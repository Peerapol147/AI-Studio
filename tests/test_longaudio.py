"""tools/longaudio.py + audio_gate_long.py: ตัววัด "เพลงแตกที่หูได้ยิน" ต้องจับห่วงโซ่แบบ Kodak และปล่อยห่วงโซ่ใหม่"""
import pathlib
import shutil
import sys

import pytest

np = pytest.importorskip("numpy")
pytest.importorskip("scipy", reason="pip install -r requirements.txt (scipy, soundfile)")
pytest.importorskip("soundfile", reason="pip install -r requirements.txt (scipy, soundfile)")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
import longaudio as LA  # noqa: E402
import audio_gate_long as GATE  # noqa: E402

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


def test_two_cues_crossfade_passes_m2_and_honours_gain_db(tmp_path):
    """ห้องตรวจ R1: 2 cue ครอสเฟด ความดังต่างกัน 15 dB + gain_db -6 → เพลงต้องไม่กระโดดที่รอยต่อ (M2 PASS)"""
    if not shutil.which("ffmpeg"):
        pytest.skip("ffmpeg not installed")
    import soundfile as sf
    loud = music(40, seed=1)
    sf.write(tmp_path / "a.wav", loud, FS, subtype="FLOAT")
    sf.write(tmp_path / "b.wav", music(40, seed=4) * 10 ** (-15 / 20), FS, subtype="FLOAT")
    t = np.arange(int(30 * FS)) / FS
    v = 0.3 * np.sin(2 * np.pi * 180 * t) * ((t % 3) < 1.6) * (t > 5)  # "คำพูด" เป็นช่วงๆ
    sf.write(tmp_path / "v.wav", np.stack([v, v], 1).astype(np.float32), FS, subtype="FLOAT")
    cues = [{"file": str(tmp_path / "a.wav"), "start": 0, "end": 16, "src_offset": 0, "fade_in": 1.5, "fade_out": 2.0},
            {"file": str(tmp_path / "b.wav"), "start": 14, "end": 30, "src_offset": 0, "fade_in": 2.0, "fade_out": 3.0, "gain_db": -6}]
    out = tmp_path / "mix"
    man = LA.mix(str(tmp_path / "v.wav"), cues, str(out))
    # cue 2 เบากว่า 15 dB → normalize ยก ~+15 แล้ว gain_db -6 ต้องยังอยู่ (ไม่ถูก normalize ทับ)
    assert abs((man["cue_gain_db"][1] - man["cue_gain_db"][0]) - (15 - 6)) < 1.5
    res, _ = GATE.check(str(out))
    r = {x["code"]: x for x in res}
    assert r["M2"]["result"] == "PASS", r["M2"]["got"]
    assert r["M3"]["result"] == "PASS"


def test_declared_drop_is_skipped_by_m2(tmp_path):
    """ห้องตรวจ Z10: ดรอปตั้งใจ (drops ใน cue, ramp ≥0.15 วิ) ต้องผ่าน M2; ดรอปที่ไม่ได้ประกาศ = FAIL"""
    if not shutil.which("ffmpeg"):
        pytest.skip("ffmpeg not installed")
    import soundfile as sf
    sf.write(tmp_path / "a.wav", music(20, seed=2), FS, subtype="FLOAT")
    c = {"file": str(tmp_path / "a.wav"), "start": 0, "end": 20, "fade_in": 1, "fade_out": 1,
         "drops": [{"t": 10, "db": -18, "ramp": 0.15, "hold": 0.4}]}
    bed, skip, _ = LA.place_music([c], 20 * FS)
    ref, _, _ = LA.place_music([{**c, "drops": []}], 20 * FS)
    assert any(a <= 10.1 and b >= 10.6 for a, b in skip)
    assert LA.music_report(bed, ref, skip, do_align=False)["slew_over"] == 0
    assert LA.music_report(bed, ref, [(0, 1), (19, 20)], do_align=False)["slew_over"] > 0
