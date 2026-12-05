#!/usr/bin/env python3
"""Build a story-v1 Short (1080x1920) HyperFrames project from the shotlist + words json.

usage: python3 build.py <a|b>   (run from anywhere; writes into ../video-short-<x>/)
- shots: times from shotlist-short-<x>.md (cue time), cut = first char of the cue - 0.08 s
- look per shot: SPEC below (image, crop focus, base zoom, camera move)
- captions: phrases from shorts/<name>.txt, <=22 Thai base chars per line, 1-2 lines per card,
  word breaks from pythainlp, times aligned to ElevenLabs scribe characters (difflib)
Camera: <=0.7 %/s scale or pan (<=8 % per 10 s), sine.inOut, transforms only.
"""
import json, os, re, sys, shutil, difflib, glob
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
from pythainlp.tokenize import word_tokenize

KEY = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
OUT = os.path.join(PROJ, f'video-short-{KEY}')
NAME = {'a': 'a-fire', 'b': 'b-alive'}[KEY]
W, H = 1080, 1920
RATE = 0.0075      # camera move per second (fraction): 7 % per 10 s
STILL = 0.006     # "นิ่ง" shots still breathe a little so no frame is dead
MAXL = 22         # Thai base chars per caption line

# (img, mode, fx, fy, zoom, move)  mode: cover | fit ; move: in out still panr panl panu pand
SPEC = {
 'a': [
  ('img44', 'cover', .40, .45, 1.00, 'in'),     # 1 Elop + NOKIA wall, wide
  ('img44', 'cover', .335, .43, 2.50, 'in'),    # 2 face Elop (hook last word)
  ('img53', 'cover', .50, .50, 1.00, 'panr'),   # 3 Nokia House entrance
  ('img45', 'cover', .72, .45, 1.10, 'still'),  # 4 Elop on stage + NOKIA
  ('img19', 'cover', .50, .45, 1.00, 'panr'),   # 5 Nokia E71 (img74 had Samsung phones)
  ('img06', 'cover', .62, .50, 1.00, 'out'),    # 6 Nokia 1100s
  ('img46', 'cover', .50, .45, 1.00, 'still'),  # 7 Elop 2008
  ('img52', 'fit',   .50, .42, 1.00, 'in', {'bg': 0.55}),  # 8 Nokia House facade, whole picture
  ('img17', 'cover', .50, .45, 1.00, 'pand'),   # 9 N95
  ('img10', 'cover', .50, .40, 1.00, 'panu'),   # 10 3210
  ('img07', 'cover', .50, .45, 1.00, 'in'),     # 11 Snake II
  ('img37', 'cover', .50, .30, 1.00, 'in'),     # 12 iPhone under glass
  ('img42', 'cover', .40, .40, 1.00, 'still'),  # 13 HTC Dream
  ('img25', 'cover', .45, .50, 1.00, 'panu'),   # 14 5800 XpressMusic
  ('img22', 'cover', .36, .40, 1.00, 'still'),  # 15 N8
  ('img23', 'cover', .50, .50, 1.00, 'still'),  # 16 N9
  ('img54', 'cover', .30, .55, 1.00, 'panr'),   # 17 Nokia House lobby
  ('img44', 'cover', .40, .45, 1.00, 'in'),     # 18 back to opening image
  ('img44', 'cover', .335, .43, 2.90, 'in'),    # 19 Elop face, closer
  ('img45', 'cover', .80, .40, 1.50, 'panl'),   # 20 Elop speaking, tighter
  ('img18', 'cover', .50, .50, 1.00, 'panr'),   # 21 Nokia N95 front/back (img75 had Samsung)
  ('img40', 'fit',   .50, .42, 1.00, 'in'),     # 22 Jobs + "iPhone" slide (crop would cut the slide)
  ('img43', 'cover', .40, .50, 1.00, 'still'),  # 23 T-Mobile G1
  ('img38', 'cover', .50, .45, 1.00, 'in'),     # 24 iPhone on dock
  ('img47', 'cover', .60, .35, 1.00, 'still'),  # 25 Ballmer
  ('img29', 'cover', .50, .50, 1.00, 'still'),  # 26 Lumia 800
  ('img64', 'cover', .30, .75, 1.00, 'in'),     # 27 Microsoft Redmond logo
  ('img35', 'cover', .62, .45, 1.00, 'still'),  # 28 Lumia 950
  ('img68', 'cover', .45, .50, 1.00, 'still'),  # 29 Nokia base station (img71 showed no Nokia)
  ('img01', 'cover', .50, .50, 1.00, 'still'),  # 30 3310
 ],
 'b': [
  ('img01', 'cover', .50, .50, 1.00, 'still'),  # 1 3310 (frame 0)
  ('img72', 'cover', .32, .31, 1.60, 'in'),     # 2 'Nokia X' wordmark on the MWC stage
  ('img64', 'cover', .30, .75, 1.00, 'in'),     # 3 Microsoft Redmond logo
  ('img33', 'cover', .58, .35, 1.00, 'panr'),   # 4 Lumia 1020 camera
  ('img34', 'fit',   .50, .42, 1.00, 'in'),     # 5 1020 + 808 pair (crop would lose one phone)
  ('img52', 'cover', .45, .50, 1.00, 'out'),    # 6 Nokia House
  ('img56', 'cover', .45, .55, 1.00, 'in'),     # 7 paper mill 1894
  ('img72', 'cover', .50, .40, 1.00, 'panr'),   # 8 Nokia stage MWC
  ('img02', 'cover', .50, .50, 1.00, 'still'),  # 9 3310 hi-res
  ('img07', 'cover', .50, .45, 1.00, 'in'),     # 10 Snake II
  ('img06', 'cover', .55, .50, 1.00, 'panr'),   # 11 Nokia 1100s (img74 had Samsung)
  ('img35', 'cover', .62, .45, 1.00, 'still'),  # 12 Lumia 950
  ('img65', 'cover', .50, .50, 1.00, 'out'),    # 13 Microsoft campus aerial
  ('img54', 'cover', .30, .55, 1.00, 'panr'),   # 14 Nokia House lobby
  ('img56', 'fit',   .50, .40, 1.50, 'still', {'bg': 0.6, 'bgcrop': (0.06, 0.08, 0.94, 0.84)}),  # 15 paper mill, full picture on its own blur
  ('img57', 'cover', .45, .55, 1.00, 'panr'),   # 16 mill on the original site
  ('img59', 'cover', .25, .50, 1.00, 'in'),     # 17 1936 Nokia boot advert
  ('img58', 'cover', .50, .55, 1.00, 'still'),  # 18 Nokian rubber boots
  ('img62', 'logo',  .50, .42, 0.70, 'still'),  # 19 Finnish Rubber Works logo
  ('img50', 'cover', .28, .35, 1.30, 'in'),     # 20 Jorma Ollila
  ('img01', 'cover', .50, .50, 1.00, 'still'),  # 21 3310 (opening image)
  ('img33', 'cover', .55, .40, 1.00, 'panr'),   # 22 Lumia 1020
  ('img70', 'cover', .50, .55, 1.00, 'panu'),   # 23 Nokia GSM base station
  ('img72', 'cover', .32, .31, 2.40, 'panr'),   # 24 'Nokia X' wordmark, closer than shot 2
  ('img35', 'cover', .70, .40, 1.20, 'still'),  # 25 Lumia 950
  ('img68', 'cover', .58, .45, 1.35, 'in'),     # 26 Flexi Zone base station, close
  ('img68', 'cover', .22, .50, 1.00, 'still'),  # 27 Nokia base station, wider/other side than 26
  ('img69', 'cover', .50, .64, 1.30, 'panu', {'grade': True}),  # 28 Nokia radio on mast, levels fixed
  ('img37', 'cover', .50, .30, 1.00, 'in'),     # 29 iPhone under glass
  ('img61', 'logo',  .50, .40, 0.80, 'still'),  # 30 Nokia logo 2023
 ],
}


