#!/usr/bin/env python3
"""เสียงคลิปยาว v2 (docs/formula-long-v2.md หมวด A): ห่วงโซ่เพลงที่ไม่แตก + ตัววัดที่จับ "แตกที่หูได้ยิน"

ใช้เป็นไลบรารี (tools/mix_long.py, tools/audio_gate_long.py) — ไม่มี CLI ของตัวเอง

หลักการ (พิสูจน์ใน docs/dev-long-v2-REPORT.md):
- เพลงถอดรหัสครั้งเดียวเป็น float32 48 kHz (soxr) ไม่ encode ซ้ำ ไม่ผ่าน adeclip/limiter/compressor
- duck = เส้น gain ที่คำนวณล่วงหน้าจากเสียงพูด (มองล่วงหน้า + hold + ramp ช้า) จำกัดความชัน ≤ SLEW_MAX dB/วิ
  → เพลงถูกคูณด้วย gain ที่เปลี่ยนช้ากว่า ~5 Hz เท่านั้น ไม่มี sideband/ความเพี้ยน
- ระดับรวมตั้งด้วย gain คงที่ตัวเดียว; true peak หลังถอด AAC ≤ -1.5 dBTP ด้วยการลด gain ไม่ใช่ limiter
"""
import json
import math
import os
import subprocess

import numpy as np

FS = 48000
FF = os.environ.get("FFMPEG", "ffmpeg")

# ---- ค่าตั้งต้น (สเปก formula-long-v2 A) ----
VOICE_LUFS = -16.0        # เสียงพูดก่อนมาสเตอร์
BED_LU_UNDER = 7.0        # เพลงช่วงไม่พูด = เสียงพูด −7 LU (≈ -23 LUFS: qa-long C9 -18~-24 ได้ยินชัด)
DUCK_DB = 7.0             # ใต้เสียงพูดลงอีก 7 dB (qa-long C8 6-8) → ห่างเสียงพูด ~13 LU (C5 ≥12)
LOOKAHEAD = 0.25          # เริ่มลงก่อนคำแรก 0.25 วิ
ATTACK = 0.40             # ลงเต็มใน 0.40 วิ (raised-cosine)
RELEASE = 1.20            # ขึ้นกลับใน 1.2 วิ
HOLD = 0.70               # ช่องหยุด <0.7 วิ ไม่ปล่อยเพลงขึ้น (กัน pumping ระหว่างคำ)
SLEW_MAX = 40.0           # dB/วิ เพดานความชันของ gain เพลง (ทั้งระบบ)
TARGET_LUFS = -15.0       # มิกซ์รวม (qa-long C1 -14..-16)
TP_MAX = -1.5             # dBTP หลังถอด AAC
AAC_KBPS = 320            # ≥256
VOICE_CEIL = -3.5         # dBTP ยอดเสียงพูดหลังมาสเตอร์ (คุมด้วย voice_peak_control เฉพาะเสียงพูด)


# ------------------------------------------------------------------ I/O
def decode(path, ss=0.0, t=None, sr=FS, ch=2):
    """ถอดรหัสเป็น float32 (ไม่ clamp) ด้วย soxr precision 28"""
    a = [FF, "-v", "error", "-nostdin"]
    if ss:
        a += ["-ss", f"{ss:.6f}"]
    if t:
        a += ["-t", f"{t:.6f}"]
    a += ["-i", path, "-af", f"aresample={sr}:resampler=soxr:precision=28", "-ac", str(ch), "-f", "f32le", "-"]
    r = subprocess.run(a, capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, ch).copy()


def write_wav(path, x, sr=FS):
    import soundfile as sf
    sf.write(path, x.astype(np.float32), sr, subtype="FLOAT")


