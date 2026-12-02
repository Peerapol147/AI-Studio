#!/usr/bin/env python3
"""ห้องตรวจ: รันสคริปต์ของห้อง dev (audio_gate_long.py / kodak_chain_repro.py / counterexamples.py) แบบเดิมทุกตัวเลข
แต่แทน longaudio.align() ด้วยสูตรเดียวกันที่คำนวณพลังงานเลื่อน 4 วิ ด้วย cumsum (ของเดิมใช้ np.convolve ตรง O(n·192000)
= ช้ามาก: 60 วิ ≈ นาทีๆ, คลิป 12 นาทีหลายชั่วโมง) — ผลลัพธ์ argmax/lag เท่ากัน (ต่างแค่ปัดเศษ float)

python3 fast_run.py <script.py> [args...]
"""
import os, runpy, sys
import numpy as np
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "tools")
sys.path.insert(0, T)
import longaudio as LA  # noqa
_orig = LA.align


def align(y, s, max_lag=4096):
    from scipy.signal import correlate
    FS = LA.FS
    n = min(len(y), len(s))
    h = FS
    e2 = (s[:n].mean(1).astype(np.float64)) ** 2
    c = np.concatenate([[0.0], np.cumsum(e2)])
    e = (c[4 * h:] - c[:-4 * h])[::h // 10]
    i = int(np.argmax(e)) * (h // 10)
    a, b = i, min(n, i + 4 * h)
    yy = y[max(0, a - max_lag):b + max_lag].mean(1)
    ss = s[a:b].mean(1)
    cc = correlate(yy, ss, mode="valid", method="fft")
    lag = int(np.argmax(np.abs(cc))) - (a - max(0, a - max_lag))
    if lag > 0:
        s2 = np.concatenate([np.zeros((lag, s.shape[1]), s.dtype), s])[:len(s)]
    elif lag < 0:
        s2 = np.concatenate([s[-lag:], np.zeros((-lag, s.shape[1]), s.dtype)])
    else:
        s2 = s
    return s2, lag


LA.align = align
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