def fname(n, opts):
    return n + ('-g' if opts.get('grade') else '')


def bgname(n, opts):
    return f"{fname(n, opts)}-bg{round(opts.get('bg', 0.38) * 100)}"


def stills_path(n):
    return glob.glob(os.path.join(PROJ, 'assets', 'stills', n + '.*'))[0]


# ---------- shots ----------
words = json.load(open(os.path.join(PROJ, 'assets', 'audio', f'words-{NAME}.json')))
chars = [c for w in words['words'] for c in w.get('characters', [])]
rows = [l.split('|') for l in open(os.path.join(PROJ, f'shotlist-short-{KEY}.md')) if re.match(r'\|\s*\d+\s*\|', l)]
cue_t = [float(r[2].split('-')[0]) for r in rows]
end_t = float(rows[-1][2].split('-')[1])
cuts = []
for t in cue_t:
    c = next(c for c in chars if c['end'] > t + 0.001 and c['text'].strip())
    cuts.append(round(max(0.0, min(t, c['start']) - 0.08), 3))
cuts[0] = 0.0
DUR = round(max(end_t, words['audio_duration_secs']) + 0.1, 2)
spec = SPEC[KEY]
assert len(spec) == len(cuts), (len(spec), len(cuts))

os.makedirs(os.path.join(OUT, 'assets', 'stills'), exist_ok=True)
os.makedirs(os.path.join(OUT, 'compositions'), exist_ok=True)
fonts_dst = os.path.join(OUT, 'fonts')
if not os.path.isdir(fonts_dst):
    shutil.copytree(os.path.join(PROJ, '..', '..', 'assets', 'fonts'), fonts_dst)