def probe(path):
    """สตรีมเสียงแรก (-select_streams a:0) — mp4 ไม่อ่าน bitrate ของวิดีโอ (ห้องตรวจ Y3)"""
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                        "format=bit_rate:stream=codec_name,sample_rate,bit_rate", "-of", "json", path],
                       capture_output=True, text=True, check=True).stdout
    j = json.loads(o)
    if not j.get("streams"):
        raise ValueError(f"ไม่มีสตรีมเสียง: {path}")
    s = j["streams"][0]
    br = s.get("bit_rate") or (j["format"].get("bit_rate") if not path.lower().endswith((".mp4", ".mov", ".mkv")) else 0) or 0
    return {"codec": s["codec_name"], "sr": int(s.get("sample_rate", 0)), "kbps": int(br) // 1000}


def encode_aac(x, out, kbps=AAC_KBPS, sr=FS):
    tmp = out + ".tmp.wav"
    write_wav(tmp, x, sr)
    subprocess.run([FF, "-v", "error", "-y", "-i", tmp, "-c:a", "aac", "-b:a", f"{kbps}k", "-ar", str(sr), out], check=True)
    os.remove(tmp)


# ------------------------------------------------------------------ วัด
def lufs(x, sr=FS):
    """BS.1770 integrated (K-weight + gate) — ตรงกับ ffmpeg ebur128 ±0.1"""
    from scipy.signal import lfilter
    x = np.atleast_2d(x.T).T
    # K-weighting @48k (ITU-R BS.1770-4 coefficients)
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    if sr != 48000:
        raise ValueError("lufs() ต้องการ 48 kHz")
    y = lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)
    blk, hop = int(0.4 * sr), int(0.1 * sr)
    n = (len(y) - blk) // hop + 1
    if n <= 0:
        return -70.0
    ms = np.array([np.mean(y[i * hop:i * hop + blk] ** 2, axis=0).sum() for i in range(n)])
    lk = -0.691 + 10 * np.log10(ms + 1e-12)
    g = ms[lk > -70]
    if not len(g):
        return -70.0
    rel = -0.691 + 10 * np.log10(g.mean()) - 10
    g2 = ms[(lk > -70) & (lk > rel)]
    return float(-0.691 + 10 * np.log10(g2.mean()))


def true_peak(x, os_=4):
    """true peak (dBTP) แบบ oversample ×4 (polyphase) ตาม BS.1770"""
    from scipy.signal import resample_poly
    x = np.atleast_2d(x.T).T
    m = 0.0
    step = FS * 20
    for i in range(0, len(x), step):
        seg = x[max(0, i - 64):i + step + 64]
        m = max(m, float(np.abs(resample_poly(seg, os_, 1, axis=0)).max()))
    return 20 * math.log10(m + 1e-12)


def overs(x, lim=1.0):
    """ตัวอย่างที่เกินเต็มสเกลหลังถอดรหัส (float) = จะ clip ในเครื่องเล่นแบบ int"""
    return int((np.abs(x) > lim).sum())


def flat_tops(x, thr=0.99, run=3):
    a = np.abs(x) >= thr
    k = a[run - 1:].copy()
    for j in range(1, run):
        k &= a[run - 1 - j:len(a) - j]
    return int(k.sum())


def hf_cutoff(x, sr=FS):
    """ความถี่ที่สเปกตรัมเฉลี่ยตกต่ำกว่ายอดช่วง 2-8 kHz เกิน 60 dB (หาขอบ lowpass ของ mp3 128k ≈ 16 kHz)"""
    from scipy.signal import welch
    m = x.mean(1) if x.ndim > 1 else x
    f, p = welch(m[: sr * 60], sr, nperseg=8192)
    pdb = 10 * np.log10(p + 1e-20)
    ref = np.median(pdb[(f > 2000) & (f < 8000)])
    above = np.where(pdb > ref - 60)[0]
    return float(f[above.max()]) if len(above) else 0.0


def _frames(n, win=1920, hop=480):
    return range(0, max(1, n - win), hop)


def gain_track(y, s, win=1920, hop=480, floor_db=-50.0):
    """gain ที่ถูกคูณเข้ากับเพลง: LS fit ต่อเฟรม 40 ms ทุก 10 ms → (t, g_db) ; เฟรมที่ต้นทางเบากว่า floor = NaN"""
    from scipy.signal import fftconvolve
    n = min(len(y), len(s))
    w2 = np.hanning(win) ** 2
    p = (y[:n].astype(np.float64) * s[:n]).sum(1)
    q = (s[:n].astype(np.float64) ** 2).sum(1)
    P = fftconvolve(p, w2, "valid")[::hop]
    Q = fftconvolve(q, w2, "valid")[::hop]
    ts = (np.arange(len(P)) * hop + win / 2) / FS
    rms = 10 * np.log10(Q / w2.sum() / s.shape[1] + 1e-20)
    g = np.where(rms >= floor_db, 20 * np.log10(np.abs(P / np.maximum(Q, 1e-30)) + 1e-9), np.nan)
    return ts, g


