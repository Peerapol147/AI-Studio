#!/usr/bin/env python3
"""Brainrot v3: one composition whose LOOK comes from the project's look.json (editing v3).
Generates index.html from index.html.tpl + episode.json (this folder) + ../look.json + the real voice timing.

  python3 build_index.py [--audio DIR] [--look FILE] [--episode FILE] [--out FILE]
    --audio    words.json + shots-th.json (default ../assets/audio)
    --look     look.json (default ../look.json = projects/<x>/look.json, written by tools/look.py pick)
    --episode  episode.json (default ./episode.json)
    --out      default ./index.html

look.json picks palette / font / caption / opening / cover / transition from templates/looks/looks.json (music_mood and
voice are for the voice step; music_file becomes the music track). Shot times come from shots-th.json only
(tools/shot_times.py, refused if stale). Every shot needs a "beat" (hook ... loop): hook + twist shots get the
fast camera, the rest hold the picture (slow 8 % push + 1 deg drift, no cut); the look's transition plays wherever the
beat changes and inside hook/twist, other cuts inside one beat are a 0.1 s match. See docs/editing-v3.md.

episode.json:
{
  "title":  ["บรรทัด 1", "บรรทัด *2*"],      # hook question on screen = the spoken hook word for word; *x* = accent
  "kicker": "POV: ..." | "71%" | null,       # opening pov: the POV line; opening number: the big number (from research.md)
  "caps":   ["ซับ", "*คำสำคัญ*", ...],         # 1-3 words per chunk, in speech order, found in words.json
  "plates": {"<shot id>": "assets/x.mp4" | "assets/x.jpg" | "graphic"},   # one per shot; graphic = empty slot #g-<id>
  "vo": "assets/vo-th.mp3"
}
The loop shot plays the hook plate so the clip's LAST frame is the frame-0 picture (video: media_start is set so it
ends on the hook's media_start; still: the push runs backwards to the frame-0 scale).
Repo root (templates/looks, assets/vendor/lucide) is found by walking up; AI_STUDIO_ROOT overrides."""
import argparse, hashlib, html, json, math, os, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
BEATS = ('hook', 'setup', 'explain', 'reveal', 'twist', 'share', 'cta', 'loop')
FAST = ('hook', 'twist')


def repo_root():
    if os.environ.get('AI_STUDIO_ROOT'):
        return pathlib.Path(os.environ['AI_STUDIO_ROOT']).resolve()
    for d in [HERE, *HERE.parents]:
        if (d / 'templates' / 'looks' / 'looks.json').exists():
            return d
    raise SystemExit(f'repo root not found above {HERE} (no templates/looks/looks.json); set AI_STUDIO_ROOT')


ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
ap.add_argument('--audio', type=pathlib.Path, default=HERE.parent / 'assets' / 'audio')
ap.add_argument('--look', type=pathlib.Path, default=HERE.parent / 'look.json')
ap.add_argument('--episode', type=pathlib.Path, default=HERE / 'episode.json')
ap.add_argument('--out', type=pathlib.Path, default=HERE / 'index.html')
# episode edit (cat-meme-ranking): meme clips. plates "footage:M05" -> assets/M05.mp4 (real clip graded by prep_assets.py)
# auto = real clip if present else assets/_placeholder/M05.mp4 (+ WARN); real = refuse placeholders; placeholder = force them
ap.add_argument('--footage', choices=('auto', 'real', 'placeholder'), default=os.environ.get('FOOTAGE', 'auto'))
A = ap.parse_args()
AUD = A.audio.resolve()
ROOT = repo_root()
CAT = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text(encoding='utf-8'))

if not A.look.exists():
    raise SystemExit(f'{A.look} missing: run python3 tools/look.py pick <project> --write (then tools/look.py check)')
LOOK = json.loads(A.look.read_text(encoding='utf-8'))
LOOK.setdefault('cover', 'stack')          # look.json written before the cover axis existed
for axis in ('palette', 'font', 'caption', 'opening', 'cover', 'transition'):
    if LOOK.get(axis) not in CAT[axis] or str(LOOK.get(axis)).startswith('_'):
        raise SystemExit(f'look.json {axis}={LOOK.get(axis)!r} not in templates/looks/looks.json')
PAL, FONT = CAT['palette'][LOOK['palette']], CAT['font'][LOOK['font']]
EP = json.loads(A.episode.read_text(encoding='utf-8'))


