#!/usr/bin/env python3
"""organs-spare: rebuild video/assets/ (gitignored) = VO + music copies, every footage plate (1080x1920, 30 fps) and the
card thumbnails / cutouts, all with ONE warm grade (palette sunrise-coral, grade "warm golden morning" = the WARM chain
of palmaris prep_assets.sh). Also writes episode/plates.js = where each still sits on its plate, so the overlays in
episode/episode.js are written in SOURCE pixels of the footage file (measured on the Pixabay files) and land on the picture.

  python3 prep_assets.py [name ...]      # default: all

still plate = source scaled by s, source point (ax, ay) placed at plate (X, Y), on a canvas (white / warm / light)
video plate = source trimmed from ss (data-media-start stays 0), cropped to 9:16, scaled to 1080x1920
Sources (footage-map.md): every file is Pixabay License, none AI.
"""
import json, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
A = HERE / 'assets'
F = HERE.parent / 'assets' / 'footage' / 'px'
AUD = HERE.parent / 'assets' / 'audio'
A.mkdir(exist_ok=True)
W, H = 1080, 1920
WARM = ('eq=contrast=1.06:saturation=1.14:gamma=1.03,colorbalance=rs=0.05:gs=0.0:bs=-0.08:rm=0.07:gm=0.01:bm=-0.07:'
        'rh=0.05:gh=0.02:bh=-0.05')
ENC = '-an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30 -g 15'.split()
CREAM = (247, 236, 222)


def run(cmd):
    subprocess.run(cmd, check=True)


def grade(png, out, q=2):
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(png), '-vf', f'format=rgb24,{WARM}', '-q:v', str(q), str(out)])


def grade_rgba(png, out):
    """warm grade a cutout and keep its alpha"""
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(png), '-filter_complex',
         f'[0:v]format=rgba,split[c][a];[c]format=rgb24,{WARM}[g];[a]alphaextract[m];[g][m]alphamerge,format=rgba',
         '-frames:v', '1', str(out)])


def lerp(a, b, u):
    return a + (b - a) * u


def radial(c0, c1, cx=540, cy=820, r=1050, sy=0.75):
    """palette radial backdrop (centre c0 -> edge c1), like palmaris bg-warm.png"""
    import numpy as np
    y, x = np.mgrid[0:H, 0:W]
    u = np.clip(np.hypot(x - cx, (y - cy) * sy) / r, 0, 1)[..., None]
    arr = (np.array(c0) * (1 - u) + np.array(c1) * u).astype('uint8')
    return Image.fromarray(arr, 'RGB')


BG2, BG = (194, 69, 58), (42, 15, 18)          # palette bg2 / bg (sunrise-coral)


def canvas(kind):
    if kind == 'white':
        return Image.new('RGB', (W, H), (255, 255, 255))
    if kind == 'cream':
        return Image.new('RGB', (W, H), CREAM)
    if kind == 'light':                          # peach glow so dark organs (spleen) read
        return radial((250, 222, 200), BG2, r=1150)
    return radial(BG2, BG)                       # warm


def src_img(name):
    im = Image.open(F / name)
    return im.convert('RGBA')


def lines40607():
    """40607 line drawing: inside of the body is transparent -> cream paper; every English label painted out."""
    im = src_img('40607.png')
    bg = Image.new('RGBA', im.size, CREAM + (255,))
    bg.alpha_composite(im)
    # the outside of the body is solid opaque black: keep only big black areas (opening 11 px), paint them cream,
    # then redraw a 4 px silhouette line on their edge (thin drawing lines are untouched)
    opq = im.split()[3].point(lambda v: 255 if v > 128 else 0)
    big = opq.filter(ImageFilter.MinFilter(11)).filter(ImageFilter.MaxFilter(11))
    edge = Image.eval(big.filter(ImageFilter.MaxFilter(5)), lambda v: v)
    ring = Image.composite(Image.new('L', im.size, 255), Image.new('L', im.size, 0),
                           Image.eval(big, lambda v: 255 - v)).point(lambda v: v)
    ring = Image.eval(ring, lambda v: v)
    ring = Image.fromarray(((__import__('numpy').array(big.filter(ImageFilter.MaxFilter(1))) > 0) &
                            (__import__('numpy').array(big.filter(ImageFilter.MinFilter(9))) == 0)).astype('uint8') * 255)
    bg.paste(CREAM + (255,), (0, 0), big)
    bg.paste((0, 0, 0, 255), (0, 0), ring)
    d = ImageDraw.Draw(bg)
    for box in [(60, 958, 442, 1222), (560, 250, 712, 296), (860, 812, 962, 858), (700, 950, 1010, 996),
                (660, 1040, 786, 1086), (660, 1120, 752, 1166), (160, 1158, 476, 1200)]:
        d.rectangle(box, fill=CREAM + (255,))
    return bg