def residual_sdr(y, s, ts, gdb, win_s=0.1, floor_db=-50.0):
    """เพลงที่ผ่านห่วงโซ่ (y) เทียบ "ต้นทาง × gain ช้า" → SDR ต่อหน้าต่าง 100 ms (dB) — ต่ำ = มีของเพี้ยน/เสียงแปลกปลอมเพิ่ม"""
    n = min(len(y), len(s))
    t = np.arange(n) / FS
    ok = ~np.isnan(gdb)
    if ok.sum() < 2:
        return np.array([])
    g = 10 ** (np.interp(t, ts[ok], gdb[ok]) / 20)[:, None]
    model = s[:n] * g
    r = y[:n] - model
    w = int(win_s * FS)
    k = n // w
    pm = (model[:k * w] ** 2).reshape(k, w, -1).sum((1, 2))
    pr = (r[:k * w] ** 2).reshape(k, w, -1).sum((1, 2))
    sm = 10 * np.log10(pm / (w * model.shape[1]) + 1e-20)
    sdr = 10 * np.log10((pm + 1e-20) / (pr + 1e-20))
    return sdr[sm > floor_db]


def slew(ts, gdb, skip=None):
    """ความชันของ gain (dB/วิ) ระหว่างเฟรมที่ใช้ได้ (ข้ามช่วง skip = [(a,b)] เช่นเฟดเข้า/ออกที่ประกาศไว้)"""
    d = np.abs(np.diff(gdb)) / np.diff(ts)
    tm = (ts[1:] + ts[:-1]) / 2
    ok = ~np.isnan(d)
    for a, b in (skip or []):
        ok &= ~((tm >= a) & (tm <= b))
    return d[ok], tm[ok]


def pumping(ts, gdb, amp=2.0, max_cycle=2.0):
    """นับรอบ ลง→ขึ้น ≥amp dB ที่จบใน max_cycle วิ (เพลงปั๊มขึ้นลงระหว่างคำ) — คืน (จำนวน, เวลา)"""
    ok = ~np.isnan(gdb)
    t, g = ts[ok], gdb[ok]
    if len(g) < 3:
        return 0, []
    # zigzag: จุดยอด/จุดต่ำที่เปลี่ยนทิศเกิน amp dB
    ext = []  # (t, g, +1 ยอด / -1 ต่ำ)
    hi_, lo_ = (t[0], g[0]), (t[0], g[0])
    state = 0
    for ti, gi in zip(t[1:], g[1:]):
        if gi > hi_[1]:
            hi_ = (ti, gi)
        if gi < lo_[1]:
            lo_ = (ti, gi)
        if state >= 0 and gi < hi_[1] - amp:
            ext.append((*hi_, 1))
            state, lo_ = -1, (ti, gi)
        elif state <= 0 and gi > lo_[1] + amp:
            ext.append((*lo_, -1))
            state, hi_ = 1, (ti, gi)
    ext.append((*hi_, 1) if state == 1 else (*lo_, -1))
    ev = []
    for (t0, g0, k0), (t1, g1, k1), (t2, g2, k2) in zip(ext, ext[1:], ext[2:]):
        if k0 == 1 and k1 == -1 and k2 == 1 and t2 - t0 <= max_cycle:
            ev.append(round(float(t1), 2))
    return len(ev), ev


def spectral_diff(y, s, sr=FS):
    """ต่างของสเปกตรัมเฉลี่ย 1/3 ออกเทฟ (หลังปรับระดับ) ระหว่างผ่านห่วงโซ่ vs ต้นทาง → (สูงสุด |dB| 40 Hz-16 kHz, HF>16k dB)"""
    from scipy.signal import welch
    n = min(len(y), len(s))
    f, py = welch(y[:n].mean(1), sr, nperseg=8192)
    _, ps = welch(s[:n].mean(1), sr, nperseg=8192)
    py = py / (py[(f > 200) & (f < 4000)].sum() + 1e-30)
    ps = ps / (ps[(f > 200) & (f < 4000)].sum() + 1e-30)
    worst = 0.0
    fc = 40.0
    while fc < 16000:
        b = (f >= fc / 2 ** (1 / 6)) & (f < fc * 2 ** (1 / 6))
        if b.any():
            worst = max(worst, abs(10 * math.log10((py[b].sum() + 1e-30) / (ps[b].sum() + 1e-30))))
        fc *= 2 ** (1 / 3)
    hb = (f > 16000) & (f < 20000)
    hf = 10 * math.log10((py[hb].sum() + 1e-30) / (ps[hb].sum() + 1e-30))
    return worst, hf