def _plain(s):
    return re.sub(r"[\s*?!.,:;'\"“”‘’=\-–—()…]+", '', (s or '').lower())


# frame 0 = the cover: the on-screen title must be the cover_text that tools/look.py checked for repeats
_ct = LOOK.get('cover_text')
_shown = ' '.join(EP.get('title', []))
if _ct and _plain(_ct) != _plain(_shown):
    raise SystemExit(f'look.json cover_text {_ct!r} != episode.json title {_shown!r} (frame 0 = cover): '
                     'make them the same text, then rerun tools/look.py check')
if not _ct:
    print('WARN look.json cover_text not set: write the frame-0 title there and run tools/look.py check', file=sys.stderr)


def norm(s):
    return re.sub(r"[\s*?!.,'’…:]", '', s.lower())


def finder():
    words = [w for w in json.loads((AUD / 'words.json').read_text(encoding='utf-8'))['words'] if w.get('type', 'word') == 'word']
    ch = [(c, w['start']) for w in words for c in norm(w['text'])]
    flat = ''.join(c for c, _ in ch)
    pos = 0

    def find(phrase):
        nonlocal pos
        p = norm(phrase)
        i = flat.find(p, pos)
        if i < 0:
            raise SystemExit(f'caption {phrase!r} not found in words.json after char {pos} (write it as the voice says it, or "shown|as transcribed" when words.json spells it differently)')
        pos = i + len(p)
        return round(ch[i][1], 3)
    return find


def load_shots():
    f = AUD / 'shots-th.json'
    if not f.exists():
        raise SystemExit(f'{f} missing: run python3 tools/shot_times.py <project> th (it deletes the file when it fails)')
    s = json.loads(f.read_text(encoding='utf-8'))
    proj = AUD.parents[1]
    for name, want in (s.get('inputs') or {}).items():
        p = proj / name
        # git autocrlf on Windows turns the json into CRLF: hash the LF form (= what shot_times.py hashed)
        if (hashlib.sha256(p.read_bytes().replace(b'\r\n', b'\n')).hexdigest() if p.exists() else None) != want:
            raise SystemExit(f'{f} is stale: {name} changed after shot_times ran. Rerun python3 tools/shot_times.py {proj} th')
    return s


TL = load_shots()
DUR = round(math.floor(TL['duration'] * 30) / 30, 3)
SHOTS = TL['shots']
for s in SHOTS:
    if s.get('beat') not in BEATS:
        raise SystemExit(f'shot {s["id"]}: beat {s.get("beat")!r} missing/unknown in shots.json (one of {", ".join(BEATS)})')
if SHOTS[0]['beat'] != 'hook' or SHOTS[-1]['beat'] != 'loop':
    raise SystemExit('first shot must be beat "hook" and the last beat "loop" (tools/pacing.py explains why)')
PLATES = EP['plates']
missing = [s['id'] for s in SHOTS if s['id'] not in PLATES]
if missing:
    raise SystemExit(f'episode.json plates has no entry for: {", ".join(missing)}')

find = finder()
CAPS = EP['caps']
# caption "shown|heard": show the script spelling, find its time with the words.json spelling
# (stomach-growl: scribe wrote "Borborygmus" for บอร์บอริกมัส and "คร่ำคร่าก" for โครกคราก)
for c in CAPS:
    if '|' in c and (c.count('|') > 1 or not c.partition('|')[0].strip() or not c.partition('|')[2].strip()):
        raise SystemExit(f'caption {c!r}: write exactly "shown|as transcribed" (one |, text on both sides)')
CAPS_MATCH = [c.partition('|')[2] or c for c in CAPS]
CAPS = [c.partition('|')[0] for c in CAPS]
capt = [find(c) for c in CAPS_MATCH]
HOOK_END = next((s['start'] for s in SHOTS if s['beat'] != 'hook'), DUR)
hook_plate = PLATES[SHOTS[0]['id']]
hook_ms = SHOTS[0].get('media_start') or 0.0
XF = 0.12


USED_PH = []
FIT = []


KEYED = EP.get('keyed', {})          # {"M04": "alpha" | "flat"}: green-screen clips keyed by prep_assets.py


