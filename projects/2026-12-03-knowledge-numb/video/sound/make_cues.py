"""numb: tools/fx_cues.py cues for this build; the episode's own "stamp" events sound like stickers (pop),
plus the reveal flash on "โดนกด" (15.24 s). Run from the repo root: python3 projects/<x>/video/sound/make_cues.py"""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / 'tools'))
import fx_cues
d = json.loads(re.search(r'const D=(\{.*?\}), DUR=', (HERE.parent / 'index.html').read_text()).group(1))
for e in d['events']:
    if e['do'] == 'stamp':
        e['do'] = 'sticker'
d['events'].append({'t': 15.24, 'do': 'punch', 'label': 'reveal flash'})
c = fx_cues.cues(d)
(HERE / 'cues-th.json').write_text(json.dumps(c, ensure_ascii=False, indent=1) + '\n')
print(len(c), 'cues')