def prep(n, mode, opts):
    """copy still (max 2400 px long edge; opts grade = baked levels/saturation fix for a washed-out photo)
    and, for fit mode, a blurred background plate of the same picture (opts bg = brightness, default 0.38)"""
    src = stills_path(n)
    im = Image.open(src)
    if mode == 'logo':  # transparent logo file -> on plain paper white
        im = im.convert('RGBA'); base = Image.new('RGBA', im.size, (244, 244, 241, 255))
        base.alpha_composite(im); im = base
    im = im.convert('RGB')
    if opts.get('grade'):  # washed-out original: stretch levels, a little more colour (baked, not a CSS filter)
        im = ImageOps.autocontrast(im, cutoff=(2, 1)).point(lambda v: int(255 * (v / 255) ** 1.15))
        im = ImageEnhance.Color(im).enhance(1.15)
    s = min(1.0, 2400 / max(im.size))
    if s < 1:
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    dst = os.path.join(OUT, 'assets', 'stills', fname(n, opts) + '.jpg')
    if not os.path.exists(dst):
        im.save(dst, quality=92)
    if mode == 'fit':
        bg = os.path.join(OUT, 'assets', 'stills', bgname(n, opts) + '.jpg')
        if not os.path.exists(bg):
            small = im.copy()
            if opts.get('bgcrop'):  # blur only the photo area (not a paper border)
                l0, t0, r0, b0 = opts['bgcrop']
                small = small.crop((round(l0 * small.width), round(t0 * small.height), round(r0 * small.width), round(b0 * small.height)))
            small.thumbnail((540, 540))
            # cover 1080x1920 then blur + darken (baked, not a CSS filter)
            sc = max(W / small.width, H / small.height)
            b = small.resize((round(small.width * sc), round(small.height * sc)), Image.LANCZOS)
            l = (b.width - W) // 2; t = (b.height - H) // 2
            b = b.crop((l, t, l + W, t + H)).filter(ImageFilter.GaussianBlur(40))
            ImageEnhance.Brightness(b).enhance(opts.get('bg', 0.38)).save(bg, quality=85)
    return im.size