def ribs_cream():
    """2931058: black lines on transparent -> cream lines (x-ray look on the warm backdrop)"""
    im = src_img('2931058.png')
    r, g, b, a = im.split()
    return Image.merge('RGBA', (Image.new('L', im.size, 246), Image.new('L', im.size, 232), Image.new('L', im.size, 214), a))


def abd(noapp=False):
    im = src_img('1463369.jpg')
    if noapp:   # appendix painted out with the white skin under the caecum (feathered patch)
        patch = im.crop((372, 972, 482, 1072)).resize((70, 104)).filter(ImageFilter.GaussianBlur(3))
        m = Image.new('L', patch.size, 0)
        ImageDraw.Draw(m).ellipse((4, 4, patch.size[0] - 4, patch.size[1] - 4), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(7))
        im.paste(patch, (430, 884), m)
    return im


# still plates: name -> (source loader, s, (ax, ay) -> (X, Y), canvas)
STILLS = {
    'hook': (lambda: src_img('1463369.jpg'), 1.1, (640, 300), (540, 740), 'white'),
    'sick': (lambda: src_img('1463369.jpg'), 2.2, (465, 925), (540, 820), 'white'),
    'safe': (lambda: abd(), 1.6, (520, 820), (540, 820), 'white'),
    'safe2': (lambda: abd(True), 1.6, (520, 820), (540, 820), 'white'),
    'q_app': (lines40607, 2.0, (385, 930), (540, 850), 'cream'),
    'app': (lines40607, 3.0, (385, 925), (560, 780), 'cream'),
    'noneed': (lines40607, 1.35, (430, 820), (560, 860), 'cream'),
    'q_spl': (lambda: src_img('9333958.jpg'), 0.74, (700, 640), (560, 800), 'light'),
    'spleen': (lambda: src_img('9333958.jpg'), 0.56, (700, 640), (360, 820), 'light'),
    'twist': (lambda: src_img('9333958.jpg'), 0.66, (700, 640), (540, 880), 'light'),
    'q_gb': (lambda: src_img('6694036.png'), 0.86, (690, 640), (540, 800), 'warm'),
    'liver': (lambda: src_img('6694036.png'), 0.82, (690, 620), (560, 720), 'warm'),
    'gb': (lambda: src_img('3332302.jpg'), 0.84, (640, 430), (560, 780), 'warm'),
    'ribs': (ribs_cream, 1.12, (486, 640), (540, 760), 'warm'),
    'wbc': (lambda: src_img('7118470.jpg'), 0.74, (620, 640), (540, 800), 'light'),
}
# rice: photo card on its own blurred copy (like palmaris "ball"): card = photo scaled 0.80 at (40, 330)
RICE = {'s': 0.80, 'x': 28, 'y': 330}

# video plates: name -> (file, ss, crop w, crop h, crop x, crop y, dur)
VIDEOS = {
    'alive': ('v119967.mp4', 1.5, 608, 1080, 700, 0, 1.6),
    'blood': ('v21617.mp4', 2.0, 608, 1080, 640, 0, 1.0),
    'germ': ('v83237.mp4', 1.0, 810, 1440, 1300, 0, 1.9),
    'vax': ('v72551.mp4', 7.68, 608, 1080, 1130, 0, 3.3),
}

MAP = {}
FADE_LOW = {'safe': (1080, 1420), 'safe2': (1080, 1420)}


