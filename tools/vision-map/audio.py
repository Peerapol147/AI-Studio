#!/usr/bin/env python3
"""Vision Map: เพลง + เสียงเอฟเฟกต์ + มิกซ์ ทำเองทั้งหมด (สังเคราะห์ด้วย numpy ไม่มีแซมเปิลของใคร = ไลเซนส์ของทีม)

ใช้:  python3 tools/vision-map/audio.py <project_dir> [--bpm 112] [--key A] [--gap 19] [--sfx -10]
ต้องมี: <project>/assets/audio/vo.mp3 และ <project>/video/assets/data.js (รัน build.py ก่อน)
ได้:   assets/audio/bgm.wav, sfx.wav, sfx_events.json, mix.wav (-14 LUFS, TP <= -1.5) + MIX.md

เพลง: แนวสารคดีลุ้นๆ — pad + เบสเดินเขบ็ต 8 + กระดิ่งเบาๆ + กลองต่ำ, คอร์ด i-VI-III-VII
SFX วางเองจาก data.js: เส้นสินค้าดับ (arcs.cut) = เสียงไฟดับ, การ์ดตัวเลข (stat.in) = ป๊อปเบา,
กล้องบินไกล (ความสูงเปลี่ยนมาก) = วูช; เพลงหรี่ลงสั้นๆ ตอนเส้นดับ
"""
import argparse, json, os, re, subprocess, wave
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("project")
ap.add_argument("--bpm", type=float, default=112)
ap.add_argument("--key", default="A", help="root note of the minor key: C C# D ... B")
ap.add_argument("--gap", type=float, default=19.0, help="music this many LU under the voice")
ap.add_argument("--sfx", type=float, default=-10.0, help="sfx gain dB")
ap.add_argument("--seed", type=int, default=7)
a = ap.parse_args()
P = os.path.abspath(a.project)
os.chdir(P)
SR = 44100
raw = open("video/assets/data.js", encoding="utf-8").read()
D = json.loads(raw[raw.index("=") + 1: raw.rstrip().rindex(";")])
DUR = float(D["duration"])
N = int(DUR * SR)
rng = np.random.default_rng(a.seed)
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
root = 45 + (NOTES.index(a.key) - 9)  # A2 = 45


def hz(m): return 440 * 2 ** ((m - 69) / 12)


def lp(x, cutoff):
    k = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - k) * x[i] + k * acc; y[i] = acc
    return y


def write(path, L, R):
    m = np.stack([L, R], 1)
    pk = np.max(np.abs(m)) + 1e-9
    m = m / pk * 0.89
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype("<i2").tobytes())


# ---------------- events from the episode data ----------------
ev = []
for e in D.get("elements", []):
    if e["type"] == "arcs" and e.get("cut") is not None:
        ev.append(("powerdown", float(e["cut"]), 0.0))
    if e["type"] == "stat" and e.get("in") is not None and e["in"] >= 0:
        ev.append(("pop", float(e["in"]), 0.0))
    if e["type"] == "arcs" and e.get("in") is not None and e["in"] > 0.5 and e.get("cut") is None:
        ev.append(("swish", float(e["in"]), 0.0))
cam = D["camera"]
for k0, k1 in zip(cam, cam[1:]):
    r = abs(np.log(k1["alt"] / k0["alt"]))
    span = abs(k1["lon"] - k0["lon"]) + abs(k1["lat"] - k0["lat"])
    if (r > 0.9 or span > 40) and k1["t"] - k0["t"] < 3.5:
        ev.append(("whoosh", float(k0["t"]) + 0.15, float(k1["t"] - k0["t"])))
ev.sort(key=lambda x: x[1])
# drop near-duplicates (same kind within 0.4 s)
clean = []
for kind, t, d in ev:
    if any(k == kind and abs(t - t2) < 0.4 for k, t2, _ in clean):
        continue
    clean.append((kind, round(t, 3), round(d, 3)))
ev = clean
cuts = [t for k, t, _ in ev if k == "powerdown"]

# ---------------- music ----------------
L = np.zeros(N); R = np.zeros(N)