def footage(fid):
    real, ph = f'assets/{fid}.mp4', f'assets/_placeholder/{fid}.mp4'
    if fid in KEYED:   # never the green original: VP9-alpha webm over the card's palette gradient, or the flat composite
        ext = {'alpha': '.webm', 'flat': '.flat.mp4'}.get(KEYED[fid])
        if not ext:
            raise SystemExit(f'episode.json keyed.{fid} = {KEYED[fid]!r}: use "alpha" or "flat"')
        real, ph = f'assets/{fid}{ext}', f'assets/_placeholder/{fid}{ext}'
        if A.footage != 'placeholder' and not (HERE / real).exists() and (HERE.parent / 'assets' / 'footage' / f'{fid}.mp4').exists():
            raise SystemExit(f'STOP: {real} missing but ../assets/footage/{fid}.mp4 exists: the chroma key has not run or '
                             f'failed. Run python prep_assets.py (tune with --key-test); the green-screen clip is never used as is')
    if A.footage != 'placeholder' and (HERE / real).exists():
        return real
    if A.footage == 'real':
        raise SystemExit(f'--footage real: {real} missing (put the clip at ../assets/footage/{fid}.mp4, run python prep_assets.py)')
    if not (HERE / ph).exists():
        raise SystemExit(f'{real} and {ph} both missing: run python prep_assets.py')
    if fid not in USED_PH:
        USED_PH.append(fid)
    return ph


# ---- per-clip framing (render round 2 on the user's PC): episode.json "footage_frame"
#   zoom_cap [[short_side_px, max_zoom], ...]: a source whose short side (assets/footage_info.json from prep_assets.py,
#     after the black-bar crop) is <= px never zooms past max_zoom inside the card (M03 320x240 broke into blocks at 1.6x);
#     its repeats (alt) play the reversed copy (M0x.rev.mp4) with another object-position instead of a tighter crop
#   "M05": {"pos": "35% 50%", "zoom": 1.2, "origin": "18% 50%", "alt_origin": "18% 40%"}: object-position of the <video>,
#     extra card zoom and its origin (M05: the dark curtain on the right of the real set)
FR = EP.get('footage_frame', {})
_ij = HERE / 'assets' / 'footage_info.json'
INFO = json.loads(_ij.read_text(encoding='utf-8')) if _ij.exists() else {}
LOWRES_POS = ['0% 50%', '100% 50%']
ALTN = {}      # alt1 / alt2 crop position of a low-res clip (cover leaves side room)


def src_info(src):
    if src not in INFO:
        import subprocess
        try:
            r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                '-of', 'csv=p=0', str(HERE / src)], capture_output=True, text=True, check=True)
            w, h = map(int, r.stdout.strip().split(',')[:2])
            INFO[src] = {'w': w, 'h': h}
        except Exception as e:
            raise SystemExit(f'cannot read the size of {src} ({e}): run python prep_assets.py (writes assets/footage_info.json)')
    return INFO[src]


def zoom_cap(src):
    i = src_info(src)
    side = min(i['w'], i['h'])
    caps = sorted(FR.get('zoom_cap', []))
    return next((z for px, z in caps if side <= px), None)


SHOTS_SRC = {x['id']: x for x in json.loads((AUD.parents[1] / 'shots.json').read_text(encoding='utf-8'))['shots']}


def media_start(s):
    # shots-th.json media_start (shot_times from footage.json) wins; until footage.json exists use the director's hint;
    # None = carry on from where the previous shot of the same clip stopped (fit_media)
    if s.get('media_start') is not None:
        return s['media_start']
    return SHOTS_SRC.get(s['id'], {}).get('media_start_hint')


# ---- short clips (episode edit, review round 3): real meme clips are 5-7 s but one meme can hold the card for ~12 s
# (Keyboard Cat r3+r3a+r3b+r3c). Every footage shot is fitted to the clip's real length (assets/durations.json from
# prep_assets.py ffprobe, else ffprobe here) so the picture never runs past the file end (= a frozen last frame):
#   fits             -> play as is (shots of one clip continue where the previous one stopped)
#   short by <= 25 % -> gentle slow-down (data-playback-rate 0.75-1)
#   shorter          -> play to the end, then restart from 0 as a new segment (hard cut inside the card) with ANOTHER
#                       crop (alt) so the repeat reads as a new angle; repeats of earlier-used footage also get an alt crop
MIN_RATE, TAIL = 0.75, 0.05
_DURS = {}
_dj = HERE / 'assets' / 'durations.json'
if _dj.exists():
    _DURS = json.loads(_dj.read_text(encoding='utf-8'))