shot_html, shot_js = [], []
for i, (cut, sp) in enumerate(zip(cuts, spec)):
    n, mode, fx, fy, z, mv = sp[:6]
    opts = sp[6] if len(sp) > 6 else {}
    src_name = fname(n, opts)
    st = cut
    en = cuts[i + 1] if i + 1 < len(cuts) else DUR
    d = round(en - st, 3)
    iw, ih = prep(n, mode, opts)
    sid = f's{i+1:02d}'
    r = RATE * d if mv != 'still' else STILL * d
    if mode == 'cover':
        sc = max(W / iw, H / ih) * z
        dw, dh = iw * sc, ih * sc
        left = min(0, max(W - dw, W / 2 - fx * dw))
        top = min(0, max(H - dh, H / 2 - fy * dh))
        # transform origin = focus point, clamped into the visible frame
        ox = min(max(fx * dw, -left + 1), -left + W - 1)
        oy = min(max(fy * dh, -top + 1), -top + H - 1)
        if mv in ('panr', 'panl', 'panu', 'pand'):
            span = (W if mv in ('panr', 'panl') else H) * r
            s0 = s1 = 1 + (span / 2 + 6) / (min(W, H) / 2)
            ox, oy = -left + W / 2, -top + H / 2
            sign = -1 if mv in ('panr', 'pand') else 1   # camera right = picture moves left
            ax = 'x' if mv in ('panr', 'panl') else 'y'
            fr, to = {ax: -sign * span / 2, 'scale': s0}, {ax: sign * span / 2, 'scale': s1}
        else:
            s0, s1 = (1.0, 1 + r) if mv in ('in', 'still') else (1 + r, 1.0)
            fr, to = {'scale': s0}, {'scale': s1}
        inner = (f'<img id="{sid}-img" class="still" src="assets/stills/{src_name}.jpg" alt="" '
                 f'style="width:{dw:.1f}px;height:{dh:.1f}px;left:{left:.1f}px;top:{top:.1f}px;'
                 f'transform-origin:{ox:.1f}px {oy:.1f}px" />')
    elif mode == 'logo':  # real logo artwork, centred on paper white
        lw = W * z; lh = lw * ih / iw
        inner = (f'<img id="{sid}-img" class="still" src="assets/stills/{src_name}.jpg" alt="" '
                 f'style="width:{lw:.1f}px;height:{lh:.1f}px;left:{(W-lw)/2:.1f}px;top:{H*fy-lh/2:.1f}px;transform-origin:50% 50%" />')
        s0, s1 = 1.0, 1 + r
        fr, to = {'scale': s0}, {'scale': s1}
    else:  # fit: full-width picture centred a bit high, same picture blurred + dark behind
        fw = W * z; dh = fw * ih / iw
        top = H * fy - dh / 2
        inner = (f'<img id="{sid}-bg" class="bgplate" src="assets/stills/{bgname(n, opts)}.jpg" alt="" />'
                 f'<img id="{sid}-img" class="still" src="assets/stills/{src_name}.jpg" alt="" '
                 f'style="width:{fw:.1f}px;height:{dh:.1f}px;left:{(W-fw)/2:.1f}px;top:{top:.1f}px;transform-origin:50% 50%" />')
        s0, s1 = 1.0, 1 + r
        fr, to = {'scale': s0}, {'scale': s1}
    shot_html.append(
        f'      <div id="{sid}" class="clip shot" data-start="{st}" data-duration="{d}" data-track-index="0" '
        f'data-shot="{i+1}" data-img="{n}" data-layout-allow-overflow' + (' style="background:#f4f4f1"' if mode == 'logo' else '') + f'>\n        {inner}\n      </div>')
    to_js = ', '.join(f'{k}: {v:.4f}' for k, v in to.items())
    fr_js = ', '.join(f'{k}: {v:.4f}' for k, v in fr.items())
    if mode == 'fit':  # the blurred plate breathes too, so the frame never sits dead
        shot_js.append(f'      tl.fromTo("#{sid}-bg", {{ scale: 1 }}, {{ scale: {1 + RATE * d:.4f}, duration: {d}, ease: "sine.inOut" }}, {st});')
    shot_js.append(f'      tl.fromTo("#{sid}-img", {{ {fr_js} }}, {{ {to_js}, duration: {d}, ease: "sine.inOut" }}, {st});')

# ---------- captions ----------
MARKS = set(chr(c) for c in list(range(0x0E31, 0x0E32)) + list(range(0x0E34, 0x0E3B)) + list(range(0x0E47, 0x0E4F)))


def tlen(s):
    return sum(1 for ch in s if ch not in MARKS)


lines_txt = [l.strip() for l in open(os.path.join(PROJ, 'shorts', f'{NAME}.txt')) if l.strip()]
tsv = [l.rstrip('\n').split('\t') for l in open(os.path.join(PROJ, 'shorts', f'{NAME}.lines.tsv')) if l.strip()]
assert len(tsv) == len(lines_txt), (len(tsv), len(lines_txt))
BREAK_BEFORE = ('แต่', 'แล้ว', 'ที่', 'ทั้ง', 'ปี', 'ใน', 'จาก', 'เหลือ', 'ก็', 'ด้วย', 'ไป', 'ซื้อ', 'มือถือ')


