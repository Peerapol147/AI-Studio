#!/usr/bin/env python3
"""cat-meme-ranking: builds video/assets/ from ../assets (Windows / macOS / Linux, needs ffmpeg on PATH).
 - real meme clips ../assets/footage/M0x.mp4 (Footage room) -> assets/M0x.mp4: one grade for all ("clean bright natural",
   mint-paper palette), 30 fps, AUDIO STRIPPED (-an: the meme's own sound/music is never used), source aspect kept (the
   card crops with object-fit: cover, so 9:16 and 16:9 sources both work), longest side <= 1280.
 - a missing clip gets a PLACEHOLDER plate assets/_placeholder/M0x.mp4 (1080x1920 30 fps 8 s, moving, labelled) so the
   composition renders without the real file; build_index.py warns whenever it uses one. Placeholder lengths = the
   expected real lengths (footage-sources.tsv: M02 5 s, the rest 7 s) so the short-clip handling is tested here too.
 - writes assets/durations.json = ffprobe length of every clip it made (build_index.py fits each shot to it: continue /
   wrap / gentle slow-down / restart with another crop, never a held frame).
 - music: ../assets/audio/music-mixkit-595.mp3 is NOT in the repo (Mixkit licence: no redistribution); download it
   first (RENDER-ON-USER-PC.md step 0), or this script stops.
   python prep_assets.py            (then: python build_index.py [--footage real])"""
import os, pathlib, shutil, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
os.chdir(H)
(H / 'assets' / '_placeholder').mkdir(parents=True, exist_ok=True)
MUSIC_URL = 'https://assets.mixkit.co/music/595/595.mp3'
for f in ('vo-th.mp3', 'music-mixkit-595.mp3'):
    src = H.parent / 'assets' / 'audio' / f
    if not src.exists():
        hint = (f'download it first (Mixkit licence forbids putting it in the repo):\n'
                f'  PowerShell: Invoke-WebRequest {MUSIC_URL} -OutFile {src}\n'
                f'  Linux/macOS: curl -L -o "{src}" {MUSIC_URL}') if f.startswith('music') else 'record the voice first'
        sys.exit(f'STOP: {src} missing: {hint}')
    shutil.copy(src, H / 'assets' / f)
F = H.parent / 'assets' / 'footage'
GR = 'eq=contrast=1.05:saturation=1.08:brightness=0.015:gamma=1.02,colorbalance=rs=-0.01:gs=0.01:rh=0.01:gh=0.015'
ENC = ['-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', '-g', '6']
FONTS = ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf']
font = next((f for f in FONTS if os.path.exists(f)), None)
ff = f":fontfile='{font.replace(':', chr(92) + ':')}'" if font else ''
PH_LEN = {'M01': 7, 'M02': 5, 'M03': 7, 'M04': 7, 'M05': 7}


def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'format=duration',
                        '-of', 'csv=p=0', str(p)], capture_output=True, text=True, check=True)
    return round(float(r.stdout.strip()), 3)


DURS = {}
for i, fid in enumerate(['M01', 'M02', 'M03', 'M04', 'M05']):
    src = F / f'{fid}.mp4'
    if src.exists():
        vf = f"fps=30,scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))':flags=lanczos,{GR}"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-vf', vf, *ENC, f'assets/{fid}.mp4'], check=True)
        DURS[f'assets/{fid}.mp4'] = probe(f'assets/{fid}.mp4')
        print('real       ', fid, '<-', src, DURS[f'assets/{fid}.mp4'], 's')
    else:
        vf = (f"hue=h={i * 72}:s=0.6,drawbox=x='mod(t*300,1080)':y=0:w=60:h=1920:color=white@0.35:t=fill,"
              f"drawtext=text='{fid} placeholder':fontcolor=white:fontsize=96:borderw=6:bordercolor=black:x=(w-tw)/2:y=(h-th)/2{ff},"
              f"drawtext=text='t %{{eif\\:t\\:d}}.%{{eif\\:mod(t*10\\,10)\\:d}}':fontcolor=white:fontsize=72:borderw=5:bordercolor=black:x=(w-tw)/2:y=h/2+120{ff},{GR}")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'testsrc2=size=1080x1920:rate=30:duration={PH_LEN[fid]}',
                        '-vf', vf, *ENC, f'assets/_placeholder/{fid}.mp4'], check=True)
        print('PLACEHOLDER', fid, f'(no {src})', file=sys.stderr)
    ph = H / 'assets' / '_placeholder' / f'{fid}.mp4'
    if ph.exists():
        DURS[f'assets/_placeholder/{fid}.mp4'] = probe(ph)
import json
(H / 'assets' / 'durations.json').write_text(json.dumps(DURS, indent=1))
print('durations', DURS)