def clip_len(src):
    if src not in _DURS:
        import subprocess
        try:
            r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                str(HERE / src)], capture_output=True, text=True, check=True)
            _DURS[src] = round(float(r.stdout.strip()), 3)
        except Exception as e:
            raise SystemExit(f'cannot read the length of {src} ({e}): run python prep_assets.py (writes assets/durations.json)')
    return _DURS[src]


CURSOR, USED = {}, {}


def fit_media(fid, src, a, end, ms):
    """-> [(t0, t1, media_start, rate, alt)] covering [a, end) without running past the clip end."""
    L, D = end - a, clip_len(src) - TAIL
    if D < 1.0:
        raise SystemExit(f'{src} is only {D + TAIL:.2f} s: too short for a shot')
    if ms is None:
        ms = CURSOR.get(fid, 0.0)
        if ms + min(L, D) * 0.7 > D:      # not enough left: wrap to the start
            ms = 0.0
    ms = min(ms, max(0.0, D - 0.5))
    avail = D - ms
    if L <= avail:
        segs = [[a, end, ms, 1.0]]
    elif avail >= MIN_RATE * L:
        segs = [[a, end, ms, round(avail / L, 3)]]
    else:
        segs, t, m = [], a, ms
        while t < end - 1e-6:
            piece = min(end - t, D - m)
            segs.append([t, t + piece, m, 1.0])
            t, m = t + piece, 0.0
        if len(segs) > 1 and segs[-1][1] - segs[-1][0] < 0.5:   # tiny tail: slow the previous piece instead
            tail = segs.pop()
            prev = segs[-1]
            prev[3] = round((D - prev[2]) / (prev[1] - prev[0] + tail[1] - tail[0]), 3)
            prev[1] = tail[1]
            if prev[3] < 0.6:
                raise SystemExit(f'{fid}: cannot fit {L:.2f} s into {D:.2f} s without a held frame')
    out = []
    for t0, t1, m0, r in segs:
        m1 = m0 + (t1 - t0) * r
        rep = sum(1 for u0, u1 in USED.get(fid, []) if m0 < u1 - 0.3 and m1 > u0 + 0.3)
        USED.setdefault(fid, []).append((m0, m1))
        out.append((round(t0, 3), round(t1, 3), round(m0, 3), r, 1 + (rep - 1) % 2 if rep else (1 if out else 0)))
        CURSOR[fid] = m1
    return out


def vtag(vid, src, a, end, ms, cls, track, rate=1.0, pos=None):
    pr = f' data-playback-rate="{rate}"' if rate != 1.0 else ''
    st = f' style="object-position:{pos}"' if pos else ''
    return (f'<video id="{vid}" class="clip {cls}" data-start="{a}" data-duration="{round(end - a, 3)}" '
            f'data-media-start="{ms}"{pr} data-track-index="{track}"{st} muted playsinline src="{html.escape(src)}"></video>')


def slot_html(sid, a, end, i):
    f = HERE / 'gfx' / f'{sid}.html'
    if not f.exists():
        return ''
    body = f.read_text(encoding='utf-8')
    loop = sid == SHOTS[-1]['id']
    # {{V:M01:ms}} = a meme clip inside a graphic (collage); ms = in-point at the hook. The loop copy ends on the hook in-point
    def v(m):
        fid, ms = m.group(1), float(m.group(2))
        if loop:
            ms = round(ms - (DUR - a), 3)
            if ms < 0:
                raise SystemExit(f'gfx/{sid}.html {fid}: hook in-point {m.group(2)} < loop length {DUR - a:.2f}')
        return vtag(f'v-{sid}-{fid}', footage(fid), a, end, ms, 'mv', 3 + i % 2, pos=FR.get(fid, {}).get('pos'))
    return re.sub(r'\{\{V:(M0\d):([\d.]+)\}\}', v, body)


def is_video(p):
    return p.lower().endswith(('.mp4', '.webm', '.mov'))


