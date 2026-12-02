"""tools/longaudio.py + audio_gate_long.py: ตัววัด "เพลงแตกที่หูได้ยิน" ต้องจับห่วงโซ่แบบ Kodak และปล่อยห่วงโซ่ใหม่"""
import numpy as np
import pytest

import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
import longaudio as LA  # noqa: E402

FS = LA.FS


def music(sec=12.0, seed=1):
    rng = np.random.default_rng(seed)
    t = np.arange(int(sec * FS)) / FS
    x = sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) / (i + 1) for i, f in enumerate([110, 220, 330, 523, 880, 1760, 3520]))
    x = x + 0.05 * rng.standard_normal(len(t))
    x = x / np.abs(x).max() * 0.5
    return np.stack([x, np.roll(x, 37)], 1).astype(np.float32)


def apply_gain_db(x, gdb):
    return (x * (10 ** (gdb / 20))[:, None]).astype(np.float32)


def test_smooth_duck_passes():
    s = music()
    act = np.zeros(len(s) // 480, bool)
    act[300:800] = True  # พูด 3-8 วิ
    g = LA.duck_curve(act, len(s))
    r = LA.music_report(apply_gain_db(s, g), s, do_align=False)
    assert r["slew_max"] <= LA.SLEW_MAX
    assert r["sdr_low_windows"] == 0
    assert r["pump_per_min"] == 0
    assert -LA.DUCK_DB - 0.5 <= g.min() <= -LA.DUCK_DB + 0.5


def test_duck_hold_bridges_short_pauses():
    act = np.zeros(1200, bool)
    for a in range(200, 1000, 60):  # คำ 0.4 วิ เว้น 0.2 วิ
        act[a:a + 40] = True
    g = LA.duck_curve(act, 1200 * 480)
    mid = g[300 * 480:900 * 480]
    assert mid.max() - mid.min() < 0.5  # ไม่ปั๊มระหว่างคำ


def test_fast_leveler_fails_slew_and_pumping():
    s = music()
    rng = np.random.default_rng(3)
    steps = np.repeat(rng.choice([0.0, -8.0, 6.0], size=len(s) // 2400 + 1), 2400)[:len(s)]  # gain 50 ms แบบ Kodak
    k = np.hanning(2400)
    g = np.convolve(steps, k / k.sum(), "same")
    r = LA.music_report(apply_gain_db(s, g), s, do_align=False)
    assert r["slew_p999"] > LA.SLEW_MAX
    assert r["pump_per_min"] > 3


def test_added_noise_fails_sdr():
    s = music()
    y = s.copy()
    rng = np.random.default_rng(5)
    for a in range(FS, len(s) - FS, FS):  # อุดรูด้วยนอยส์เป็นช่วง 50 ms
        y[a:a + 2400] += 0.08 * rng.standard_normal((2400, 2)).astype(np.float32)
    r = LA.music_report(y, s, do_align=False)
    assert r["sdr_low_windows"] >= 5


def test_hard_clip_fails_sdr():
    s = music() * 3
    r = LA.music_report(np.clip(s, -0.9, 0.9), s, do_align=False)
    assert r["sdr_p1"] < 30


def test_true_peak_sees_intersample():
    t = np.arange(FS) / FS
    x = np.sin(2 * np.pi * (FS / 4) * t + np.pi / 4).astype(np.float32)  # ยอดตัวอย่าง 0.707 แต่ยอดจริง 1.0
    assert abs(LA.true_peak(np.stack([x, x], 1)) - 0.0) < 0.3
    assert 20 * np.log10(np.abs(x).max()) < -2.9


def test_voice_peak_control_ceiling():
    v = music(4, seed=9) * 2.5
    out, gr = LA.voice_peak_control(v, 0.5)
    assert LA.true_peak(out) <= 20 * np.log10(0.5) + 0.3
    assert gr < 0


def test_hf_cutoff_detects_lowpass():
    rng = np.random.default_rng(2)
    x = rng.standard_normal((FS * 4, 2)).astype(np.float32) * 0.1
    X = np.fft.rfft(x, axis=0)
    X[np.fft.rfftfreq(len(x), 1 / FS) > 16000] = 0  # ขอบ lowpass แบบ mp3 128k
    lp = np.fft.irfft(X, len(x), axis=0)
    assert LA.hf_cutoff(x) > 20000
    assert LA.hf_cutoff(lp) < 17500


def test_pumping_counter():
    ts = np.arange(0, 60, 0.01)
    g = -4 * (np.sin(2 * np.pi * 1.0 * ts) > 0)  # ลง-ขึ้น 4 dB ทุกวินาที
    n, _ = LA.pumping(ts, g.astype(float))
    assert n >= 50
    n2, _ = LA.pumping(ts, -7 * (ts > 10).astype(float))
    assert n2 == 0
