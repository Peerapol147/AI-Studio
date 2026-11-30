#!/usr/bin/env python3
"""Sound cues from the motion of a brainrot-v3 build (dev v3.8): every trick gets its sound, at the frame it happens.

  python3 tools/fx_cues.py <project>/video/index.html [--out <project>/video/sound/cues-th.json]

Reads the DATA block build_index.py wrote (shots, fx events, impacts, cut accents) and writes tools/sound_pass_vo.py
cues: the look's transition = soft whoosh, a glitch cut / glitch event = glitch, a sticker / counter = pop, focus =
tick, shake / punch impacts = impact (quiet, under the voice). Hard cuts without an accent get nothing (a whoosh on
every cut is noise). Levels are quiet on purpose (user 2026-11-26 "เพลงก็ดังเกิน"); edit the file after if needed.
"""
import argparse, json, pathlib, re, sys

GAIN = {'movement': -24, 'appear': -18, 'hover_or_small_ui': -20, 'reveal': -16, 'error_or_tech': -22}


def cues(data):
    out = []
    add = lambda t, typ, desc: out.append({'t': round(t, 3), 'type': typ, 'desc': desc, 'gain': GAIN[typ]})
    for s in data['sc'][1:]:
        if s['k'] not in ('cut', 'none', 'match'):
            add(s['a'], 'movement', f'{s["k"]} into {s["id"]}')
    for c in data.get('cutfx', []):
        if c['kind'] in ('whip', 'glitch'):
            add(c['t'], 'movement' if c['kind'] == 'whip' else 'error_or_tech', f'cut accent {c["kind"]}')
    for e in data.get('events', []):
        typ = {'sticker': 'appear', 'counter': 'appear', 'focus': 'hover_or_small_ui', 'shake': 'reveal',
               'punch': 'reveal', 'glitch': 'error_or_tech'}[e['do']]
        add(e['t'], typ, f'{e["do"]} {e.get("label") or e.get("icon") or ""}'.strip())
    for m in data.get('impacts', []):
        add(m['t'], 'error_or_tech' if m['kind'] == 'glitch' else 'reveal', f'impact {m["kind"]}')
    out.sort(key=lambda c: c['t'])
    keep = []
    for c in out:                                  # one sound at a time: drop a cue < 0.15 s after the previous
        if keep and c['t'] - keep[-1]['t'] < 0.15:
            continue
        keep.append(c)
    return keep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('index', type=pathlib.Path)
    ap.add_argument('--out', type=pathlib.Path)
    a = ap.parse_args(argv)
    m = re.search(r'const D=(\{.*?\}), DUR=', a.index.read_text())
    if not m:
        raise SystemExit(f'{a.index}: no DATA block (build it with templates/brainrot-v3/build_index.py)')
    c = cues(json.loads(m.group(1)))
    out = a.out or a.index.parent / 'sound' / 'cues-th.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(c, ensure_ascii=False, indent=1) + '\n')
    print(f'{len(c)} cues -> {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
