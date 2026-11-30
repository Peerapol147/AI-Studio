#!/usr/bin/env python3
"""cat-meme-ranking: builds video/assets/ from ../assets (Windows / macOS / Linux, needs ffmpeg on PATH).
 - real meme clips ../assets/footage/M0x.mp4 (Footage room) -> assets/M0x.mp4: one grade for all ("clean bright natural",
   mint-paper palette), 30 fps, AUDIO STRIPPED (-an: the meme's own sound/music is never used), source aspect kept (the
   card crops with object-fit: cover, so 9:16 and 16:9 sources both work), longest side <= 1280.
 - a missing clip gets a PLACEHOLDER plate assets/_placeholder/M0x.mp4 (moving, labelled) so the composition renders
   without the real file; build_index.py warns whenever it uses one. Placeholder lengths = the expected real lengths
   (footage-sources.tsv: M02 5 s, the rest 7 s); M03's placeholder is 320x240 (= the real Keyboard Cat) and M04's is a
   green screen, so the low-res and chroma-key paths are tested without the real files.
 - GREEN SCREEN (KEY_IDS, = M04 Maxwell): graded clip -> chroma key -> two files, never the green original:
     assets/M04.webm      VP9 + alpha (the card's palette gradient shows through; episode.json "keyed": "alpha")
     assets/M04.flat.mp4  keyed cat composited in ffmpeg over the palette gradient (look.json palette bg -> bg2);
                          used when episode.json "keyed": {"M04": "flat"} and by build_ffmpeg_fallback.py
   the key is verified (enough of the frame turned transparent, little key colour left); a failed key STOPS here.
   Tune: python prep_assets.py --key-test  -> key-test/M04-key-{1,2,3}.png (green source | keyed over the card colour),
   change CHROMA_* / DESPILL_* below (or try --sim/--blend/--color/--despill-mix first), run again.
 - LOW-RES sources (short side <= 480 px after the black-bar crop, e.g. M03 320x240): writes assets/M0x.rev.mp4 (the
   clip reversed). build_index.py caps the card zoom of these clips (episode.json footage_frame.zoom_cap) and plays
   their repeats (alt) reversed with another crop position instead of zooming in.
 - writes assets/durations.json (ffprobe length of every clip it made) and assets/footage_info.json (w, h, rev).
 - music: ../assets/audio/music-mixkit-595.mp3 is NOT in the repo (Mixkit licence: no redistribution); download it
   first (RENDER-ON-USER-PC.md step 0), or this script stops.
   interlaced sources get yadif, black bars inside the frame are cropped (cropdetect): see clean_filters().
   python prep_assets.py [--key-test]     (then: python build_index.py [--footage real])"""
import argparse, json, os, pathlib, re, shutil, subprocess, sys

# ---- chroma key (M04 Maxwell green screen): change these, then python prep_assets.py --key-test and look at the PNGs ----
KEY_IDS = ('M04',)
CHROMA_COLOR = 'auto'      # 'auto' = median of the green border pixels of the clip, or a hex like '00B140' (no #)
CHROMA_SIM = 0.16          # chromakey similarity 0.01-0.4: higher = removes more green (too high eats dark fur edges)
CHROMA_BLEND = 0.06        # edge softness 0-0.3: higher = softer edge, more see-through fur
DESPILL = True             # remove the green fringe on the cat's edges / whiskers
DESPILL_MIX = 0.5          # despill strength 0-1
DESPILL_EXPAND = 0.0       # despill expand 0-1
KEY_MIN_CLEAR = 0.15       # STOP if less than this share of the frame turned transparent (= the key missed the screen)
KEY_MAX_GREEN = 0.03       # STOP if more than this share of the keyed frame is still close to the key colour
LOWRES_MAX = 480           # short side (px, after crop) at or below this = low-res source (zoom cap + reversed copy)

