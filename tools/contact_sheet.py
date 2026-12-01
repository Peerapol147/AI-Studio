#!/usr/bin/env python3
"""Contact sheets of EVERY 0.25 s of a render, for the director and the reviewer (palmaris feedback 1, 2026-11-26).

The user: "Motion มันห่วยแตกลงขนาดนี้ เกิดอะไรขึ้น". The director had looked at 14 frames and sent it, and told the
reviewer not to judge the graphics. Rule now: before anything goes to the user, the director AND the reviewer look at
every sheet made here, and nobody may tell the reviewer to skip the visual side.

  python3 tools/contact_sheet.py make   <video.mp4> <out dir> [--step 0.25] [--cols 8] [--rows 5]
      -> <out>/sheet-01.jpg ... (40 frames = 10 s per sheet, timestamp under each frame, a red frame around frames that
         did not change for > 0.5 s), <out>/INDEX.md (sheets + still spans), <out>/frames.json
      also WARN "main picture held": spans > 3 s where the MAIN picture / layout stays the same (caffeine-ranking
      2026-11-27: one gauge picture sat ~7 s and passed the 0.5 s still check because small bubbles moved in it).
      Each frame is reduced to a 9x16 colour grid with the caption band (Y 55-73 %) cut out, so captions, small moving
      elements and a camera push (<= ~17 %) do not count as a new picture; a cut / new layout does (grid diff >= 25).
      dev v3.8 (desert 2026-11-30: a diagram on a flat purple background held ~49 % of the clip): also WARN when the
      held spans add up to > 25 % of the clip, and "flat background" (a diagram / empty plate: >= 70 % of the 9x16 grid
      within 28 of the median colour, captions cut out) runs > 3 s in a row or covers > 25 % of the clip.
      dev v3.8: WARN "murky / blurry" spans (sharpest-tile edge < 0.50, or contrast < 135 and frame edge < 0.45, in >= 4 of 5
      frames; during a focus ring only the blur rule), the dark blurry palm / mouse of the demo (review v3.8-B).
  python3 tools/contact_sheet.py verify <project> [<out dir>]
      exit 1 unless review.md has a "## ตรวจภาพทุกเฟรม" section that names every sheet file of <out dir>
      (default: the newest renders/frames-*/ of the project) with a note per sheet.
Needs ffmpeg and Pillow.
"""
import argparse, json, pathlib, re, subprocess, sys, tempfile

STILL = 0.5           # s without change that counts as a still frame (style.md Motion: no still frame > 0.5 s)
DIFF = 0.005          # share of pixels whose luma changed by > 8 (at 216 px wide) below which two frames are "the same"
                      # (measured: a slow 8 % push-in ~0.08, a small moving element ~0.025, a held frame 0.000)
MAIN_HOLD = 3.0      # s: same main picture longer than this -> WARN (reviewer decides; long diagrams need a reason)
MAIN_DIFF = 25.0     # mean |diff| of the 9x16 RGB grid vs the frame the picture started on (measured on real photos:
                     # push 1.04 -> 1.21 = 5-24, cut between two photos = 41-54)
