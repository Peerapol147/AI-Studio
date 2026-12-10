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
(tools/shot_times.py, refused if stale). Every shot needs a "beat" (hook ... loop). Camera (dev v3.7): every shot
moves at a speed set by its REAL length (camera() below: a short shot pushes faster, never a still frame > 0.5 s),
hook/twist ~1.3x stronger. Cuts (dev v3.7 #18, brainrot-v2 feel): the look's transition (look.py rotates it) plays
wherever the beat changes and inside hook/twist; every other cut is a HARD cut (was a 0.1 s crossfade); the loop shot
keeps a 0.1 s match into the hook plate. Zoom punch (v2): the picture punches in on highlighted *caption* words, at
most one per PUNCH_GAP s (episode.json "punch": "off" | ["caption text", ...] overrides). See docs/editing-v3.md.

episode.json:
{
  "title":  ["บรรทัด 1", "บรรทัด *2*"],      # hook question on screen = the spoken hook word for word; *x* = accent
  "kicker": "ถ้าเป็นคุณ: ..." | "71%" | null,  # opening pov: the POV line IN THAI (labels are Thai only); number: research number
  "caps":   ["ซับ", "*คำสำคัญ*", ...],         # 1-3 words per chunk, in speech order, found in words.json
  "plates": {"<shot id>": "assets/x.mp4" | "assets/x.jpg" | "graphic"},   # one per shot; graphic = empty slot #g-<id>
  "vo": "assets/vo-th.mp3"
}
Motion v3.8 (user 2026-11-30 "ใส่ Motion ให้หลากหลาย มีลูกเล่นเยอะๆ"; fx.js / fx.css are inlined): look.json "fx"
({text, hit, impact, cut, ramp, beat}, catalog looks.json "fx", tools/look.py pick rotates it) sets the kinetic captions
(word by word), the impact on *strong* words, the accent on every hard cut, the camera speed ramp and the beat pulse.
episode.json may add:
  "plates": {"<id>": {"src": "assets/x.jpg", "parallax": [x, y, r]}}      # still: 2.5D (subject layer vs background),
                                                                            # default for every still: [0.5, 0.45, 0.34]
            {"<id>": {"split": ["assets/a.mp4", "assets/b.jpg"], "labels": ["ก่อน", "หลัง"]}}   # split screen
  "fx": [{"at": "<caption text>" | seconds, "do": "focus", "x": .6, "y": .4, "r": 170, "dur": 1.4},
         {"at": ..., "do": "counter", "to": 33, "from": 0, "suffix": "°C", "label": "...", "dur": 2.2, "y": 0.2},
         {"at": ..., "do": "sticker", "icon": "flame" | "src": "assets/x.png", "x": .78, "y": .3, "label": "...", "dur": 1.6},
         {"at": ..., "do": "shake" | "glitch" | "punch"}]
  "beats": "assets/audio/beats.json" (default ../assets/audio/beats.json from tools/beats.py: beat pulse + music in-point)
Build prints "fx: N events / D s" and WARNs a shot > 2.5 s with no event, a still with no event, < 1 event per 2 s.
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
A = ap.parse_args()
AUD = A.audio.resolve()
ROOT = repo_root()
CAT = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())

if not A.look.exists():
    raise SystemExit(f'{A.look} missing: run python3 tools/look.py pick <project> --write (then tools/look.py check)')
LOOK = json.loads(A.look.read_text())
LOOK.setdefault('cover', 'stack')          # look.json written before the cover axis existed
for axis in ('palette', 'font', 'caption', 'opening', 'cover', 'transition'):
    if LOOK.get(axis) not in CAT[axis] or str(LOOK.get(axis)).startswith('_'):
        raise SystemExit(f'look.json {axis}={LOOK.get(axis)!r} not in templates/looks/looks.json')
PAL, FONT = CAT['palette'][LOOK['palette']], CAT['font'][LOOK['font']]
FX_SLOTS = ('text', 'hit', 'impact', 'cut', 'ramp', 'beat', 'sticker', 'camera', 'frame')
MIX_SLOTS = {'text': (2, 3), 'hit': (1, 2), 'sticker': (1, 3)}   # how many rotate inside ONE clip, drawn per episode


def fx_opts(slot):
    return [k for k in CAT.get('fx', {}).get(slot, {}) if not k.startswith('_')]


def fx_of(look):
    """look.json "fx" (tools/look.py pick) or, for an older look.json, one drawn from a hash of the look (still varies
    per episode). Every slot is checked against templates/looks/looks.json "fx"."""
    h = int(hashlib.sha256('|'.join(str(look.get(k)) for k in ('palette', 'font', 'caption', 'opening', 'cover',
                                                                 'transition', 'cover_text')).encode()).hexdigest(), 16)
    out = {}
    for i, slot in enumerate(FX_SLOTS):
        opts = fx_opts(slot)
        v = (look.get('fx') or {}).get(slot)
        if v is None:
            v = opts[(h >> (8 * i)) % len(opts)]
            if slot == 'cut':                       # 2-3 cut accents that alternate inside the clip
                v = [opts[(h >> (8 * i + k)) % len(opts)] for k in range(3)]
        vals = v if isinstance(v, list) else [v]
        bad = [x for x in vals if x not in opts]
        if bad or not vals:
            raise SystemExit(f'look.json fx.{slot}={v!r} not in templates/looks/looks.json fx.{slot} ({", ".join(opts)})')
        if slot in MIX_SLOTS:       # user 2026-11-30 "รวมโมชั่นหลายๆแบบในคลิปเดียว": the look's value first, then others
            if isinstance(v, list):                 # look.py pick writes the episode's own subset: use it as is
                out[slot] = list(dict.fromkeys(vals))
            else:                                   # how MANY rotate also differs per episode (review v3.8-B: all 3 every time)
                lo, hi = MIX_SLOTS[slot]
                n = lo + (h >> (3 * i + 40)) % (hi - lo + 1)
                vals = list(dict.fromkeys(vals + sorted(opts, key=lambda o: hashlib.sha256(f'{h}{slot}{o}'.encode()).hexdigest())))
                out[slot] = vals[:n]
        else:
            out[slot] = list(dict.fromkeys(vals)) if slot == 'cut' else v
    if look.get('caption') == 'box':                # typewriter reserves the whole word box before its letters (empty box)
        out['text'] = [x for x in out['text'] if x != 'typewriter'] or ['pop']
    if out['hit'][0] == out['text'][0]:             # a strong word must move differently from the others
        rest = [o for o in fx_opts('hit') if o != out['text'][0]]
        out['hit'] = list(dict.fromkeys([x for x in out['hit'] if x != out['text'][0]] + rest))[:max(1, len(out['hit']))]
    out['_seed'] = h % 9973                         # per-episode rhythm: where frames / stickers / camera cycle start
    return out


