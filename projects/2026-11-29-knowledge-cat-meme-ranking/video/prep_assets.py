#!/usr/bin/env python3
"""cat-meme-ranking: builds video/assets/ from ../assets (Windows / macOS / Linux, needs ffmpeg on PATH).
 - real meme clips ../assets/footage/M0x.mp4 (Footage room) -> assets/M0x.mp4: one grade for all ("clean bright natural",
   mint-paper palette), 30 fps, AUDIO STRIPPED (-an: the meme's own sound/music is never used), source aspect kept (the
   card crops with object-fit: cover, so 9:16 and 16:9 sources both work), longest side <= 1280.
 - a missing clip gets a PLACEHOLDER plate assets/_placeholder/M0x.mp4 (1080x1920 30 fps 8 s, moving, labelled) so the
   composition renders without the real file; build_index.py warns whenever it uses one.
   python prep_assets.py            (then: python build_index.py [--footage real])"""
import os, pathlib, shutil, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
os.chdir(H)
(H / 'assets' / '_placeholder').mkdir(parents=True, exist_ok=True)
for f in ('vo-th.mp3', 'music-mixkit-595.mp3'):
    shutil.copy(H.parent / 'assets' / 'audio' / f, H / 'assets' / f)
F = H.parent / 'assets' / 'footage'
GR = 'eq=contrast=1.05:saturation=1.08:brightness=0.015:gamma=1.02,colorbalance=rs=-0.01:gs=0.01:rh=0.01:gh=0.015'
ENC = ['-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', '-g', '6']
FONTS = ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf']
font = next((f for f in FONTS if os.path.exists(f)), None)
ff = f":fontfile='{font.replace(':', chr(92) + ':')}'" if font else ''
for i, fid in enumerate(['M01', 'M02', 'M03', 'M04', 'M05']):
    src = F / f'{fid}.mp4'
    if src.exists():
        vf = f"fps=30,scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))':flags=lanczos,{GR}"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-vf', vf, *ENC, f'assets/{fid}.mp4'], check=True)
        print('real       ', fid, '<-', src)
    else:
        vf = (f"hue=h={i * 72}:s=0.6,drawbox=x='mod(t*300,1080)':y=0:w=60:h=1920:color=white@0.35:t=fill,"
              f"drawtext=text='{fid} placeholder':fontcolor=white:fontsize=96:borderw=6:bordercolor=black:x=(w-tw)/2:y=(h-th)/2{ff},"
              f"drawtext=text='t %{{eif\\:t\\:d}}.%{{eif\\:mod(t*10\\,10)\\:d}}':fontcolor=white:fontsize=72:borderw=5:bordercolor=black:x=(w-tw)/2:y=h/2+120{ff},{GR}")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc2=size=1080x1920:rate=30:duration=8',
                        '-vf', vf, *ENC, f'assets/_placeholder/{fid}.mp4'], check=True)
        print('PLACEHOLDER', fid, f'(no {src})', file=sys.stderr)
