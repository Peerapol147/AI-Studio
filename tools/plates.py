#!/usr/bin/env python3
"""Plates from footage, written down (dev v3.8 r3; review v3.8-B: "nobody wrote which footage file each plate came from
and where it was cut, the reviewer had to match them by eye").

  python3 tools/plates.py <project> [--only id,id] [--check]

Reads <project>/video/plates.json:
  {"grade": "eq=contrast=1.08:saturation=1.12",          # optional, applied to every plate (the look's grade)
   "plates": {"<name>": {"src": "assets/footage/pixabay-123.mp4", "ss": 2.0, "dur": 1.8 | null,
                         "size": "full" | "half", "vf": "<extra ffmpeg filter>", "flip": false,
                         "cx": 0.5, "cy": 0.5,          # optional crop centre (fraction of the source; default centre)
                         "fit": "cover" | "contain", "fg_scale": 1.0}}}  # contain: the whole picture across the width on a blurred,
                                                        # darkened copy of itself (wide stills: two faces far apart)
  name = file name in video/assets/ (<name>.mp4 for video sources, <name>.jpg for stills); dur null = the shot of the
  same id in assets/audio/shots-th.json + 0.6 s (or 2.0 s).
Writes video/assets/<name>.mp4|jpg (1080x1920 or 1080x960, 30 fps) and prints the table. --check only reports:
  WARN a footage file used by more than 2 plates (review v3.8-B: one skin photo in 7 of 22 shots), a plate a video
  source cannot fill (ss + dur beyond its length), a missing source.
"""
import argparse, json, pathlib, subprocess, sys

REUSE_MAX = 2


def dur_of(f):
    try:
        return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of',
                                              'csv=p=0', str(f)]).strip())
    except (subprocess.CalledProcessError, ValueError):
        return None


def is_video(p):
    return str(p).lower().endswith(('.mp4', '.webm', '.mov'))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('project', type=pathlib.Path)
    ap.add_argument('--only')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args(argv)
    proj = a.project
    cfg = json.loads((proj / 'video' / 'plates.json').read_text())
    shots = {}
    sf = proj / 'assets' / 'audio' / 'shots-th.json'
    if sf.exists():
        shots = {s['id']: s for s in json.loads(sf.read_text())['shots']}
    grade = cfg.get('grade', '')
    only = set(a.only.split(',')) if a.only else None
    uses, warns, rows = {}, [], []
    for name, p in cfg['plates'].items():
        src = proj / p['src']
        uses.setdefault(p['src'], []).append(name)
        if not src.exists():
            warns.append(f'{name}: source {p["src"]} missing (download it: credits in assets/credits/footage.json)')
            continue
        d = p.get('dur') or (shots[name]['dur'] + 0.6 if name in shots else 2.0)
        ss = float(p.get('ss', 0))
        if is_video(src):
            L = dur_of(src)
            if L is not None and ss + d > L + 0.05:
                warns.append(f'{name}: {p["src"]} is {L:.1f} s, cannot fill {d:.1f} s from {ss} s (pick an earlier ss)')
        size = '1080:960' if p.get('size') == 'half' else '1080:1920'
        cx, cy = float(p.get('cx', 0.5)), float(p.get('cy', 0.5))
        crop = f"crop={size}:'max(0,min(iw-ow,iw*{cx}-ow/2))':'max(0,min(ih-oh,ih*{cy}-oh/2))'"
        if p.get('fit') == 'contain':
            W, H = size.split(':')
            base = ','.join(x for x in [('hflip' if p.get('flip') else ''), 'split[pa][pb]'] if x)
            fw = round(int(W) * float(p.get('fg_scale', 1.0)) / 2) * 2     # >1: crop the picture's sides a little
            vf = (f'{base};[pa]scale={size}:force_original_aspect_ratio=increase,crop={size},boxblur=60:3,'
                  f'eq=brightness=-0.22:saturation=0.8[pbg];[pb]scale={fw}:-2[pfg];'
                  f'[pbg][pfg]overlay=(W-w)/2:(H-h)*{cy}' + ''.join(',' + x for x in [p.get('vf', ''), grade] if x))
        else:
            vf = ','.join(x for x in [('hflip' if p.get('flip') else ''),
                                       f'scale={size}:force_original_aspect_ratio=increase', crop,
                                       p.get('vf', ''), grade] if x)
        out = proj / 'video' / 'assets' / (f'{name}.mp4' if is_video(src) else f'{name}.jpg')
        rows.append((name, p['src'], ss if is_video(src) else '-', round(d, 2) if is_video(src) else '-', p.get('size', 'full'), out.name))
        if a.check or (only and name not in only):
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        if is_video(src):
            cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', str(src), '-vf', vf + ',fps=30', '-an',
                   '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', str(out)]
        else:
            cmd = ['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-vf', vf, '-q:v', '2', str(out)]
        subprocess.run(cmd, check=True)
    for src, names in uses.items():
        if len(names) > REUSE_MAX:
            warns.append(f'{src} feeds {len(names)} plates ({", ".join(names)}): <= {REUSE_MAX} (the same picture again and '
                         'again reads as a template; find more footage)')
    print('| plate | from | ss | dur | size | file |\n|---|---|---|---|---|---|')
    for r in rows:
        print('| ' + ' | '.join(map(str, r)) + ' |')
    for w in warns:
        print('WARN', w)
    return 0


if __name__ == '__main__':
    sys.exit(main())
