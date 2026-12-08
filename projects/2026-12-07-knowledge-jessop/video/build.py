#!/usr/bin/env python3
"""Jessop story short v1 (9:16): shots.json + timeline-th.json -> index.html (HyperFrames) + sound/cues.json.

    python3 build.py            # make plates (ffmpeg, cached in assets/plates/) + write index.html + sound/cues.json
    python3 build.py --force    # remake every plate

shots.json, per shot (times in seconds of the clip; start/end already snapped to the music grid, "cue" = word time):
  src          still (.jpg/.png) or video (.mp4 ...) from the project root; null = quiet placeholder ("รอ ...")
  media_start  second in the source video where the shot starts
  crop         [x0, y0, x1, y1] fractions of the source (pillarbox / watermark / logo out)
  grade        "archive" (sepia film) | "color" (3D / underwater, muted teal-warm)
  camera       {"move": push|pull|pan-r|pan-l|rise|sink, "focus": [x, y], "amt", "from", "travel"}
  box          picture box height px (default = 1080 / aspect); "neg": 1 = film negative
  enter        cut | dissolve | flash | burn (warm light leak)
  tag          small documentary label top-left (max 4 in the clip)
  kind         media (default) | hook (fg still masked over "bg" video) | map ("phase": mark|beach over "bg")
               | diagram ("phase": pull|crush over "bg") | tri (three "panels" stacked, labelled)
  fx           [{"do": counter|boats|ring|flow|bubbles|crack|shake|flash|dark, "at": s, ...}] overlays
Top level: "sfx" cue list for tools/sound_pass_vo.py (written to sound/cues.json, times follow the snapped cuts).
"""
import hashlib, html, json, pathlib, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
PROJ = HERE.parent
W, H, FPS = 1080, 1920, 30
BOX_CY = 830
DISSOLVE = 0.4
GRADES = {
    'archive': ("eq=contrast=1.07:saturation=0.28:gamma=0.98,"
                "colorbalance=rs=0.05:gs=0.015:bs=-0.05:rm=0.05:gm=0.015:bm=-0.05:rh=0.03:gh=0.01:bh=-0.03"),
    'color': ("eq=contrast=1.05:saturation=0.62:gamma=0.97,"
              "colorbalance=rs=-0.03:gs=0.0:bs=0.04:rh=0.04:gh=0.01:bh=-0.02"),
}
GRADE_V = 'g2'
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


def plate(key_id, src, ms, crop, grade, vis_dur, force, neg=False, tall=False):
    """Graded + cropped foreground and a blurred background. Returns dict for the page."""
    sp = (PROJ / src).resolve()
    if not sp.exists():
        sys.exit(f'{key_id}: src {src} not found (path is from the project root)')
    vid = sp.suffix.lower() in VIDEO_EXT
    g = GRADES.get(grade or 'archive', GRADES['archive'])
    key = hashlib.md5(f'{sp}|{sp.stat().st_size}|{ms}|{crop}|{g}|{neg}|{tall}|{vis_dur:.2f}|{GRADE_V}'.encode()).hexdigest()[:8]
    out = HERE / 'assets' / 'plates'
    out.mkdir(parents=True, exist_ok=True)
    ext = '.mp4' if vid else '.jpg'
    fg, bg = out / f'{key_id}-{key}-fg{ext}', out / f'{key_id}-{key}-bg{ext}'
    cf = ''
    if crop:
        x0, y0, x1, y1 = crop
        cf = f'crop=trunc(iw*{x1 - x0}/2)*2:trunc(ih*{y1 - y0}/2)*2:iw*{x0}:ih*{y0},'
    scale = "scale=-2:'min(1920,ih)'" if tall else ("scale='min(1440,iw)':-2" if vid else "scale='min(2160,iw)':-2")
    vf = f"{cf}{scale},format=rgb24,{g}" + (',negate' if neg else '')
    blur = ('scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=sigma=9,'
            'eq=brightness=-0.10:saturation=0.7')
    if force or not fg.exists() or not bg.exists():
        for old in out.glob(f'{key_id}-*'):
            old.unlink()
        if vid:
            run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{ms}', '-i', str(sp), '-t', f'{vis_dur + 0.3:.2f}', '-an',
                 '-vf', f'{vf},fps={FPS},tpad=stop_mode=clone:stop_duration={vis_dur + 0.3:.2f},format=yuv420p',
                 '-t', f'{vis_dur + 0.3:.2f}', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', str(fg)])
            run(['ffmpeg', '-y', '-v', 'error', '-i', str(fg), '-an', '-vf', blur,
                 '-c:v', 'libx264', '-crf', '26', '-pix_fmt', 'yuv420p', '-preset', 'fast', str(bg)])
        else:
            run(['ffmpeg', '-y', '-v', 'error', '-i', str(sp), '-vf', vf, '-q:v', '3', str(fg)])
            run(['ffmpeg', '-y', '-v', 'error', '-i', str(fg), '-vf', blur, '-q:v', '4', str(bg)])
    iw, ih = probe_size(fg)
    return {'vid': vid, 'fg': f'assets/plates/{fg.name}', 'bg': f'assets/plates/{bg.name}', 'iw': iw, 'ih': ih}