def scenes():
    out, sc = [], []
    for i, s in enumerate(SHOTS):
        sid, a = s['id'], s['start']
        b = DUR if i == len(SHOTS) - 1 else SHOTS[i + 1]['start']
        plate = hook_plate if s['beat'] == 'loop' else PLATES[sid]
        loop = s['beat'] == 'loop'
        inner = ''
        card = plate.startswith('footage:')
        seg, frame = [], {}
        if card:
            fid = plate.split(':', 1)[1]
            plate = footage(fid)
        if plate == 'graphic':
            inner = f'<div class="gslot" id="g-{sid}">{slot_html(sid, a, min(DUR, b + XF), i)}</div>'
        elif card:
            end = min(DUR, b + XF)
            parts = fit_media(fid, plate, a, end, media_start(s))
            zcap, rev = zoom_cap(plate), src_info(plate).get('rev')
            fr = FR.get(fid, {})
            vids = ''
            for k, (t0, t1, m0, r, alt) in enumerate(parts):
                src, ms0, pos = plate, m0, fr.get('pos')
                if alt and zcap:      # low-res repeat: reversed copy + another side of the frame, no extra zoom
                    pos = LOWRES_POS[ALTN.get(fid, 0) % 2]       # each repeat shows the other side of the frame
                    ALTN[fid] = ALTN.get(fid, 0) + 1
                    if rev:
                        src, ms0 = rev, round(max(0.0, clip_len(plate) - (m0 + (t1 - t0) * r)), 3)
                vids += vtag('v-' + sid + (f'-{k + 1}' if k else ''), src, t0, min(DUR, t1 + (XF if k < len(parts) - 1 else 0)),
                             ms0, 'mv', 1 + i % 2 + 2 * (k % 2), r, pos)
            seg = [[t0, alt] for t0, _, _, _, alt in parts]
            FIT.append(f'{sid}:{fid} ' + ' + '.join(f'{m0:.2f}-{m0 + (t1 - t0) * r:.2f}s' + (f' x{r}' if r != 1 else '') +
                                                   (f' alt{alt}' if alt else '') + (' rev' if alt and zcap and rev else '')
                                                   for t0, t1, m0, r, alt in parts) + (f' zmax{zcap}' if zcap else ''))
            frame = {'zmax': zcap, 'fz': fr.get('zoom'), 'fo': fr.get('origin'), 'fao': fr.get('alt_origin'), 'low': bool(zcap)}
            inner = f'<div class="mcard" id="cd-{sid}"><div class="mz" id="mz-{sid}">{vids}</div></div>'

        elif is_video(plate):
            ms = round(hook_ms - (DUR - a), 3) if loop else (s.get('media_start') or 0)
            if ms < 0:
                raise SystemExit(f'loop shot is {DUR - a:.2f} s but the hook media_start is {hook_ms}: pick a later hook '
                                 f'in-point (media_start >= loop length) so the last frame = frame 0')
            end = min(DUR, b + XF)
            inner = (f'<video id="v-{sid}" class="clip vid" data-start="{a}" data-duration="{round(end - a, 3)}" '
                     f'data-media-start="{ms}" data-track-index="{1 + i % 2}" muted playsinline src="{html.escape(plate)}"></video>')
        else:
            inner = f'<img class="vid" src="{html.escape(plate)}" alt=""/>'
        out.append(f'  <div class="sc" id="sh-{sid}"><div class="kb" id="kb-{sid}">{inner}</div><div class="vig"></div></div>')
        sc.append({'id': sid, 'a': a, 'b': b, 'beat': s['beat'], 'still': loop or i == 0, 'seg': seg, **{k: v for k, v in frame.items() if v},
                   'card': card or (plate == 'graphic' and i > 1 and not loop)})
    return '\n'.join(out), sc


def caps():
    out = []
    for i, txt in enumerate(CAPS):
        s = capt[i]
        e = capt[i + 1] if i + 1 < len(capt) else DUR
        d = round(e - s, 3)
        if d < 0.4:
            raise SystemExit(f'caption {txt!r} is on screen {d} s (< 0.4 s): merge it with the next chunk')
        n = len(re.sub(r'[ัิ-ฺ็-๎*\s]', '', txt))
        size = 96 if n <= 9 else (88 if n <= 11 else 80)
        if n > 12:
            print(f'WARN caption {txt!r} has {n} letters: style wants 1-3 words per beat, split it')
        body = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html.escape(txt))
        out.append(f'  <div id="c{i}" class="clip cap" data-start="{s}" data-duration="{d}" data-track-index="20">'
                   f'<span style="font-size:{size}px">{body}</span></div>')
    return '\n'.join(out)


