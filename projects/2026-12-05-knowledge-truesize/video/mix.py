#!/usr/bin/env python3
"""เสียงซีรีส์ "เทียบให้เห็น" (ไม่มีเสียงพูด): เพลง + sfx ตาม timing.json -> mux กับวิดีโอเงียบ
ใช้: python3 mix.py <silent.mp4> <out.mp4>
เป้า: -15 LUFS (ช่วง -14..-16), true peak <= -1.5 dBTP (วัดจาก MP4 จริงหลัง AAC)
"""
import json, math, pathlib, re, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
proj = here.parent
tm = json.loads((here / 'timing.json').read_text())
ep = json.loads((here / 'episode.json').read_text())
bj = json.loads((proj / 'assets/audio/beats.json').read_text())
dur = tm['dur']
SFX = proj / 'assets/sfx'
KIND = {  # file, gain dB, offset (s, negative = before the cue)
    'whoosh': ('fs-702773-swipe-wav.ogg', -9, None),     # peak at the middle of the move (set below)
    'lock': ('kenney-impact-impactsoft-heavy-000.ogg', -6, -0.01),
    'lock2': ('kenney-interface-drop-002.ogg', -10, 0.0),
    'cut': ('fs-786514-swoosh-v2.ogg', -8, -0.07),
    'stamp': ('fs-824189-pop-in-sfx.ogg', -7, 0.0),
    'tick': ('fs384187.ogg', -16, 0.0),
    'tick2': ('fs528561.ogg', -16, 0.0),
}
beats = tm['beats']
moves = [s for s in ep['steps'] if s['do'] == 'move']
cues = []
for c in tm['sfx']:
    t = c['t']
    if c['kind'] == 'whoosh':
        m = next((m for m in moves if m['b'][0] == c['b']), None)
        mid = (beats[m['b'][0]] + beats[m['b'][1]]) / 2 if m else t + 0.4
        cues.append(('whoosh', mid - 0.42))          # the swipe's loudest part is ~0.4 s in
    elif c['kind'] == 'lock':
        cues += [('lock', t - 0.01), ('lock2', t)]
    elif c['kind'] == 'tickrun':
        # one tick per counter step: cnt = 1 + (R-1)*ease3(u)
        R = ep['areas_km2']['RU'] / ep['areas_km2']['TH']
        t0, t1 = t, c['t_end']
        ease3 = lambda u: 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
        for n in range(2, int(R) + 1):
            target = (n - 1) / (R - 1); lo, hi = 0.0, 1.0
            for _ in range(40):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if ease3(mid) < target else (lo, mid)
            cues.append(('tick' if n % 2 else 'tick2', t0 + lo * (t1 - t0)))
    else:
        f, g, off = KIND[c['kind']]
        cues.append((c['kind'], t + (off or 0)))
cues = [(k, max(0.0, round(t, 3))) for k, t in cues]
json.dump(cues, open(here / 'sfx_cues.json', 'w'), indent=0)

silent, out = sys.argv[1], sys.argv[2]
music_gain = float(sys.argv[3]) if len(sys.argv) > 3 else -3.0
ms = bj['music_start']
inputs = ['-i', silent, '-ss', f'{ms:.3f}', '-t', f'{dur + 0.5:.3f}', '-i', str(proj / 'assets/audio/music.mp3')]
fc = [f'[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={music_gain}dB,afade=t=out:st={dur - 0.9:.3f}:d=0.9[m]']
labels = ['[m]']
for i, (k, t) in enumerate(cues):
    f, g, _ = KIND[k]
    inputs += ['-i', str(SFX / f)]
    idx = i + 2
    d = int(round(t * 1000))
    fc.append(f'[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={d}|{d}[s{i}]')
    labels.append(f'[s{i}]')
fc.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0:dropout_transition=0,atrim=0:{dur:.3f}[mix]')
fc.append('[mix]alimiter=limit=0.70:attack=3:release=60:level=false[a]')
cmd = ['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[a]',
       '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', out]
subprocess.run(cmd, check=True)
o = subprocess.run(['ffmpeg', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = re.findall(r'I:\s+([-\d.]+) LUFS', o)[-1]; TP = re.findall(r'Peak:\s+([-\d.]+) dBFS', o)[-1]
print(f'{out}: {I} LUFS, true peak {TP} dBTP, {len(cues)} sfx')
