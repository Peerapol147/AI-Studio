"""Cut-out edges (v3.8 review round 2: a white/grey ring from the old studio backdrop round arms and hair).

defringe(cut, original, box): every semi-transparent edge pixel is UNMIXED: observed = a*subject + (1-a)*backdrop,
so subject = (observed - (1-a)*backdrop) / a, with the backdrop colour estimated locally from the original photo
around the subject. Fur and hair keep their detail and lose the old backdrop's colour (a first version pushed the
inner colour outward instead: it put a dark ragged band round the camel's fur). Alpha is unchanged.
Without the original (a hand-made cut-out) it falls back to that push, limited to the soft edge.
toward_bg(cut, original, box): how far (RGB units) the edge band's colour is pulled from the subject's inner band
toward the original backdrop's colour, over the soft (semi-transparent) edge only.
"""
import numpy as np
from PIL import Image, ImageFilter

FRINGE = 40        # toward_bg above this = WARN: look at the edge (backlit fur/hair also score high, so not an ERROR)


def _box(x, r, ax):
    pad = [(r + 1, r) if i == ax else (0, 0) for i in range(x.ndim)]
    c = np.cumsum(np.pad(x, pad, mode='edge'), axis=ax)
    n = x.shape[ax]
    return (np.take(c, range(2 * r + 1, 2 * r + 1 + n), axis=ax) - np.take(c, range(0, n), axis=ax)) / (2 * r + 1)


def blur(arr, r):
    """Box blur twice (close to a gaussian) on a float array."""
    x = arr.astype(np.float32)
    for _ in range(2):
        x = _box(_box(x, r, 0), r, 1)
    return x


def _fill(values, mask, radii=(4, 12, 30, 80)):
    """Per channel: normalised blur of values where mask, widening radius until every pixel has a value."""
    out = np.zeros(values.shape, dtype=np.float32)
    done = np.zeros(mask.shape, bool)
    m = mask.astype(np.float32)
    for r in radii:
        w = blur(m, r)
        ok = (w > 0.02) & ~done
        for c in range(values.shape[2]):
            v = blur(values[..., c] * m, r) / np.maximum(w, 1e-6)
            out[..., c][ok] = v[ok]
        done |= ok
    out[~done] = values[~done]
    return out


def defringe(cut, original=None, box=None):
    cut = cut.convert('RGBA')
    A = cut.split()[3]
    a = np.asarray(A, dtype=np.float32) / 255
    C = np.asarray(cut.convert('RGB'), dtype=np.float32)
    soft = a < 0.98
    if original is not None and box is not None:
        O = np.asarray(original.convert('RGB').crop(tuple(box)), dtype=np.float32)
        if O.shape[:2] == a.shape:
            B = _fill(O, a < 0.05)                                  # backdrop colour behind every edge pixel
            aa = np.maximum(a, 0.2)[..., None]
            F = (C - (1 - aa) * B) / aa
            # a soft pixel that IS backdrop (the cut-out's own alpha feather reaches past the subject) unmixes to the
            # backdrop again: there take the subject's colour just inside instead; elsewhere keep the unmixed detail
            core = np.asarray(A.filter(ImageFilter.MinFilter(5)), dtype=np.float32) / 255 > 0.98
            I = _fill(C, core, (3, 8, 20, 50))
            t = np.clip(np.linalg.norm(C - B, axis=2) / 40, 0, 1)[..., None]
            out = np.where(soft[..., None], t * F + (1 - t) * I, C)
            return Image.fromarray(np.dstack([out.clip(0, 255), a * 255]).astype(np.uint8), 'RGBA')
    core = np.asarray(A.filter(ImageFilter.MinFilter(5)), dtype=np.float32) / 255 > 0.98
    I = _fill(C, core, (3, 8, 20, 50))
    out = np.where(soft[..., None], I, C)
    return Image.fromarray(np.dstack([out.clip(0, 255), a * 255]).astype(np.uint8), 'RGBA')


def toward_bg(cut, original, box):
    cut = cut.convert('RGBA')
    A = cut.split()[3]
    a = np.asarray(A, dtype=np.float32) / 255
    rgb = np.asarray(cut.convert('RGB'), dtype=np.float32)
    f = lambda k: np.asarray(A.filter(ImageFilter.MinFilter(k)), dtype=np.float32) / 255
    edge = (a > 0.3) & (a < 0.98) & (f(7) < 0.5)          # the soft edge: only a mixed pixel can carry backdrop colour
    #  (an opaque edge that is lighter is the photo's own rim light: the cat's backlit fur, hair against a window)
    ring = (f(9) > 0.9) & (f(25) < 0.5)                    # 4-12 px inside
    o = np.asarray(original.convert('RGB').crop(tuple(box)), dtype=np.float32)
    if o.shape[:2] != a.shape:
        return 0.0
    bgm = (a < 0.05) & (np.asarray(A.filter(ImageFilter.MaxFilter(25)), dtype=np.float32) / 255 > 0.5)
    if edge.sum() < 50 or ring.sum() < 50 or bgm.sum() < 50:
        return 0.0
    e, i, b = rgb[edge].mean(0), rgb[ring].mean(0), o[bgm].mean(0)
    d = b - i
    n = float(np.linalg.norm(d))
    return float(np.dot(e - i, d) / n) if n > 1 else 0.0