CAP_BAND = (0.55, 0.73)
SHARE_MAX = 0.25     # dev v3.8: held / flat pictures may cover at most 25 % of the clip
FLAT_CELLS, FLAT_DIST = 0.70, 28.0
# murky (planning room 2026-12-01, review v3.8-B: dark blurry palm / mouse shots): luma p95-p5 of the picture below the
# title band without the caption band; measured on demo r3 at 216 px: good shots 140-240, the palm 117-130, a dark
# headphones shot 83-94 -> < 135 for >= 4 of 5 frames (1.25 s) = WARN (reviewer decides: shallow-focus can be fine)
MURKY_CONTRAST, MURKY_WIN, MURKY_MIN = 135.0, 5, 4
# transitions round (planning room 2026-12-01): contrast alone flagged a crisp red shirt on black and missed a blurry
# mouse -> add EDGE sharpness = p99 of the luma gradient / contrast (blur smooths edges whatever the contrast). Measured
# on demo r3 at 216 px: mouse 0.20-0.33, palm 0.13-0.53, lab (shallow focus) 0.29-0.37, red shirt on black 0.37-0.58,
# sharp shots 0.64-0.95. murky = edge < 0.34, or contrast < 135 with edge < 0.45. During a focus ring (the template
# dims the outside on purpose; from the project's video/index.html) only the edge rule counts.
MURKY_EDGE, MURKY_EDGE_LOWCON = 0.50, 0.45
# typo round (review round 4): the whole-frame edge flagged a shallow-focus lab shot whose subject is crisp -> the BLUR
# rule uses the sharpest of 3x3 tiles (a sharp subject anywhere = not blurry): demo lab 0.57-0.79, pufferfish 0.74-0.79,
# blurry mouse 0.35-0.44 -> < 0.50. The low-contrast rule keeps the whole-frame edge (dark soft palm 0.12-0.42).   # measured: real photos/video 0.05-0.45, a diagram on a flat background 0.75-1.0
TILE_W = 216
HEAD = '## ตรวจภาพทุกเฟรม'