# width of a title line in em of its font size (measured in Chromium at weight 900/700: Thai letters ~0.57-0.60 em
# for Kanit / Prompt / Noto Sans Thai / Sarabun, Latin capitals ~0.82): marks above/below the line take no width.
# The old rule 880/n*1.9 overflowed: "ทั้งที่เพิ่งกินข้าว?" (stomach-growl) ran past the card and past the 960 px title box.
def line_ems(ln):
    t = re.sub(r'\*', '', ln)
    w = 0.0
    for ch in t:
        if re.match(r'[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]', ch):
            continue                       # combining Thai vowel / tone mark
        if ch == ' ':
            w += 0.28
        elif 'A' <= ch <= 'Z' or ch in 'MW@%&':
            w += 0.84
        else:
            w += 0.62
    return w


TITLE_BAND = 450                           # title starts at Y 250, must end by ~Y 700 (style.md)
# pov / number put a kicker above the question: let those titles run lower (captions start at Y 1100);
# review v3.3: a 270 px number inside the 450 px band shrank the question to 10-59 px
BAND = {'pov': 500, 'number': 570}
NUM_SIZE = lambda n: 220 if n <= 1 else 170 if n == 2 else 140   # the big number above the question
MIN_TITLE = (72, 60)                       # px for <= 2 / 3+ lines; smaller is unreadable on a phone -> refuse, never shrink silently


def title_room(ln):
    """px a title line may use: 960 title box minus the stroke / card padding / plate padding of this look."""
    room = 960 - 30                        # 22 px text stroke + margin
    if LOOK['cover'] == 'card':
        room = 960 - 80 - 20               # card padding 40+40
    if LOOK['opening'] == 'midstory':
        room -= 52                         # accent plate padding 26+26
    if LOOK['cover'] == 'tilt':
        room -= 40                         # rotated lines
    room -= 34 * ln.count('*') // 2        # padding of each highlighted word on a plate
    return room


def title():
    lines = EP['title']
    big = 150 if LOOK['opening'] in ('question', 'pov') else 118
    rows = []
    kick = EP.get('kicker')
    if LOOK['opening'] == 'pov':
        rows.append(f'<div class="kick pov">{html.escape(kick or "POV:")}</div>')
    if LOOK['opening'] == 'number':
        if not kick:
            raise SystemExit('opening "number" needs episode.json kicker = the number (from research.md)')
        num = NUM_SIZE(len(lines))
        rows.append(f'<div class="kick num" style="font-size:{num}px">{html.escape(kick)}</div>')
    sizes = [min(big, int(title_room(ln) / max(0.5, line_ems(ln)))) for ln in lines]
    # keep the whole title inside the Y 240-700 band (style.md): taller Thai line-height (1.42) needs a height cap
    per = 1.42 + (0.16 if LOOK['opening'] == 'midstory' else 0)
    gap = {'tilt': 30}.get(LOOK['cover'], 14)
    kick_h = {'pov': 104, 'number': NUM_SIZE(len(lines)) + 12}.get(LOOK['opening'], 0)
    fixed = gap * (len(rows) + len(lines) - 1) + kick_h + (74 if LOOK['cover'] == 'card' else 0)
    room = BAND.get(LOOK['opening'], TITLE_BAND) - fixed
    # a line with a highlight plate grows: the plate is an inline-block 1.12 em + .38 em top + .24 em bottom padding
    pers = [max(per, 1.74 + (0.16 if LOOK['opening'] == 'midstory' else 0)) if '*' in ln else per for ln in lines]
    if sum(sz * pp for sz, pp in zip(sizes, pers)) > room:
        k = room / sum(sz * pp for sz, pp in zip(sizes, pers))
        sizes = [int(sz * k) for sz in sizes]
    floor = MIN_TITLE[0] if len(lines) <= 2 else MIN_TITLE[1]
    if min(sizes) < floor:
        raise SystemExit(f'title {lines!r} would be {min(sizes)} px with opening {LOOK["opening"]!r} / cover '
                         f'{LOOK["cover"]!r} (min {floor} px, unreadable on a phone): shorten the lines, use fewer '
                         'lines, or pick another opening/cover in look.json')
    for ln, size in zip(lines, sizes):
        body = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html.escape(ln))
        rows.append(f'<div class="tl" style="font-size:{size}px">{body}</div>')
    return '\n'.join(rows)


