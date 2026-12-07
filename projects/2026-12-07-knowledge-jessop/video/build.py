#!/usr/bin/env python3
"""Jessop story short (9:16): shots.json + timeline-th.json -> index.html (HyperFrames root composition).

    python3 build.py            # prepare plates (ffmpeg, cached) + write index.html
    python3 build.py --force    # remake every plate

Look (story formula v1, user 2026-12-07 "ตัวหนังสือที่มันไม่รกสวยงาม"):
- a landscape picture full width (1080) in the middle, the same picture blurred + darkened fills the frame behind it
- slow Ken Burns per shot (shots.json "camera"), old-photo tone (one ffmpeg grade for every plate), soft grain + vignette
- hard cuts by default; "enter": "dissolve" (0.4 s) or "flash" (soft white flash) per shot
- one caption at a time, whole phrase, white with a soft dark shadow, Prompt 700, ~68 % of the height, max 2 lines
- small documentary tag top-left ("tag") on at most 4 shots
- a shot whose "src" is null shows a quiet placeholder (dark box + "รอ Fx" in the corner): put a file in "src" and rebuild
Plates go to video/assets/plates/ (gitignored, regenerated from the project's assets/ by this script).
"""
import hashlib, html, json, pathlib, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
PROJ = HERE.parent
W, H, FPS = 1080, 1920, 30
BOX_CY = 830                 # centre line of a landscape picture (keeps the caption band below it on the blur)
DISSOLVE, FLASH = 0.4, 0.35
GRADE = ("format=rgb24,eq=contrast=1.06:saturation=0.32:gamma=0.98,"
         "colorbalance=rs=0.05:gs=0.015:bs=-0.05:rm=0.05:gm=0.015:bm=-0.05:rh=0.03:gh=0.01:bh=-0.03")
GRADE_V = 'g1'               # bump to remake every plate after changing GRADE
VIDEO_EXT = ('.mp4', '.mov', '.webm', '.mkv', '.m4v')
MAX_TAGS = 4


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'command failed: {" ".join(cmd)}\n{r.stderr[-1500:]}')
    return r.stdout


def probe_size(p):
    out = run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
               '-of', 'csv=p=0', str(p)])
    w, h = out.strip().split('\n')[0].split(',')[:2]
    return int(w), int(h)


def plate(shot, vis_dur, force):
    """Graded foreground + blurred background for one shot. Returns dict for the page, or None (placeholder)."""
    src = shot.get('src')
    if not src:
        return None
    sp = (PROJ / src).resolve()
    if not sp.exists():
        sys.exit(f'{shot["id"]}: src {src} not found (path is from the project root)')
    vid = sp.suffix.lower() in VIDEO_EXT
    ms = float(shot.get('media_start') or 0)
    key = hashlib.md5(f'{sp}|{sp.stat().st_size}|{ms}|{vis_dur:.2f}|{GRADE_V}'.encode()).hexdigest()[:8]
    out = HERE / 'assets' / 'plates'
    out.mkdir(parents=True, exist_ok=True)
    ext = '.mp4' if vid else '.jpg'
    fg, bg = out / f'{shot["id"]}-{key}-fg{ext}', out / f'{shot["id"]}-{key}-bg{ext}'
    blur = ('scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=sigma=9,'
            'eq=brightness=-0.10:saturation=0.7')
    if force or not fg.exists() or not bg.exists():
        for old in out.glob(f'{shot["id"]}-*'):
            old.unlink()
        if vid:
            dur = f'{vis_dur + 0.3:.2f}'
            run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{ms}', '-i', str(sp), '-t', dur, '-an',
                 '-vf', f"scale='min(1440,iw)':-2,fps={FPS},{GRADE}", '-c:v', 'libx264', '-crf', '18',
                 '-pix_fmt', 'yuv420p', '-preset', 'fast', str(fg)])
            run(['ffmpeg', '-y', '-v', 'error', '-i', str(fg), '-an', '-vf', f'{blur}',
                 '-c:v', 'libx264', '-crf', '26', '-pix_fmt', 'yuv420p', '-preset', 'fast', str(bg)])
        else:
            run(['ffmpeg', '-y', '-v', 'error', '-i', str(sp), '-vf', f"scale='min(2160,iw)':-2,{GRADE}",
                 '-q:v', '3', str(fg)])
            run(['ffmpeg', '-y', '-v', 'error', '-i', str(fg), '-vf', blur, '-q:v', '4', str(bg)])
    iw, ih = probe_size(fg)
    return {'vid': vid, 'fg': f'assets/plates/{fg.name}', 'bg': f'assets/plates/{bg.name}', 'iw': iw, 'ih': ih}