TRACK = [10]


def media_el(p, el_id, cls, start, dur):
    if p['vid']:
        TRACK[0] += 1
        return (f'<video id="{el_id}" class="clip {cls}" data-start="{start}" data-duration="{dur}" '
                f'data-media-start="0" data-track-index="{TRACK[0]}" muted playsinline src="{p["fg"]}"></video>')
    return f'<img id="{el_id}" class="{cls}" src="{p["fg"]}" alt=""/>'


def blur_el(p, el_id, start, dur):
    if p['vid']:
        TRACK[0] += 1
        return (f'<video id="{el_id}" class="clip" data-start="{start}" data-duration="{dur}" data-media-start="0" '
                f'data-track-index="{TRACK[0]}" muted playsinline src="{p["bg"]}"></video>')
    return f'<img id="{el_id}" src="{p["bg"]}" alt=""/>'


def captions(subs, joins, pairs=()):
    """Subtitle blocks from timeline subs. "join_subs" glues a block to the next with no space (words split by the
    char-split timeline: ข้าง|ลำ, กัป|ตัน, ท้าย|เรือ); "pair_subs" joins with a space (no line under ~1 s)."""
    out, glue = [], None
    for s in subs:
        s = dict(s)
        if glue is not None:
            prev = out[-1]
            prev['text'] += glue + s['text']
            prev['end'] = s['end']
            if glue:
                prev['parts'].append(s['text'])
            else:
                prev['parts'][-1] += s['text']
        else:
            s['parts'] = [s['text']]
            out.append(s)
        st = s['start']
        glue = '' if any(abs(st - j) < 0.02 for j in joins) else ' ' if any(abs(st - j) < 0.02 for j in pairs) else None
    return out


