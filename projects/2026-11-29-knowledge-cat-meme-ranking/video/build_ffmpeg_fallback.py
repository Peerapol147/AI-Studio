#!/usr/bin/env python3
"""SPARE PATH (only if HyperFrames cannot be installed/rendered): a plain but usable MP4 with ffmpeg alone.
Meme clip per shot in a tall 960x880 card at Y 612 (cover-cropped, any aspect) + header + rank label on "อันดับ…" + year on the spoken year
+ voice + music (-24 dB, ducked ~8 dB under the voice by sidechain) -> loudnorm -16 LUFS / TP -4.
No subtitles animation, no graphics shots (they show the header + rank text on the paper colour). Times come from the
generated index.html (shots-th.json + words.json via build_index.py), so run python build_index.py first.

  python build_ffmpeg_fallback.py [--out ../renders/cat-meme-ranking-th-fallback.mp4] [--font C:/Windows/Fonts/LeelawUI.ttf]
Uses assets/M0x.mp4 (real) else assets/_placeholder/M0x.mp4 (prints a WARN)."""
import argparse, json, os, pathlib, re, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument('--out', default=str(H.parent / 'renders' / 'cat-meme-ranking-th-fallback.mp4'))
ap.add_argument('--font', default=None)
A = ap.parse_args()
page = (H / 'index.html').read_text(encoding='utf-8')
W = json.loads(re.search(r'const W=(\{.*?\});', page).group(1))
D = json.loads(re.search(r'const D=(\{.*?\}), DUR=', page).group(1))
DUR, SC = D['dur'], {s['id']: s for s in D['sc']}
EP = json.loads((H / 'episode.json').read_text(encoding='utf-8'))
LOOK = json.loads((H.parent / 'look.json').read_text(encoding='utf-8'))
font = A.font
for f in ([font] if font else []) + ['C:/Windows/Fonts/LeelaUIb.ttf', 'C:/Windows/Fonts/LeelawUI.ttf', 'C:/Windows/Fonts/tahomabd.ttf',
                                     '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
    if f and os.path.exists(f):
        font = f; break
else:
    sys.exit('no font found: pass --font <a .ttf with Thai, e.g. C:/Windows/Fonts/LeelawUI.ttf>')
ff = font.replace('\\', '/').replace(':', '\\:')
BG, INK, ACC = '0xE8F5EE', '0x0F2A22', '0x00A878'   # mint-paper bg/ink/accent (look.json palette) - ffmpeg needs literal colours
tmp = pathlib.Path(tempfile.mkdtemp())
def txt(name, s):
    p = tmp / f'{name}.txt'; p.write_text(s, encoding='utf-8'); return str(p).replace('\\', '/').replace(':', '\\:')
def dt(name, s, x, y, size, color, a, b, box=False):
    return (f"drawtext=fontfile='{ff}':textfile='{txt(name, s)}':x={x}:y={y}:fontsize={size}:fontcolor={color}:"
            f"borderw={max(4, size // 14)}:bordercolor={INK}" + (f":box=1:boxcolor={INK}:boxborderw=24" if box else '') +
            f":enable='between(t,{a},{b})'")
inputs, chains, last, k = [], [], '[bg]', 0
warn = []
# every card video segment from index.html (build_index fit_media: in-point, slow-down rate, restart segments) so the
# fallback shows the same footage moments as the HyperFrames render; -stream_loop -1 = never a held last frame
VID = re.findall(r'<video id="v-(r\w+?)(?:-\d+)?" class="clip mv" data-start="([\d.]+)" data-duration="([\d.]+)" '
                 r'data-media-start="([\d.]+)"(?: data-playback-rate="([\d.]+)")?[^>]*src="([^"]+)"', page)
for sid, a, d, ms, rate, src in VID:
    if sid not in SC:
        continue
    a, d, ms, rate = float(a), float(d), float(ms), float(rate or 1)
    src = H / src
    if src.suffix == '.webm':   # keyed green screen (M04): ffmpeg here has no alpha path -> the flat keyed composite
        src = src.with_name(src.stem + '.flat.mp4')
        if not src.exists():
            sys.exit(f'STOP: {src} missing: run python prep_assets.py (chroma key of the green-screen clip)')
    if '_placeholder' in str(src):
        fid = src.name.split('.')[0]; warn += [fid] if fid not in warn else []
    b = min(a + d, SC[sid]['b'])
    inputs += ['-stream_loop', '-1', '-ss', str(ms), '-t', str(round(d * rate + 0.5, 3)), '-i', str(src)]
    k += 1
    chains.append(f"[{k}:v]setpts=(PTS-STARTPTS)/{rate},fps=30,scale=960:880:force_original_aspect_ratio=increase,crop=960:880,"
                  f"setpts=PTS+{a}/TB[v{k}]")
    chains.append(f"{last}[v{k}]overlay=60:612:eof_action=pass:enable='between(t,{a},{b})'[o{k}]")
    last = f'[o{k}]'
if not VID:
    sys.exit('no card <video> tags in index.html: run python build_index.py first')
mpath = H / 'assets' / LOOK['music_file']
if not mpath.exists():
    sys.exit(f'STOP: music {mpath} missing (not in the repo, Mixkit licence). Download it (RENDER-ON-USER-PC.md step 0):\n'
             f'  Invoke-WebRequest https://assets.mixkit.co/music/595/595.mp3 -OutFile {H.parent / "assets" / "audio" / LOOK["music_file"]}\n'
             'then python prep_assets.py')
R = [('5', 'Pop Cat', 'r5'), ('4', 'แมวหมุน Maxwell', 'r4'), ('3', 'Keyboard Cat', 'r3'), ('2', 'แมวเยอรมัน', 'r2'), ('1', 'Nyan Cat', 'r1')]
on_a, on_b = SC['intro']['a'], SC['loop']['a']
draw = [f"drawbox=x=0:y=0:w=1080:h=204:color={INK}:t=fill:enable='between(t,{on_a},{on_b})'",
        dt('hdr', 'จัดอันดับมีมแมว', '(w-text_w)/2', 50, 84, 'white', on_a, on_b)]
nxt = [W['r4'], W['r3'], W['r2'], W['r1'], SC['cta']['a']]
for (n, name, key), end in zip(R, nxt):
    draw.append(dt('r' + n, f'อันดับ {n}  {name}', '(w-text_w)/2', 330, 86, 'white' if n != '1' else 'yellow', W[key], end, box=True))
# same badges as index.html YR: Keyboard Cat 1984 on "ถ่ายราว", 2007 on "อัปยูทูบ", 2009 on "แต่มาดังจริง"
YR = [('2020', W['y2020'], SC['r4']['a']), ('2017', W['y2017'], SC['r4b']['a']), ('2022', W['y2022'], SC['r3']['a']),
      ('1984', W['shoot'], W['up']), ('2007', W['up'], W['famous']), ('2009', W['famous'], SC['r3c']['a']),
      ('2011', W['y2011'], SC['r1b']['a'])]
for y, a, end in YR:
    draw.append(dt('y' + y, 'ปี ' + y, 104, 1360, 150, 'white', a, end))   # bottom-left of the card (Y 612-1492), 44 px in
draw.append(dt('kbt', '1984 ถ่าย → 2007 อัปยูทูบ → 2009 ดังจริง', '(w-text_w)/2', 650, 36, 'white', W['famous'], SC['r2']['a'], box=True))
draw.append(dt('own', 'เจ้าของขยับให้', '(w-text_w)/2', 1384, 56, 'white', W['owner'], SC['r2']['a'], box=True))
draw.append(dt('hook', 'แมวดัง 5 ตัว\nบางตัวไม่ใช่แมวจริง', '(w-text_w)/2', 300, 96, 'white', 0, SC['intro']['a']))
draw.append(dt('loop', 'แมวดัง 5 ตัว\nบางตัวไม่ใช่แมวจริง', '(w-text_w)/2', 300, 96, 'white', on_b, DUR))
draw.append(dt('cta', 'ตัวไหนควรได้ที่ 1?', '(w-text_w)/2', 1000, 96, 'white', SC['cta']['a'], on_b, box=True))
vo, mu = k + 1, k + 2
fc = ';'.join([f"color=c={BG}:s=1080x1920:r=30:d={DUR}[bg]"] + chains + [f"{last}{','.join(draw)},format=yuv420p[vout]",
      f"[{vo}:a]aresample=48000,aformat=channel_layouts=stereo,asplit[va][vk]",
      f"[{mu}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-24dB[m]",
      "[m][vk]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=300:makeup=1[md]",
      f"[va][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-4:LRA=11[aout]"])
cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo'] + inputs + \
      ['-i', str(H / 'assets' / 'vo-th.mp3'), '-i', str(mpath),
       '-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-t', str(DUR),
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', A.out]
# input 0 is a dummy (anullsrc) so footage inputs start at 1 like the chains above
os.makedirs(os.path.dirname(os.path.abspath(A.out)), exist_ok=True)
if warn:
    print('WARN placeholder footage for', ', '.join(warn), '(not for upload)', file=sys.stderr)
r = subprocess.run(cmd)
sys.exit(r.returncode or print('wrote', A.out))
