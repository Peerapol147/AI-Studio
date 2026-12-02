#!/usr/bin/env python3
"""ด่านเสียงคลิปยาว หมวด M (docs/formula-long-v2.md A): จับ "เพลงแตกที่หูได้ยิน" ที่ qa.py C9 (นับ clip ≥0.999) จับไม่ได้

python3 tools/audio_gate_long.py <mix_dir> [--final <mp4|m4a>] [--json out.json] [--pre-render]

<mix_dir> ต้องมี (สร้างโดย tools/mix_long.py): mix.json (cues, master_gain_db, fade_zones), mix.wav, mix.m4a,
stem-voice.wav, stem-music.wav, stem-fx.wav (ก่อนมาสเตอร์: mix = 10^(master_gain/20) × ผลรวม stems)
--pre-render: ด่านก่อนเรนเดอร์ทั้งคลิป (M0 ต้องมี preview-30s.m4a และผู้ใช้อนุมัติใน approvals.json)

ทุกข้อ PASS/FAIL: exit 0 = ผ่านหมด, 1 = มี FAIL, 2 = รออนุมัติ (M0)
M1 ต้นทางเพลง: lossless (สเปกตรัมถึง ≥19 kHz) หรือ lossy ≥256 kbps; ไฟล์ lossless ที่ตัดที่ <17.5 kHz = แปลงจาก lossy (FAIL)
   ยอดแบน >500/นาที (มาสเตอร์แตกจากต้นทาง) = WARN ให้เปลี่ยนเพลง
M2 เพลงในมิกซ์เทียบต้นทาง: SDR ต่อ 100 ms ≥30 dB (≤0.5% หน้าต่างต่ำกว่า), ความชัน gain p99.9 ≤40 dB/วิ, สูงสุด ≤60, pumping ≤3/นาที
M3 มิกซ์ = ผลรวม stems × gain คงที่ (SDR ≥50 dB) → ไม่มี limiter/clipper/compressor แตะมิกซ์
M4 หลังถอด AAC: true peak (×4) ≤ -1.5 dBTP, ตัวอย่างเกิน 1.0 = 0, AAC ≥256 kbps
M5 duck: เพลงใต้เสียงพูดลง 5-9 dB จากช่วงไม่พูด; เสียงพูด − เพลง (มัธยฐานขณะพูด) ≥12 dB
M0 (--pre-render) ตัวอย่างเพลงในมิกซ์ 30 วิ มีจริง + approvals.json {"music_preview_approved": true, "preview_sha256": ...} ตรงไฟล์
"""
import hashlib
import json
import os
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import longaudio as LA  # noqa: E402

FLAT_WARN = 500  # ยอดแบน (≥3 ตัวอย่างที่ ≥0.99 FS) ต่อนาที — เกิน = WARN ให้เปลี่ยนเพลง (ห้องตรวจ Y5)
LOSSLESS = {"flac", "pcm_s16le", "pcm_s24le", "pcm_f32le", "pcm_s32le", "alac", "wavpack"}