ap = argparse.ArgumentParser(description='prepare meme clips for build_index.py')
ap.add_argument('--key-test', action='store_true', help='key M04 only and write key-test/M04-key-{1,2,3}.png')
ap.add_argument('--sim', type=float, help=f'override CHROMA_SIM ({CHROMA_SIM})')
ap.add_argument('--blend', type=float, help=f'override CHROMA_BLEND ({CHROMA_BLEND})')
ap.add_argument('--color', help=f'override CHROMA_COLOR ({CHROMA_COLOR})')
ap.add_argument('--despill-mix', type=float, help=f'override DESPILL_MIX ({DESPILL_MIX})')
A = ap.parse_args()
CHROMA_SIM = A.sim if A.sim is not None else CHROMA_SIM
CHROMA_BLEND = A.blend if A.blend is not None else CHROMA_BLEND
CHROMA_COLOR = (A.color or CHROMA_COLOR).lstrip('#')
DESPILL_MIX = A.despill_mix if A.despill_mix is not None else DESPILL_MIX

H = pathlib.Path(__file__).resolve().parent
os.chdir(H)
for d in ('_placeholder', '_key'):
    (H / 'assets' / d).mkdir(parents=True, exist_ok=True)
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
PH_SIZE = {'M03': (320, 240)}          # = the real Keyboard Cat file (tests the low-res path); the rest 1080x1920


def palette():
    """(bg, bg2) hex of the look.json palette (the card background behind the keyed cat), read, never hard-coded."""
    look = json.loads((H.parent / 'look.json').read_text(encoding='utf-8'))
    for d in [H, *H.parents]:
        cat = d / 'templates' / 'looks' / 'looks.json'
        if cat.exists():
            p = json.loads(cat.read_text(encoding='utf-8'))['palette'][look['palette']]
            return p['bg'].lstrip('#'), p['bg2'].lstrip('#')
    sys.exit('STOP: templates/looks/looks.json not found above video/ (needed for the palette behind the keyed M04)')


def run(cmd, what):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit(f'STOP: {what} failed (ffmpeg exit {r.returncode}):\n{r.stderr[-1500:]}')
    return r


def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                        '-of', 'csv=p=0', str(p)], capture_output=True, text=True, encoding='utf-8', check=True)
    return round(float(r.stdout.strip()), 3)


def dims(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                        '-of', 'csv=p=0', str(p)], capture_output=True, text=True, encoding='utf-8', check=True)
    w, h = r.stdout.strip().split(',')[:2]
    return int(w), int(h)