def captions(subs, joins, pairs=()):
    """Subtitle blocks from timeline subs. A start time in "join_subs" is glued to the next block with no space
    (the char-split timeline broke a few words: ข้าง|ลำ, กัป|ตัน, ท้าย|เรือ); one in "pair_subs" is joined with a
    space (very short phrase + its neighbour, so no line flashes by in under ~1 s). Chains are allowed."""
    out = []
    glue = None
    for s in subs:
        s = dict(s)
        if glue is not None:
            prev = out[-1]
            prev['text'] = prev['text'] + glue + s['text']
            prev['end'] = s['end']
            if glue:
                prev['parts'].append(s['text'])
            else:
                prev['parts'][-1] += s['text']
            cur = prev
        else:
            s['parts'] = [s['text']]
            out.append(s)
            cur = s
        st = s['start']
        glue = '' if any(abs(st - j) < 0.02 for j in joins) else ' ' if any(abs(st - j) < 0.02 for j in pairs) else None
    return out


def main():
    force = '--force' in sys.argv
    cfg = json.loads((HERE / 'shots.json').read_text())
    tl = json.loads((PROJ / 'assets/audio/timeline-th.json').read_text())
    shots, vo_dur = cfg['shots'], float(cfg['vo_dur'])
    dur = round(vo_dur + float(cfg.get('tail_black', 0.6)), 3)
    # ---- checks
    for a, b in zip(shots, shots[1:]):
        if abs(a['end'] - b['start']) > 1e-6:
            sys.exit(f'{a["id"]} ends {a["end"]} but {b["id"]} starts {b["start"]}: shots must butt')
    if abs(shots[-1]['end'] - dur) > 0.05:
        sys.exit(f'last shot ends {shots[-1]["end"]}, clip is {dur}')
    tags = [s for s in shots if s.get('tag')]
    if len(tags) > MAX_TAGS:
        sys.exit(f'{len(tags)} tags: at most {MAX_TAGS} accents in the whole clip')
    # ---- assets: vo + fonts
    (HERE / 'assets').mkdir(exist_ok=True)
    vo_src = PROJ / cfg['vo']
    vo_dst = HERE / 'assets' / vo_src.name
    if not vo_dst.exists() or vo_dst.stat().st_size != vo_src.stat().st_size:
        shutil.copy2(vo_src, vo_dst)
    fonts = HERE / 'fonts'
    if not (fonts / 'fonts.css').exists():
        shutil.copytree(PROJ.parent.parent / 'assets' / 'fonts', fonts, dirs_exist_ok=True)

    music = None
    mj = HERE / 'sound' / 'music.json'
    if mj.exists():
        music = json.loads(mj.read_text())

    # ---- shots
    data, scenes_html = [], []
    for i, s in enumerate(shots):
        nxt = shots[i + 1] if i + 1 < len(shots) else None
        tail = DISSOLVE if nxt and nxt.get('enter') == 'dissolve' else 0.0
        vis = round(s['end'] - s['start'] + tail, 3)
        p = plate(s, vis, force)
        sid = s['id']
        box_h = s.get('box')
        if p:
            nat = W * p['ih'] / p['iw']
            box_h = box_h or min(nat, 1920)
        box_h = int(round(box_h or W * 9 / 16))
        cy = max(box_h / 2, min(BOX_CY, H - box_h / 2))
        top = int(round(cy - box_h / 2))
        cam = s.get('camera') or {}
        d = {'id': sid, 'a': s['start'], 'b': s['end'], 'vis': vis, 'enter': s.get('enter', 'cut'),
             'box': [top, box_h], 'cam': cam, 'tag': s.get('tag')}
        parts = [f'<div class="shot" id="sh-{sid}">']
        if p:
            d['img'] = [p['iw'], p['ih']]
            if p['vid']:
                common = (f'class="clip" data-start="{s["start"]}" data-duration="{vis}" data-media-start="0" '
                          f'muted playsinline')
                parts.append(f'<div class="bg"><video id="bg-{sid}" {common} data-track-index="{2 + i % 2}" '
                             f'src="{p["bg"]}"></video></div>')
                fg_el = (f'<video id="fg-{sid}" class="clip fg" data-start="{s["start"]}" data-duration="{vis}" '
                         f'data-media-start="0" data-track-index="{4 + i % 2}" muted playsinline src="{p["fg"]}"></video>')
            else:
                parts.append(f'<div class="bg"><img id="bg-{sid}" src="{p["bg"]}" alt=""/></div>')
                fg_el = f'<img id="fg-{sid}" class="fg" src="{p["fg"]}" alt=""/>'
            parts.append(f'<div class="box" style="top:{top}px;height:{box_h}px">{fg_el}</div>')
        else:
            wait = html.escape(s.get('wait') or ('รอ ' + (s.get('want') or '').split(' ')[0]))
            parts.append(f'<div class="ph-bg"></div><div class="box ph" style="top:{top}px;height:{box_h}px">'
                         f'<div class="ph-light" id="pl-{sid}"></div></div><div class="wait">{wait}</div>')
        parts.append('</div>')
        scenes_html.append(''.join(parts))
        data.append(d)

    caps = captions(tl['subs'], cfg.get('join_subs', []), cfg.get('pair_subs', []))
    def cap_inner(parts):
        # each joined phrase stays on one line, so a 2-line caption breaks between phrases, not inside one
        return ' '.join(f'<span class="ph1">{html.escape(w)}</span>' if len(w) <= 34 else html.escape(w)
                        for w in parts)
    cap_html = '\n'.join(f'<div class="cap" id="cap-{i}"><span>{cap_inner(c["parts"])}</span></div>'
                         for i, c in enumerate(caps))
    tag_html = '\n'.join(f'<div class="tag" id="tag-{s["id"]}"><i></i>{html.escape(s["tag"])}</div>' for s in tags)
    music_html = ''
    if music:
        music_html = (f'<audio id="music" class="clip" data-start="{music.get("start", 0)}" data-duration="{dur}" '
                      f'data-media-start="{music.get("media_start", 0)}" data-track-index="31" '
                      f'data-volume="{music.get("volume", 0.1)}" src="{music["file"]}"></audio>')
    page = (HERE / 'index.html.tpl').read_text()
    page = (page.replace('%%DUR%%', str(dur)).replace('%%SCENES%%', '\n'.join(scenes_html))
            .replace('%%CAPS%%', cap_html).replace('%%TAGS%%', tag_html).replace('%%MUSIC%%', music_html)
            .replace('%%VO%%', f'assets/{vo_dst.name}').replace('%%VODUR%%', str(vo_dur))
            .replace('%%DATA%%', json.dumps({'dur': dur, 'vo': vo_dur, 'shots': data,
                                             'caps': [[c['start'], c['end']] for c in caps]}, ensure_ascii=False)))
    (HERE / 'index.html').write_text(page)
    n_ph = sum(1 for s in shots if not s.get('src'))
    lens = [s['end'] - s['start'] for s in shots]
    print(f'index.html: {dur} s, {len(shots)} shots (avg {sum(lens) / len(lens):.2f} s, '
          f'min {min(lens):.2f}, max {max(lens):.2f}), {len(shots) - n_ph} with media, {n_ph} placeholders, '
          f'{len(caps)} captions, {len(tags)} tags, music: {"yes" if music else "no"}')


if __name__ == '__main__':
    main()