def add(buf_l, buf_r, sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N or i + len(sig) <= 0: return
    if i < 0: sig = sig[-i:]; i = 0
    s = sig[: N - i] * gain
    buf_l[i:i + len(s)] += s * (1 - max(pan, 0))
    buf_r[i:i + len(s)] += s * (1 + min(pan, 0))


beat = 60 / a.bpm; bar = beat * 4
prog = [[0, 3, 7], [-4, 0, 3], [3, 7, 10], [-2, 2, 5]]  # i  VI  III  VII
nb = int(np.ceil(DUR / bar)) + 1
for b in range(nb):  # pad
    st = b * bar; n = int((bar + 0.6) * SR); t = np.arange(n) / SR
    env = np.minimum(1, t / 0.5) * np.exp(-np.maximum(0, t - bar) * 5)
    ch = [root + 12 + x for x in prog[b % 4]]
    sig = sum(np.sin(2 * np.pi * hz(m) * (1 + d) * t) for m in ch for d in (-0.0025, 0.0025)) / 6
    add(L, R, sig * env * 0.55, st)
n8 = int(beat / 2 * SR); t8 = np.arange(n8) / SR
k = 0
while k * beat / 2 < DUR:  # bass pulse 8ths
    st = k * beat / 2; b = int(st // bar)
    m = root + prog[b % 4][0] - 12 + (12 if k % 8 == 6 else 0)
    x = np.sin(2 * np.pi * hz(m) * t8) + 0.35 * np.sin(4 * np.pi * hz(m) * t8)
    x *= np.exp(-t8 * 9) * np.minimum(1, t8 / 0.006)
    add(L, R, x, st, 0.32 if k % 2 == 0 else 0.22)
    k += 1
nbell = int(1.2 * SR); tb = np.arange(nbell) / SR
k = 0
pat = [2, 1, 0, 1]
while k * beat < DUR:  # soft bell on beats 1 and 3 from bar 2
    st = k * beat; b = int(st // bar)
    if st >= bar and k % 2 == 0:
        m = root + 24 + prog[b % 4][pat[(k // 2) % 4]]
        x = (np.sin(2 * np.pi * hz(m) * tb) + 0.25 * np.sin(2 * np.pi * hz(m) * 2.76 * tb)) * np.exp(-tb * 4.5)
        add(L, R, x, st, 0.09, pan=0.3 if (k // 2) % 2 else -0.3)
    k += 1
nk = int(0.45 * SR); tk = np.arange(nk) / SR
drum = np.sin(2 * np.pi * (42 + 55 * np.exp(-tk * 22)) * tk) * np.exp(-tk * 7)
k = 0
while k * beat < DUR:  # low drum on 1, light on 3 (from bar 2)
    st = k * beat
    if st >= bar and k % 4 in (0, 2):
        add(L, R, drum, st, 0.5 if k % 4 == 0 else 0.25)
    k += 1
n16 = int(0.035 * SR)
k = 0
while k * beat / 4 < DUR:  # ticking hats (time pressure), from bar 3
    st = k * beat / 4
    if st >= 2 * bar and k % 2 == 1:
        nz = rng.standard_normal(n16); nz = nz - lp(nz, 6000)
        add(L, R, nz * np.exp(-np.arange(n16) / SR * 110), st, 0.035, pan=0.35 if k % 4 == 1 else -0.35)
    k += 1
mus = np.stack([L, R], 1)
for c in cuts:  # duck the music for the "power down"
    i0 = int((c + 0.05) * SR); i1 = i0 + int(0.7 * SR); i2 = i1 + int(0.6 * SR)
    i1, i2 = min(i1, N), min(i2, N)
    mus[i0:i1] *= 0.12
    mus[i1:i2] *= np.linspace(0.12, 1, i2 - i1)[:, None]
fi = int(0.2 * SR); mus[:fi] *= np.linspace(0.3, 1, fi)[:, None]
fo = int(1.2 * SR); mus[-fo:] *= np.linspace(1, 0, fo)[:, None]
write("assets/audio/bgm.wav", mus[:, 0], mus[:, 1])

# ---------------- sfx ----------------
SL = np.zeros(N); SRr = np.zeros(N)
for kind, t0, d in ev:
    if kind == "powerdown":  # falling tone + thump
        n = int(0.9 * SR); t = np.arange(n) / SR
        f = 420 * np.exp(-t * 3.2) + 40
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.0) * 0.8
        x += np.sin(2 * np.pi * (55 + 30 * np.exp(-t * 25)) * t) * np.exp(-t * 9) * 0.9
        add(SL, SRr, x, t0, 1.0)
    elif kind == "pop":
        n = int(0.18 * SR); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * (900 + 600 * np.exp(-t * 40)) * t) * np.exp(-t * 28)
        add(SL, SRr, x, t0, 0.35)
    elif kind == "swish":
        n = int(0.5 * SR); nz = rng.standard_normal(n); t = np.arange(n) / SR
        x = (nz - lp(nz, 2500)) * np.sin(np.pi * t / 0.5) ** 2
        add(SL, SRr, x, t0, 0.12, pan=-0.3)
    elif kind == "whoosh":
        dd = max(0.6, min(d, 2.2)); n = int(dd * SR); t = np.arange(n) / SR
        nz = rng.standard_normal(n)
        x = lp(nz, 900) * np.sin(np.pi * t / dd) ** 2
        add(SL, SRr, x, t0, 0.5)
write("assets/audio/sfx.wav", SL, SRr)
json.dump(ev, open("assets/audio/sfx_events.json", "w"), ensure_ascii=False, indent=0)


# ---------------- mix ----------------
def lufs(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", out)[-1])


vo_I, _ = lufs("assets/audio/vo.mp3"); bgm_I, _ = lufs("assets/audio/bgm.wav")
g = (vo_I - a.gap) - bgm_I
fc = (f"[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,apad=whole_dur={DUR}[vo];"
      f"[1:a]aresample=48000,volume={g:.2f}dB,atrim=0:{DUR}[bg];"
      f"[2:a]aresample=48000,volume={a.sfx}dB,atrim=0:{DUR}[fx];"
      f"[vo][bg][fx]amix=inputs=3:normalize=0:duration=first,atrim=0:{DUR},alimiter=limit=0.4:attack=2:release=60:level=false[m]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "assets/audio/vo.mp3", "-i", "assets/audio/bgm.wav", "-i", "assets/audio/sfx.wav",
                "-filter_complex", fc, "-map", "[m]", "-c:a", "pcm_s16le", "assets/audio/premix.wav"], check=True)
out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", "assets/audio/premix.wav", "-af", "loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
s = json.loads(out[out.rfind("{"):])
filt = (f"loudnorm=I=-14:TP=-2.2:LRA=11:measured_I={s['input_i']}:measured_TP={s['input_tp']}:measured_LRA={s['input_lra']}"
        f":measured_thresh={s['input_thresh']}:offset={s['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "assets/audio/premix.wav", "-af", filt, "-c:a", "pcm_s16le", "assets/audio/mix.wav"], check=True)
os.remove("assets/audio/premix.wav")
I, TP = lufs("assets/audio/mix.wav")
counts = {k: sum(1 for x in ev if x[0] == k) for k in ("powerdown", "pop", "swish", "whoosh")}
md = (f"# Mix\n- VO {vo_I:.1f} LUFS; BGM สังเคราะห์เอง (tools/vision-map/audio.py) {a.bpm:g} BPM คีย์ {a.key} minor ตั้งไว้ {vo_I - a.gap:.1f} LUFS = ต่ำกว่าพูด {a.gap:g} LU (gain {g:+.1f} dB); เพลงหรี่ 0.7 วิ ตอนเส้นสินค้าดับ ({', '.join(f'{c:.2f}s' for c in cuts)})\n"
      f"- SFX สังเคราะห์เอง {a.sfx:g} dB วางจาก data.js: " + ", ".join(f"{k} x{v}" for k, v in counts.items()) + " (รายละเอียด sfx_events.json)\n"
      f"- master: {I:.1f} LUFS integrated, true peak {TP:.1f} dBFS (เป้า -14 / <= -1.5)\n")
open("assets/audio/MIX.md", "w", encoding="utf-8").write(md)
print(md)
