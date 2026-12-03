#!/usr/bin/env python3
"""Mix for "5 เรื่องปี 2027" (user rule after Kodak: the music distorted -> NO limiter, NO compressor, gain only).

  python -X utf8 mix.py <silent.mp4> <out.mp4>

voice (assets/vo-th.mp3, -18 LUFS, untouched) at 0 dB
+ music bed from the drop (beats.json music_start), set to 19 LU under the voice as both play, gentle 3 dB gain dip
  under speech (a smooth gain envelope, not a compressor), 1.5 s fade-out at the end
+ CC0 sfx (.claude/skills/sound-effects/sfx/kit): whoosh on each rank shot, pop on each pink stamp, riser before #1
then ONE static gain for the whole mix so the MP4 is near -16 LUFS but its TRUE PEAK stays <= -1.5 dBTP
(measured on the encoded AAC 256k file, every ffmpeg call has a timeout).
"""
import json, pathlib, re, subprocess, sys

import numpy as np
import soundfile as sf
import librosa

HERE = pathlib.Path(__file__).resolve().parent
PROJ = HERE.parent
ROOT = PROJ.parents[1]
SR = 48000
LU_UNDER = 19.0
DUCK_DB = 3.0
TP_MAX = -1.5
TARGET = -16.0
SFX = ROOT / '.claude' / 'skills' / 'sound-effects' / 'sfx' / 'kit'


def run(cmd, t=300):
    return subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=t)


def lufs(arr_or_path):
    p = arr_or_path
    if not isinstance(p, (str, pathlib.Path)):
        p = HERE / '_m.wav'
        sf.write(p, arr_or_path, SR)
    o = run(['ffmpeg', '-nostats', '-i', str(p), '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
    I = float(re.findall(r'I:\s+([-\d.]+) LUFS', o)[-1])
    P = float(re.findall(r'Peak:\s+([-\d.]+) dBFS', o)[-1])
    return I, P


def load(p):
    a, _ = librosa.load(str(p), sr=SR, mono=False)
    a = np.atleast_2d(a)
    if a.shape[0] == 1:
        a = np.vstack([a, a])
    return a.T.astype(np.float64)


silent, out = sys.argv[1], sys.argv[2]
shots = json.loads((PROJ / 'assets' / 'audio' / 'shots-th.json').read_text(encoding='utf-8'))
DUR = shots['duration']
A = {s['id']: s['start'] for s in shots['shots']}
beats = json.loads((PROJ / 'assets' / 'audio' / 'beats.json').read_text(encoding='utf-8'))
n = int(round(DUR * SR))

vo = load(HERE / 'assets' / 'vo-th.mp3')[:n]
vo = np.pad(vo, ((0, n - len(vo)), (0, 0)))

mus = load(HERE / 'assets' / 'music-jamendo-54db515f.mp3')
m0 = int(beats['music_start'] * SR)
bed = mus[m0:m0 + n]
bed = np.pad(bed, ((0, n - len(bed)), (0, 0)))
f = int(1.5 * SR)
bed[-f:] *= np.linspace(1, 0, f)[:, None]
bed[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))[:, None]

# smooth gain dip under speech: speech activity from the voice RMS (10 ms), 60 ms attack / 400 ms release
hop = 480
vm = np.abs(vo).mean(1)
k = len(vm) // hop
rms = np.sqrt((vm[:k * hop].reshape(k, hop) ** 2).mean(1))
act = (rms > rms.max() * 0.04).astype(float)
g = np.zeros(k)
x = 0.0
at, rl = np.exp(-1 / (0.06 * SR / hop)), np.exp(-1 / (0.40 * SR / hop))
for i in range(k):
    c = at if act[i] > x else rl
    x = c * x + (1 - c) * act[i]
    g[i] = x
env = 10 ** (-DUCK_DB * np.interp(np.arange(n), np.arange(k) * hop, g) / 20)
bed *= env[:, None]

vI, _ = lufs(vo)
bI, _ = lufs(bed)
bed *= 10 ** (((vI - LU_UNDER) - bI) / 20)
bI2, _ = lufs(bed)

sfx = np.zeros_like(vo)
cues = []
for r in ('r5', 'r4', 'r3', 'r2', 'r1'):
    cues.append((A[r] - 0.12, 'whoosh.ogg', -12))
cues.append((A['r1'] - 0.9, 'riser.ogg', -16))
for s in ('ac_delay', 'ac_fifa', 'art_no', 'art_delay', 'ypp_rumor', 'heat_all', 'heat_forecast', 'loop'):
    cues.append((A[s] + 0.12, 'pop.ogg', -14))
for t, name, gdb in cues:
    a = load(SFX / name) * 10 ** (gdb / 20)
    i = max(0, int(t * SR))
    m = min(len(a), n - i)
    sfx[i:i + m] += a[:m]

mix = vo + bed + sfx
raw = HERE / '_mix_raw.wav'
sf.write(raw, mix.astype(np.float32), SR, subtype='FLOAT')


def export(gain_db):
    r = run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', str(raw), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
             '-af', f'volume={gain_db:.2f}dB', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest',
             '-movflags', '+faststart', out], 600)
    if r.returncode:
        raise SystemExit(r.stderr[-800:])
    return lufs(out)


gain = 0.0
for it in range(8):
    I, P = export(gain)
    print(f'pass {it + 1}: gain {gain:+.2f} dB -> {I:.1f} LUFS, true peak {P:.2f} dBTP')
    want = TARGET - I
    room = (TP_MAX - 0.2) - P
    step = min(want, room)
    if P <= TP_MAX and (abs(want) <= 0.3 or room < 0.3):
        break
    gain += step
I, P = lufs(out)
rep = {'voice_lufs_stereo': round(vI, 2), 'bed_lufs': round(bI2, 2), 'bed_under_voice_lu': round(vI - bI2, 2),
       'duck_db': DUCK_DB, 'limiter': 'none', 'compressor': 'none', 'final_gain_db': round(gain, 2),
       'mp4_lufs': round(I, 2), 'mp4_true_peak_dbtp': round(P, 2), 'aac_kbps': 256,
       'sfx': [{'t': round(t, 3), 'file': 'kit/' + nm, 'gain_db': gd} for t, nm, gd in cues]}
(HERE / 'mix-report.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding='utf-8')
for p in (raw, HERE / '_m.wav'):
    p.unlink(missing_ok=True)
print(json.dumps(rep, ensure_ascii=False))
if P > TP_MAX:
    raise SystemExit(f'true peak {P} > {TP_MAX}')
