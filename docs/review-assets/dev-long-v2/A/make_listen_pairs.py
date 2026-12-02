#!/usr/bin/env python3
"""ทำไฟล์ฟังเทียบที่ "หูแยกได้" (ห้องตรวจ Y5): ช่วงที่ห่วงโซ่ Kodak ยก/กดเพลงหนักสุด
1) เสียงพูดแบบมีช่องหายใจ 0.35-1.0 วิ (แบบคนอ่านจริง — leveler/duck ของ Kodak ทำงานในช่องพวกนี้)
2) รันห่วงโซ่ Kodak (kodak_chain_repro.py) และห่วงโซ่ใหม่ (tools/mix_long.py) บนไทม์ไลน์เดียวกัน
3) เลือกช่วงพูด 20 วิ ที่ gain เพลงของ Kodak เปลี่ยนเร็ว (>40 dB/วิ) บ่อยสุด + เพลงล้วน 10 วิ
4) ออก: mix ก่อน/หลัง + เพลงอย่างเดียว (stem) ก่อน/หลัง ที่ความดังเท่ากัน (-20 LUFS) · AAC 320k

python3 make_listen_pairs.py <master.flac> <voice> <work_dir> <out_dir>
"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
import longaudio as LA  # noqa: E402

FS = LA.FS
master, voice, W, OUT = sys.argv[1:5]
os.makedirs(W, exist_ok=True)
DUR, OFF, V0 = 60.0, 20.0, 12.0

# 1) เสียงพูดมีช่องหายใจ: ตัดที่จุดเบาสุดใกล้ทุก ~2.6 วิ แล้วเว้น 0.35/0.6/1.0 วิ วนไป
v = LA.decode(voice)
e = np.convolve((v.mean(1) ** 2), np.ones(960) / 960, "same")
cuts, t = [0], 2.6
while t < len(v) / FS - 1.0:
    a, b = int((t - 0.5) * FS), int((t + 0.5) * FS)
    cuts.append(a + int(np.argmin(e[a:b])))
    t = cuts[-1] / FS + 2.6
cuts.append(len(v))
gaps = [0.35, 0.6, 1.0]
tl = np.zeros((int(DUR * FS), 2), np.float32)
pos = int(V0 * FS)
xf = int(0.01 * FS)
r = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
    seg = v[a:b].copy()
    seg[:xf] *= r
    seg[-xf:] *= 1 - r
    tl[pos:pos + len(seg)] += seg[:len(tl) - pos]
    pos += len(seg) + int(gaps[i % 3] * FS)
vt = os.path.join(W, "voice-gapped.wav")
LA.write_wav(vt, tl)
print("ช่วงพูด", V0, "-", round(pos / FS, 1), "วิ ·", len(cuts) - 1, "วลี")

# 2) สองห่วงโซ่
k = os.path.join(W, "kodak")
n_ = os.path.join(W, "new")
subprocess.run([sys.executable, os.path.join(HERE, "..", "kodak_chain_repro.py"), master, vt, k, "--mp3k", "128",
                "--src-offset", str(OFF), "--voice-at", "0", "--dur", str(DUR)], check=True, stdout=subprocess.DEVNULL)
cues = os.path.join(W, "cues.json")
json.dump([{"file": master, "start": 0, "end": DUR, "src_offset": OFF, "fade_in": 1.5, "fade_out": 3.5}], open(cues, "w"))
subprocess.run([sys.executable, os.path.join(HERE, "..", "..", "..", "..", "tools", "mix_long.py"), vt, cues, n_], check=True, stdout=subprocess.DEVNULL)

# 3) เลือกช่วง: gain เพลง Kodak เทียบต้นทาง
kb, _ = sf.read(os.path.join(k, "stem-music.wav"), dtype="float32", always_2d=True)
ref = LA.decode(master, ss=OFF, t=DUR)[:len(kb)]
ref, _ = LA.align(kb, ref)
ts, g = LA.gain_track(kb, ref)
d = np.abs(np.diff(g)) / np.diff(ts)
d = np.nan_to_num(d)
hot = np.convolve((d > 40).astype(float), np.ones(2000), "valid")  # หน้าต่าง 20 วิ (ทีละ 10 ms)
lo, hi = int(V0 / 0.01), int((pos / FS - 20) / 0.01)
i2 = lo + int(np.argmax(hot[lo:max(lo + 1, hi)]))
s2 = round(ts[i2] - 0.02, 2)
s1 = 1.5  # เพลงล้วน 10 วิ ก่อนพูด
print("ช่วงพูดที่ gain Kodak เปลี่ยนเร็วบ่อยสุด:", s2, "-", s2 + 20, "วิ · เฟรมที่ >40 dB/วิ:", int(hot[i2 - lo + lo]))


def cut(x, a, b):
    return x[int(a * FS):int(b * FS)].copy()


def join(a, c):
    xf2 = int(0.3 * FS)
    rr = np.linspace(0, 1, xf2, dtype=np.float32)[:, None]
    a[-xf2:] *= 1 - rr
    c[:xf2] *= rr
    return np.concatenate([a[:-xf2], a[-xf2:] + c[:xf2], c[xf2:]])


os.makedirs(OUT, exist_ok=True)
res = {"speech_window": [s2, s2 + 20], "music_window": [s1, s1 + 10]}
for name, dd, stem in (("before-kodak-chain", k, "stem-music.wav"), ("after-new-chain", n_, "stem-music.wav")):
    m, _ = sf.read(os.path.join(dd, "mix.wav"), dtype="float32", always_2d=True)
    y = join(cut(m, s1, s1 + 10), cut(m, s2, s2 + 20))
    LA.encode_aac(y, os.path.join(OUT, f"music-in-mix-30s-{name}.m4a"), 320)
    b, _ = sf.read(os.path.join(dd, stem), dtype="float32", always_2d=True)
    yb = cut(b, s2, s2 + 20)
    yb = yb * 10 ** ((-20 - LA.lufs(yb)) / 20)  # ความดังเท่ากัน → ต่างกันแค่ "การยก/กด/ความเพี้ยน"
    LA.encode_aac(yb, os.path.join(OUT, f"music-only-20s-{name}.m4a"), 320)
    tsb, gb = LA.gain_track(yb, cut(ref, s2, s2 + 20))
    db = np.nan_to_num(np.abs(np.diff(gb)) / np.diff(tsb))
    res[name] = {"music_only_gain_changes_over_40dBs": int((db > 40).sum()), "music_only_gain_range_db": round(float(np.nanmax(gb) - np.nanmin(gb)), 1)}
json.dump(res, open(os.path.join(OUT, "listen-pairs.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
