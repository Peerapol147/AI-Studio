#!/usr/bin/env python3
"""SFX สังเคราะห์เอง (numpy) เฉพาะเหตุการณ์บนจอ: เส้นหัก (crack) ตอนพัง 2 ครั้ง + น้ำกระจาย (splash) + whoosh ตอนขยาย ×10
เวลาอ่านจาก assets/audio/timeline.json + sim.json  ใช้: python3 tools/make_sfx.py -> assets/audio/sfx.wav"""
import json, wave, numpy as np, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open(f"{P}/assets/audio/timeline.json")); SIM = json.load(open(f"{P}/video/assets/sim.json"))
SR = 44100; N = int(TL["dur"] * SR); L = np.zeros(N); rng = np.random.default_rng(5)
def add(x, t, g):
    i = int(t * SR); x = x[: max(0, N - i)] * g; L[i:i + len(x)] += x
def hp(x, k=0.97):
    y = np.zeros_like(x); p = 0.0; q = 0.0
    for i, v in enumerate(x): y[i] = k * (q + v - p); p = v; q = y[i]
    return y
def lp(x, k):
    y = np.zeros_like(x); acc = 0.0
    for i, v in enumerate(x): acc = (1 - k) * v + k * acc; y[i] = acc
    return y
def crack():
    out = np.zeros(int(0.5 * SR))
    for j in range(7):   # เสียงหักแห้งๆ หลายชิ้นต่อกัน
        n = int(0.05 * SR); t = np.arange(n) / SR; s = hp(rng.standard_normal(n)) * np.exp(-t * 90)
        i = int((0.012 * j + 0.03 * rng.random()) * SR); out[i:i + n] += s * (1 - j * 0.1)
    return out
def splash():
    n = int(1.0 * SR); t = np.arange(n) / SR
    s = lp(rng.standard_normal(n), 0.8) * np.minimum(1, t / 0.05) * np.exp(-t * 3.5)
    return s / (np.abs(s).max() + 1e-9)
def whoosh(d=0.8):
    n = int(d * SR); t = np.arange(n) / SR; env = np.sin(np.pi * t / d) ** 2
    s = lp(rng.standard_normal(n), 0.93) * env
    return s / (np.abs(s).max() + 1e-9)
can = TL["can"]
t_people = [c for c in can if c[0] == "sim" and c[3]["scene"] == "people"][0][1] + SIM["scenes"]["people"]["fail_frame"] / SIM["fps"]
t_bus = TL["bus_start"] + SIM["scenes"]["buses"]["fail_frame"] / SIM["fps"]
t_grow = [c for c in can if c[0] == "grow"][0][1]
EV = [("crack", t_people, 0.9), ("splash", t_people + 0.75, 0.45), ("crack", t_bus, 1.0), ("splash", t_bus + 0.8, 0.6), ("whoosh", t_grow, 0.5)]
for k, t, g in EV: add({"crack": crack, "splash": splash, "whoosh": whoosh}[k](), t, g)
L /= np.abs(L).max() + 1e-9; L *= 0.9
pcm = (np.stack([L, L], 1) * 32767).astype("<i2")
with wave.open(f"{P}/assets/audio/sfx.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
json.dump(EV, open(f"{P}/assets/audio/sfx_events.json", "w"))
print(EV)