def still(name):
    load, s, (ax, ay), (X, Y), cv = STILLS[name]
    im = load()
    ox, oy = X - s * ax, Y - s * ay
    MAP[name] = {'s': s, 'ox': round(ox, 2), 'oy': round(oy, 2)}
    sc = im.resize((round(im.size[0] * s), round(im.size[1] * s)), Image.LANCZOS)
    c = canvas(cv).convert('RGBA')
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    layer.paste(sc, (round(ox), round(oy)), sc)
    c.alpha_composite(layer)
    if name in FADE_LOW:   # r2 (review r1): no empty white lower half -> the drawing fades into the palette backdrop
        import numpy as np
        y0, y1 = FADE_LOW[name]
        a = np.clip((np.arange(H) - y0) / (y1 - y0), 0, 1)
        m = Image.fromarray((np.repeat(a[:, None], W, 1) * 255).astype('uint8'), 'L')
        c.paste(canvas('warm').convert('RGBA'), (0, 0), m)
    tmp = A / f'_{name}.png'
    c.convert('RGB').save(tmp)
    grade(tmp, A / f'{name}.jpg')
    tmp.unlink()


def rice():
    im = Image.open(F / '7249273.jpg').convert('RGB')
    s = RICE['s']
    card = im.resize((round(im.size[0] * s), round(im.size[1] * s)), Image.LANCZOS)
    big = im.resize((round(im.size[0] * H / im.size[1]), H), Image.LANCZOS)
    x0 = (big.size[0] - W) // 2
    bg = big.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg, lambda v: int(v * 0.72))
    d = ImageDraw.Draw(bg)
    cx, cy = RICE['x'] + (W - 2 * RICE['x'] - card.size[0]) // 2, RICE['y']
    d.rounded_rectangle((cx - 10, cy - 10, cx + card.size[0] + 10, cy + card.size[1] + 10), 34, fill=(26, 10, 6))
    m = Image.new('L', card.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, card.size[0], card.size[1]), 26, fill=255)
    bg.paste(card, (cx, cy), m)
    MAP['rice'] = {'s': s, 'ox': cx, 'oy': cy}
    tmp = A / '_rice.png'
    bg.save(tmp)
    grade(tmp, A / 'rice.jpg')
    tmp.unlink()


def video(name):
    f, ss, cw, ch, cx, cy, dur = VIDEOS[name]
    run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(dur), '-i', str(F / f), '-vf',
         f'fps=30,crop={cw}:{ch}:{cx}:{cy},scale={W}:{H}:flags=lanczos,{WARM}', *ENC, str(A / f'{name}.mp4')])


def cutouts():
    """card thumbnails + the small spleen cutout (hook / ribs / liver): RGBA, warm graded"""
    spl = src_img('9333958.jpg').crop((150, 20, 1180, 1250))      # whole spleen + vessels
    spl.thumbnail((520, 620), Image.LANCZOS)
    spl.save(A / '_spl.png'); grade_rgba(A / '_spl.png', A / 'spleen-cut.png')
    gbl = src_img('6694036.png').crop((210, 280, 1170, 1000))      # liver + gallbladder
    gbl.thumbnail((600, 460), Image.LANCZOS)
    gbl.save(A / '_gbl.png'); grade_rgba(A / '_gbl.png', A / 'liver-cut.png')
    app = lines40607().crop((270, 830, 490, 1006)).convert('RGB')  # caecum + appendix (labels painted out)
    app = app.resize((660, 528), Image.LANCZOS)
    ImageDraw.Draw(app).ellipse((250, 150, 470, 420), outline=(255, 210, 63), width=14)   # palette accent ring
    app.save(A / '_app.png'); grade(A / '_app.png', A / 'app-cut.jpg')
    for n in ('_spl.png', '_gbl.png', '_app.png'):
        (A / n).unlink()


def copies():
    for n in ('vo-th.mp3', 'music-el-organs.mp3'):
        run(['cp', str(AUD / n), str(A / n)])


want = set(sys.argv[1:]) or {'copies', 'cutouts', 'rice', *STILLS, *VIDEOS}
if 'copies' in want:
    copies()
if 'cutouts' in want:
    cutouts()
old = HERE / 'episode' / 'plates.js'
if old.exists():
    txt = old.read_text()
    MAP.update(json.loads(txt[txt.index('{'):txt.rindex('}') + 1]))
for n in STILLS:
    if n in want:
        still(n)
if 'rice' in want:
    rice()
for n in VIDEOS:
    if n in want:
        video(n)
(HERE / 'episode' / 'plates.js').write_text(
    '/* GENERATED by prep_assets.py: still plates, plate = (ox + s*x, oy + s*y) for a source pixel (x, y) */\n'
    'window.PLATES=' + json.dumps(MAP, sort_keys=True) + ';\n')
print('ok', sorted(want))