def align(y, s, max_lag=4096):
    """เลื่อน s ให้ตรง y (cross-correlation บนช่วงที่ดังสุด 4 วิ) → s ที่เลื่อนแล้ว, lag (ตัวอย่าง)"""
    from scipy.signal import correlate
    n = min(len(y), len(s))
    h = FS
    c2 = np.concatenate([[0.0], np.cumsum(s[:n].mean(1).astype(np.float64) ** 2)])
    e = (c2[4 * h:] - c2[:-4 * h])[::h // 10]  # พลังงานเลื่อน 4 วิ (cumsum; ห้องตรวจ Z1)
    i = int(np.argmax(e)) * (h // 10)
    a, b = i, min(n, i + 4 * h)
    yy = y[max(0, a - max_lag):b + max_lag].mean(1)
    ss = s[a:b].mean(1)
    c = np.abs(correlate(yy, ss, mode="valid", method="fft"))
    off = a - max(0, a - max_lag)
    lags = np.arange(len(c)) - off
    cand = np.where(c >= 0.99 * c.max())[0]  # เพลงที่ซ้ำเป็นคาบมีหลายยอดเท่ากัน → เลือกยอดที่ใกล้ 0 ที่สุด
    lag = int(lags[cand[np.argmin(np.abs(lags[cand]))]])
    if lag > 0:
        s2 = np.concatenate([np.zeros((lag, s.shape[1]), s.dtype), s])[:len(s)]
    elif lag < 0:
        s2 = np.concatenate([s[-lag:], np.zeros((-lag, s.shape[1]), s.dtype)])
    else:
        s2 = s
    return s2, lag


def music_report(y, s, skip=None, do_align=True):
    """รายงานความสะอาดของเพลง 1 ชิ้นเทียบต้นทาง (ใช้ทั้งใน gate และในรายงานไล่ห่วงโซ่)"""
    if do_align:
        s, _ = align(y, s)
    ts, gdb = gain_track(y, s)
    sdr = residual_sdr(y, s, ts, gdb)
    sl, slt = slew(ts, gdb, skip)
    npump, pev = pumping(ts, gdb)
    sd, hf = spectral_diff(y, s)
    dur = len(y) / FS
    return {
        "sdr_p1": round(float(np.percentile(sdr, 1)), 1) if len(sdr) else None,
        "sdr_median": round(float(np.median(sdr)), 1) if len(sdr) else None,
        "sdr_low_windows": int((sdr < 30).sum()),
        "slew_p999": round(float(np.percentile(sl, 99.9)), 1) if len(sl) else 0.0,
        "slew_max": round(float(sl.max()), 1) if len(sl) else 0.0,
        "slew_over": int((sl > SLEW_MAX).sum()),
        "slew_over_at": [round(float(x), 2) for x in slt[sl > SLEW_MAX][:8]],
        "pump_per_min": round(npump / dur * 60, 1),
        "pump_at": pev[:8],
        "spec_diff_db": round(sd, 1),
        "hf_16k_db": round(hf, 1),
        "gain_range_db": [round(float(np.nanmin(gdb)), 1), round(float(np.nanmax(gdb)), 1)] if np.isfinite(gdb).any() else None,
    }


# ------------------------------------------------------------------ ห่วงโซ่ใหม่
def voice_activity(v, sr=FS, thr_db=-38.0):
    """เปิด/ปิดต่อเฟรม 10 ms จาก RMS เสียงพูด (เทียบระดับหลังตั้ง VOICE_LUFS)"""
    m = v.mean(1) if v.ndim > 1 else v
    h = sr // 100
    k = len(m) // h
    r = 20 * np.log10(np.sqrt((m[:k * h].reshape(k, h) ** 2).mean(1)) + 1e-9)
    return r > thr_db


def duck_curve(active, n, sr=FS, depth=DUCK_DB, look=LOOKAHEAD, attack=ATTACK, release=RELEASE, hold=HOLD):
    """เส้น gain (dB, ต่อ sample) สำหรับเพลง: 0 ตอนไม่พูด, -depth ตอนพูด
    hold: ช่องหยุดสั้นกว่า hold ถือว่ายังพูด (ไม่ปั๊ม) · มองล่วงหน้า look · ramp raised-cosine ช้า"""
    h = sr // 100
    a = active.copy()
    # เติมช่องหยุดสั้น
    hk = int(hold * 100)
    i = 0
    while i < len(a):
        if not a[i]:
            j = i
            while j < len(a) and not a[j]:
                j += 1
            if 0 < i and j < len(a) and j - i < hk:
                a[i:j] = True
            i = j
        else:
            i += 1
    # มองล่วงหน้า: เลื่อนจุดเริ่มพูดมาก่อน look
    lk = int(look * 100)
    a2 = a.copy()
    for k_ in range(1, lk + 1):
        a2[:-k_] |= a[k_:]
    tgt = np.where(a2, -depth, 0.0)
    # ramp แบบจำกัดความชัน (ลง: depth/attack, ขึ้น: depth/release) → แล้วเกลี่ยมุมด้วย hann
    dn, up = depth / attack / 100, depth / release / 100
    g = np.zeros(len(tgt))
    cur = 0.0
    for i, t_ in enumerate(tgt):
        cur = max(t_, cur - dn) if t_ < cur else min(t_, cur + up)
        g[i] = cur
    ker = np.hanning(max(3, int(0.15 * 100)))
    g = np.convolve(np.pad(g, (len(ker), len(ker)), mode="edge"), ker / ker.sum(), "same")[len(ker):-len(ker)]
    gs = np.interp(np.arange(n) / sr, (np.arange(len(g)) + 0.5) / 100, g)
    return gs.astype(np.float32)


def voice_peak_control(v, ceil_lin, hold=0.1, smooth=0.02):
    """คุมยอดเสียงพูด (ไม่ใช้กับเพลง): gain = hann(min-filter(ceil/|x|, hold), smooth) ≤ ที่ต้องการทุกจุด
    ใช้ envelope แบบ oversample ×4 (กันยอดระหว่างตัวอย่าง) · คืน (เสียงพูด, gain reduction สูงสุด dB)"""
    from scipy.ndimage import minimum_filter1d
    from scipy.signal import resample_poly
    env = np.abs(resample_poly(v, 4, 1, axis=0)).max(1)
    env = env[: len(v) * 4].reshape(-1, 4).max(1)
    req = np.minimum(1.0, ceil_lin / np.maximum(env, 1e-9))
    if req.min() >= 1.0:
        return v, 0.0
    g = minimum_filter1d(req, int(hold * FS), mode="nearest")
    k = np.hanning(int(smooth * FS))
    g = np.convolve(np.pad(g, len(k), mode="edge"), k / k.sum(), "same")[len(k):-len(k)]
    g = np.minimum(g, 1.0).astype(np.float32)
    return v * g[:, None], float(20 * np.log10(g.min()))


def place_music(cues, n, sr=FS, target=None, gains=None):
    """cues = [{file, start, end, src_offset, gain_db?, fade_in?, fade_out?, drops?}] → (bed float, skip zones, gain ต่อ cue)
    ระดับตั้ง "ต่อ cue ก่อนรวม" (ไม่คูณหางของ cue อื่นที่ครอสเฟดซ้อนกัน):
      target ให้มา → gain = target − LUFS(cue) + gain_db  ·  gains ให้มา → ใช้ค่านั้นตรงๆ (ด่านสร้างต้นทางซ้ำ)  ·  ไม่ให้ → gain_db
    ครอสเฟด equal-power ตาม fade_in/fade_out · drops = [{"t": วิบนไทม์ไลน์, "db": -12, "ramp": ≥0.15, "hold": 0.4}] ดรอปตั้งใจ
    (ramp raised-cosine ≥0.15 วิ แล้วประกาศเป็น skip zone ให้ด่าน M2)"""
    bed = np.zeros((n, 2), np.float32)
    skip, applied = [], []
    for i, c in enumerate(cues):
        st, en = float(c["start"]), float(c["end"])
        fi, fo = float(c.get("fade_in", 1.5)), float(c.get("fade_out", 2.0))
        x = decode(c["file"], ss=float(c.get("src_offset", 0.0)), t=en - st + 0.1)
        L = min(len(x), int((en - st) * sr), n - int(st * sr))
        x = x[:L]
        if gains is not None:
            g = float(gains[i])
        elif target is not None:
            g = target - (lufs(x) if L > sr else -70.0) + float(c.get("gain_db", 0.0))
        else:
            g = float(c.get("gain_db", 0.0))
        applied.append(round(g, 2))
        x = x * (10 ** (g / 20))
        t = np.arange(L) / sr
        env = np.ones(L, np.float32)
        if fi > 0:
            k = t < fi
            env[k] = np.sin(0.5 * np.pi * t[k] / fi)
        if fo > 0:
            k = t > (L / sr - fo)
            env[k] = np.minimum(env[k], np.sin(0.5 * np.pi * (L / sr - t[k]) / fo))
        for d in c.get("drops", []):
            r = max(0.15, float(d.get("ramp", 0.3)))
            h, db, t0 = float(d.get("hold", 0.4)), float(d["db"]), float(d["t"]) - st
            gd = np.zeros(L)
            up = (t >= t0) & (t < t0 + r)
            gd[up] = db * (0.5 - 0.5 * np.cos(np.pi * (t[up] - t0) / r))
            gd[(t >= t0 + r) & (t < t0 + r + h)] = db
            dn = (t >= t0 + r + h) & (t < t0 + 2 * r + h)
            gd[dn] = db * (0.5 + 0.5 * np.cos(np.pi * (t[dn] - t0 - r - h) / r))
            env *= (10 ** (gd / 20)).astype(np.float32)
            skip.append((st + t0, st + t0 + 2 * r + h))
        a = int(st * sr)
        bed[a:a + L] += x * env[:, None]
        skip += [(st, st + fi), (st + L / sr - fo, st + L / sr)]
    return bed, skip, applied


def mix(voice_path, cues, out_dir, sfx=None, target=TARGET_LUFS, tp_max=TP_MAX, kbps=AAC_KBPS, tail=0.0):
    """ห่วงโซ่ใหม่ (float ตลอด): เสียงพูดผู้ใช้ (ตัดมาแล้ว ไม่แตะเวลา) + เพลง duck นุ่ม + sfx → mix.wav + mix.m4a + stems + manifest"""
    os.makedirs(out_dir, exist_ok=True)
    v = decode(voice_path)
    vl = lufs(v)
    v = v * 10 ** ((VOICE_LUFS - vl) / 20)
    n = len(v) + int(tail * FS)
    v = np.concatenate([v, np.zeros((n - len(v), 2), np.float32)])
    # ระดับเพลงต่อ cue (ตั้งก่อนรวม): ช่วงไม่พูด = VOICE_LUFS − BED_LU_UNDER แล้วบวก gain_db ของ cue
    bed, skip, gains = place_music(cues, n, target=VOICE_LUFS - BED_LU_UNDER)
    act = voice_activity(v)
    gd = duck_curve(act, n)
    bed_d = bed * (10 ** (gd / 20))[:, None]
    fx = np.zeros_like(v)
    for e in (sfx or []):
        x = decode(e["file"]) * 10 ** (float(e.get("gain_db", -12)) / 20)
        a = int(float(e["t"]) * FS)
        L = min(len(x), n - a)
        fx[a:a + L] += x[:L]
    G = target - lufs(v + bed_d + fx)
    # คุมยอดเฉพาะเสียงพูด (เพลงไม่ผ่าน limiter): ยอด true peak ของเสียงพูดหลังมาสเตอร์ ≤ VOICE_CEIL
    vgr = 0.0
    for _ in range(2):
        v, gr_ = voice_peak_control(v, 10 ** ((VOICE_CEIL - G) / 20))
        vgr = min(vgr, gr_)
        G = target - lufs(v + bed_d + fx)
    raw = v + bed_d + fx
    m = raw * 10 ** (G / 20)
    # true peak หลังถอด AAC ≤ tp_max: ลด gain ทั้งก้อน (ไม่ limiter) วนจนผ่าน (สูงสุด 3 dB)
    m4a = os.path.join(out_dir, "mix.m4a")
    cut = 0.0
    for _ in range(8):
        mm = m * 10 ** (-cut / 20)
        encode_aac(mm, m4a, kbps)
        dec = decode(m4a)
        tp = true_peak(dec)
        if tp <= tp_max and overs(dec) == 0:
            break
        cut += max(0.5, tp - tp_max + 0.2)
    m = m * 10 ** (-cut / 20)
    write_wav(os.path.join(out_dir, "mix.wav"), m)
    # stems = ก่อนมาสเตอร์ (มิกซ์ = master_gain × ผลรวม stems) — ข้อตกลงเดียวกับ audio_gate_long.py
    write_wav(os.path.join(out_dir, "stem-voice.wav"), v)
    write_wav(os.path.join(out_dir, "stem-music.wav"), bed_d)
    write_wav(os.path.join(out_dir, "stem-fx.wav"), fx)
    man = {"spec": "formula-long-v2 A", "voice": voice_path, "voice_lufs_in": round(vl, 2), "cues": cues, "cue_gain_db": gains,
           "master_gain_db": round(G - cut, 2), "tp_cut_db": round(cut, 2), "duck": {"depth": DUCK_DB, "lookahead": LOOKAHEAD,
           "attack": ATTACK, "release": RELEASE, "hold": HOLD}, "fade_zones": skip, "aac_kbps": kbps,
           "voice_peak_gr_db": round(vgr, 2), "lufs": round(lufs(dec), 2), "true_peak_aac": round(tp, 2), "overs_aac": overs(dec)}
    json.dump(man, open(os.path.join(out_dir, "mix.json"), "w"), ensure_ascii=False, indent=1)
    return man


# ------------------------------------------------------------------ ตัวอย่าง 30 วิ (ด่านบังคับก่อนเรนเดอร์ทั้งคลิป)
def preview(out_dir, dur=30.0, music_only=10.0, kbps=AAC_KBPS):
    """ตัดจาก mix.wav: ช่วงเพลงดังสุดที่ไม่มีเสียงพูด (music_only วิ) + ช่วงพูดทับเพลงที่เพลงดังสุด (ที่เหลือ) → preview-30s.m4a"""
    import soundfile as sf
    m, _ = sf.read(os.path.join(out_dir, "mix.wav"), dtype="float32")
    b, _ = sf.read(os.path.join(out_dir, "stem-music.wav"), dtype="float32")
    v, _ = sf.read(os.path.join(out_dir, "stem-voice.wav"), dtype="float32")
    h = FS // 10
    k = len(m) // h
    pb = (b[:k * h] ** 2).reshape(k, h, 2).mean((1, 2))
    pv = (v[:k * h] ** 2).reshape(k, h, 2).mean((1, 2))
    quiet = 10 * np.log10(pv + 1e-12) < -50
    w1, w2 = int(music_only * 10), int((dur - music_only) * 10)

    def best(mask, w):
        sc = np.convolve(np.where(mask, pb, -1e3), np.ones(w), "valid")
        i = int(np.argmax(sc))
        return i, sc[i] > 0

    i1, ok1 = best(quiet, w1)
    i2, _ = best(~quiet, w2)
    if not ok1:  # ไม่มีช่วงเพลงล้วนยาวพอ → ใช้ช่วงเพลงล้วนที่ยาวที่สุด
        i1 = int(np.argmax(np.where(quiet, pb, 0)))
    xf = int(0.3 * FS)
    a = m[i1 * h:(i1 + w1) * h].copy()
    c = m[i2 * h:(i2 + w2) * h].copy()
    r = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
    a[-xf:] *= 1 - r
    c[:xf] *= r
    y = np.concatenate([a[:-xf], a[-xf:] + c[:xf], c[xf:]])
    out = os.path.join(out_dir, "preview-30s.m4a")
    encode_aac(y, out, kbps)
    info = {"file": out, "music_only_from": round(i1 / 10, 1), "speech_from": round(i2 / 10, 1), "dur": round(len(y) / FS, 2), "kbps": kbps}
    json.dump(info, open(os.path.join(out_dir, "preview-30s.json"), "w"), indent=1)
    return info
