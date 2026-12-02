#!/usr/bin/env python3
"""ห้องตรวจ long-v2: ตัวอย่างค้านด่าน M (tools/audio_gate_long.py)
เริ่มจากผลของ tools/mix_long.py (<new_dir> ที่ PASS) แล้วสร้างรุ่นที่ "แย่ลงทีละอย่าง" ดูว่าด่านจับได้ไหม

python3 counterexamples.py <new_dir> <out_root>
  lim03  : alimiter ลด ~0.3 dB (แตะยอดนิดเดียว)                → ดูว่าจับไหม
  lim1   : alimiter เบา (ลด ~1 dB เฉพาะยอด) บนมิกซ์        → ควร FAIL M3
  lim3   : alimiter ลด ~3 dB บนมิกซ์                       → ควร FAIL M3
  fastduck: duck เพลงด้วย sidechaincompress attack 20/rel 150 ratio 2 (กดจริง ~4-6 dB) → ควร FAIL M2
  softclip: soft clip (tanh) บนเพลง drive ~+6 dB             → ควร FAIL M2 (SDR)
  quietdrop: ดรอปเพลง -12 dB ใน 50 ms ที่กลางเพลง (นอก fade zone) → ควร FAIL M2 (slew)
"""
import json, os, shutil, subprocess, sys
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "tools"))
import longaudio as LA  # noqa

src, root = sys.argv[1:3]
man = json.load(open(f"{src}/mix.json"))
G = 10 ** (man["master_gain_db"] / 20)
rd = lambda n: sf.read(f"{src}/{n}", dtype="float32", always_2d=True)[0]
V, M, F = rd("stem-voice.wav"), rd("stem-music.wav"), rd("stem-fx.wav")


def emit(name, v, m, fx, mix):
    d = f"{root}/{name}"
    os.makedirs(d, exist_ok=True)
    for k, x in (("stem-voice", v), ("stem-music", m), ("stem-fx", fx), ("mix", mix)):
        LA.write_wav(f"{d}/{k}.wav", x)
    LA.encode_aac(mix * 10 ** (-0.6 / 20), f"{d}/mix.m4a", 320)
    json.dump(man, open(f"{d}/mix.json", "w"))
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "fast_run.py"), os.path.join(os.path.dirname(LA.__file__), "audio_gate_long.py"), d, "--json", f"{d}/gate.json"],
                       capture_output=True, text=True)
    g = {x["code"]: x["result"] for x in json.load(open(f"{d}/gate.json"))}
    got = {x["code"]: x["got"] for x in json.load(open(f"{d}/gate.json"))}
    print(name, g, "| M2", {k: got["M2"][k] for k in ("sdr_low_windows", "slew_p999", "slew_max", "pump_per_min")}, "| M3", got["M3"])


def ff(x, af):
    t = f"{root}/_in.wav"
    LA.write_wav(t, x)
    o = subprocess.run(["ffmpeg", "-v", "error", "-i", t, "-af", af, "-f", "f32le", "-ac", "2", "-ar", "48000", "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(o, np.float32).reshape(-1, 2).copy()
    return y[:len(x)] if len(y) >= len(x) else np.concatenate([y, np.zeros((len(x) - len(y), 2), np.float32)])


os.makedirs(root, exist_ok=True)
raw = (V + M + F) * G
pk = float(np.abs(raw).max())
emit("baseline", V, M, F, raw)
ONLY = sys.argv[3:]
emit("lim03", V, M, F, ff(raw, f"alimiter=limit={pk * 10 ** (-0.3 / 20):.4f}:attack=5:release=60:level=disabled:latency=1"))
emit("lim1", V, M, F, ff(raw, f"alimiter=limit={pk * 10 ** (-1 / 20):.4f}:attack=5:release=60:level=disabled:latency=1"))
emit("lim3", V, M, F, ff(raw, f"alimiter=limit={pk * 10 ** (-3 / 20):.4f}:attack=5:release=60:level=disabled:latency=1"))
# fast duck: ใช้เพลงก่อน duck = M / duck curve ที่ใช้จริง → ประกอบใหม่ด้วย compressor เร็ว
act = LA.voice_activity(V)
gd = LA.duck_curve(act, len(V))
bed = M / (10 ** (gd / 20))[:, None]
t = f"{root}/_sc.wav"
LA.write_wav(t, V)
LA.write_wav(f"{root}/_bed.wav", bed)
o = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{root}/_bed.wav", "-i", t, "-filter_complex",
                    "[0:a][1:a]sidechaincompress=threshold=0.02:ratio=2:attack=20:release=150:knee=2[o]", "-map", "[o]",
                    "-f", "f32le", "-ac", "2", "-ar", "48000", "-"], capture_output=True, check=True).stdout
fd = np.frombuffer(o, np.float32).reshape(-1, 2)[:len(V)].copy()
emit("fastduck", V, fd, F, (V + fd + F) * G)
sc = np.tanh(M * 2.0 / (np.abs(M).max() * 0.5)) * (np.abs(M).max() * 0.5) / 2.0
emit("softclip", V, sc.astype(np.float32), F, (V + sc + F).astype(np.float32) * G)
qd = M.copy()
a = int(10.0 * LA.FS)
r = np.linspace(1, 10 ** (-12 / 20), int(0.05 * LA.FS), dtype=np.float32)[:, None]
qd[a:a + len(r)] *= r
qd[a + len(r):a + int(1.0 * LA.FS)] *= 10 ** (-12 / 20)
qd[a + int(1.0 * LA.FS):a + int(1.0 * LA.FS) + len(r)] *= r[::-1]
emit("quietdrop", V, qd, F, (V + qd + F) * G)