FX = fx_of(LOOK)
EP = json.loads(A.episode.read_text())
# thai-only planning room 2026-12-10 (wins over fx v3.8): zoom only on the first shot, hard cuts elsewhere, no beat
# pulse / cut accents / frames; episode.json "motion": {"camera": "static", "cutfx": "off", "beat": "off", "frame": "full"}
MOTION = EP.get('motion') or {}
if MOTION.get('frame'):
    FX['frame'] = MOTION['frame']
if MOTION.get('beat') == 'off':
    FX['beat'] = 'off'


def _plain(s):
    return re.sub(r"[\s*?!.,:;'\"“”‘’=\-–—()…/]+", '', (s or '').lower())


# frame-0 title = look.json cover_text (the feed's first frame, checked for repeats by tools/look.py). The covers that
# get UPLOADED are separate since 2026-11-26 (look.json "covers" A/B -> cover.html, tools/cover_check.py)
_ct = LOOK.get('cover_text')
_shown = ' '.join(EP.get('title', []))
if _ct and _plain(_ct) != _plain(_shown):
    raise SystemExit(f'look.json cover_text {_ct!r} != episode.json title {_shown!r} (cover_text = the frame-0 title): '
                     'make them the same text, then rerun tools/look.py check')
if not _ct:
    print('WARN look.json cover_text not set: write the frame-0 title there and run tools/look.py check', file=sys.stderr)


def norm(s):
    return re.sub(r"[\s*?!.,'’…:]", '', s.lower())


def finder():
    words = [w for w in json.loads((AUD / 'words.json').read_text())['words'] if w.get('type', 'word') == 'word']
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
    s = json.loads(f.read_text())
    proj = AUD.parents[1]
    for name, want in (s.get('inputs') or {}).items():
        p = proj / name
        if (hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None) != want:
            raise SystemExit(f'{f} is stale: {name} changed after shot_times ran. Rerun python3 tools/shot_times.py {proj} th')
    return s


TL = load_shots()
DUR = round(math.floor(TL['duration'] * 30) / 30, 3)
SHOTS = TL['shots']
for s in SHOTS:
    if s.get('beat') not in BEATS:
        raise SystemExit(f'shot {s["id"]}: beat {s.get("beat")!r} missing/unknown in shots.json (one of {", ".join(BEATS)})')
if SHOTS[0]['beat'] != 'hook' or SHOTS[-1]['beat'] not in ('loop', 'cta'):
    raise SystemExit('first shot must be beat "hook" and the last beat "loop" (tools/pacing.py explains why)')
# thai-only (planning room 2026-12-10): ranking ends on a cta shot that replays the hook plate itself (no loop beat)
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


def tokens(c):
    """'ทุกครั้งที่*ขนลุก*' -> ['ทุกครั้งที่', '*ขนลุก*']: words split at spaces and at *highlight* edges (Thai has no
    spaces), so the captions can come in word by word (dev v3.8 kinetic type)."""
    out = []
    for n, part in enumerate(c.split()):
        out += [(x, n > 0 and k == 0) for k, x in enumerate(y for y in re.split(r'(\*[^*]+\*)', part) if y)]
    return out or [(c, False)]


CAP_TOK, capt = [], []
for c, m in zip(CAPS, CAPS_MATCH):
    if m != c:                                  # "shown|heard": one token timed with the heard spelling
        CAP_TOK.append([(c, find(m), False)])
    else:
        CAP_TOK.append([(tk, find(tk.replace('*', '')), sp) for tk, sp in tokens(c)])
    capt.append(CAP_TOK[-1][0][1])
if capt and capt[0] <= 0.1:                      # thai-only: the first caption is on screen from frame 0
    capt[0] = 0.0; CAP_TOK[0][0] = (CAP_TOK[0][0][0], 0.0, CAP_TOK[0][0][2])
HOOK_END = next((s['start'] for s in SHOTS if s['beat'] != 'hook'), DUR)
hook_plate = PLATES[SHOTS[0]['id']]
hook_ms = SHOTS[0].get('media_start') or 0.0
XF = 0.12


def camera(d, beat, i):
    """Ken Burns of one shot from its real length d (s), brainrot-v2 feel (every shot moves: push + tilt + drift).
    push grows with length but slower than the length, so a short cut moves faster (1 s: 10 %/s, 2 s: 6.5 %/s,
    4 s+: 17 % = 4.3 %/s and less) and a 24 px pan (up/down, alternating) rides on every shot; it starts at 2.2x its mean speed on the cut (the punch) and keeps >= 40 % of the
    mean speed to the next cut (the old smootherstep stood still for the first and last ~10 % of every hold shot), and
    the drift never stops. hook/twist get 1.3x push (scale capped at 1.22) and a wider drift. k0 >= 1.04/1.06 keeps
    the plate edge out of frame under the tilt + drift."""
    fast = beat in FAST
    push = min(0.17, max(0.10, 0.07 + 0.03 * d)) * (1.3 if fast else 1.0)
    k0 = 1.06 if fast else 1.04
    rot = (0.8 if fast else 0.6) * (1 if i % 2 else -1)
    return {'k0': k0, 'k1': round(min(1.22, k0 + push), 4), 'r0': rot, 'r1': -rot, 'dr': 14 if fast else 10,
            'pan': 24 if i % 2 else -24, 'mode': cam_mode(i, beat) if 'FX' in globals() else 'push'}


CAM_CYCLE = {'push': ('push', 'push', 'pull', 'push'), 'pan': ('panL', 'push', 'panR', 'rise'),
             'mixed': ('push', 'panR', 'pull', 'rise', 'panL')}


def cam_mode(i, beat):
    """Camera move of shot i (dev v3.8 variety: not every shot is the same push). hook / loop always push (frame-0 seam)."""
    if beat in ('hook', 'loop'):
        return 'push'
    cyc = CAM_CYCLE[FX['camera']]
    return cyc[(i + FX['_seed']) % len(cyc)]       # the cycle starts at a different move per episode


