#!/usr/bin/env python3
"""Cover (uploaded thumbnail) A/B check, separate from frame 0 (palmaris feedback 7-8, 2026-11-26).

  python3 tools/cover_check.py <project> [--final] [--no-git]
  python3 tools/cover_check.py log <project> --variant a --ctr 9.8 [--impressions 1200] [--note ".."]

The user: "ปกชีพ ไม่น่ากด ... คนกดสูงสุดแค่ 11% อยากได้ปกที่เห็นแล้วอยากกด" and "มันล้นๆ บาลานซ์ไม่ดีปะ".
Frame 0 of the clip keeps its own rule (understood in 1 s with the sound off: the Shorts feed shows frame 0, and most
views come from the feed). The cover is the image uploaded as thumbnail and may be a curiosity line instead, made in 2
variants every episode so CTR can be compared (YouTube "Test & compare", or one per platform), then logged.

look.json "covers": [{"id": "a", "lines": ["หมอตัดเส้นนี้", "ไปใช้ได้!?"]}, {"id": "b", "lines": [...]}]
images + layout: <project>/covers/cover-<id>.jpg and cover-<id>.json from `node tools/cover_shot.js video/cover.html
<project>/covers a,b` (template: templates/brainrot-v3/cover.html). The jpgs are committed (small, public anyway once
uploaded) so later episodes can be compared with them.

ERROR (exit 1):
  - the text in the image (cover-<id>.json) is not the look.json text (cover_shot.js injects look.json; a stale image or
    a hand-edited cover.html fails)
  - fewer than 2 variants, a variant with 0 or more than 2 lines, two variants with the same text
  - a word repeated inside one cover (same token twice, or the same 3+ letter Thai run twice: "ร่างกาย... ร่างกาย")
  - cover text equal/similar (look.py similarity >= 0.6) to a cover or frame-0 text of ANY earlier episode of the channel
  - layout (from cover-<id>.json): text lines overlapping each other or the badge, a text/badge box closer than
    MARGIN px to the image edge or overflowing its box, a text line whose letters are under MIN_PX tall when the
    cover is shrunk to 200 px wide, or a text area with too little light/dark contrast at 200 px (p95-p5 luma < MIN_CONTRAST)
  - --final: images/layout missing
  - v3.8 photo composite (ผู้ใช้ 2026-11-30 "ปกโคตรจะกากเลยปกติอะ ใช้ภาพต่างๆ มาตัดต่อ ทำสี"): no cut-out hero photo on
    the cover (data-cover="hero" from covers/photos.json, rembg cut-out), the hero not a real photo (flat fills = clip-art),
    the hero drawn under HERO_MIN of the cover, a photo not in covers/photos.json / without licence / labelled AI,
    a photo blown up more than UPSCALE_ERR x (WARN over UPSCALE_WARN x: "แตก" risk from a small original),
    a hero cut-out that was not defringed (tools/cutout_edge.py: no white/grey ring from the old backdrop); WARN when
    its soft edge still leans toward the backdrop colour (toward_bg > FRINGE)
  - the whole cover at 200 px: flat (share of 10x10 tiles with almost no detail > MAX_FLAT: "พื้นเรียบไร้จุดเด่น"),
    washed out (colourfulness < MIN_COLORFUL), too bright (mean luma > MAX_MEAN: the channel's covers are dark),
    or low overall contrast (p95-p5 luma < MIN_CONTRAST_ALL)
  - A and B with the same hero photo (same photos.json source:id): A/B must test two pictures
  - a formal/written word in the cover text (by word with pythainlp: pip install pythainlp; else substrings) (ข้อความต้องผ่านขั้นเกลาภาษาพูด style.md); --final: no "draft" (the
    text before the spoken-Thai pass) in a cover entry
  - --final: a cover whose edge sheet (covers/edge-<id>.png) was not looked at (covers[].edge_checked != true)
WARN: images missing (not final), no earlier cover images found to compare, no "draft" (not final), upscale,
  edge not looked at yet (not final), a solid edge band leaning to the old backdrop (cutout_edge.opaque_toward).
Writes <project>/covers/cover-<id>-200.png (what a phone grid shows) and covers/compare.png (this episode's A/B next to
up to 6 earlier covers of the channel): the director looks at compare.png before sending.
Thresholds are tool settings from the feedback (2 lines, 200 px), not research numbers. The v3.8 image thresholds were
set on 2026-11-30 from the covers the user rejected (flat 0.19-0.63, colourfulness 41-56, mean luma up to 0.81) and the
approved desert cover / v3.8 samples (flat 0.09-0.18, colourfulness 63-95, mean 0.26-0.51).
"""
import argparse, datetime, io, json, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import look  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
MARGIN = 40          # px from the 1080x1920 edge
MIN_PX = 9           # text font size after shrinking to 200 px wide (170 px font -> 31 px; 60 px font -> 11 px)
MIN_CONTRAST = 0.30  # p95 - p5 luma (0..1) inside a text line box at 200 px
THAI_RUN = 3
MAX_FLAT = 0.25          # share of 10x10 tiles at 200 px whose RGB std is < FLAT_STD
FLAT_STD = 4
MIN_COLORFUL = 55        # Hasler-Suesstrunk colourfulness at 200 px
MAX_MEAN = 0.58          # mean luma 0..1 at 200 px
MIN_CONTRAST_ALL = 0.60  # p95 - p5 luma of the whole cover at 200 px
HERO_MIN = 0.18          # drawn hero (cut-out) area / cover area
from cutout_edge import FRINGE  # noqa: E402  (edge ring in the old backdrop colour)
ART_SCORE = 0.47         # art_score above this = clip-art/cartoon, not a photo
HERO_FLAT = 0.5          # share of flat tiles inside the hero's opaque area = flat fills, not a photo
UPSCALE_WARN, UPSCALE_ERR = 2.0, 3.0
SOURCES = ('pixabay', 'smithsonian', 'wikimedia', 'local')   # local = a footage file credited in assets/credits/footage.json (cover_photos.py get local:...)
# written/formal words that the spoken-Thai pass (style.md "ขั้นเกลาภาษาพูด") removes
FORMAL = ('ซึ่ง', 'ดังนั้น', 'อย่างไร', 'เพราะเหตุใด', 'หรือไม่', 'ท่าน', 'จึง', 'มิได้', 'ทั้งนี้', 'อนึ่ง', 'บ่งบอก')
SMALL = 200