def main():
    force = '--force' in sys.argv
    cfg = json.loads((HERE / 'shots.json').read_text())
    tl = json.loads((PROJ / 'assets/audio/timeline-th.json').read_text())
    shots, vo_dur = cfg['shots'], float(cfg['vo_dur'])
    dur = round(vo_dur + float(cfg.get('tail_black', 0.6)), 3)
    for a, b in zip(shots, shots[1:]):
        if abs(a['end'] - b['start']) > 1e-6:
            sys.exit(f'{a["id"]} ends {a["end"]} but {b["id"]} starts {b["start"]}: shots must butt')
    if abs(shots[-1]['end'] - dur) > 0.05:
        sys.exit(f'last shot ends {shots[-1]["end"]}, clip is {dur}')
    tags = [s for s in shots if s.get('tag')]
    if len(tags) > MAX_TAGS:
        sys.exit(f'{len(tags)} tags: at most {MAX_TAGS}')
    cue2start = {round(s.get('cue', s['start']), 3): s['start'] for s in shots}

    def at_time(t):
        return cue2start.get(round(t, 3), t)

    (HERE / 'assets').mkdir(exist_ok=True)
    vo_src = PROJ / cfg['vo']
    vo_dst = HERE / 'assets' / vo_src.name
    if not vo_dst.exists() or vo_dst.stat().st_size != vo_src.stat().st_size:
        shutil.copy2(vo_src, vo_dst)
    fonts = HERE / 'fonts'
    if not (fonts / 'fonts.css').exists():
        shutil.copytree(PROJ.parent.parent / 'assets' / 'fonts', fonts, dirs_exist_ok=True)
    maps = json.loads((HERE / 'maps.json').read_text())

    data, scenes_html, ovl_html = [], [], []
    for i, s in enumerate(shots):
        nxt = shots[i + 1] if i + 1 < len(shots) else None
        tail = DISSOLVE if nxt and nxt.get('enter') == 'dissolve' else 0.0
        vis = round(s['end'] - s['start'] + tail, 3)
        sid, kind, a = s['id'], s.get('kind', 'media'), s['start']
        d = {'id': sid, 'a': a, 'b': s['end'], 'vis': vis, 'enter': s.get('enter', 'cut'), 'kind': kind,
             'cam': s.get('camera') or {}, 'tag': s.get('tag')}
        parts = [f'<div class="shot k-{kind}" id="sh-{sid}">']
        bgp = None
        if s.get('bg'):
            b = s['bg']
            bgp = plate(sid + 'b', b['src'], b.get('media_start', 0), b.get('crop'), b.get('grade'), vis, force)
            d['bgimg'] = [bgp['iw'], bgp['ih']]
            parts.append(f'<div class="full">{media_el(bgp, "bgv-" + sid, "fullm", a, vis)}</div>')
        if kind == 'tri':
            d['panels'] = []
            for k, pn in enumerate(s['panels']):
                pp = plate(f'{sid}p{k}', pn['src'], 0, pn.get('crop'), s.get('grade'), vis, force)
                d['panels'].append({'img': [pp['iw'], pp['ih']], 'focus': pn.get('focus', [0.5, 0.5])})
                parts.append(f'<div class="panel" id="pn-{sid}-{k}">{media_el(pp, f"pi-{sid}-{k}", "fg", a, vis)}'
                             f'<div class="plab">{html.escape(pn["label"])}</div></div>')
        elif kind == 'map':
            m = maps['aegean']
            d['map'] = {'pts': m['pts'], 'phase': s.get('phase', 'mark')}
            wx, wy = m['pts']['wreck']
            kx, ky = m['pts']['kea']
            mx, my = m['pts']['makronisos']
            ph = s.get('phase', 'mark')
            # beach route: from the wreck south-east toward the north-west coast of Kea
            route = f'M{wx:.0f},{wy:.0f} C{wx + 10:.0f},{wy + 22:.0f} {kx - 30:.0f},{ky - 40:.0f} {kx - 22:.0f},{ky - 18:.0f}'
            parts.append(
                f'<div class="mapclip"><div class="mapwrap" id="mw-{sid}"><svg class="map" id="map-{sid}" viewBox="0 0 {m["w"]} {m["h"]}" '
                f'width="{m["w"]}" height="{m["h"]}"><rect width="{m["w"]}" height="{m["h"]}" class="sea"/>'
                f'<path class="grid" d="{m["grid"]}"/><path class="land" d="{m["land"]}"/>'
                f'<text class="mlab" x="{kx + 6:.0f}" y="{ky + 70:.0f}">KEA</text>'
                + (f'<path class="route" id="rt-{sid}" d="{route}" pathLength="1"/>' if ph == 'beach' else '')
                + f'<g id="pin-{sid}" transform="translate({wx:.0f},{wy:.0f})"><circle class="pulse" r="10"/>'
                f'<circle class="pdot" r="9"/></g>'
                + (f'<text class="mtime" x="{wx - 26:.0f}" y="{wy - 30:.0f}" text-anchor="end">08:12</text>' if ph == 'mark' else '')
                + '</svg></div></div>')
        elif kind == 'diagram':
            d['phase'] = s.get('phase', 'pull')
            parts.append(DIAGRAM.replace('%%ID%%', sid))
        else:
            src = s.get('src')
            p = plate(sid, src, s.get('media_start') or 0, s.get('crop'), s.get('grade'), vis, force,
                      neg=bool(s.get('neg'))) if src else None
            box_h = s.get('box')
            if p:
                box_h = box_h or min(W * p['ih'] / p['iw'], 1920)
            box_h = int(round(box_h or W * 9 / 16))
            if kind == 'hook':
                top = 60
            else:
                cy = max(box_h / 2, min(BOX_CY, H - box_h / 2))
                top = int(round(cy - box_h / 2))
            d['box'] = [top, box_h]
            if p:
                d['img'] = [p['iw'], p['ih']]
                if kind != 'hook':
                    parts.append(f'<div class="bg">{blur_el(p, "bg-" + sid, a, vis)}</div>')
                parts.append(f'<div class="box{" hookbox" if kind == "hook" else ""}" style="top:{top}px;height:{box_h}px">'
                             f'{media_el(p, "fg-" + sid, "fg", a, vis)}</div>')
            else:
                wait = html.escape(s.get('wait') or ('รอ ' + (s.get('want') or '').split(' ')[0]))
                parts.append(f'<div class="ph-bg"></div><div class="box ph" style="top:{top}px;height:{box_h}px">'
                             f'<div class="ph-light" id="pl-{sid}"></div></div><div class="wait">{wait}</div>')
        parts.append('</div>')
        scenes_html.append(''.join(parts))
        # overlays
        fx = []
        for k, e in enumerate(s.get('fx', [])):
            e = dict(e)
            e['at'] = at_time(e.get('at', a))
            e['id'] = f'{sid}-{k}'
            e['shot'] = sid
            if e['do'] == 'counter':
                unit = f'<div class="cunit">{html.escape(e["unit"])}</div>' if e.get('unit') else ''
                ovl_html.append(f'<div class="counter" id="fx-{e["id"]}"><div class="cnum"></div>{unit}</div>')
            elif e['do'] == 'boats':
                n = int(e.get('n', 48))
                icons = ''.join(f'<i id="bt-{e["id"]}-{j}"></i>' for j in range(n))
                ovl_html.append(f'<div class="boats" id="fx-{e["id"]}"><div class="cnum bnum"></div><div class="bgrid">{icons}</div></div>')
            elif e['do'] in ('ring', 'flow', 'crack', 'bubbles'):
                ovl_html.append(f'<svg class="fxsvg" id="fx-{e["id"]}" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
                                f'{SVGFX[e["do"]](e)}</svg>')
            fx.append(e)
        d['fx'] = fx
        data.append(d)

    caps = captions(tl['subs'], cfg.get('join_subs', []), cfg.get('pair_subs', []))

    breaks = cfg.get('cap_breaks', {})   # "long phrase": "first half|second half" (Thai has no spaces to wrap at)
    caps = [dict(c, parts=[q for w in c['parts'] for q in breaks.get(w, w).split('|')]) for c in caps]

    def cap_inner(parts):
        return ' '.join(f'<span class="ph1">{html.escape(w)}</span>' if len(w) <= 34 else html.escape(w) for w in parts)
    cap_html = '\n'.join(f'<div class="cap" id="cap-{i}"><span>{cap_inner(c["parts"])}</span></div>'
                         for i, c in enumerate(caps))
    tag_html = '\n'.join(f'<div class="tag" id="tag-{s["id"]}"><i></i>{html.escape(s["tag"])}</div>' for s in tags)
    music_html = ''
    mj = HERE / 'sound' / 'music.json'
    if mj.exists():   # preview only: the delivered mix is made by tools/sound_pass_vo.py
        music = json.loads(mj.read_text())
        music_html = (f'<audio id="music" class="clip" data-start="0" data-duration="{dur}" '
                      f'data-media-start="{music.get("media_start", 0)}" data-track-index="31" '
                      f'data-volume="{music.get("volume", 0.1)}" src="{music["file"]}"></audio>')
    page = (HERE / 'index.html.tpl').read_text()
    page = (page.replace('%%DUR%%', str(dur)).replace('%%SCENES%%', '\n'.join(scenes_html))
            .replace('%%OVL%%', '\n'.join(ovl_html))
            .replace('%%CAPS%%', cap_html).replace('%%TAGS%%', tag_html).replace('%%MUSIC%%', music_html)
            .replace('%%VO%%', f'assets/{vo_dst.name}').replace('%%VODUR%%', str(vo_dur))
            .replace('%%DATA%%', json.dumps({'dur': dur, 'vo': vo_dur, 'shots': data,
                                             'caps': [[c['start'], c['end']] for c in caps]}, ensure_ascii=False)))
    (HERE / 'index.html').write_text(page)
    # sound cues for tools/sound_pass_vo.py (times follow the snapped cuts)
    cues = [{**c, 't': round(at_time(c['t']), 3)} for c in cfg.get('sfx', [])]
    (HERE / 'sound').mkdir(exist_ok=True)
    (HERE / 'sound' / 'cues.json').write_text(json.dumps(cues, ensure_ascii=False, indent=1))
    lens = [s['end'] - s['start'] for s in shots]
    n_ph = sum(1 for s in shots if s.get('kind', 'media') in ('media', 'hook') and not s.get('src'))
    print(f'index.html: {dur} s, {len(shots)} shots (avg {sum(lens) / len(lens):.2f} s, min {min(lens):.2f}, '
          f'max {max(lens):.2f}), {n_ph} placeholders, {len(caps)} captions, {len(tags)} tags, '
          f'{sum(len(d["fx"]) for d in data)} fx, {len(cues)} sfx cues')