FRAME_MAX, FRAME_GAP = 3, 3


def frame_plan():
    """Shot ids that sit in a frame (card / polaroid / tv): <= FRAME_MAX a clip, >= FRAME_GAP shots apart, never the same
    picture twice in a frame, positions drawn per episode (review v3.8-B: every 3rd shot = 6 polaroids, 3 of one skin)."""
    if FX['frame'] == 'full':
        return set()
    cands = []
    for i, s in enumerate(SHOTS):
        pl = plate_of(PLATES[s['id']]) if s['beat'] != 'loop' else None
        if not pl or pl['split'] or pl['src'] == 'graphic' or s['beat'] in ('hook', 'loop', 'cta'):
            continue
        cands.append((hashlib.sha256(f"{FX['_seed']}|{s['id']}".encode()).hexdigest(), i, s['id'], pl['src']))
    chosen, srcs = [], set()
    for _, i, sid, src in sorted(cands):
        if len(chosen) >= FRAME_MAX:
            break
        if src in srcs or any(abs(i - j) < FRAME_GAP for j, _ in chosen):
            continue
        chosen.append((i, sid)); srcs.add(src)
    return {sid for _, sid in chosen}


def framed(i, s, kind):
    return kind in ('video', 'still') and s['id'] in FRAMED


def cut_kind(i, s, prev):
    """How shot i enters: none (first), match (loop seam), episode.json "enter" (the director's choice by meaning),
    the rotation (beat change / hook / twist), a zoom on every 3rd cut inside a beat (explain is not hard cuts only),
    else a hard cut."""
    if i == 0:
        return 'none'
    if s['beat'] == 'loop' and s['id'] not in ENTER:
        return 'match'
    return KINDS[s['id']]


ZOOM_GAP, ENTER_GAP = 3.0, 2      # review round 4: no automatic zoom < 3 s from another zoom or < 2 shots from an enter


def plan_kinds():
    """Entrance of every shot. Director's enter first; automatic choices (rotation at beat changes, a zoom on every
    3rd cut inside a beat) then drop a zoom that lands < ZOOM_GAP s after another zoom or < ENTER_GAP shots from a
    shot the director set (16.6-19.6 s of demo had 3 zooms: one chosen, two automatic)."""
    ids = [x['id'] for x in SHOTS]
    for sid, k in ENTER.items():
        if sid not in ids:
            raise SystemExit(f'episode.json enter: no shot {sid!r} in shots.json (typo? shots: {", ".join(ids)})')
        if sid in (ids[0], ids[-1]):
            print(f'WARN episode.json enter {sid}: the first (hook) and loop shots keep their own entrance; ignored',
                  file=sys.stderr)
    kinds, auto = {}, {}
    for i, s in enumerate(SHOTS):
        prev = SHOTS[i - 1] if i else None
        if i == 0:
            kinds[s['id']] = 'none'
        elif s['beat'] == 'loop' and s['id'] not in ENTER:
            kinds[s['id']] = 'match'
        elif s['id'] in ENTER:
            kinds[s['id']] = ENTER[s['id']]
        elif s['beat'] in FAST or s['beat'] != prev['beat']:
            kinds[s['id']] = TRANS_CYCLE[i % len(TRANS_CYCLE)]; auto[s['id']] = 'rot'
        elif (i + FX['_seed']) % 3 == 0:
            kinds[s['id']] = 'zoom'; auto[s['id']] = 'beat'
        else:
            kinds[s['id']] = 'cut'
    enter_idx = [ids.index(k) for k in ENTER if k in ids[1:-1]]
    last_zoom = -99.0
    for i, s in enumerate(SHOTS):
        sid = s['id']
        if kinds[sid] != 'zoom':
            continue
        near_enter = sid in auto and any(0 < abs(i - j) < ENTER_GAP for j in enter_idx)
        later_chosen = [x['start'] for x in SHOTS[i + 1:] if kinds[x['id']] == 'zoom' and x['id'] not in auto
                        and x['start'] - s['start'] < ZOOM_GAP]
        if sid in auto and (near_enter or s['start'] - last_zoom < ZOOM_GAP or later_chosen):
            alt = [k for k in TRANS_CYCLE if k != 'zoom'] or ['cut']           # alternate, not the same fallback each time
            kinds[sid] = alt[i % len(alt)] if auto[sid] == 'rot' else 'cut'
            continue
        last_zoom = s['start']
    return kinds


# v3.8: the look's transition + zoom + another, rotated over the clip's beat changes (user 2026-12-01: "ใส่ transition
# ในบางจังหวะที่เหมาะสม เช่น ซูม" -> zoom is in every clip)
_tr = [k for k in CAT['transition'] if not k.startswith('_') and k not in (LOOK['transition'], 'match', 'zoom')]
TRANS_CYCLE = [LOOK['transition']] + (['zoom'] if LOOK['transition'] != 'zoom' else []) + \
    sorted(_tr, key=lambda k: hashlib.sha256(f"{LOOK.get('cover_text')}|{k}".encode()).hexdigest())[:1 if LOOK['transition'] != 'zoom' else 2]
TRANS_OK = [k for k in CAT['transition'] if not k.startswith('_')] + ['cut']
ENTER = EP.get('enter') or {}
KINDS = None                      # filled by plan_kinds() once SHOTS / FX are known (below)
for _sid, _k in ENTER.items():
    if _k not in TRANS_OK:
        raise SystemExit(f'episode.json enter {_sid}: {_k!r} not one of {", ".join(TRANS_OK)} (zoom = in/closer, whip = '
                         'another place/time, flash = the reveal, wipe/iris/slide = a new section, cut = hard cut)')


PUNCH_GAP = 1.2    # dev v3.8: impacts (punch / shake / glitch, mixed) on strong words, denser than v3.7 (1.5 s, 8)
PUNCH_AFTER_CUT = 0.3
PUNCH_MAX = 12     # review v3.7 Y5: a punch right on a cut/transition stacks two hits; skip it


