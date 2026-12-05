#!/usr/bin/env python3
"""ริงโทนสังเคราะห์เอง: ทำนอง Gran Vals (Francisco Tárrega, 1902, สาธารณสมบัติ) ห้อง 13-16, 13 โน้ต
กีตาร์ดีดแบบ Karplus-Strong (numpy) — ไม่ใช้ไฟล์ริงโทนของ Nokia · ยาว ≤3.0 วิ (รวมหางเสียง)
python3 ringtone.py out.wav [--bpm 210]"""
import sys, numpy as np, soundfile as sf
FS = 48000
NOTES = "E5 D5 F#4 G#4 C#5 B4 D4 E4 B4 A4 C#4 E4 A4".split()
BEATS = [.5, .5, 1, 1, .5, .5, 1, 1, .5, .5, 1, 1, 2]
SEMI = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}

def freq(n):
    name, octv = n[:-1], int(n[-1])
    midi = 12 * (octv + 1) + SEMI[name]
    return 440.0 * 2 ** ((midi - 69) / 12)

def pluck(f, dur, rng, decay=0.996, bright=0.55):
    n = int(dur * FS); N = int(round(FS / f))
    buf = rng.uniform(-1, 1, N)
    # ดีดด้วยปิ๊กนุ่ม: กรองต่ำ burst เริ่มต้น
    for _ in range(2): buf = 0.5 * (buf + np.roll(buf, 1))
    out = np.zeros(n); idx = 0
    for i in range(n):
        out[i] = buf[idx]
        nxt = (idx + 1) % N
        buf[idx] = decay * (bright * buf[idx] + (1 - bright) * buf[nxt])
        idx = nxt
    return out

def main():
    out = sys.argv[1]
    bpm = float(sys.argv[sys.argv.index("--bpm") + 1]) if "--bpm" in sys.argv else 210.0
    beat = 60.0 / bpm
    total = 3.0
    y = np.zeros(int(total * FS) + FS)
    rng = np.random.default_rng(1902)
    t = 0.0
    for n, b in zip(NOTES, BEATS):
        ring = min(0.75, total - t)  # โน้ตกังวานต่อ (กีตาร์) แต่ไม่เกินความยาวรวม
        s = pluck(freq(n), ring, rng)
        env = np.ones_like(s); a = int(0.002 * FS); env[:a] = np.linspace(0, 1, a)
        i0 = int(t * FS); y[i0:i0 + len(s)] += s * env * 0.6
        t += b * beat
    y = y[: int(total * FS)]
    # body: เรโซแนนซ์เบาๆ (convolution สั้น) + เฟดท้าย 0.35 วิ
    ir = np.exp(-np.arange(int(0.08 * FS)) / (0.012 * FS)) * rng.uniform(-1, 1, int(0.08 * FS)) * 0.15
    ir[0] = 1.0
    y = np.convolve(y, ir)[: len(y)]
    f = int(0.35 * FS); y[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2
    y = y / np.max(np.abs(y)) * 0.5
    sf.write(out, np.stack([y, y], 1).astype(np.float32), FS, subtype="FLOAT")
    print(out, f"{len(y)/FS:.2f}s bpm={bpm} last-note-at={(sum(BEATS[:-1])*beat):.2f}s")

if __name__ == "__main__":
    main()