def _ring(e):
    return ('<circle class="ring-a" r="10" cx="0" cy="0"/><circle class="ring-b" r="10" cx="0" cy="0"/>')


def _flow(e):
    return ''.join(f'<path class="flowl" id="fl-{e["id"]}-{j}" pathLength="1" d=""/>' for j in range(5))


def _crack(e):
    # fixed hand-made branches (relative to the start point), drawn by dashoffset in the page
    br = ['M0,0 L38,22 L61,19 L96,48 L131,52 L170,86', 'M38,22 L44,61 L71,88 L79,126',
          'M0,0 L-34,9 L-58,-12 L-97,-6', 'M96,48 L118,21 L152,14', 'M-34,9 L-41,44 L-70,63']
    return '<g class="crk">' + ''.join(f'<path pathLength="1" d="{p}"/>' for p in br) + '</g>'


def _bubbles(e):
    return ''.join(f'<circle class="bub" r="1"/>' for _ in range(int(e.get('n', 24))))


SVGFX = {'ring': _ring, 'flow': _flow, 'crack': _crack, 'bubbles': _bubbles}

# side-view diagram: stern with a turning propeller, two lifeboats pulled along the current into it
DIAGRAM = '''<div class="diag" id="dg-%%ID%%"><svg viewBox="0 0 1080 1920" width="1080" height="1920">
<defs><linearGradient id="sky-%%ID%%" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05080d" stop-opacity=".96"/>
<stop offset="1" stop-color="#0b1420" stop-opacity=".9"/></linearGradient>
<linearGradient id="deep-%%ID%%" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b2236" stop-opacity=".35"/>
<stop offset="1" stop-color="#03070c" stop-opacity=".92"/></linearGradient></defs>
<rect x="0" y="0" width="1080" height="622" fill="url(#sky-%%ID%%)"/>
<rect x="0" y="622" width="1080" height="1298" fill="url(#deep-%%ID%%)"/>
<g id="hull-%%ID%%"><path class="hull" d="M1180,330 L760,330 C700,330 655,350 640,400 L626,470 C618,520 640,560 700,580 L1180,640 Z"/>
<path class="hullred" d="M1180,560 L760,548 C720,546 690,560 676,575 L700,582 L1180,640 Z"/>
<path class="shaft" d="M700,560 L640,640"/></g>
<g id="prop-%%ID%%" transform="translate(640,640)"><g class="blades" id="bl-%%ID%%">
<path d="M0,0 C30,-40 34,-110 6,-132 C-22,-108 -24,-44 0,0Z"/><path d="M0,0 C30,-40 34,-110 6,-132 C-22,-108 -24,-44 0,0Z" transform="rotate(120)"/>
<path d="M0,0 C30,-40 34,-110 6,-132 C-22,-108 -24,-44 0,0Z" transform="rotate(240)"/></g>
<g class="blades ghost" id="bg1-%%ID%%"><path d="M0,0 C30,-40 34,-110 6,-132 C-22,-108 -24,-44 0,0Z"/><path d="M0,0 C30,-40 34,-110 6,-132 C-22,-108 -24,-44 0,0Z" transform="rotate(120)"/>
<path d="M0,0 C30,-40 34,-110 6,-132 C-22,-108 -24,-44 0,0Z" transform="rotate(240)"/></g>
<circle r="18" class="hub"/></g>
<path class="surf" id="sf-%%ID%%" d=""/>
<g id="flows-%%ID%%">''' + ''.join(f'<path class="cur" id="cu-%%ID%%-{j}" pathLength="1" d=""/>' for j in range(6)) + '''</g>
<g id="lb1-%%ID%%" class="lboat"><path d="M-62,-6 L62,-6 L46,16 L-46,16 Z"/><path class="lbrim" d="M-62,-6 L62,-6"/></g>
<g id="lb2-%%ID%%" class="lboat"><path d="M-54,-6 L54,-6 L40,14 L-40,14 Z"/><path class="lbrim" d="M-54,-6 L54,-6"/></g>
<g id="frag-%%ID%%">''' + ''.join(f'<path class="frag" id="fr-%%ID%%-{j}" d="M-9,-5 L11,-3 L6,7 L-8,5Z"/>' for j in range(22)) + '''</g>
<g id="spl-%%ID%%">''' + ''.join(f'<circle class="spl" id="sp-%%ID%%-{j}" r="4"/>' for j in range(26)) + '''</g>
</svg></div>'''


if __name__ == '__main__':
    main()