def units_of(line):
    """space-separated segments; a segment longer than MAXL is cut at Thai word boundaries"""
    out = []
    for seg in line.split(' '):
        if tlen(seg) <= MAXL:
            out.append((seg, True)); continue
        ws = word_tokenize(seg, engine='newmm', keep_whitespace=False)
        cur = ''
        first = True
        for w in ws:
            if cur and tlen(cur + w) > MAXL * 0.6:
                out.append((cur, first)); cur = ''; first = False
            cur += w
        out.append((cur, first))
    return out  # (text, space_before)


def join(us):
    s = ''
    for k, (t, sp) in enumerate(us):
        s += ((' ' if sp and k else '') + t)
    return s


def split_lines(us):
    """DP: fewest lines (<=MAXL), then most balanced, preferring breaks before BREAK_BEFORE words"""
    n = len(us)
    best = {n: (0, 0.0, [])}
    for i in range(n - 1, -1, -1):
        cand = None
        for j in range(i + 1, n + 1):
            txt = join(us[i:j])
            if tlen(txt) > MAXL and j > i + 1:
                break
            nl, cost, rest = best[j]
            pen = (MAXL - tlen(txt)) ** 2 * 0.2
            if j < n and not us[j][0].startswith(BREAK_BEFORE):
                pen += 30
            if j < n and not us[j][1]:
                pen += 15  # break inside a spaceless run
            c = (nl + 1, cost + pen, [txt] + rest)
            if cand is None or c[:2] < cand[:2]:
                cand = c
        best[i] = cand
    return best[0][2]