def make(video, out, step=0.25, cols=8, rows=5):
    from PIL import Image, ImageDraw, ImageChops, ImageStat
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob('sheet-*.jpg'):
        old.unlink()
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(video), '-vf', f'fps=1/{step},scale={TILE_W}:-2',
                        f'{td}/f%05d.png'], check=True)
        files = sorted(pathlib.Path(td).glob('f*.png'))
        if not files:
            raise SystemExit(f'no frames from {video}')
        frames = [Image.open(f).convert('RGB') for f in files]
    times = [round(i * step, 3) for i in range(len(frames))]
    small = [f.convert('L') for f in frames]
    diffs = [None] + [ImageStat.Stat(ImageChops.difference(small[i], small[i - 1]).point(lambda p: 255 if p > 8 else 0)).mean[0] / 255
                      for i in range(1, len(small))]
    still, spans, run0 = set(), [], None
    for i in range(1, len(frames) + 1):
        same = i < len(frames) and diffs[i] < DIFF
        if same and run0 is None:
            run0 = i - 1
        if not same and run0 is not None:
            if (i - 1 - run0) * step > STILL:
                spans.append((times[run0], times[i - 1]))
                still.update(range(run0, i))
            run0 = None
    holds = main_holds(frames, times, step)
    flat = flat_spans(frames, times, step)
    murky = murky_spans(frames, times, step, focus_windows(out))
    total = len(frames) * step
    held_share = sum(b - a for a, b in holds) / total if total else 0
    flat_share = sum(b - a for a, b in flat) / total if total else 0
    th = frames[0].height
    per = cols * rows
    sheets = []
    for s in range(0, len(frames), per):
        chunk = list(range(s, min(s + per, len(frames))))
        r = (len(chunk) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * (TILE_W + 6) + 6, r * (th + 26) + 6), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for k, i in enumerate(chunk):
            x, y = 6 + (k % cols) * (TILE_W + 6), 6 + (k // cols) * (th + 26)
            sheet.paste(frames[i], (x, y))
            if i in still:
                d.rectangle([x - 3, y - 3, x + TILE_W + 2, y + th + 2], outline=(255, 40, 40), width=3)
            d.text((x + 2, y + th + 4), f'{times[i]:.2f}s' + (' STILL' if i in still else ''),
                   fill=(255, 90, 90) if i in still else (235, 235, 235))
        name = f'sheet-{len(sheets) + 1:02d}.jpg'
        sheet.save(out / name, quality=85)
        sheets.append({'file': name, 'from': times[chunk[0]], 'to': times[chunk[-1]]})
    (out / 'frames.json').write_text(json.dumps({'video': str(video), 'step': step, 'times': times,
                                                 'diff': diffs, 'still_spans': spans, 'main_holds': holds,
                                                 'held_share': round(held_share, 3), 'flat_spans': flat,
                                                 'flat_share': round(flat_share, 3), 'murky_spans': murky,
                                                 'sheets': sheets}, indent=1))
    lines = [f'# Contact sheets: {video} (every {step} s, {len(frames)} frames)', '',
             'ผู้กำกับและ reviewer ต้องเปิดดู**ทุกแผ่น**ก่อนส่งผู้ใช้ (feedback palmaris ข้อ 1) แล้วจดใน review.md หัวข้อ',
             f'`{HEAD}` ทีละแผ่น: `- sheet-01.jpg (0.00-9.75s): <สิ่งที่เห็น/ปัญหา หรือ "ผ่าน">`', '',
             '| แผ่น | ช่วงเวลา |', '|---|---|'] + [f'| {s["file"]} | {s["from"]:.2f}-{s["to"]:.2f}s |' for s in sheets]
    lines += ['', f'## ภาพนิ่งเกิน {STILL} วิ (กรอบแดงในแผ่น)'] + ([f'- {a:.2f}-{b:.2f}s' for a, b in spans] or ['- ไม่มี'])
    lines += ['', f'## ภาพหลักไม่เปลี่ยนเกิน {MAIN_HOLD:.0f} วิ (WARN: ซับ/ของเล็กขยับหรือกล้อง push ไม่นับเป็นภาพใหม่)'] + (
        [f'- WARN {a:.2f}-{b:.2f}s ({b - a:.1f} วิ) ภาพหลักเดิม: ตัดภาพใหม่/เปลี่ยนเลย์เอาต์ หรือจดเหตุผลใน review.md' for a, b in holds]
        or ['- ไม่มี'])
    if held_share > SHARE_MAX:
        lines.append(f'- WARN ภาพหลักค้างรวม {held_share:.0%} ของคลิป (> {SHARE_MAX:.0%}): ตัดภาพใหม่ให้ถี่ขึ้น (dev v3.8)')
    lines += ['', f'## พื้นเรียบ/แผนภาพ (>= {FLAT_CELLS:.0%} ของจอสีเดียวกัน) เกิน {MAIN_HOLD:.0f} วิ หรือรวม > {SHARE_MAX:.0%}']
    lines += [f'- WARN {a:.2f}-{b:.2f}s ({b - a:.1f} วิ) พื้นเรียบ/แผนภาพ: ใส่ภาพจริงของเรื่องเป็นพื้น หรือตัดสั้น' for a, b in flat
              if b - a > MAIN_HOLD]
    if flat_share > SHARE_MAX:
        lines.append(f'- WARN พื้นเรียบ/แผนภาพรวม {flat_share:.0%} ของคลิป (> {SHARE_MAX:.0%}) (ทะเลทราย 2026-11-30 ~49%)')
    if lines[-1].startswith('## '):
        lines.append('- ไม่มี')
    lines += ['', f'## ภาพขุ่น/เบลอ (ขอบส่วนที่คมสุด < {MURKY_EDGE} หรือคอนทราสต์ < {MURKY_CONTRAST:.0f} + ขอบ < {MURKY_EDGE_LOWCON}; {MURKY_MIN} ใน {MURKY_WIN} เฟรม)']
    lines += [f'- WARN {a:.2f}-{b:.2f}s ภาพขุ่น/เบลอ: เปลี่ยน footage, ตัดช่วงที่คม, หรือเกรด (reviewer ตัดสิน: ชัดตื้นตั้งใจได้)' for a, b in murky] or ['- ไม่มี']
    (out / 'INDEX.md').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    return sheets, spans


def main_holds(frames, times, step):
    """Spans (start, end) longer than MAIN_HOLD where every frame stays within MAIN_DIFF of the frame the span began on."""
    from PIL import Image
    import numpy as np
    sig = []
    for f in frames:
        a = np.asarray(f.convert('RGB'), dtype=np.float32)
        h = a.shape[0]
        a = np.vstack([a[:int(h * CAP_BAND[0])], a[int(h * CAP_BAND[1]):]])      # captions out
        sig.append(np.asarray(Image.fromarray(a.astype('uint8')).resize((9, 16), Image.BOX), dtype=np.float32))
    out, a0 = [], 0
    for i in range(1, len(frames) + 1):
        if i == len(frames) or float(np.abs(sig[i] - sig[a0]).mean()) >= MAIN_DIFF:
            end = times[i - 1] + step
            if end - times[a0] > MAIN_HOLD:
                out.append((times[a0], round(end, 3)))
            a0 = i
    return out


def _grid(f):
    from PIL import Image
    import numpy as np
    a = np.asarray(f.convert('RGB'), dtype=np.float32)
    h = a.shape[0]
    a = np.vstack([a[:int(h * CAP_BAND[0])], a[int(h * CAP_BAND[1]):]])      # captions out
    return np.asarray(Image.fromarray(a.astype('uint8')).resize((9, 16), Image.BOX), dtype=np.float32)


def flat_share_of(f):
    """Share of the 9x16 grid cells within FLAT_DIST of the median colour (1.0 = one flat colour)."""
    import numpy as np
    g = _grid(f).reshape(-1, 3)
    return float((np.linalg.norm(g - np.median(g, 0), axis=1) < FLAT_DIST).mean())


def quality_of(f):
    """(contrast, edge, best tile edge): luma p95-p5, p99 gradient / contrast for the frame and for its sharpest 3x3 tile,
    below the title band without the caption band."""
    import numpy as np
    a = np.asarray(f.convert('L'), dtype=np.float32)
    h = a.shape[0]
    a = np.vstack([a[int(h * 0.38):int(h * CAP_BAND[0])], a[int(h * CAP_BAND[1]):]])   # below the title, no captions
    con = float(np.percentile(a, 95) - np.percentile(a, 5))
    g = np.hypot(np.abs(np.diff(a, axis=1))[:-1], np.abs(np.diff(a, axis=0))[:, :-1])
    H, W = g.shape
    best = max(float(np.percentile(g[y:y + H // 3, x:x + W // 3], 99))
               for y in range(0, H - H // 3 + 1, H // 3) for x in range(0, W - W // 3 + 1, W // 3))
    return con, float(np.percentile(g, 99)) / max(con, 1.0), best / max(con, 1.0)


def is_murky(f, focus=False):
    """focus=True: the template's focus ring dims the outside on purpose -> only the edge (blur) rule counts."""
    con, edge, best = quality_of(f)
    return best < MURKY_EDGE or (not focus and con < MURKY_CONTRAST and edge < MURKY_EDGE_LOWCON)


def focus_windows(out):
    """[(start, end)] of focus events from <project>/video/index.html (out = <project>/renders/frames-*), or []."""
    idx = out.parent.parent / 'video' / 'index.html'
    try:
        m = re.search(r'const D=(\{.*?\}), DUR=', idx.read_text())
        return [(e['t'], e['t'] + e['dur']) for e in json.loads(m.group(1)).get('events', []) if e.get('do') == 'focus']
    except (OSError, AttributeError, ValueError):
        return []


def murky_spans(frames, times, step, skip=()):
    """(start, end) where >= MURKY_MIN of every MURKY_WIN frames are murky (blurry, or low contrast and soft), merged;
    frames inside a skip window (the template's focus dim) never count."""
    low = [is_murky(f, any(a <= t < b for a, b in skip)) for f, t in zip(frames, times)]
    hit = [False] * len(frames)
    for i in range(len(frames) - MURKY_WIN + 1):
        if sum(low[i:i + MURKY_WIN]) >= MURKY_MIN:
            for k in range(i, i + MURKY_WIN):
                hit[k] = hit[k] or low[k]
    out, a0 = [], None
    for i in range(len(frames) + 1):
        h = i < len(frames) and hit[i]
        if h and a0 is None:
            a0 = i
        if not h and a0 is not None:
            if out and times[a0] - out[-1][1] <= step + 1e-6:          # a one-frame gap does not split a murky shot
                out[-1] = (out[-1][0], round(times[i - 1] + step, 3))
            else:
                out.append((times[a0], round(times[i - 1] + step, 3)))
            a0 = None
    return out


def flat_spans(frames, times, step):
    """(start, end) runs of flat-background frames (diagram / empty plate)."""
    out, a0 = [], None
    for i in range(len(frames) + 1):
        fl = i < len(frames) and flat_share_of(frames[i]) >= FLAT_CELLS
        if fl and a0 is None:
            a0 = i
        if not fl and a0 is not None:
            out.append((times[a0], round(times[i - 1] + step, 3)))
            a0 = None
    return out


def verify(project, out=None):
    if out is None:
        cands = sorted((project / 'renders').glob('frames-*/frames.json'), key=lambda f: f.stat().st_mtime)
        if not cands:
            print(f'ERROR no renders/frames-*/ in {project}: python3 tools/contact_sheet.py make <mp4> {project}/renders/frames-th')
            return 1
        out = cands[-1].parent
    fj = json.loads((out / 'frames.json').read_text())
    sheets = [s['file'] for s in fj['sheets']]
    for a, b in fj.get('main_holds', []):
        print(f'WARN main picture held {a:.2f}-{b:.2f}s ({b - a:.1f} s > {MAIN_HOLD:.0f} s): new picture/layout, or a reason in review.md')
    if fj.get('held_share', 0) > SHARE_MAX:
        print(f'WARN held pictures cover {fj["held_share"]:.0%} of the clip (> {SHARE_MAX:.0%})')
    for a, b in fj.get('flat_spans', []):
        if b - a > MAIN_HOLD:
            print(f'WARN flat background / diagram {a:.2f}-{b:.2f}s ({b - a:.1f} s > {MAIN_HOLD:.0f} s)')
    for a, b in fj.get('murky_spans', []):
        print(f'WARN murky / low-contrast picture {a:.2f}-{b:.2f}s: other footage, a sharper part, or more contrast')
    if fj.get('flat_share', 0) > SHARE_MAX:
        print(f'WARN flat background / diagram covers {fj["flat_share"]:.0%} of the clip (> {SHARE_MAX:.0%})')
    rv = project / 'review.md'
    text = rv.read_text() if rv.exists() else ''
    m = re.search(rf'^{re.escape(HEAD)}[^\n]*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    errs = []
    if not m:
        errs.append(f'review.md has no "{HEAD}" section (reviewer must look at every sheet in {out})')
    else:
        body = m.group(1)
        for s in sheets:
            line = next((l for l in body.splitlines() if s in l), None)
            if not line:
                errs.append(f'{s} not reviewed (no line naming it under "{HEAD}")')
            elif not re.sub(rf'.*{re.escape(s)}[^:：]*[:：]?', '', line).strip():
                errs.append(f'{s}: no note (write what was seen, or "ผ่าน")')
    for e in errs:
        print('ERROR', e)
    print('frames: FAIL' if errs else f'frames: OK ({len(sheets)} sheets reviewed)')
    return 1 if errs else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    m = sub.add_parser('make'); m.add_argument('video', type=pathlib.Path); m.add_argument('out', type=pathlib.Path)
    m.add_argument('--step', type=float, default=0.25); m.add_argument('--cols', type=int, default=8)
    m.add_argument('--rows', type=int, default=5)
    v = sub.add_parser('verify'); v.add_argument('project', type=pathlib.Path); v.add_argument('out', type=pathlib.Path, nargs='?')
    a = ap.parse_args(argv)
    if a.cmd == 'make':
        make(a.video, a.out, a.step, a.cols, a.rows)
        return 0
    return verify(a.project, a.out)


if __name__ == '__main__':
    sys.exit(main())
