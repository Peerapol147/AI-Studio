#!/usr/bin/env python3
"""cat-meme-ranking: SFX cues from the same word times the graphics use (const W in index.html) -> sound/cues-th.json"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parents[1]
W = json.loads(re.search(r'const W=(\{.*?\});', (H / 'index.html').read_text(encoding='utf-8')).group(1))
C = []
add = lambda t, typ, d, f, g: C.append({'t': round(t, 3), 'type': typ, 'desc': d, 'sfx': f, 'gain': g})
add(W['rank'], 'appear', 'rank list slides in', 'kit/whoosh.ogg', -24)
for n in '54321':
    add(W['r' + n], 'reveal', f'rank sticker #{n} on "อันดับ"', 'kit/impact.ogg', -20 if n != '1' else -16)
    add(W['n' + n], 'appear', f'name #{n} fills its row', 'kit/pop.ogg', -22)
# badge pops: most on the spoken year; Keyboard Cat 1984/2007/2009 pop on "ถ่ายราว" / "อัปยูทูบ" / "แต่มาดังจริง" (index.html YR)
for k, y in (('y2020', '2020'), ('y2017', '2017'), ('y2022', '2022'), ('shoot', '1984'), ('up', '2007'), ('famous', '2009'), ('y2011', '2011')):
    add(W[k], 'hover_or_small_ui', f'year badge {y}', 'kit/tick.ogg', -20)
for w in ('w1', 'w2', 'w3', 'w4'):
    add(W[w], 'appear', 'made-up German word piece', 'pop/kenney-interface-pluck-001.ogg', -22)
add(W['notreal'], 'appear', 'hook tags pop', 'kit/pop.ogg', -24)
add(W['upl'], 'appear', '≠ pops', 'kit/click.ogg', -20)
add(W['cta'], 'appear', 'question card', 'kit/pop.ogg', -22)
C.sort(key=lambda c: c['t'])
(H / 'sound' / 'cues-th.json').write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding='utf-8')
print(len(C), 'cues')