# hand-set caption cards per script line: "||" = next card, "|" = line break (checked against the .txt)
CARDS = {
 'a': [
  'Nokia ยังเบอร์หนึ่ง | แต่ CEO บอกว่ากำลังไฟไหม้',
  'กุมภาพันธ์ 2011 | จดหมายภายใน || ของ Stephen Elop | ซีอีโอคนใหม่ของ Nokia || หลุดออกมา',
  'แต่ตอนนั้น Nokia | ไม่ได้ขายไม่ออกนะ || ปี 2011 ทั้งปี | ยังขายมือถือได้ || สี่ร้อยกว่าล้านเครื่อง | มากที่สุดในโลก',
  'แล้วไฟมันไหม้ตรงไหน',
  'Nokia ใหญ่ขนาดที่ช่วงพีก || บริษัทเดียวคิดเป็นราว | 4% ของ GDP ฟินแลนด์',
  'ปลายปี 2007 | มือถือที่ขายทั่วโลก || 4 ใน 10 | เครื่องเป็น Nokia || ทั้ง 3310 ทั้งเกมงู | ทั้งริงโทนที่คนทั้งโลกจำได้',
  'แต่ปีเดียวกันนั้น | iPhone เปิดตัว || ปีต่อมา Android ตามมา',
  'ส่วนแบ่งมือถือของ Nokia | จาก 38.6% ในปี 2008 || เหลือ 28.9% ในปี 2010 || แล้วก็ 23.8% ในปี 2011',
  'ยังเบอร์หนึ่งอยู่ | แต่ตัวเลขลดลงทุกปี',
  'กลับมาที่จดหมายฉบับนั้น || Elop เปรียบ Nokia | เหมือนคนที่ยืนอยู่ || บนแท่นขุดเจาะน้ำมัน | กลางทะเล ที่ไฟกำลังลุก',
  'แล้วไฟที่ว่าคืออะไร',
  'Elop เขียนไว้เองว่า | การต่อสู้ของตัวเครื่อง || ตอนนี้กลายเป็น | สงครามของระบบนิเวศแล้ว',
  'คู่แข่งไม่ได้แย่งตลาด | ด้วยมือถือสักเครื่อง || แต่แย่งด้วยทั้งระบบ || ทั้งแอป ทั้งร้านค้าแอป | ทุกอย่างที่มากับมัน',
  'สามวันต่อมา Nokia | ประกาศจับมือกับ Microsoft || เปลี่ยนไปใช้ Windows Phone',
  'อีกสองปีกว่า Nokia | ก็ขายแผนกมือถือ || ทั้งหมดให้ Microsoft',
  'ทางที่เลือกเป็นยังไง || แล้ว Nokia วันนี้ | ไปอยู่ตรงไหน || เล่าเต็มไว้ | ในคลิปยาวของช่องแล้วนะ',
 ],
 'b': [
  'Nokia ขายแผนกมือถือทิ้ง | แต่บริษัทไม่ได้ตาย',
  'กันยายน 2013 | Nokia ประกาศขายธุรกิจมือถือ || ทั้งหมดให้ Microsoft | ราว 7,200 ล้านดอลลาร์',
  'ใครๆ ก็คิดว่า | นี่คือตอนจบของ Nokia',
  'แต่ Nokia ไม่ได้ล้มละลาย | ไม่ได้ปิดบริษัท || แล้วนี่ก็ไม่ใช่ครั้งแรกด้วย || ที่มันทิ้งธุรกิจ | ที่ทำให้ตัวเองดัง',
  'ในสายตาคนทั้งโลก | มือถือคือทุกอย่างของ Nokia || 3310 เกมงู | ริงโทนที่ทุกคนจำได้',
  'ปลายปี 2007 | มือถือที่ขายทั่วโลก || ราว 4 ใน 10 | เครื่องเป็น Nokia',
  'ส่วนแผนกมือถือ | ที่ Microsoft ซื้อไป || ไม่ถึงสองปีหลังปิดดีล || ก็ตัดขาดทุน | 7,600 ล้านดอลลาร์ || แล้วลดคนอีก | 7,800 ตำแหน่ง',
  'แล้วทำไมบริษัทที่ขายของ | ที่ทำให้ตัวเองดังทิ้งไป || ถึงยังอยู่ได้',
  'ย้อนไปปี 1865 | Nokia เริ่มจากโรงงาน || เยื่อกระดาษในฟินแลนด์',
  'ปี 1967 ควบรวมจนกลายเป็น | บริษัทที่ทำทั้งยางรถยนต์ || รองเท้าบูตยาง สายเคเบิล | ไปจนถึงทีวี',
  'ปลายยุค 80 | Nokia เริ่มแยกธุรกิจยาง || ขายธุรกิจกระดาษ || แล้วปี 1992 ซีอีโอคนใหม่ | ก็หันบริษัทมาเน้นการสื่อสาร',
  'กลับมาที่ปี 2013 || สองเดือนก่อนประกาศขายมือถือ || Nokia เพิ่งจ่ายราว | 2,200 ล้านดอลลาร์ || ซื้อหุ้นแผนกเครือข่าย | คืนจาก Siemens',
  'นั่นแหละคำตอบ || Nokia ไม่ได้ทิ้งทุกอย่าง | มันเลือกว่าจะเก็บอะไรไว้ || มือถือไป | แต่เครือข่ายอยู่',
  'ปี 2015 ซื้อ | Alcatel-Lucent || อีก 15,600 ล้านยูโร || แล้ววันนี้ Nokia ก็เป็น | หนึ่งในสามผู้ผลิตอุปกรณ์ || เครือข่ายรายใหญ่ | ที่สุดของโลก',
  'แล้ว Nokia | ตามมือถือไม่ทันได้ยังไง || ตั้งแต่ iPhone | จนถึงวันขาย || เล่าเต็มไว้ | ในคลิปยาวของช่องแล้วนะ',
 ],
}
cards = []  # (lines, line_index)
for li, line in enumerate(lines_txt):
    if KEY in CARDS:
        spec_l = CARDS[KEY][li]
        assert spec_l.replace('||', '').replace('|', '').replace(' ', '') == line.replace(' ', ''), (li, spec_l, line)
        for cd in spec_l.split('||'):
            ls = [x.strip() for x in cd.split('|')]
            assert all(tlen(x) <= MAXL + 1 for x in ls), ls
            cards.append((ls, li))
        continue
    ls = split_lines(units_of(line))
    if li == 0:
        cards.append((ls, li)); continue  # hook = one card, whole sentence
    k = 0
    while k < len(ls):
        take = 2 if len(ls) - k != 3 else 1  # 3 lines -> 1 + 2
        cards.append((ls[k:k + take], li)); k += take

# align display text to transcript characters
norm = lambda s: s.replace(' ', '').lower()
disp, dmap = '', []
for ci, (ls, li) in enumerate(cards):
    t = norm(''.join(ls))
    disp += t; dmap += [ci] * len(t)
trans = ''.join(norm(c['text']) for c in chars)
tchars = [c for c in chars if norm(c['text'])]
sm = difflib.SequenceMatcher(None, disp, trans, autojunk=False)
d2t = {}
for a, b, size in sm.get_matching_blocks():
    for k in range(size):
        d2t[a + k] = b + k