def icons():
    luc = ROOT / 'assets' / 'vendor' / 'lucide'
    out = []
    for n in EP.get('icons', []):
        f = luc / f'{n}.svg'
        if not f.exists():
            raise SystemExit(f'missing icon {f}')
        inner = re.sub(r'\s+', ' ', re.search(r'>\s*(.*)</svg>', f.read_text(encoding='utf-8'), re.S).group(1).strip())
        out.append(f'<symbol id="ic-{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
                   f'stroke-linecap="round" stroke-linejoin="round">{inner}</symbol>')
    return '\n'.join(out)


SCENES, SC = scenes()
VARS = {'--bg': PAL['bg'], '--bg2': PAL['bg2'], '--ink': PAL['ink'], '--text': PAL['text'], '--accent': PAL['accent'],
        '--accent2': PAL['accent2'], '--panel': PAL['panel'], '--paneltext': PAL['panel_text'], '--font': f"'{FONT['family']}'",
        '--tw': str(FONT['title_weight']), '--cw': str(FONT['cap_weight'])}
music = LOOK.get('music_file')
if music and not (HERE / 'assets' / pathlib.Path(music).name).exists():
    _src = HERE.parent / 'assets' / 'audio' / pathlib.Path(music).name
    raise SystemExit(f'STOP: music {music} missing (not in the repo: Mixkit licence forbids redistribution). Download it:\n'
                     f'  PowerShell: Invoke-WebRequest https://assets.mixkit.co/music/595/595.mp3 -OutFile {_src}\n'
                     f'then run python prep_assets.py again')
MUSIC = (f'<audio id="music" class="clip" data-start="0" data-duration="{DUR}" data-track-index="31" data-volume="0.1" '
         f'src="assets/{html.escape(pathlib.Path(music).name)}"></audio>') if music else '<!-- no music_file in look.json yet -->'
DATA = {'dur': DUR, 'capt': capt, 'sc': SC, 'hookEnd': HOOK_END, 'look': {k: LOOK[k] for k in
        ('palette', 'font', 'caption', 'opening', 'cover', 'transition')}}
rep = {'%%DUR%%': str(DUR), '%%VARS%%': ';'.join(f'{k}:{v}' for k, v in VARS.items()),
       '%%SCENES%%': SCENES, '%%CAPS%%': caps(), '%%TITLE%%': title(), '%%ICONS%%': icons(),
       '%%CAPSTYLE%%': 'cap-' + LOOK['caption'], '%%OPENING%%': f"op-{LOOK['opening']} cv-{LOOK['cover']}",
       '%%VO%%': html.escape(EP.get('vo', 'assets/vo-th.mp3')), '%%MUSIC%%': MUSIC,
       '%%DATA%%': json.dumps(DATA, ensure_ascii=False), '%%LOOKNAME%%': html.escape(
           f"{LOOK['palette']} / {LOOK['font']} / {LOOK['caption']} / {LOOK['opening']} / {LOOK['cover']} / {LOOK['transition']}")}
# episode edit (cat-meme-ranking, as never-colonized): graphics word times. episode.json "word_times" =
# [[key, "phrase|or shown|heard"], ...] in speech order -> const W in the page
_wf = finder()
rep['%%WORDS%%'] = json.dumps({k: _wf(ph.partition('|')[2] or ph) for k, ph in EP.get('word_times', [])})
page = (HERE / 'index.html.tpl').read_text(encoding='utf-8')
for k, v in rep.items():
    page = page.replace(k, v)
left = re.findall(r'%%\w+%%', page)
if left:
    raise SystemExit(f'unfilled placeholders {left}')
A.out.write_text(page, encoding='utf-8')
if __name__ == '__main__':
    if USED_PH:
        print(f'WARN PLACEHOLDER footage for {", ".join(USED_PH)} (assets/_placeholder/): NOT for upload. Put the real '
              'clips at ../assets/footage/<id>.mp4, run python prep_assets.py, then python3 build_index.py --footage real',
              file=sys.stderr)
    print('footage fit:', '; '.join(FIT))
    print('dur', DUR, 'shots', len(SHOTS), 'captions', len(CAPS), 'look', rep['%%LOOKNAME%%'])