def punches(caps, times, dur, hook_end, cuts=()):
    """Zoom-punch times: highlighted captions after the hook, >= PUNCH_GAP s apart, not in the last 0.5 s (loop seam),
    not within PUNCH_AFTER_CUT s after a shot enters (cut or the look's transition)."""
    want = EP.get('punch', 'auto')
    if want == 'off':
        return []
    if isinstance(want, list):
        pick = [t for c, t in zip(caps, times) if c in want or c.replace('*', '') in want]
    else:
        pick = [t for c, t in zip(caps, times) if '*' in c and t >= hook_end]
    out = []
    for t in pick:
        if any(0 <= t - c < PUNCH_AFTER_CUT for c in cuts):
            continue
        if t < dur - 0.5 and (not out or t - out[-1] >= PUNCH_GAP):
            out.append(t)
    if len(out) > PUNCH_MAX and not isinstance(want, list):   # spread over the clip, <= PUNCH_MAX
        out = [out[round(k * (len(out) - 1) / (PUNCH_MAX - 1))] for k in range(PUNCH_MAX)]
    return out


def punch_feel():
    """Punch strength (scale kick) and decay per look, so every episode does not punch the same (review v3.7 ⚪)."""
    h = int(hashlib.sha256('|'.join(str(LOOK[k]) for k in ('palette', 'font', 'caption', 'opening', 'cover', 'transition'))
                           .encode()).hexdigest(), 16)
    return {'amp': round(0.06 + 0.04 * (h % 101) / 100, 3), 'decay': round(6 + 3 * (h // 101 % 101) / 100, 2)}


def impact_kinds(times, fx):
    """Impact per strong word: the look's impact on 2 of 3, another kind on the third, so one clip mixes them."""
    kinds = ['punch', 'shake', 'glitch']
    alt = [k for k in kinds if k != fx['impact']]
    return [{'t': t, 'kind': fx['impact'] if i % 3 != 2 else alt[(i // 3) % len(alt)]} for i, t in enumerate(times)]


EVENT_DO = {'focus': 1.4, 'counter': 2.2, 'sticker': 1.6, 'shake': 0.5, 'glitch': 0.2, 'punch': 0.8}


def events(ep_fx, caps_tok, dur, icons_have):
    """episode.json "fx" -> [{"t", "do", "dur", ...}] with "at" = caption text (found in speech order) or seconds."""
    out, k0 = [], 0
    flat = [(_plain(tk), wt, ci) for ci, toks in enumerate(caps_tok) for tk, wt, _ in toks]
    chunks = [(_plain(''.join(tk for tk, _, _ in toks)), toks[0][1], ci) for ci, toks in enumerate(caps_tok)]
    for e in ep_fx or []:
        do = e.get('do')
        if do not in EVENT_DO:
            raise SystemExit(f'episode.json fx {e!r}: "do" must be one of {", ".join(EVENT_DO)}')
        at = e.get('at')
        if isinstance(at, (int, float)):
            t = float(at)
        else:
            want = _plain(at)
            hit = next(((wt, ci) for pl, wt, ci in chunks if ci >= k0 and want and pl == want), None) or \
                next(((wt, ci) for pl, wt, ci in flat if ci >= k0 and want and pl == want), None) or \
                next(((wt, ci) for pl, wt, ci in chunks if ci >= k0 and want and want in pl), None)
            if hit is None:
                raise SystemExit(f'episode.json fx at {at!r}: no caption (or caption word) with that text after caption '
                                 f'{k0} (write it as in "caps", in speech order)')
            t, k0 = hit[0], hit[1]
        if not 0 <= t < dur:
            raise SystemExit(f'episode.json fx at {at!r} = {t} s is outside the clip')
        ev = {**e, 't': round(t + float(e.get('delay', 0)), 3), 'dur': float(e.get('dur', EVENT_DO[do]))}
        ev.pop('at', None)
        if do == 'sticker':
            if not (e.get('icon') or e.get('src')):
                raise SystemExit(f'sticker {e!r}: needs "icon" (lucide name in assets/vendor/lucide) or "src" (photo cut-out)')
            if e.get('icon') and e['icon'] not in icons_have:
                icons_have.append(e['icon'])
        if do == 'counter' and not isinstance(e.get('to'), (int, float)):
            raise SystemExit(f'counter {e!r}: needs a number "to" (from research.md, Thai units: °C, บาท, กม.)')
        if do == 'counter' and isinstance(e['to'], int) and 1800 <= e['to'] <= 2100:
            if e.get('from', 0) != e['to']:      # no "from" counts up from 0 in fx.js: a year would roll 0 -> 1807 -> 2020
                print(f'WARN counter to {e["to"]} looks like a year: it lands without rolling through years that never '
                      'happened (review v3.8-B: 2005 -> 2017 -> 2020)', file=sys.stderr)
            ev['from'] = e['to']; ev['group'] = False
        out.append(ev)
    return sorted(out, key=lambda x: x['t'])


def cut_accents(sc, fx):
    """Accent on every hard cut, alternating the look's cut kinds (kick / blur / glitch / whip)."""
    out, n = [], 0
    for s in sc[1:]:
        if s['k'] == 'cut':
            out.append({'t': s['a'], 'kind': fx['cut'][n % len(fx['cut'])]})
            n += 1
    return out


def load_beats(dur):
    """assets/audio/beats.json (tools/beats.py) -> beat times on the clip clock, or None. Only used when it belongs to
    the look's music_file (a stale beats.json of another track would pulse off the beat)."""
    f = pathlib.Path(EP['beats']) if EP.get('beats') else AUD / 'beats.json'
    if not f.is_absolute():
        f = (HERE / f) if EP.get('beats') else f
    if not f.exists():
        return None
    b = json.loads(f.read_text())
    mf = LOOK.get('music_file')
    if mf and b.get('file') and pathlib.Path(b['file']).name != pathlib.Path(mf).name:
        print(f'WARN {f.name} is for {b["file"]}, not music_file {mf}: rerun tools/beats.py (no beat sync)', file=sys.stderr)
        return None
    ms = float(b.get('music_start', 0))
    beats = [round(t - ms, 3) for t in b.get('beats', []) if 0 <= t - ms < dur]
    down = [round(t - ms, 3) for t in b.get('downbeats', []) if 0 <= t - ms < dur]
    return {'start': ms, 'beats': beats, 'down': down or beats[::4], 'bpm': b.get('bpm')}


def density(sc, evs, impacts, dur):
    """WARN where the picture has nothing happening besides the camera (user 2026-11-30 "คลิปโคตรกาก": half the
    desert clip was one diagram)."""
    warns = []
    times = [e['t'] for e in evs] + [i['t'] for i in impacts]
    for s in sc:
        inside = [t for t in times if s['a'] <= t < s['b']]
        if s['b'] - s['a'] > 2.5 and not inside and s['beat'] != 'loop':
            warns.append(f'shot {s["id"]} is {s["b"] - s["a"]:.1f} s with no fx event (focus/counter/sticker/impact): '
                         'add one in episode.json "fx" or a *strong* caption word')
        if s['kind'] == 'still' and not inside and s['beat'] not in ('hook', 'loop'):
            warns.append(f'shot {s["id"]} is a still with no fx event: a still needs parallax/Ken Burns + a trick '
                         '(episode.json "fx": focus / sticker / counter)')
    rate = len(times) / max(1.0, dur)
    if rate < 0.5:
        warns.append(f'{len(times)} fx events in {dur:.1f} s ({rate:.2f}/s): want >= 1 every 2 s')
    return warns, rate


def is_video(p):
    return isinstance(p, str) and p.lower().endswith(('.mp4', '.webm', '.mov'))


PLX_DEFAULT = [0.5, 0.45, 0.34]


def plate_of(v):
    """episode.json plate -> {"src": str|None, "split": [..]|None, "labels": [..], "parallax": [x, y, r]|None}."""
    if isinstance(v, str):
        v = {'src': v}
    if not isinstance(v, dict) or not (v.get('src') or v.get('split')):
        raise SystemExit(f'plate {v!r}: write "assets/x.mp4|jpg", "graphic", {{"src": .., "parallax": [x, y, r]}} or '
                         '{"split": [a, b], "labels": [..]}')
    if v.get('split') is not None and (not isinstance(v['split'], list) or len(v['split']) != 2):
        raise SystemExit(f'split plate {v!r}: needs exactly 2 sources')
    src = v.get('src')
    still = isinstance(src, str) and src != 'graphic' and not is_video(src)
    plx = v.get('parallax', PLX_DEFAULT if still else None)
    if plx in (False, 'off'):
        plx = None
    if plx is not None and (len(plx) != 3 or not all(isinstance(x, (int, float)) for x in plx)):
        raise SystemExit(f'parallax {plx!r}: [x, y, r] as fractions of the frame (subject centre and radius)')
    return {'src': src, 'split': v.get('split'), 'labels': v.get('labels') or [], 'parallax': plx}


def media(src, mid, a, end, ms, track, cls='vid'):
    if is_video(src):
        return (f'<video id="{mid}" class="clip {cls}" data-start="{a}" data-duration="{round(end - a, 3)}" '
                f'data-media-start="{ms}" data-track-index="{track}" muted playsinline src="{html.escape(src)}"></video>')
    return f'<img class="{cls}" src="{html.escape(src)}" alt=""/>'


def scenes():
    out, sc = [], []
    for i, s in enumerate(SHOTS):
        sid, a = s['id'], s['start']
        b = DUR if i == len(SHOTS) - 1 else SHOTS[i + 1]['start']
        loop = s['beat'] == 'loop'
        own = loop and sid in PLATES        # thai-proud: the loop shot may name its own plate (director: cta flag, media_start)
        pl = plate_of(PLATES[sid] if (own or not loop) else hook_plate)
        plate = pl['src']
        end = min(DUR, b + XF)
        inner, kind = '', 'video'
        if pl['split']:
            kind = 'split'
            halves = []
            for k, src in enumerate(pl['split']):
                if src == 'graphic':
                    raise SystemExit(f'split plate of {sid}: a half cannot be "graphic"')
                m = media(src, f'v-{sid}-{k}', a, end, s.get('media_start') or 0, 3 + (i + k) % 2, 'vid half-m')
                lab = pl['labels'][k] if k < len(pl['labels']) else ''
                lab = f'<div class="half-lab lab">{html.escape(lab)}</div>' if lab else ''
                halves.append(f'<div class="half h{k}" id="half-{sid}-{k}">{m}{lab}</div>')
            inner = ''.join(halves) + '<div class="half-div"></div>'
        elif plate == 'graphic':
            kind = 'graphic'
            inner = f'<div class="gslot" id="g-{sid}"></div>'
        elif is_video(plate):
            ms = round(hook_ms - (DUR - a), 3) if (loop and not own) else (s.get('media_start') or 0)
            if ms < 0:
                raise SystemExit(f'loop shot is {DUR - a:.2f} s but the hook media_start is {hook_ms}: pick a later hook '
                                 f'in-point (media_start >= loop length) so the last frame = frame 0')
            inner = media(plate, f'v-{sid}', a, end, ms, 1 + i % 2)
        else:
            kind = 'still'
            px = pl['parallax']
            if px:
                x, y, r = px
                mask = (f'radial-gradient(ellipse {round(r * 1080)}px {round(r * 1.25 * 1080)}px at {round(x * 100, 1)}% '
                        f'{round(y * 100, 1)}%,#000 55%,transparent 100%)')
                inner = (f'<div class="plx"><img class="vid plx-bg" id="pb-{sid}" src="{html.escape(plate)}" alt=""/>'
                         f'<img class="vid plx-fg" id="pf-{sid}" src="{html.escape(plate)}" alt="" '
                         f'style="-webkit-mask-image:{mask};mask-image:{mask};transform-origin:{round(x * 100, 1)}% '
                         f'{round(y * 100, 1)}%"/></div>')
            else:
                inner = f'<img class="vid" src="{html.escape(plate)}" alt=""/>'
        fr = framed(i, s, kind)
        if fr:
            inner = f'<div class="frm frm-{FX["frame"]}">{inner}</div>'
        out.append(f'  <div class="sc{" framed" if fr else ""}" id="sh-{sid}"><div class="kb" id="kb-{sid}">{inner}</div><div class="vig"></div></div>')
        sc.append({'id': sid, 'a': a, 'b': b, 'beat': s['beat'], 'still': loop or i == 0, 'cam': camera(b - a, s['beat'], i),
                   'k': cut_kind(i, s, SHOTS[i - 1] if i else None), 'kind': kind,
                   'plx': bool(kind == 'still' and pl['parallax']), 'split': kind == 'split', 'framed': fr})
    return '\n'.join(out), sc


def caps():
    out = []
    for i, txt in enumerate(CAPS):
        s = capt[i]
        e = capt[i + 1] if i + 1 < len(capt) else DUR
        d = round(e - s, 3)
        if d < 0.4:
            raise SystemExit(f'caption {txt!r} is on screen {d} s (< 0.4 s): merge it with the next chunk')
        lines = txt.split('/')
        n = max(len(re.sub(r'[ัิ-ฺ็-๎*\s]', '', ln)) for ln in lines)
        size = 96 if n <= 9 else (88 if n <= 11 else 80)
        if n > 14 or len(lines) > 2:
            print(f'WARN caption {txt!r}: {len(lines)} lines, longest {n} letters (planning room: <= 14 a line, <= 2 lines)')
        words = []
        for k, (tk, wt, space) in enumerate(CAP_TOK[i]):
            hit = tk.startswith('*') and tk.endswith('*') and len(tk) > 2 and tk.count('*') == 2
            w = html.escape(tk.strip('*') if hit else tk)
            w = w.replace('/', '\x00')       # thai-only: phrase captions on <= 2 lines (<br/> after the em markup)
            if not hit and '*' in tk:          # "shown|heard" chunk is one token: keep its highlight (demo v3.8 bug)
                w = re.sub(r'\*(.+?)\*', r'<em>\1</em>', w)
            sp = ' ' if space else ''
            w = w.replace('\x00', '<br/>')
            words.append(f'{sp}<i class="w{" hit" if hit else ""}" data-t="{round(wt, 3)}">{"<em>" + w + "</em>" if hit else w}</i>')
        out.append(f'  <div id="c{i}" class="clip cap" data-start="{s}" data-duration="{d}" data-track-index="20">'
                   f'<span style="font-size:{size}px">{"".join(words)}</span></div>')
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
BAND = {'pov': 540, 'number': 570}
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
        rows.append(f'<div class="kick pov lab acc">{html.escape(kick or "ถ้าเป็นคุณ:")}</div>')
    if LOOK['opening'] == 'number':
        if not kick:
            raise SystemExit('opening "number" needs episode.json kicker = the number (from research.md)')
        num = NUM_SIZE(len(lines))
        rows.append(f'<div class="kick num" style="font-size:{num}px">{html.escape(kick)}</div>')
    sizes = [min(big, int(title_room(ln) / max(0.5, line_ems(ln)))) for ln in lines]
    # keep the whole title inside the Y 240-700 band (style.md): taller Thai line-height (1.42) needs a height cap
    tilt = LOOK['cover'] == 'tilt' and LOOK['opening'] != 'midstory'   # tight 1.26 line (no plates), see index.html.tpl
    per = (1.26 if tilt else 1.42) + (0.16 if LOOK['opening'] == 'midstory' else 0)
    gap = {'tilt': 30}.get(LOOK['cover'], 14)
    kick_h = {'pov': 104, 'number': NUM_SIZE(len(lines)) + 12}.get(LOOK['opening'], 0)
    fixed = gap * (len(rows) + len(lines) - 1) + kick_h + (74 if LOOK['cover'] == 'card' else 0)
    room = BAND.get(LOOK['opening'], TITLE_BAND) - fixed
    # a line with a highlight plate grows: the plate is an inline-block 1.12 em + .38 em top + .24 em bottom padding
    # tilt: the highlighted word is an underline (1.12 em + 4 px + 16 px border), ~24 px below the 1.26 line
    pers = [max(per, 1.74 + (0.16 if LOOK['opening'] == 'midstory' else 0)) if '*' in ln and not tilt else per for ln in lines]
    room -= 24 * sum('*' in ln for ln in lines) if tilt else 0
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
    for n in ICONS_USED:
        f = luc / f'{n}.svg'
        if not f.exists():
            raise SystemExit(f'missing icon {f}')
        inner = re.sub(r'\s+', ' ', re.search(r'>\s*(.*)</svg>', f.read_text(), re.S).group(1).strip())
        out.append(f'<symbol id="ic-{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
                   f'stroke-linecap="round" stroke-linejoin="round">{inner}</symbol>')
    return '\n'.join(out)


KINDS = plan_kinds()
FRAMED = frame_plan()
SCENES, SC = scenes()
ICONS_USED = list(EP.get('icons', []))
EVENTS = events(EP.get('fx'), CAP_TOK, DUR, ICONS_USED)
PUNCH_T = punches(CAPS, capt, DUR, HOOK_END, [s['a'] for s in SC[1:]])
IMPACTS = impact_kinds(PUNCH_T, FX)
CUTFX = [] if MOTION.get('cutfx') == 'off' else cut_accents(SC, FX)
BEATS = load_beats(DUR)
DENS_WARN, DENS_RATE = density(SC, EVENTS, IMPACTS, DUR)
for w in DENS_WARN:
    print('WARN', w, file=sys.stderr)
VARS = {'--bg': PAL['bg'], '--bg2': PAL['bg2'], '--ink': PAL['ink'], '--text': PAL['text'], '--accent': PAL['accent'],
        '--accent2': PAL['accent2'], '--panel': PAL['panel'], '--paneltext': PAL['panel_text'], '--font': f"'{FONT['family']}'",
        '--tw': str(FONT['title_weight']), '--cw': str(FONT['cap_weight'])}
music = LOOK.get('music_file')
MUSIC = (f'<audio id="music" class="clip" data-start="0" data-duration="{DUR}" data-track-index="31" data-volume="0.1" '
         + (f'data-media-start="{round(BEATS["start"], 3)}" ' if BEATS else '') +
         f'src="assets/{html.escape(pathlib.Path(music).name)}"></audio>') if music else '<!-- no music_file in look.json yet -->'


def cap_styles():
    """Word motion per caption chunk: rotates with the shot it sits in (fx.text[0..2], fx.hit[0..1])."""
    if EP.get('cap_motion'):
        return [EP['cap_motion']] * len(capt)
    out = []
    for t in capt:
        k = max([j for j, s in enumerate(SC) if s['a'] <= t + 1e-6] or [0])
        out.append([FX['text'][k % len(FX['text'])], FX['hit'][k % len(FX['hit'])]])
    return out


DATA = {'dur': DUR, 'capt': capt, 'sc': SC, 'hookEnd': HOOK_END, 'capStyle': cap_styles(),
        'punch': sorted([i['t'] for i in IMPACTS if i['kind'] == 'punch'] + [e['t'] for e in EVENTS if e['do'] == 'punch']),
        'impacts': IMPACTS, 'punchFeel': punch_feel(), 'fx': FX, 'events': EVENTS, 'cutfx': CUTFX,
        'beats': BEATS, 'camStatic': MOTION.get('camera') == 'static', 'titleBack': MOTION.get('title_back', True), 'look': {k: LOOK[k] for k in ('palette', 'font', 'caption', 'opening', 'cover', 'transition')}}


STK_SPOTS = [(0.76, 0.27), (0.24, 0.28), (0.78, 0.45), (0.22, 0.44)]   # clear of title (hook) and caption band (Y 55-73 %)
_FACES = {}


def faces_at(t):
    """Face boxes (x0, y0, x1, y1 in 1080x1920 px) in the plate on screen at clip time t, from the plate file itself
    (camera push <= 1.22x ignored; boxes grown 15 % for it). [] when OpenCV is missing, the shot is a graphic / split, or
    the file cannot be read. Planning room 2026-12-01: the "พิมพ์มาเลย" sticker sat on the girl's face (demo r3 26.5 s)."""
    try:
        import cv2
        cv2.CascadeClassifier
    except (ImportError, AttributeError):
        if not _FACES.get('_warned'):
            _FACES['_warned'] = True
            print('WARN no OpenCV 4 (pip install "opencv-python-headless<5"): stickers are NOT checked against faces; '
                  'look at every sticker frame yourself', file=sys.stderr)
        return []
    s = next((s for s in reversed(SC) if s['a'] <= t), SC[0])
    shot = next(x for x in SHOTS if x['id'] == s['id'])
    pl = plate_of(hook_plate if s['beat'] == 'loop' else PLATES[s['id']])
    src = pl['src']
    if not src or src == 'graphic' or pl['split']:
        return []
    f = HERE / src
    if not f.exists():
        return []
    ms = (shot.get('media_start') or 0) + (t - s['a'])
    key = (str(f), round(ms, 1))
    if key not in _FACES:
        if is_video(src):
            cap = cv2.VideoCapture(str(f)); cap.set(cv2.CAP_PROP_POS_MSEC, ms * 1000); ok, img = cap.read(); cap.release()
        else:
            img = cv2.imread(str(f)); ok = img is not None
        boxes = []
        if ok:
            img = cv2.resize(img, (1080, 1920)) if img.shape[:2] != (1920, 1080) else img
            g = cv2.equalizeHist(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
            for name in ('haarcascade_frontalface_default.xml', 'haarcascade_profileface.xml'):
                det = cv2.CascadeClassifier(cv2.data.haarcascades + name)
                # strict (10 neighbours): a sweater / phone read as a face at 6 (demo r3 cta plate)
                for (x, y, w, h) in det.detectMultiScale(g, 1.1, 10, minSize=(140, 140)):
                    gx, gy = 0.15 * w, 0.15 * h
                    boxes.append((x - gx, y - gy, x + w + gx, y + h + gy))
        _FACES[key] = boxes
    return _FACES[key]


def stk_box(x, y):
    """Screen box of a sticker centred at (x, y) px: badge ~260 px + label below."""
    return (x - 150, y - 150, x + 150, y + 210)


def hits_face(box, faces):
    return any(not (box[2] < f[0] or box[0] > f[2] or box[3] < f[1] or box[1] > f[3]) for f in faces)


LAB_PX, LAB_PAD = 58, 64           # label font size / box padding (fx.css .lab)


def lab_width(text):
    return line_ems(text) * LAB_PX + LAB_PAD


def check_labels():
    """One label system (review round 4, user: "ฟอนต์บางช็อตไม่เข้า"): every on-screen label is Thai (no "Cell" /
    "POV:"), says something the caption on screen at the same time does not, and fits the frame. ERROR (build stops)."""
    errs = []
    abbr = [a for a in (CAT.get('label_abbr') or {}).get('ok', []) if a != '°F']

    def latin(x):
        """English left after removing the whitelisted abbreviations (looks.json label_abbr), or °F (never allowed)."""
        x = x or ''
        if re.search(r'°\s*F|ฟาเรนไฮต์', x):
            return '°F'
        for a in sorted(abbr, key=len, reverse=True):
            x = re.sub(rf'(?<![A-Za-z]){re.escape(a)}(?![A-Za-z])', '', x)
        m = re.search(r'[A-Za-z]+', x)
        return m.group(0) if m else None
    caps_at = lambda a, b: [c for c, t0, t1 in zip(CAPS, capt, capt[1:] + [DUR]) if t0 < b and t1 > a]

    def dup(lab, caps):
        pl = _plain(lab)
        for c in caps:
            pc = _plain(c)
            if len(pl) >= 3 and (pl in pc or (len(pc) >= 3 and pc in pl)):
                return c
        return None
    kick = EP.get('kicker')
    if LOOK['opening'] == 'pov' and kick and latin(kick):
        errs.append(f'kicker {kick!r}: write it in Thai (labels are Thai only, e.g. "ถ้าเป็นคุณ: ...")')
    for e in EVENTS:
        for part in ('prefix', 'suffix'):
            if e.get(part) and latin(e[part]):
                errs.append(f'{e["do"]} {part} {e[part]!r} at {e["t"]:.2f} s: Thai units (°C, กม., กก., %, เท่า ...), not '
                            f'{latin(e[part])!r}')
        lab = e.get('label')
        if not lab:
            continue
        if latin(lab):
            errs.append(f'{e["do"]} label {lab!r} at {e["t"]:.2f} s: Thai only ({latin(lab)!r}; abbreviations allowed: '
                        'templates/looks/looks.json label_abbr)')
        c = dup(lab, caps_at(e['t'] - 0.3, e['t'] + e['dur']))
        if c:
            errs.append(f'{e["do"]} label {lab!r} at {e["t"]:.2f} s repeats the caption {c!r}: say something the caption '
                        'does not (or drop the label, icon only)')
        if lab_width(lab) > 1000:
            errs.append(f'{e["do"]} label {lab!r} is ~{lab_width(lab):.0f} px wide (> 1000): shorten it')
    for s in SC:
        pl = plate_of(hook_plate if s['beat'] == 'loop' else PLATES[s['id']])
        for lab in pl['labels']:
            if latin(lab):
                errs.append(f'split label {lab!r} ({s["id"]}): Thai only')
            if lab_width(lab) > 860:
                errs.append(f'split label {lab!r} ({s["id"]}) is ~{lab_width(lab):.0f} px wide (> 860): shorten it')
            c = dup(lab, caps_at(s['a'], s['b']))
            if c:
                errs.append(f'split label {lab!r} ({s["id"]}) repeats the caption {c!r}: say something the caption does not')
    if errs:
        raise SystemExit('labels:\n  ' + '\n  '.join(errs))


def fx_html():
    """Overlay layer above the picture, below title/captions: focus dim + ring, counters, stickers, glitch bars."""
    out = ['<div id="fxl" data-layout-allow-overflow data-layout-allow-overlap>',
           '<div id="gbars"><i></i><i></i><i></i></div>', '<div id="edge"></div>']
    n_stk = 0
    for i, e in enumerate(EVENTS):
        if e['do'] == 'focus':
            x, y, r = float(e.get('x', 0.5)) * 1080, float(e.get('y', 0.4)) * 1920, float(e.get('r', 170))
            out.append(f'<div class="fdim" id="fx{i}" style="background:radial-gradient(circle at {x:.0f}px {y:.0f}px,'
                       f'rgba(0,0,0,0) {r * 1.05:.0f}px,rgba(0,0,0,.58) {r * 1.9:.0f}px)"></div>')
            out.append(f'<svg class="fring" id="fr{i}" width="1080" height="1920" viewBox="0 0 1080 1920">'
                       f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" pathLength="100"/></svg>')
        elif e['do'] == 'counter':
            y = float(e.get('y', 0.2)) * 1920
            lab = f'<div class="ctr-lab lab">{html.escape(e["label"])}</div>' if e.get('label') else ''
            out.append(f'<div class="ctr" id="fx{i}" style="top:{y:.0f}px"><div class="ctr-num"><b id="cn{i}">'
                       f'{html.escape(str(e.get("from", 0)))}</b><small>{html.escape(e.get("suffix", ""))}</small></div>{lab}</div>')
        elif e['do'] == 'sticker':
            sx, sy = STK_SPOTS[(n_stk + FX['_seed']) % len(STK_SPOTS)]   # not always top-right (review v3.8-B)
            x, y = float(e.get('x', sx)) * 1080, float(e.get('y', sy)) * 1920
            fc = faces_at(e['t'] + 0.3)
            if fc and hits_face(stk_box(x, y), fc):
                if 'x' in e or 'y' in e:
                    print(f'WARN sticker {e.get("icon") or e.get("src")} at {e["t"]:.2f} s covers a face: move its x/y', file=sys.stderr)
                else:                                   # a default spot: take the next spot that keeps the face clear
                    for k in range(1, len(STK_SPOTS) + 1):
                        cx, cy = STK_SPOTS[(n_stk + FX['_seed'] + k) % len(STK_SPOTS)]
                        if not hits_face(stk_box(cx * 1080, cy * 1920), fc):
                            x, y = cx * 1080, cy * 1920
                            print(f'sticker at {e["t"]:.2f} s moved off a face to ({cx}, {cy})')
                            break
                    else:
                        print(f'WARN sticker at {e["t"]:.2f} s: every spot covers a face, give it x/y', file=sys.stderr)
            if e.get('icon'):
                body = f'<div class="stk-badge"><svg viewBox="0 0 24 24"><use href="#ic-{html.escape(e["icon"])}"/></svg></div>'
            else:
                body = f'<div class="stk-photo"><img src="{html.escape(e["src"])}" alt=""/></div>'
            lab = f'<div class="stk-lab lab">{html.escape(e["label"])}</div>' if e.get('label') else ''
            half = max(150, lab_width(e['label']) / 2) if e.get('label') else 150    # badge or label, whichever is wider
            x = min(max(x, 30 + half), 1050 - half)                                  # inside the frame (demo 14.0 s overflow)
            sty = e.get('style') or FX['sticker'][n_stk % len(FX['sticker'])]     # shapes rotate inside the clip
            n_stk += 1
            out.append(f'<div class="stk sty-{sty}" id="fx{i}" style="left:{x:.0f}px;top:{y:.0f}px">{body}{lab}</div>')
    out.append('</div>')
    return '\n'.join(out)


def asset(name):
    """fx.js / fx.css from this folder, else from templates/brainrot-v3 (projects copied before v3.8)."""
    for d in (HERE, ROOT / 'templates' / 'brainrot-v3'):
        if (d / name).exists():
            return (d / name).read_text()
    raise SystemExit(f'{name} missing (templates/brainrot-v3/{name})')


check_labels()
rep = {'%%DUR%%': str(DUR), '%%FXHTML%%': fx_html(), '%%FXCSS%%': asset('fx.css'), '%%FXJS%%': asset('fx.js'), '%%VARS%%': ';'.join(f'{k}:{v}' for k, v in VARS.items()),
       '%%SCENES%%': SCENES, '%%CAPS%%': caps(), '%%TITLE%%': title(), '%%ICONS%%': icons(),
       '%%CAPSTYLE%%': 'cap-' + LOOK['caption'], '%%OPENING%%': f"op-{LOOK['opening']} cv-{LOOK['cover']}",
       '%%VO%%': html.escape(EP.get('vo', 'assets/vo-th.mp3')), '%%MUSIC%%': MUSIC,
       '%%DATA%%': json.dumps(DATA, ensure_ascii=False), '%%LOOKNAME%%': html.escape(
           f"{LOOK['palette']} / {LOOK['font']} / {LOOK['caption']} / {LOOK['opening']} / {LOOK['cover']} / {LOOK['transition']}")}
page = (HERE / 'index.html.tpl').read_text()
for k, v in rep.items():
    page = page.replace(k, v)
left = re.findall(r'%%\w+%%', page)
if left:
    raise SystemExit(f'unfilled placeholders {left}')
A.out.write_text(page)
if __name__ == '__main__':
    print('dur', DUR, 'shots', len(SHOTS), 'captions', len(CAPS), 'look', rep['%%LOOKNAME%%'])
    print('transitions: ' + ' '.join(f"{s['id']}={s['k']}" for s in SC[1:] if s['k'] != 'cut'))
    print(f"fx: {len(EVENTS)} events + {len(IMPACTS)} impacts + {len(CUTFX)} cut accents / {DUR} s "
          f"({DENS_RATE:.2f} events/s); text={FX['text']} hit={FX['hit']} impact={FX['impact']} cut={'/'.join(FX['cut'])} "
          f"ramp={FX['ramp']} beat={FX['beat']} sticker={FX['sticker']} camera={FX['camera']} frame={FX['frame']}" + (f" beats={len(BEATS['beats'])} @ {BEATS['bpm']} BPM" if BEATS else ' (no beats.json)'))
