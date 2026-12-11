#!/usr/bin/env python3
"""BGM ทำเองทั้งหมด (สังเคราะห์ด้วย numpy ไม่มีแซมเปิลของใคร) = ไลเซนส์ของทีมเอง
แนว: "การทดลองลุ้นๆ" pluck arpeggio + pad + kick 124 BPM คีย์ D minor (Dm-Bb-F-C) เงียบสั้นๆ ตอนสะพานพัง (--drops)
ใช้: python3 tools/make_bgm.py --dur 46 --out assets/audio/bgm.wav
"""
import argparse, wave, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--dur", type=float, required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--bpm", type=float, default=124)
ap.add_argument("--drops", default="")
a = ap.parse_args()
SR = 44100
N = int(a.dur * SR)
beat = 60 / a.bpm
bar = beat * 4
rng = np.random.default_rng(23)
L = np.zeros(N); R = np.zeros(N)


def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N: return
    s = sig[: N - i] * gain
    L[i:i + len(s)] += s * (1 - max(pan, 0))
    R[i:i + len(s)] += s * (1 + min(pan, 0))


def lp(x, cutoff):
    a_ = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a_) * x[i] + a_ * acc; y[i] = acc
    return y


def hz(m): return 440 * 2 ** ((m - 69) / 12)

# chords (midi): Dm, Bb, F, C
CH = [[50, 53, 57], [46, 50, 53], [53, 57, 60], [48, 52, 55]]
nb = int(np.ceil(a.dur / bar)) + 1

# pad: soft detuned sines with slow attack
for b in range(nb):
    st = b * bar; n = int(bar * SR) + int(0.5 * SR); t = np.arange(n) / SR
    env = np.minimum(1, t / 0.6) * np.exp(-np.maximum(0, t - bar) * 6)
    sig = sum(np.sin(2 * np.pi * hz(m) * (1 + d) * t) for m in CH[b % 4] for d in (-0.002, 0.002)) / 6
    sub = np.sin(2 * np.pi * hz(CH[b % 4][0] - 12) * t) * 0.5
    add((sig * 0.35 + sub * 0.35) * env, st, 0.7)

# pluck arpeggio 8ths (karplus-ish: decaying sine + 2nd harmonic)
n8 = int(beat / 2 * SR * 1.6); t8 = np.arange(n8) / SR
k = 0
pattern = [0, 2, 1, 2, 0, 2, 1, 0]
while k * beat / 2 < a.dur:
    st = k * beat / 2; b = int(st // bar)
    m = CH[b % 4][pattern[k % 8]] + 12
    x = (np.sin(2 * np.pi * hz(m) * t8) + 0.3 * np.sin(4 * np.pi * hz(m) * t8)) * np.exp(-t8 * 7) * np.minimum(1, t8 / 0.004)
    add(x, st, 0.22 if k % 2 == 0 else 0.15, pan=0.25 if k % 2 else -0.25)
    k += 1

# soft kick on 1 and 3 after first bar
nk = int(0.3 * SR); tk = np.arange(nk) / SR
kick = np.sin(2 * np.pi * (48 + 70 * np.exp(-tk * 28)) * tk) * np.exp(-tk * 10)
k = 0
while k * beat < a.dur:
    st = k * beat
    if st >= bar: add(kick, st, 0.45 if k % 2 == 0 else 0.3)
    k += 1

# shaker 16ths (very soft), from bar 2
n16 = int(0.04 * SR)
k = 0
while k * beat / 4 < a.dur:
    st = k * beat / 4
    if st >= bar * 2:
        nz = rng.standard_normal(n16); nz = nz - lp(nz, 5000)
        add(nz * np.exp(-np.arange(n16) / SR * 90), st, 0.05 * (1.4 if k % 4 == 2 else 0.8), pan=0.3 if k % 2 else -0.3)
    k += 1

mix = np.stack([L, R], 1)
for d in filter(None, a.drops.split(",")):          # เงียบ 0.6 วิ ตอนพัง แล้วค่อยกลับ
    i0 = int(float(d) * SR); i1 = i0 + int(0.6 * SR); i2 = i1 + int(0.5 * SR)
    mix[i0:i1] *= 0.08; mix[i1:i2] *= np.linspace(0.08, 1, len(mix[i1:i2]))[:, None]
mix /= np.max(np.abs(mix)) + 1e-9
mix *= 0.89
fi = int(0.3 * SR); mix[:fi] *= np.linspace(0, 1, fi)[:, None]
fo = int(1.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
pcm = (mix * 32767).astype("<i2")
with wave.open(a.out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print(a.out, a.dur, "s", a.bpm, "BPM")