def tokens(text):
    return [t for t in re.split(r'[\s*?!.,:;"\'“”‘’=\-–—()/]+', text.lower()) if t]


def repeated(lines):
    """First repeated word/run in a cover, or None."""
    toks = tokens(' '.join(lines))
    seen = set()
    for t in toks:
        if len(t) >= 2 and t in seen:
            return t
        seen.add(t)
    s = look._norm(''.join(lines))
    for n in range(len(s) // 2, THAI_RUN - 1, -1):
        for i in range(len(s) - n + 1):
            sub = s[i:i + n]
            if re.search(r'[ก-ฮ]', sub) and s.count(sub) >= 2:
                return sub
    return None


def _plain(t):
    return re.sub(r'[\s*]+', '', t or '')


def _overlap(a, b):
    w = min(a['x'] + a['w'], b['x'] + b['w']) - max(a['x'], b['x'])
    h = min(a['y'] + a['h'], b['y'] + b['h']) - max(a['y'], b['y'])
    return max(0, w) * max(0, h) / max(1, min(a['w'] * a['h'], b['w'] * b['h']))


def layout_errors(geo, vid):
    errs = []
    W, H = geo.get('w') or 1080, geo.get('h') or 1920
    items = [i for i in geo.get('items', []) if i['kind'] in ('text', 'badge', 'tag')]
    texts = [i for i in items if i['kind'] == 'text']
    if len(texts) > 2:
        errs.append(f'cover {vid}: {len(texts)} text lines on the image (max 2)')
    for e in geo.get('errors') or []:
        errs.append(f'cover {vid}: page error {e}')
    for k, a in enumerate(items):
        if a['x'] < MARGIN or a['y'] < MARGIN or a['x'] + a['w'] > W - MARGIN or a['y'] + a['h'] > H - MARGIN:
            errs.append(f'cover {vid}: {a["kind"]} {a["text"]!r} touches/leaves the edge (keep {MARGIN} px inside)')
        if a.get('overflow'):
            errs.append(f'cover {vid}: {a["kind"]} {a["text"]!r} overflows its box')
        for b in items[k + 1:]:
            if _overlap(a, b) > 0.02:
                errs.append(f'cover {vid}: {a["kind"]} {a["text"]!r} overlaps {b["kind"]} {b["text"]!r}')
        if a['kind'] == 'text' and a.get('font_px', 99) * SMALL / W < MIN_PX:
            errs.append(f'cover {vid}: text {a["text"]!r} is {a["font_px"] * SMALL / W:.1f} px at {SMALL} px wide '
                        f'(min {MIN_PX}): make it bigger or shorter')
    return errs


def small_and_contrast(img_path, geo, vid, out):
    from PIL import Image
    im = Image.open(img_path).convert('RGB')
    W = im.width
    s = SMALL / W
    sm = im.resize((SMALL, round(im.height * s)), Image.LANCZOS)
    sm.save(out)
    errs = []
    g = sm.convert('L')
    for i in (geo or {}).get('items', []):
        if i['kind'] != 'text':
            continue
        box = (int(i['x'] * s), int(i['y'] * s), max(int(i['x'] * s) + 1, int((i['x'] + i['w']) * s)),
               max(int(i['y'] * s) + 1, int((i['y'] + i['h']) * s)))
        crop = g.crop(box)
        px = sorted(crop.get_flattened_data() if hasattr(crop, 'get_flattened_data') else crop.getdata())
        if not px:
            continue
        c = (px[int(len(px) * .95) - 1 if len(px) > 1 else 0] - px[int(len(px) * .05)]) / 255
        if c < MIN_CONTRAST:
            errs.append(f'cover {vid}: text {i["text"]!r} has low contrast at {SMALL} px ({c:.2f} < {MIN_CONTRAST})')
    return sm, errs


def old_covers(root, channel, exclude, use_git):
    """[(episode id, PIL image)] of earlier covers: projects/*/covers/cover-*.jpg here and on claude/ep-* branches."""
    from PIL import Image
    found = {}
    for f in sorted((root / 'projects').glob('*/covers/cover-*.jpg')):
        pid = f.parts[-3]
        m = look.ID_RE.match(pid)
        if m and m.group(2) == channel and pid != exclude and pid < exclude:
            found.setdefault(f'{pid}/{f.name}', lambda f=f: Image.open(f))
    if use_git:
        refs = (look._git(root, 'for-each-ref', '--format=%(refname)', 'refs/remotes/origin/claude/ep-*',
                          'refs/heads/claude/ep-*') or '').split()
        for ref in refs:
            names = look._git(root, 'ls-tree', '-r', '--name-only', ref, 'projects') or ''
            for n in names.split():
                mm = re.match(r'projects/([^/]+)/covers/(cover-[^/]+\.jpg)$', n)
                if not mm:
                    continue
                pid = mm.group(1); m = look.ID_RE.match(pid)
                if not (m and m.group(2) == channel and pid != exclude and pid < exclude):
                    continue
                key = f'{pid}/{mm.group(2)}'
                if key not in found:
                    def ld(ref=ref, n=n):
                        b = subprocess.run(['git', '-C', str(root), 'show', f'{ref}:{n}'], capture_output=True).stdout
                        return Image.open(io.BytesIO(b))
                    found[key] = ld
    keys = sorted(found)[-6:]
    out = []
    for k in keys:
        try:
            out.append((k, found[k]().convert('RGB')))
        except Exception:                                     # unreadable blob: skip, it is only for looking at
            pass
    return out


def compare_sheet(mine, olds, out):
    from PIL import Image, ImageDraw
    tiles = [(f'THIS {k}', im) for k, im in mine] + [(k, im) for k, im in olds]
    th = max(im.height for _, im in tiles) if tiles else 356
    sheet = Image.new('RGB', (len(tiles) * (SMALL + 10) + 10, th + 40), (24, 24, 24))
    d = ImageDraw.Draw(sheet)
    for n, (k, im) in enumerate(tiles):
        im = im.resize((SMALL, round(im.height * SMALL / im.width)))
        x = 10 + n * (SMALL + 10)
        sheet.paste(im, (x, 30))
        d.text((x, 8), k[-30:], fill=(255, 255, 255) if k.startswith('THIS') else (170, 170, 170))
    sheet.save(out)


def _px(im):
    return list(im.get_flattened_data() if hasattr(im, 'get_flattened_data') else im.getdata())


def image_stats(sm):
    """(contrast, mean luma, colourfulness, flat share) of a 200 px wide RGB image."""
    from PIL import ImageStat
    g = sorted(_px(sm.convert('L')))
    n = len(g)
    contrast = (g[int(n * .95) - 1] - g[int(n * .05)]) / 255
    mean = sum(g) / n / 255
    r, gg, b = (_px(c) for c in sm.split())
    rg = [x - y for x, y in zip(r, gg)]
    yb = [(x + y) / 2 - z for x, y, z in zip(r, gg, b)]
    def ms(v):
        m = sum(v) / len(v)
        return m, (sum((q - m) ** 2 for q in v) / len(v)) ** .5
    (mrg, srg), (myb, syb) = ms(rg), ms(yb)
    colorful = (srg ** 2 + syb ** 2) ** .5 + .3 * (mrg ** 2 + myb ** 2) ** .5
    W, H = sm.size
    tiles = [(x, y) for y in range(0, H - 9, 10) for x in range(0, W - 9, 10)]
    flat = sum(1 for x, y in tiles if max(ImageStat.Stat(sm.crop((x, y, x + 10, y + 10))).stddev) < FLAT_STD)
    return contrast, mean, colorful, flat / max(1, len(tiles))


def look_errors(sm, vid):
    c, mean, col, flat = image_stats(sm)
    errs = []
    if flat > MAX_FLAT:
        errs.append(f'cover {vid}: {flat:.0%} of the cover is flat at {SMALL} px (max {MAX_FLAT:.0%}): '
                    f'"พื้นเรียบไร้จุดเด่น": fill it with the photo composite (bg photo + hero), not a colour field')
    if col < MIN_COLORFUL:
        errs.append(f'cover {vid}: colourfulness {col:.0f} < {MIN_COLORFUL} at {SMALL} px: grade the photos '
                    f'(split tone, saturation, rim light; templates/brainrot-v3/cover.html "grade")')
    if mean > MAX_MEAN:
        errs.append(f'cover {vid}: too bright (mean luma {mean:.2f} > {MAX_MEAN}): "ภาพสว่างจืด": darken the background/edges')
    if c < MIN_CONTRAST_ALL:
        errs.append(f'cover {vid}: overall contrast {c:.2f} < {MIN_CONTRAST_ALL} at {SMALL} px')
    return errs


def art_score(png):
    """Clip-art score of a cut-out's inside: share of it covered by its 32 commonest colours minus its share of
    mid-strength texture. Photos (fur, skin, sand, crystal, even a smooth studio portrait) -0.2..0.37; flat,
    gradient, striped or cartoon art 0.57..1.0 (v3.8 review 2026-11-30: gradient/pattern clip-art passed the old
    flat-tile test, so did user-supplied cartoon art)."""
    from collections import Counter
    from PIL import Image, ImageChops, ImageFilter
    im = Image.open(png).convert('RGBA')
    im = im.resize((400, max(1, round(im.height * 400 / im.width))), Image.LANCZOS)
    a = _px(im.split()[3].filter(ImageFilter.MinFilter(9)))          # inside only, away from the cut edge
    g = im.convert('L')
    hp = _px(ImageChops.difference(g, g.filter(ImageFilter.GaussianBlur(1.5))))
    rgb = _px(im)
    ins = [i for i, x in enumerate(a) if x > 250]
    if not ins:
        return 1.0
    mid = sum(1 for i in ins if 2 <= hp[i] <= 10) / len(ins)
    c = Counter((rgb[i][0] >> 3, rgb[i][1] >> 3, rgb[i][2] >> 3) for i in ins)
    return sum(n for _, n in c.most_common(32)) / len(ins) - mid


def hero_is_photo(png):
    """True if the opaque part of the cut-out has photo detail (clip-art / SVG = flat fills, gradients, patterns)."""
    from PIL import Image, ImageStat
    im = Image.open(png).convert('RGBA')
    im = im.resize((200, max(1, round(im.height * 200 / im.width))))
    a = im.split()[3]
    rgb = im.convert('RGB')
    flat = tot = 0
    for y in range(0, im.height - 9, 10):
        for x in range(0, im.width - 9, 10):
            box = (x, y, x + 10, y + 10)
            if ImageStat.Stat(a.crop(box)).mean[0] < 250:
                continue                                      # edge or background tile
            tot += 1
            if max(ImageStat.Stat(rgb.crop(box)).stddev) < FLAT_STD:
                flat += 1
    return tot > 0 and flat / tot <= HERO_FLAT and art_score(png) <= ART_SCORE


def fringe(cdir, p):
    """tools/cutout_edge.toward_bg of a photos.json entry's cut-out (0 when the original is not on disk)."""
    from PIL import Image
    import cutout_edge
    orig, cut = cdir / p.get('file', ''), cdir / p['cutout']
    if not p.get('cut_box') or not orig.is_file() or not cut.is_file():
        return 0.0
    return cutout_edge.toward_bg(Image.open(cut), Image.open(orig), p['cut_box'])


def photo_errors(geo, vid, cdir, photos):
    """(errors, warnings) for the real-photo parts of one cover."""
    errs, warns = [], []
    W, H = geo.get('w') or 1080, geo.get('h') or 1920
    imgs = [i for i in geo.get('items', []) if i['kind'] in ('hero', 'photo')]
    by_role = {p.get('role'): p for p in photos}
    heroes = [i for i in imgs if i['kind'] == 'hero']
    if not heroes:
        errs.append(f'cover {vid}: no hero photo (a real person/animal/object cut out with tools/cover_photos.py cutout, '
                    f'look.json covers[].photos.hero): "ปก = ภาพจริงตัดต่อ"')
    for i in imgs:
        role = i.get('role') or '?'
        if not i.get('loaded', True):
            errs.append(f'cover {vid}: {i["kind"]} {role} did not load ({i.get("src")})')
            continue
        p = by_role.get(role)
        if not p:
            errs.append(f'cover {vid}: photo {role} is not in covers/photos.json (licence/credit unknown): '
                        f'tools/cover_photos.py get')
            continue
        if p.get('source') not in SOURCES or not p.get('license') or not p.get('page'):
            errs.append(f'cover {vid}: photo {role} has no source/licence/page in photos.json')
        if p.get('ai') != 'ok':
            errs.append(f'cover {vid}: photo {role} is labelled AI generated ({p.get("ai_check")}): use a real photo')
        sc = i.get('scale') or 0
        if sc > UPSCALE_ERR:
            errs.append(f'cover {vid}: {role} is blown up {sc:.1f}x ({i.get("natural_w")} px source): it breaks up '
                        f'("แตก"): pick a bigger original or draw it smaller')
        elif sc > UPSCALE_WARN:
            warns.append(f'cover {vid}: {role} is blown up {sc:.1f}x: look at it at full size for blur/blocks')
        if i['kind'] == 'hero':
            if p.get('cutout') and not (cdir / p['cutout']).exists():
                errs.append(f'cover {vid}: {p["cutout"]} is not on disk (covers/photos/ is not in git): '
                            f'python3 tools/cover_photos.py restore {cdir.parent}')
                continue
            if not p.get('cutout') or not str(i.get('src', '')).endswith(p['cutout']):
                errs.append(f'cover {vid}: hero {role} is not a cut-out: tools/cover_photos.py cutout <project> {role}')
            elif not hero_is_photo(cdir / p['cutout']):
                errs.append(f'cover {vid}: hero {role} looks like flat clip-art, not a photo: "ห้ามคลิปอาร์ต"')
            elif not p.get('defringe'):
                errs.append(f'cover {vid}: hero {role} cut-out was not defringed (its edge may keep the old backdrop\'s '
                            f'colour: a white/grey ring): python3 tools/cover_photos.py cutout {cdir.parent} {role}')
            else:
                fr = fringe(cdir, p)
                if fr > FRINGE:
                    warns.append(f'cover {vid}: hero {role} soft edge leans toward the old backdrop colour ({fr:.0f}): '
                                 f'look at the edge at full size (backlit fur/hair can score high and be fine)')
            dw = min(W, (i.get('natural_w') or 0) * sc)
            dh = min(H, (i.get('natural_h') or 0) * sc)
            if dw * dh / (W * H) < HERO_MIN:
                errs.append(f'cover {vid}: hero {role} covers {dw * dh / (W * H):.0%} of the cover '
                            f'(min {HERO_MIN:.0%}): make the subject big')
    return errs, warns


# Thai has no spaces: a formal word inside a longer everyday word is not formal ("ท่านอน" = ท่า+นอน, not ท่าน)
NOT_FORMAL = {'ท่าน': ('ท่านอน', 'ท่านั่ง', 'ท่าน้ำ', 'ท่านี้', 'ท่านั้น', 'ท่าไหน'), 'จึง': (), 'ซึ่ง': (),
              'บ่งบอก': (), 'หรือไม่': ('หรือไม่ก็',)}


def formal_words(text):
    """Formal/written words in a cover line, by word (pythainlp when installed, else substrings minus the known
    everyday compounds in NOT_FORMAL)."""
    try:
        from pythainlp.tokenize import word_tokenize
        toks = word_tokenize(text, engine='newmm')
        return [w for w in FORMAL if w in toks or (' ' not in w and any(w == t for t in toks))]
    except ImportError:
        out = []
        for w in FORMAL:
            k = 0
            while (k := text.find(w, k)) >= 0:
                if not any(text.startswith(x, k) for x in NOT_FORMAL.get(w, ())):
                    out.append(w)
                    break
                k += 1
        return out


def edge_review(geo, vid, cdir, photos, cover, img, final):
    """Edge sheet covers/edge-<id>.png: 6 crops x2 of the RENDERED cover along the hero's outline (what a viewer sees).
    A solid backdrop/glow band that rembg kept as subject is not reliably measurable (natural rim light looks the
    same to a pixel test), so a person looks: --final needs covers[].edge_checked = true (v3.8 review round 3)."""
    from PIL import Image
    import cutout_edge
    errs, warns = [], []
    by_role = {p.get('role'): p for p in photos}
    im = Image.open(img).convert('RGB')
    tiles = []
    for h in [i for i in geo.get('items', []) if i['kind'] == 'hero']:
        p = by_role.get(h.get('role'))
        if not p or not p.get('cutout') or not (cdir / p['cutout']).is_file():
            continue
        cut = Image.open(cdir / p['cutout'])
        orig = cdir / p.get('file', '')
        if p.get('cut_box') and orig.is_file():
            ob = cutout_edge.opaque_toward(cut, Image.open(orig), p['cut_box'])
            if ob > cutout_edge.OPAQUE_BAND:
                warns.append(f'cover {vid}: hero {h["role"]} has a solid lighter band at its edge leaning to the old '
                             f'backdrop ({ob:.2f}): look at covers/edge-{vid}.png (natural rim light also scores high)')
        sc = h.get('scale') or 1
        for x, y in cutout_edge.edge_points(cut.split()[3]):
            cx, cy = h['x'] + x * sc, h['y'] + y * sc
            if 0 <= cx < im.width and 0 <= cy < im.height:
                box = (int(cx - 90), int(cy - 90), int(cx + 90), int(cy + 90))
                tiles.append(im.crop(box).resize((360, 360), Image.LANCZOS))
    if tiles:
        sheet = Image.new('RGB', (3 * 370 + 10, ((len(tiles) + 2) // 3) * 370 + 10), (30, 30, 30))
        for k, t in enumerate(tiles):
            sheet.paste(t, (10 + (k % 3) * 370, 10 + (k // 3) * 370))
        sheet.save(cdir / f'edge-{vid}.png')
        if not cover.get('edge_checked'):
            (errs if final else warns).append(
                f'cover {vid}: open covers/edge-{vid}.png (the hero\'s outline x2) and look for a white/grey/glow band '
                f'or a cut through the subject, then set "edge_checked": true in look.json covers[] ("ซูมดูขอบทุกครั้ง")')
    return errs, warns


def text_rules(c, final):
    """(errors, warnings): formal words, the spoken-Thai pass recorded as "draft"."""
    vid, text = c.get('id', '?'), ' '.join(c.get('lines') or [])
    errs, warns = [], []
    bad = formal_words(text)
    if bad:
        errs.append(f'cover {vid}: written word {"/".join(bad)} in {text!r}: run the spoken-Thai pass (style.md)')
    if not c.get('draft'):
        (errs if final else warns).append(f'cover {vid}: no "draft" (the text before the spoken-Thai pass, style.md '
                                          f'"ขั้นเกลาภาษาพูด"): record it so the pass is visible')
    return errs, warns


def earlier_texts(root, project, use_git):
    """[(episode id, text)] of frame-0 cover_text and covers[].lines of every earlier episode of the channel."""
    m = look.ID_RE.match(project.name)
    h = look.history(root, m.group(2), project.name, use_git, until=m.group(1))
    h.pop('_refs', None)
    out = []
    for pid, e in h.items():
        lk = e['look'] or {}
        for t in [lk.get('cover_text') or e.get('cover_text')] + [' '.join(c.get('lines', [])) for c in lk.get('covers') or []]:
            if t:
                out.append((pid, t))
    return out


def check(root, project, final=False, use_git=True):
    errs, warns = [], []
    f = project / 'look.json'
    if not f.exists():
        return [f'{f} missing'], []
    lk = json.loads(f.read_text())
    covers = lk.get('covers') or []
    if len(covers) < 2:
        errs.append('look.json "covers": need 2 variants (A/B) every episode: '
                    '[{"id": "a", "lines": [..]}, {"id": "b", "lines": [..]}]')
    texts = {}
    for c in covers:
        vid, lines = c.get('id', '?'), [l for l in c.get('lines') or [] if l.strip()]
        if not lines:
            errs.append(f'cover {vid}: no text lines')
            continue
        if len(lines) > 2:
            errs.append(f'cover {vid}: {len(lines)} lines (max 2: the user found 3 long lines "ล้นๆ")')
        r = repeated(lines)
        if r:
            errs.append(f'cover {vid}: {r!r} appears twice in {" / ".join(lines)!r}: drop one')
        texts[vid] = ' '.join(lines)
        e1, w1 = text_rules(c, final)
        errs += e1
        warns += w1
    ids = list(texts)
    # A/B must test two different pictures, not two captions on one (v3.8 review: brush-rinse B reused A's person)
    pf0 = project / 'covers' / 'photos.json'
    db = {p.get('role'): p for p in (json.loads(pf0.read_text()).get('photos', []) if pf0.exists() else [])}
    def hero_key(c):
        r = (c.get('photos') or {}).get('hero')
        e = db.get(r) or {}
        return (e.get('source'), e.get('id')) if e.get('id') else r
    heroes = {c.get('id'): hero_key(c) for c in covers if (c.get('photos') or {}).get('hero')}
    if len(heroes) >= 2 and len(set(heroes.values())) < len(heroes):
        errs.append('covers: A and B use the same hero photo: give B its own subject '
                    '(A/B must differ in the picture, not only in the words or layout)')
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if look.similarity(texts[a], texts[b]) >= 0.8:
                errs.append(f'covers {a} and {b} say the same thing: an A/B test needs 2 different lines')
    for pid, old in earlier_texts(root, project, use_git):
        for vid, t in texts.items():
            sim = look.similarity(t, old)
            if sim >= look.SIMILAR:
                errs.append(f'cover {vid} {t!r} too close to {pid} {old!r} (similarity {sim:.2f})')
    cdir = project / 'covers'
    pf = cdir / 'photos.json'
    photos = json.loads(pf.read_text()).get('photos', []) if pf.exists() else []
    mine = []
    for vid in ids:
        img, lay = cdir / f'cover-{vid}.jpg', cdir / f'cover-{vid}.json'
        if not img.exists() or not lay.exists():
            (errs if final else warns).append(
                f'cover {vid}: {img.name}/{lay.name} missing: node tools/cover_shot.js <video/cover.html> {cdir} {",".join(ids)}')
            continue
        geo = json.loads(lay.read_text())
        shown = [i['text'] for i in geo.get('items', []) if i['kind'] == 'text']
        want = next((c.get('lines') or [] for c in covers if c.get('id') == vid), [])
        if [_plain(t) for t in shown] != [_plain(t) for t in want]:
            errs.append(f'cover {vid}: the image says {" / ".join(shown)!r} but look.json covers says '
                        f'{" / ".join(want)!r}: re-run node tools/cover_shot.js (it takes the text from look.json)')
        errs += layout_errors(geo, vid)
        e3, w3 = photo_errors(geo, vid, cdir, photos)
        errs += e3
        warns += w3
        sm, e2 = small_and_contrast(img, geo, vid, cdir / f'cover-{vid}-{SMALL}.png')
        errs += e2 + look_errors(sm, vid)
        e4, w4 = edge_review(geo, vid, cdir, photos, next((c for c in covers if c.get('id') == vid), {}), img, final)
        errs += e4
        warns += w4
        mine.append((vid, sm))
    if mine:
        m = look.ID_RE.match(project.name)
        olds = old_covers(root, m.group(2), project.name, use_git)
        if not olds:
            warns.append('no earlier cover images found (projects/*/covers/ here or on claude/ep-* branches): '
                         'compare by eye with the channel page')
        compare_sheet(mine, olds, cdir / 'compare.png')
        print('look at:', cdir / 'compare.png', f'({len(olds)} earlier covers)')
    return errs, warns


def log_ctr(root, project, variant, ctr, impressions=None, note=''):
    m = look.ID_RE.match(project.name)
    f = root / 'channels' / m.group(2) / 'cover-ctr.md'
    if not f.exists():
        f.write_text('# CTR ปก A/B (tools/cover_check.py log)\nจดหลังลง ≥48 ชม. จาก YouTube Studio (Impressions click-through rate) '
                     'เทียบกับสถิติเดิมสูงสุด 11% (ผู้ใช้ 2026-11-26)\n\n'
                     '| วันที่จด | ตอน | ปก | ข้อความ | CTR % | impressions | หมายเหตุ |\n|---|---|---|---|---|---|---|\n')
    lk = json.loads((project / 'look.json').read_text()) if (project / 'look.json').exists() else {}
    text = next((' / '.join(c.get('lines', [])) for c in lk.get('covers') or [] if c.get('id') == variant), '')
    row = f'| {datetime.date.today()} | {project.name} | {variant} | {text} | {ctr} | {impressions or ""} | {note} |\n'
    with f.open('a') as fh:
        fh.write(row)
    print('logged in', f, row.strip())


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == 'log':
        ap = argparse.ArgumentParser()
        ap.add_argument('project', type=pathlib.Path); ap.add_argument('--variant', required=True)
        ap.add_argument('--ctr', type=float, required=True); ap.add_argument('--impressions', type=int)
        ap.add_argument('--note', default='')
        a = ap.parse_args(argv[1:]); p = a.project.resolve()
        log_ctr(p.parents[1] if p.parent.name == 'projects' else ROOT, p, a.variant, a.ctr, a.impressions, a.note)
        return 0
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('project', type=pathlib.Path); ap.add_argument('--final', action='store_true')
    ap.add_argument('--no-git', action='store_true')
    ap.add_argument('--root', type=pathlib.Path, help='repo to compare old covers/texts with (default: the project\'s)')
    a = ap.parse_args(argv)
    p = a.project.resolve()
    root = a.root.resolve() if a.root else (p.parents[1] if p.parent.name == 'projects' else ROOT)
    errs, warns = check(root, p, a.final, not a.no_git)
    for w in warns:
        print('WARN ', w)
    for e in errs:
        print('ERROR', e)
    print('cover: FAIL' if errs else 'cover: OK')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