def clean_filters(src):
    """Footage room round 1 (real render on Windows): M03 is interlaced (scan lines) -> yadif, only when ffprobe says so;
    M05 / M01 have black side bars inside the frame (960x720 pillarbox) -> cropdetect over the clip, crop when it removes
    >= 2 % of a side (rounded to even px). Returns the filter prefix ('' when the clip is clean)."""
    pre = []
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=field_order,width,height',
                        '-of', 'json', str(src)], capture_output=True, text=True, encoding='utf-8', check=True)
    st = json.loads(r.stdout)['streams'][0]
    fo = (st.get('field_order') or 'unknown').lower()
    if fo not in ('progressive', 'unknown'):
        pre.append('yadif=mode=0:parity=auto:deint=all')
    else:   # field_order missing/unknown: ask idet (counts interlaced frames) so a badly tagged file is caught too
        r = subprocess.run(['ffmpeg', '-v', 'info', '-hide_banner', '-i', str(src), '-t', '5', '-vf', 'idet', '-an', '-f', 'null', '-'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace')
        # ffmpeg 8 prints this line twice (an auto-inserted instance first, all zeros): use the last one
        ms = re.findall(r'Multi frame detection: TFF:\s*(\d+)\s*BFF:\s*(\d+)\s*Progressive:\s*(\d+)', r.stderr)
        m = ms[-1] if ms else None
        if m and int(m[0]) + int(m[1]) > 2 * int(m[2]):
            pre.append('yadif=mode=0:parity=auto:deint=all')
    W0, H0 = int(st['width']), int(st['height'])
    r = subprocess.run(['ffmpeg', '-v', 'info', '-hide_banner', '-i', str(src), '-vf', ','.join(pre + ['cropdetect=limit=24:round=2:reset=0']),
                        '-an', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    crops = re.findall(r'crop=(\d+):(\d+):(\d+):(\d+)', r.stderr)
    if crops:
        w, h, x, y = map(int, crops[-1])            # reset=0: the last line = the union of picture over the whole clip
        if w >= W0 * 0.4 and h >= H0 * 0.4 and (W0 - w >= W0 * 0.04 or H0 - h >= H0 * 0.04):
            pre.append(f'crop={w}:{h}:{x}:{y}')
    if pre:
        print('  clean', src.name, ', '.join(pre))
    return ''.join(f + ',' for f in pre)


# ---------------- chroma key ----------------
def frame_rgb(p, t, w=64, alpha=False):
    """one frame scaled to w px wide -> (w, h, bytes rgb24 / rgba)."""
    vw, vh = dims(p)
    h = max(2, round(w * vh / vw / 2) * 2)
    dec = ['-c:v', 'libvpx-vp9'] if str(p).endswith('.webm') else []   # the native vp9 decoder drops the alpha plane
    r = subprocess.run(['ffmpeg', '-v', 'error', *dec, '-ss', f'{t:.3f}', '-i', str(p), '-frames:v', '1',
                        '-vf', f'scale={w}:{h}:flags=area', '-pix_fmt', 'rgba' if alpha else 'rgb24', '-f', 'rawvideo', '-'],
                       capture_output=True, check=True)
    return w, h, r.stdout


def auto_key_color(p):
    """median colour of the green-dominant pixels on the frame border (the screen behind the cat)."""
    px = []
    for t in (0.3, probe(p) / 2):
        w, h, b = frame_rgb(p, t)
        for y in range(h):
            for x in range(w):
                if x < 4 or x >= w - 4 or y < 4 or y >= h - 4:
                    i = 3 * (y * w + x)
                    r, g, bl = b[i], b[i + 1], b[i + 2]
                    if g > 60 and g > 1.25 * r and g > 1.25 * bl:
                        px.append((r, g, bl))
    if len(px) < 20:
        sys.exit(f'STOP: CHROMA_COLOR auto found no green screen on the border of {p.name}: set CHROMA_COLOR at the top of '
                 'prep_assets.py to the screen colour (hex, e.g. 00B140) or pass --color, then run --key-test')
    med = [sorted(c[k] for c in px)[len(px) // 2] for k in range(3)]
    return '%02X%02X%02X' % tuple(med)


def key_filter(color):
    f = f'chromakey=color=0x{color}:similarity={CHROMA_SIM}:blend={CHROMA_BLEND}'
    if DESPILL:
        f += f',despill=type=green:mix={DESPILL_MIX}:expand={DESPILL_EXPAND}'
    return f


def grad_src(w, h, d):
    bg, bg2 = palette()     # same as the card CSS: linear-gradient(180deg, var(--bg), var(--bg2))
    return f'gradients=s={w}x{h}:c0=0x{bg}:c1=0x{bg2}:x0=0:y0=0:x1=0:y1={h}:nb_colors=2:speed=0.00001:r=30:d={d}'


def chroma_key(green, base):
    """green (graded clip) -> base.webm (VP9 alpha) + base.flat.mp4 (over the palette gradient); verified, else STOP."""
    webm, flat = pathlib.Path(f'{base}.webm'), pathlib.Path(f'{base}.flat.mp4')
    for f in (webm, flat):
        f.unlink(missing_ok=True)
    color = auto_key_color(green) if CHROMA_COLOR.lower() == 'auto' else CHROMA_COLOR.upper()
    kf = key_filter(color)
    print(f'  key {green.name}: color {color} sim {CHROMA_SIM} blend {CHROMA_BLEND} despill {DESPILL and DESPILL_MIX}')
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(green), '-vf', f'{kf},format=yuva420p', '-an', '-c:v', 'libvpx-vp9',
         '-pix_fmt', 'yuva420p', '-b:v', '0', '-crf', '20', '-row-mt', '1', '-deadline', 'good', '-cpu-used', '2',
         '-auto-alt-ref', '0', '-g', '6', '-r', '30', str(webm)], f'chroma key -> {webm}')
    w, h = dims(green)
    d = probe(green)
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(green), '-f', 'lavfi', '-i', grad_src(w, h, d + 1),
         '-filter_complex', f'[0:v]{kf}[fg];[1:v][fg]overlay=shortest=1,format=yuv420p', *ENC, str(flat)],
        f'keyed composite -> {flat}')
    if not (webm.exists() and webm.stat().st_size and flat.exists() and flat.stat().st_size):
        sys.exit(f'STOP: chroma key wrote no {webm} / {flat}: M04 would show the green screen. Fix the key '
                 '(python prep_assets.py --key-test) before building')
    # verify: alpha really decoded + enough screen removed, and little key colour left on the composite
    kr, kg, kb = (int(color[i:i + 2], 16) for i in (0, 2, 4))
    clear = green_left = n = 0
    for t in (d * 0.25, d * 0.5, d * 0.75):
        _, _, a = frame_rgb(webm, t, alpha=True)
        _, _, c = frame_rgb(flat, t)
        for i in range(len(a) // 4):
            n += 1
            clear += a[4 * i + 3] < 32
            r, g, b = c[3 * i], c[3 * i + 1], c[3 * i + 2]
            green_left += (r - kr) ** 2 + (g - kg) ** 2 + (b - kb) ** 2 < 60 ** 2
    clear, green_left = clear / n, green_left / n
    print(f'  key check: {clear:.0%} transparent, {green_left:.1%} still key colour')
    if clear < KEY_MIN_CLEAR or green_left > KEY_MAX_GREEN:
        for f in (webm, flat):      # never leave a bad (green) key behind for build_index to pick up
            f.unlink(missing_ok=True)
    if clear < KEY_MIN_CLEAR:
        sys.exit(f'STOP: chroma key removed only {clear:.0%} of {green.name} (< {KEY_MIN_CLEAR:.0%}): the key colour {color} '
                 'missed the screen. Raise CHROMA_SIM or set CHROMA_COLOR, check with python prep_assets.py --key-test')
    if green_left > KEY_MAX_GREEN:
        sys.exit(f'STOP: {green_left:.1%} of the keyed {green.name} is still green (> {KEY_MAX_GREEN:.0%}). Raise CHROMA_SIM '
                 '/ CHROMA_BLEND, check with python prep_assets.py --key-test')
    return webm, flat, color


def key_test(green, flat, color):
    out = H / 'key-test'
    out.mkdir(exist_ok=True)
    d = probe(flat)
    for k, t in enumerate((d * 0.25, d * 0.5, d * 0.75), 1):
        png = out / f'M04-key-{k}.png'
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', str(green), '-ss', f'{t:.3f}', '-i', str(flat),
             '-filter_complex', '[0:v]scale=-2:720[a];[1:v]scale=-2:720[b];[a][b]hstack', '-frames:v', '1', str(png)],
            f'key test {png}')
        print('  key test', png)
    print(f'key-test: left = green source, right = keyed over the card colour (palette bg -> bg2).\n'
          f'  values used: CHROMA_COLOR={color} CHROMA_SIM={CHROMA_SIM} CHROMA_BLEND={CHROMA_BLEND} DESPILL_MIX={DESPILL_MIX}\n'
          f'  green halo / green left -> raise CHROMA_SIM (0.02 steps) or DESPILL_MIX; holes in the black fur -> lower CHROMA_SIM;\n'
          f'  hard jaggy edge -> raise CHROMA_BLEND. Write the good values at the top of prep_assets.py, run python prep_assets.py')


# ---------------- per clip ----------------
DJ, IJ = H / 'assets' / 'durations.json', H / 'assets' / 'footage_info.json'
DURS = json.loads(DJ.read_text(encoding='utf-8')) if A.key_test and DJ.exists() else {}
INFO = json.loads(IJ.read_text(encoding='utf-8')) if A.key_test and IJ.exists() else {}


def finish(fid, made, folder):
    """made = graded (green for KEY_IDS) clip -> key / reverse copy, durations + info."""
    for stale in (folder / f'{fid}.webm', folder / f'{fid}.flat.mp4', folder / f'{fid}.rev.mp4'):
        stale.unlink(missing_ok=True)
    w, h = dims(made)
    rel = lambda p: p.relative_to(H).as_posix()
    if fid in KEY_IDS:
        green = H / 'assets' / '_key' / f'{fid}-green{"-ph" if folder.name == "_placeholder" else ""}.mp4'
        shutil.move(str(made), green)
        webm, flat, color = chroma_key(green, folder / fid)
        for p in (webm, flat):
            DURS[rel(p)] = probe(p)
        INFO[rel(webm)] = INFO[rel(flat)] = {'w': w, 'h': h, 'key': color}
        if A.key_test:
            key_test(green, flat, color)
        return
    DURS[rel(made)] = probe(made)
    INFO[rel(made)] = {'w': w, 'h': h}
    if min(w, h) <= LOWRES_MAX:
        rev = folder / f'{fid}.rev.mp4'
        run(['ffmpeg', '-v', 'error', '-y', '-i', str(made), '-vf', 'reverse', *ENC, str(rev)], f'reverse {made.name}')
        DURS[rel(rev)] = probe(rev)
        INFO[rel(made)]['rev'] = rel(rev)
        print(f'  low-res {w}x{h}: zoom capped in build_index, repeats play {rev.name}')


for i, fid in enumerate(['M01', 'M02', 'M03', 'M04', 'M05']):
    if A.key_test and fid not in KEY_IDS:
        continue
    src = F / f'{fid}.mp4'
    if src.exists():
        pre = clean_filters(src)
        vf = f"{pre}fps=30,scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))':flags=lanczos,{GR}"
        out = H / 'assets' / f'{fid}.mp4'
        run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-vf', vf, *ENC, str(out)], f'grade {src}')
        print('real       ', fid, '<-', src, probe(out), 's')
        finish(fid, out, H / 'assets')
    else:
        (H / 'assets' / f'{fid}.mp4').unlink(missing_ok=True) if fid in KEY_IDS else None
        pw, ph_ = PH_SIZE.get(fid, (1080, 1920))
        fs = min(pw, ph_) // 11
        if fid in KEY_IDS:   # green screen with a dark moving blob (= Maxwell) to exercise the key
            base = (f"drawbox=x=0:y=0:w=iw:h=ih:color=0x00B140:t=fill,"
                    f"drawbox=x='iw*0.22+iw*0.12*sin(t*2)':y='ih*0.42':w=iw*0.5:h=ih*0.2:color=0x141414:t=fill,"
                    f"drawbox=x='iw*0.30+iw*0.12*sin(t*2)':y='ih*0.36':w=iw*0.18:h=ih*0.08:color=0x141414:t=fill,")
        else:
            base = f"hue=h={i * 72}:s=0.6,drawbox=x='mod(t*{pw // 3.6:.0f},iw)':y=0:w=iw/18:h=ih:color=white@0.35:t=fill,"
        vf = (f"{base}drawtext=text='{fid} placeholder':fontcolor=white:fontsize={fs}:borderw={max(2, fs // 16)}:bordercolor=black:x=(w-tw)/2:y=(h-th)/2{ff},"
              f"drawtext=text='t %{{eif\\:t\\:d}}.%{{eif\\:mod(t*10\\,10)\\:d}}':fontcolor=white:fontsize={fs * 3 // 4}:borderw={max(2, fs // 18)}:bordercolor=black:x=(w-tw)/2:y=h/2+{fs * 5 // 4}{ff},{GR}")
        out = H / 'assets' / '_placeholder' / f'{fid}.mp4'
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'testsrc2=size={pw}x{ph_}:rate=30:duration={PH_LEN[fid]}',
             '-vf', vf, *ENC, str(out)], f'placeholder {fid}')
        print('PLACEHOLDER', fid, f'(no {src})', file=sys.stderr)
        finish(fid, out, H / 'assets' / '_placeholder')
    if not A.key_test:   # keep the placeholder entry for build_index --footage placeholder when the real clip exists
        ph = H / 'assets' / '_placeholder'
        for p in (ph / f'{fid}.mp4', ph / f'{fid}.webm', ph / f'{fid}.flat.mp4', ph / f'{fid}.rev.mp4'):
            if p.exists() and p.relative_to(H).as_posix() not in DURS:
                DURS[p.relative_to(H).as_posix()] = probe(p)
DJ.write_text(json.dumps(DURS, indent=1), encoding='utf-8')
IJ.write_text(json.dumps(INFO, indent=1), encoding='utf-8')
print('durations', DURS)