def check(d, final=None, pre_render=False):
    man = json.load(open(os.path.join(d, "mix.json")))
    res = []
    put = lambda code, ok, rule, got: res.append({"code": code, "result": "PASS" if ok else "FAIL", "rule": rule, "got": got})
    # M1
    src = {}
    for c in man["cues"]:
        f = c["file"]
        if f in src:
            continue
        p = LA.probe(f)
        x = LA.decode(f, t=90)
        cut = LA.hf_cutoff(x)
        lossless = p["codec"] in LOSSLESS
        ok = (lossless and cut >= 19000) or (not lossless and p["kbps"] >= 256 and cut >= 17500)
        ftm = LA.flat_tops(x) / (len(x) / LA.FS / 60)
        src[f] = {"codec": p["codec"], "kbps": p["kbps"], "hf_cutoff": round(cut), "ok": bool(ok),
                  "flat_tops_per_min": round(ftm), "decoded_overs_90s": LA.overs(x), "hot_master": bool(ftm > FLAT_WARN)}
    hot = [os.path.basename(k) for k, v in src.items() if v["hot_master"]]
    m1 = {os.path.basename(k): v for k, v in src.items()}
    put("M1", all(v["ok"] for v in src.values()), "ต้นทางเพลง lossless ≥19 kHz หรือ lossy ≥256k (ห้ามแปลงซ้ำ)", m1)
    if hot and res[-1]["result"] == "PASS":
        res[-1]["result"] = "WARN"
        res[-1]["rule"] += f" · ยอดแบน >{FLAT_WARN}/นาที = มาสเตอร์แตกจากต้นทาง → เปลี่ยนเพลง: {hot}"
    # M2
    vs, _ = sf.read(os.path.join(d, "stem-voice.wav"), dtype="float32", always_2d=True)
    ms, _ = sf.read(os.path.join(d, "stem-music.wav"), dtype="float32", always_2d=True)
    fx, _ = sf.read(os.path.join(d, "stem-fx.wav"), dtype="float32", always_2d=True)
    n = min(len(vs), len(ms), len(fx))
    vs, ms, fx = vs[:n], ms[:n], fx[:n]
    # ต้นทางวางซ้ำด้วย gain ต่อ cue เดียวกับมิกซ์ (ไม่มี duck) — ครอสเฟดหลาย cue จึงเทียบได้ตรง
    ref, _, _ = LA.place_music(man["cues"], n, gains=man.get("cue_gain_db"))
    skip = [tuple(z) for z in man.get("fade_zones", [])]
    r = LA.music_report(ms, ref, skip)
    tot = max(1, int(len(ms) / LA.FS / 0.1))
    ok2 = r["sdr_low_windows"] <= 0.005 * tot and r["slew_p999"] <= LA.SLEW_MAX and r["slew_max"] <= 1.5 * LA.SLEW_MAX and r["pump_per_min"] <= 3
    put("M2", ok2, "เพลงเทียบต้นทาง: SDR<30 dB ≤0.5% หน้าต่าง · gain slew p99.9 ≤40 dB/s, max ≤60 · pumping ≤3/นาที", r)
    # M3
    m, _ = sf.read(os.path.join(d, "mix.wav"), dtype="float32", always_2d=True)
    m = m[:n]
    model = (vs + ms + fx) * 10 ** (man["master_gain_db"] / 20)
    resid = m - model
    sdr = float(10 * np.log10((model ** 2).sum() / ((resid ** 2).sum() + 1e-20)))
    big = np.abs(model) > 0.3
    gr = float((20 * np.log10(np.abs(m[big]) / np.abs(model[big]))).min()) if big.any() else 0.0
    put("M3", sdr >= 50, "มิกซ์ = stems × gain คงที่ (SDR ≥50 dB: ไม่มี limiter/clipper ที่กดเกิน ~0.5 dB)", {"sdr_db": round(sdr, 1), "max_gain_reduction_db": round(gr, 2)})
    # M4
    fa = final or os.path.join(d, "mix.m4a")
    dec = LA.decode(fa)
    pr = LA.probe(fa)
    tp, ov = LA.true_peak(dec), LA.overs(dec)
    put("M4", tp <= LA.TP_MAX and ov == 0 and pr["kbps"] >= 256, "หลังถอด AAC: TP ≤ -1.5 dBTP · เกิน 1.0 = 0 · ≥256 kbps",
        {"file": os.path.basename(fa), "true_peak": round(tp, 2), "overs": ov, "kbps": pr["kbps"], "lufs": round(LA.lufs(dec), 2)})
    # M5
    h = LA.FS // 10
    k = n // h
    db = lambda x: 10 * np.log10((x[:k * h] ** 2).reshape(k, h, -1).mean((1, 2)) + 1e-12)
    vr, br = db(vs), db(ms)
    speak = vr > -35
    quiet = vr < -55
    has_m = br > -70
    depth = float(np.median(br[quiet & has_m]) - np.median(br[speak & has_m])) if (quiet & has_m).sum() > 20 and (speak & has_m).sum() > 20 else None
    gap = float(np.median((vr - br)[speak & has_m])) if (speak & has_m).any() else None
    ok5 = depth is not None and 5 <= depth <= 9 and gap is not None and gap >= 12
    put("M5", ok5, "duck 5-9 dB จากช่วงไม่พูด · เสียงพูด−เพลง ขณะพูด ≥12 dB",
        {"duck_depth_db": None if depth is None else round(depth, 1), "speech_minus_music_db": None if gap is None else round(gap, 1)})
    status = 0 if all(x["result"] in ("PASS", "WARN") for x in res) else 1
    if pre_render:
        pv = os.path.join(d, "preview-30s.m4a")
        ap = os.path.join(d, "approvals.json")
        a = json.load(open(ap)) if os.path.exists(ap) else {}
        sha = hashlib.sha256(open(pv, "rb").read()).hexdigest() if os.path.exists(pv) else None
        ok0 = sha and a.get("music_preview_approved") is True and a.get("preview_sha256") == sha
        res.append({"code": "M0", "result": "PASS" if ok0 else ("WAIT" if sha else "FAIL"),
                    "rule": "ผู้ใช้ฟังตัวอย่างเพลงในมิกซ์ 30 วิ แล้วอนุมัติ (approvals.json ตรง sha256)", "got": {"preview": bool(sha), "sha256": sha, "approvals": a}})
        if not ok0 and status == 0:
            status = 2 if sha else 1
    return res, status


def main():
    d = sys.argv[1]
    final = sys.argv[sys.argv.index("--final") + 1] if "--final" in sys.argv else None
    res, st = check(d, final, "--pre-render" in sys.argv)
    for x in res:
        print(f"{x['code']} {x['result']:4} {x['rule']}\n     {json.dumps(x['got'], ensure_ascii=False)}")
    if "--json" in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), ensure_ascii=False, indent=1)
    print("ผล:", {0: "ผ่าน", 1: "ไม่ผ่าน", 2: "รอผู้ใช้อนุมัติตัวอย่าง 30 วิ"}[st])
    sys.exit(st)


if __name__ == "__main__":
    main()