first = {}
for di, ci in enumerate(dmap):
    if di in d2t and ci not in first:
        first[ci] = tchars[d2t[di]]['start']
last = {}
for di, ci in enumerate(dmap):
    if di in d2t:
        last[ci] = tchars[d2t[di]]['end']
cap = []
for ci, (ls, li) in enumerate(cards):
    s = first.get(ci)
    lst, len_ = float(tsv[li][1]), float(tsv[li][2])
    if s is None or s < lst - 0.3 or s > len_:
        s = lst
    cap.append([max(0.0, s - 0.05), last.get(ci, len_), ls, li])
cap[0][0] = 0.0
for k in range(len(cap)):
    nxt = cap[k + 1][0] if k + 1 < len(cap) else DUR
    e = max(cap[k][1], float(tsv[cap[k][3]][2])) if (k + 1 == len(cap) or cap[k + 1][3] != cap[k][3]) else cap[k][1]
    e = nxt if nxt - e < 0.8 else e + 0.35
    cap[k][1] = round(min(e, nxt, DUR), 3)
    cap[k][0] = round(cap[k][0], 3)

cap_html = []
for k, (s, e, ls, li) in enumerate(cap):
    inner = '<br/>'.join(f'<span class="ln">{x}</span>' for x in ls)
    cap_html.append(f'    <div id="c{k+1:02d}" class="clip cap" data-start="{s}" data-duration="{round(e-s,3)}" data-track-index="0">{inner}</div>')

captions = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; }}
    .cap {{
      position: absolute; left: 0; width: 100%; top: 1300px; transform: translateY(-50%);
      text-align: center; font-family: 'Kanit', sans-serif; font-weight: 700; font-size: 72px;
      line-height: 1.32; color: #fff; overflow: visible;
    }}
    .cap .ln {{
      white-space: nowrap;
      text-shadow: 7.0px 0.0px 0 #000, 6.8px 1.8px 0 #000, 6.1px 3.5px 0 #000, 4.9px 4.9px 0 #000, 3.5px 6.1px 0 #000, 1.8px 6.8px 0 #000, 0.0px 7.0px 0 #000, -1.8px 6.8px 0 #000, -3.5px 6.1px 0 #000, -4.9px 4.9px 0 #000, -6.1px 3.5px 0 #000, -6.8px 1.8px 0 #000, -7.0px 0.0px 0 #000, -6.8px -1.8px 0 #000, -6.1px -3.5px 0 #000, -4.9px -4.9px 0 #000, -3.5px -6.1px 0 #000, -1.8px -6.8px 0 #000, -0.0px -7.0px 0 #000, 1.8px -6.8px 0 #000, 3.5px -6.1px 0 #000, 4.9px -4.9px 0 #000, 6.1px -3.5px 0 #000, 6.8px -1.8px 0 #000, 0 6px 18px rgba(0,0,0,.6);
    }}
  </style>
  <link rel="stylesheet" href="fonts/fonts.css" />
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-duration="{DUR}">
{chr(10).join(cap_html)}
  </div>
  <script>
    window.__timelines["captions"] = gsap.timeline({{ paused: true }});
  </script>
</template>
'''
open(os.path.join(OUT, 'compositions', 'captions.html'), 'w').write(captions)

index = f'''<!doctype html>
<html lang="th">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <!-- generated by build.py ({KEY}); edit SPEC there and re-run -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <link rel="stylesheet" href="fonts/fonts.css" />
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; font-family: 'Kanit', sans-serif; }}
      .shot {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; z-index: 1; }}
      .shot .still {{ position: absolute; display: block; max-width: none; }}
      .shot .bgplate {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      #captions {{ z-index: 10; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
{chr(10).join(shot_html)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="{DUR}" data-track-index="1" data-track-kind="captions"
        data-width="{W}" data-height="{H}"></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(shot_js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(os.path.join(OUT, 'index.html'), 'w').write(index)

json.dump({'duration': DUR, 'cuts': cuts, 'captions': [[s, e, ' / '.join(ls)] for s, e, ls, li in cap]},
          open(os.path.join(OUT, 'build.json'), 'w'), ensure_ascii=False, indent=1)
for s, e, ls, li in cap:
    print(f'{s:6.2f}-{e:6.2f}  ' + ' / '.join(f'{x}({tlen(x)})' for x in ls))
print('DUR', DUR, 'shots', len(cuts))
