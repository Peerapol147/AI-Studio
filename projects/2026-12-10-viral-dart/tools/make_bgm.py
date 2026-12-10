#!/usr/bin/env python3
"""BGM ทำเองทั้งหมด (สังเคราะห์ด้วย numpy ไม่มีแซมเปิลของใคร) = ไลเซนส์ของทีมเอง
แนว: cinematic tension pulse 120 BPM คีย์ D minor สร้างขึ้นเรื่อยๆ จนถึงจุดชน (--impact) แล้วเงียบ 1 จังหวะ
จากนั้นกลับมาแบบโล่ง (pad + pulse เบา) ไปจนจบ
ใช้: python3 make_bgm.py --dur 44 --impact 28.5 --out assets/audio/bgm.wav
"""
import argparse, numpy as np, soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument("--dur", type=float, required=True)
ap.add_argument("--impact", type=float, required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--bpm", type=float, default=120)
a = ap.parse_args()
SR = 44100
N = int(a.dur * SR)
t = np.arange(N) / SR
beat = 60 / a.bpm
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)


def env(n, att, rel):
    e = np.ones(n)
    na, nr = int(att * SR), int(rel * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.exp(-np.linspace(0, 6, nr))
    return e


def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N: return
    s = sig[: N - i] * gain
    L[i:i + len(s)] += s * (1 - max(pan, 0))
    R[i:i + len(s)] += s * (1 + min(pan, 0))


def saw(f, n):
    ph = (np.arange(n) * f / SR) % 1
    return 2 * ph - 1


def lowpass(x, cutoff):
    # one-pole
    a_ = np.exp(-2 * np.pi * cutoff / SR)
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a_) * x[i] + a_ * acc; y[i] = acc
    return y


# intensity curve 0..1 : rises to impact, then drops
imp = a.impact
inten = np.clip(t / imp, 0, 1) ** 1.3
after = t > imp
inten[after] = 0.35

# chord roots per bar (D minor: Dm - Bb - F - C)
roots = [73.42, 58.27, 87.31, 65.41]
bar = beat * 4
# 1) sub drone + pad (filtered saws), per bar
nb = int(np.ceil(a.dur / bar))
for b in range(nb):
    st = b * bar
    if st >= imp - 0.01 and st < imp + beat: pass
    f = roots[b % 4]
    n = int(bar * SR)
    pad = sum(saw(f * m * (1 + d), n) for m in (1, 1.5, 2) for d in (-0.003, 0.003)) / 6
    pad = lowpass(pad, 500 + 1500 * float(inten[min(int(st * SR), N - 1)]))
    sub = np.sin(2 * np.pi * f / 2 * np.arange(n) / SR)
    sig = (pad * 0.35 + sub * 0.45) * env(n, 0.3, 0.4)
    add(sig, st, 0.8)

# 2) pulse bass 8ths (gets louder with intensity), stops 1 beat around impact
n8 = int(beat / 2 * SR)
k = 0
while k * beat / 2 < a.dur:
    st = k * beat / 2; k += 1
    if imp - beat * 0.5 < st < imp + beat: continue
    b = int(st // bar); f = roots[b % 4]
    x = saw(f, n8) * env(n8, 0.003, n8 / SR * 0.8)
    x = lowpass(x, 900)
    g = 0.25 + 0.55 * float(inten[int(st * SR)])
    add(x, st, g)

# 3) hats 16ths from 30% intensity
n16 = int(0.05 * SR)
k = 0
while k * beat / 4 < a.dur:
    st = k * beat / 4; k += 1
    ii = float(inten[min(int(st * SR), N - 1)])
    if ii < 0.3 or (imp - beat < st < imp + beat * 2): continue
    nz = rng.standard_normal(n16); nz = nz - lowpass(nz, 6000)
    add(nz * env(n16, 0.001, 0.045), st, 0.10 * ii * (1.3 if k % 4 == 1 else 0.8), pan=0.3 if k % 2 else -0.3)

# 4) kick on beats from 50% intensity
nk = int(0.35 * SR)
tk = np.arange(nk) / SR
kick = np.sin(2 * np.pi * (45 + 90 * np.exp(-tk * 30)) * tk) * np.exp(-tk * 9)
k = 0
while k * beat < a.dur:
    st = k * beat; k += 1
    ii = float(inten[min(int(st * SR), N - 1)])
    if ii < 0.5 or (imp - beat * 0.5 < st < imp + beat): continue
    add(kick, st, 0.6 * ii)

# 5) riser: filtered noise into impact (last 4 s)
rl = 4.0
nr = int(rl * SR)
nz = rng.standard_normal(nr)
ramp = np.linspace(0, 1, nr) ** 2
hp = nz - lowpass(nz, 300)
add(hp * ramp * 0.25, imp - rl)
# tonal rise
tr = np.arange(nr) / SR
fr = 200 * 2 ** (tr / rl * 2.5)
add(np.sin(2 * np.pi * np.cumsum(fr) / SR) * ramp * 0.08, imp - rl)

# 6) boom at impact
nbm = int(3 * SR); tb = np.arange(nbm) / SR
boom = np.sin(2 * np.pi * (30 + 60 * np.exp(-tb * 8)) * tb) * np.exp(-tb * 1.6)
nz = lowpass(rng.standard_normal(nbm), 1200) * np.exp(-tb * 3)
add(boom * 0.9 + nz * 0.5, imp)

mix = np.stack([L, R], 1)
mix /= np.max(np.abs(mix)) + 1e-9
mix *= 0.89
# fade out last 1.5 s
fo = int(1.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
sf.write(a.out, mix, SR)
print(a.out, a.dur, "s impact", imp)
