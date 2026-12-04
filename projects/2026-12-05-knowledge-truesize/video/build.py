#!/usr/bin/env python3
"""ซีรีส์ "เทียบให้เห็น": episode.json + template.html -> index.html (ข้อความทุกชิ้นเขียนเป็นแท็ก HTML จริง แก้ใน Studio ได้)
ใช้: python3 build.py   (ในโฟลเดอร์ video/)
episode.json: เวลาเป็นเลขจังหวะเพลง (beats จาก ../assets/audio/beats.json, เริ่มที่ music_start)
ในข้อความ: *คำ* = เหลือง (คำเด่น 1 คำ/แคปชัน), #คำ# = ป้ายชมพู
"""
import html, json, pathlib, re

here = pathlib.Path(__file__).resolve().parent
ep = json.loads((here / 'episode.json').read_text())
bj = json.loads((here.parent / 'assets/audio/beats.json').read_text())
ms = bj['music_start']
beats = [round(b - ms, 3) for b in bj['beats'] if b >= ms - 0.02]
beats[0] = max(0.0, beats[0])
beats[0] = 0.0
B = lambda i: beats[i]
dur = round(B(ep['end_beat']), 3)


def rich(s):
    s = html.escape(s)
    s = re.sub(r'\*(.+?)\*', r'<span class="y">\1</span>', s)
    s = re.sub(r'#(.+?)#', r'<span class="p">\1</span>', s)
    return s


def clip(i, b, cls, inner, track, pop=True, extra=''):
    t0, t1 = B(b[0]), B(b[1])
    return (f'  <div id="{i}" class="clip {cls}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" '
            f'data-track-index="{track}" data-pop="{1 if pop else 0}"{extra}>{inner}</div>')


out = []
for n, c in enumerate(ep['captions']):
    lines = ''.join(f'<span class="ln{" sm" if len(re.sub(r"[*#]", "", l)) > 12 else ""}">{rich(l)}</span>' for l in c['lines'])
    out.append(clip(f'c{n}', c['b'], 'cap', f'<span class="pop">{lines}</span>', 2, c.get('pop', True)))
    if c.get('stamp'):
        sb = [c['b'][0], c['b'][1]]
        t0 = B(sb[0]) + 0.12
        t1 = B(sb[1])
        out.append(f'  <div id="s{n}" class="clip stamp" data-start="{round(t0, 3)}" data-duration="{round(t1 - t0, 3)}" '
                   f'data-track-index="3" data-pop="1"><span class="rot"><span class="pop">{html.escape(c["stamp"])}</span></span></div>')
area = ep['areas_km2']
panels = ep.get('panels', [])
for n, P in enumerate(panels):
    vals = [area[r['code']] for r in P['rows']]
    mx = max(vals)
    inner = ''
    for r, v in zip(P['rows'], vals):
        w = max(6, round(840 * v / mx))
        inner += (f'<div class="row {r["c"]}"><span class="nm">{html.escape(r["name"])}</span>'
                  f'<span class="v">{v:,} <small>ตร.กม.</small></span></div><div class="bar {r["c"]}" style="width:{w}px"></div>')
    if P.get('note'):
        inner += f'<div class="pnote">{html.escape(P["note"])}</div>'
    out.append(clip(f'p{n}', P['b'], 'panel', inner, 4, False, f' data-grow="{0 if P["b"][0] == 0 else 1}"'))
    if P.get('ratio'):
        out.append(clip(f'r{n}', P['ratio']['b'], 'ratio', f'<span class="fade"{" id=\"rcount\"" if P["ratio"].get("count") else ""}>{html.escape(P["ratio"]["text"])}</span>', 5, False, ' data-fade="1"'))
if panels:
    ep['chips'] = []
    ep['chips_hidden'] = []
hide = sorted(ep.get('chips_hidden', []))
spans_th, cur = [], 0
for h in hide:
    if h[0] > cur:
        spans_th.append((cur, h[0]))
    cur = h[1]
spans_th.append((cur, ep['end_beat']))
for n, (a, b2) in enumerate(spans_th if not panels else []):
    out.append(clip(f'band{n}', [a, b2], 'band', '', 15, False))
    out.append(clip(f'kth{n}', [a, b2], 'chips', f'<div class="chip th"><i></i>{html.escape(ep["home_name"])} <b>{area[ep["home"]]:,} ตร.กม.</b></div>', 4, False))
for n, k in enumerate(ep['chips']):
    out.append(clip(f'k{n}', k['b'], 'chips', f'<div class="chip tg"><i></i>{html.escape(k["text"])} '
                    f'<b>{area[k["code"]]:,} ตร.กม.</b></div>', 5 + n % 2, False))
    if k.get('note'):
        out.append(clip(f'kn{n}', k['b'], 'note', html.escape(k['note']), 7, False))
# source line: hidden while a note uses the same slot
notes = sorted([k['b'] for k in ep['chips'] if k.get('note')] + [t['b'] for t in ep.get('map_tags', []) if 'top' not in t] + ep.get('chips_hidden', []))
spans, cur = [], 0
for b in sorted(notes):
    if b[0] > cur:
        spans.append((cur, b[0]))
    cur = max(cur, b[1])
spans.append((cur, ep['end_beat']))
for n, (a, b) in enumerate(spans):
    out.append(clip(f'src{n}', [a, b], 'src', html.escape(ep['source_line']), 8, False))
for n, t in enumerate(ep.get('map_tags', [])):
    out.append(clip(f'tag{n}', t['b'], 'tag' + (' hi' if t.get('hi') else ''), f'<span>{html.escape(t["text"])}</span>', 10 + n % 2, False,
                    f' style="top:{t["top"]}px"' if 'top' in t else ''))
for n, L in enumerate(ep.get('map_labels', [])):
    out.append(clip(f'ml{n}', L['b'], 'mlabel', html.escape(L['text']), 12 + n, False))

cfg = dict(final_ratio=ep.get('final_ratio'), beats=beats, dur=dur, home=ep['home'], steps=ep['steps'], map_labels=ep.get('map_labels', []), areas_km2=area)
fill = [s for s in ep['steps'] if s['do'] == 'fill']
cs = B(fill[0]['fill'][0]) if fill else dur
tpl = (here / 'template.tpl.html').read_text()
page = (tpl.replace('__CLIPS__', '\n'.join(out)).replace('__CONFIG__', json.dumps(cfg, ensure_ascii=False))
        .replace('__DUR__', str(dur)).replace('__HOME_NAME__', html.escape(ep['home_name']))
        .replace('__COUNT_START__', str(cs)).replace('__COUNT_DUR__', str(round(B(fill[0]['fill'][1]) - cs, 3)) if fill else '0'))
(here / 'index.html').write_text(page)
(here / 'timing.json').write_text(json.dumps({'dur': dur, 'beats': beats[:ep['end_beat'] + 1],
                                              'sfx': [dict(s, t=B(s['b']), t_end=B(s['to']) if 'to' in s else None) for s in ep.get('sfx', [])]},
                                             ensure_ascii=False, indent=1))
print('index.html', dur, 's', len(out), 'clips')
