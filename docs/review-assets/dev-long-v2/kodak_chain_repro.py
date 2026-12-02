#!/usr/bin/env python3
"""จำลองห่วงโซ่เพลง Kodak RC12 (branch claude/ep-2026-11-29-knowledge-kodak-long, edit/assemble.py `audio` + รอบ 2)
ทีละขั้น แล้ววัดว่าขั้นไหนทำเพลงเพี้ยน (ใช้ tools/longaudio.py)

python3 kodak_chain_repro.py <master.flac> <voice> <out_dir> [--mp3k 128] [--src-offset 28] [--voice-at 18] [--dur 60]

ห้ามใช้ทำคลิปจริง — เป็นหลักฐานเท่านั้น (พารามิเตอร์คัดลอกจาก assemble.py บรรทัด 683-843, 905-1047)
"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
import longaudio as LA  # noqa: E402

FF = "ffmpeg"


def loud(path):  # = assemble.loud (ffmpeg ebur128)
    o = subprocess.run([FF, "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float([l for l in o.splitlines() if l.strip().startswith("I:")][-1].split()[1])


def main():
    master, voice, R = sys.argv[1:4]
    arg = lambda k, d: float(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
    mp3k, off, vat, DUR = int(arg("--mp3k", 128)), arg("--src-offset", 28.0), arg("--voice-at", 18.0), arg("--dur", 60.0)
    os.makedirs(R, exist_ok=True)
    sr = LA.FS
    # K1 ไฟล์ส่งแบบ Pixabay: mp3 (ต้นทางที่ Kodak ใช้)
    src = f"{R}/k1-source.mp3"
    subprocess.run([FF, "-v", "error", "-y", "-i", master, "-c:a", "libmp3lame", "-b:a", f"{mp3k}k", src], check=True)
    # เสียงพูดวางที่ vat บนไทม์ไลน์ DUR วิ
    vtl = f"{R}/voice-tl.wav"
    subprocess.run([FF, "-v", "error", "-y", "-i", voice, "-af", f"aresample=48000,adelay={int(vat*1000)}:all=1,apad=whole_dur={DUR}",
                    "-ac", "2", "-t", str(DUR), "-c:a", "pcm_f32le", vtl], check=True)
    vl = loud(vtl)
    # ---- K2 กราฟ ffmpeg ของ assemble.audio() (ช่วงเพลงเดียว: fin 1.5, fout 3.5) ----
    VEND = DUR
    du = DUR
    ml = float(subprocess.run([FF, "-hide_banner", "-nostats", "-ss", str(off), "-t", str(min(du, 120)), "-i", src, "-af", "ebur128",
                               "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split()[0])
    g = -20.0 - ml
    fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={-16 - vl:.2f}dB,apad=whole_dur={VEND}[vo]",
          "[vo]asplit=3[voice][sc][voS]",
          f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{du:.3f},volume={g:.2f}dB,afade=t=in:d=1.5,"
          f"afade=t=out:st={du - 3.5:.3f}:d=3.5,adelay=0|0[m0]",
          f"[m0]amix=inputs=1:normalize=0,apad=whole_dur={VEND}[bed]",
          f"[sc]atrim=start=0.15,asetpts=PTS-STARTPTS,apad=whole_dur={VEND}[scl]",
          "[bed][scl]sidechaincompress=threshold=0.04:ratio=3:attack=60:release=350:knee=4:makeup=1[duck]",
          "[duck]asplit=2[duckS][bedpre]"]
    # สำเนาเพลงก่อน duck (อ้างอิงของขั้น K2) — กราฟเดียวกันแต่ไม่ duck
    fc_pre = fc[:4] + ["[voice]anullsink", "[sc]anullsink", "[voS]anullsink"]
    sc = f"{R}/k.ffscript"
    open(sc, "w").write(";\n".join(fc[:-1] + ["[duck]anull[duckS]", "[voice]anullsink"]))
    subprocess.run([FF, "-v", "error", "-y", "-i", vtl, "-ss", f"{off:.2f}", "-t", f"{du + 0.5:.2f}", "-i", src, "-filter_complex_script", sc,
                    "-map", "[voS]", "-c:a", "pcm_f32le", f"{R}/stem-voice.wav", "-map", "[duckS]", "-c:a", "pcm_f32le", f"{R}/k2-bed.wav"], check=True)
    open(sc, "w").write(";\n".join(fc_pre))
    subprocess.run([FF, "-v", "error", "-y", "-i", vtl, "-ss", f"{off:.2f}", "-t", f"{du + 0.5:.2f}", "-i", src, "-filter_complex_script", sc,
                    "-map", "[bed]", "-c:a", "pcm_f32le", f"{R}/k1-bed-nodsp.wav"], check=True)
    vs, _ = sf.read(f"{R}/stem-voice.wav", dtype="float32")
    bs, _ = sf.read(f"{R}/k2-bed.wav", dtype="float32")
    n = min(len(vs), len(bs))
    vs, bs = vs[:n], bs[:n]
    fx = np.zeros_like(vs)
    st = {"k1": sf.read(f"{R}/k1-bed-nodsp.wav", dtype="float32")[0][:n], "k2": bs.copy()}
    # ---- K3 รอบ 2: กดเพลง -13 dB ทีละ 1.2 วิ (เกลี่ย 150 ms) ----
    w = int(0.4 * sr)
    k = n // w
    rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x[:k * w, 0].reshape(k, w) ** 2, axis=1)) + 1e-9)
    vr, br = rms(vs), rms(bs)
    bad = np.where((vr > -30) & ((vr - br) < 8))[0]
    env = np.ones(n, np.float32)
    for i in bad:
        env[max(0, int((i * 0.4 - 0.4) * sr)):min(n, int((i * 0.4 + 0.8) * sr))] = 0.22
    ker = np.hanning(int(0.15 * sr)).astype(np.float32)
    env = np.convolve(env, ker / ker.sum(), "same").astype(np.float32)
    bs = bs * env[:, None]
    st["k3"] = bs.copy()
    # ---- K4 leveler 50 ms (คัดลอกตรง) ----
    drop = np.ones(n, np.float32)
    w2 = int(0.05 * sr)
    k2 = n // w2
    tt = np.arange(k2) * w2 / sr
    dk = drop[:k2 * w2].reshape(k2, w2).min(1)
    pw = lambda x: np.mean(x[:k2 * w2, 0].reshape(k2, w2) ** 2, axis=1)
    pm = lambda x: np.mean(x[:k2 * w2].mean(1).reshape(k2, w2) ** 2, axis=1)
    v4 = 10 * np.log10(np.convolve(pw(vs), np.ones(8) / 8, "same") + 1e-12)
    ok_ = (tt > 1.5) & (tt < n / sr - 5)
    lo = np.where(dk > 0.9, -33.0, -34.0)
    hi = np.where(v4 > -30, np.maximum(v4 - 8.5, lo), 0.0)
    tot = np.zeros(k2)
    for it_ in range(14):
        bb = 10 * np.log10(pw(bs) + 1e-12)
        bm = 10 * np.log10(pm(bs) + 1e-12)
        mx = 10 * np.log10(pm(vs + bs + fx) + 1e-12)
        up = np.where((mx < lo + 0.5) & (bm > -75), np.minimum(lo + 1.0 - bm, 24 - tot), 0)
        dn = np.where(bb > hi, hi - 0.5 - bb, 0)
        need = np.where(ok_, np.where(up > 0, np.maximum(up, 0), np.maximum(dn, -20 - tot)), 0)
        if not (np.abs(need) > 0.3).any():
            break
        tot += need
        fl = np.concatenate([np.repeat(10 ** (need / 20), w2), np.ones(n - k2 * w2)]).astype(np.float32)
        kf = np.hanning(int(0.05 * sr)).astype(np.float32)
        bs = bs * np.convolve(fl, kf / kf.sum(), "same").astype(np.float32)[:, None]
    st["k4"] = bs.copy()
    lev = {"up_windows": int((tot > 0.3).sum()), "down_windows": int((tot < -0.3).sum()), "iters": it_ + 1,
           "max_up_db": round(float(tot.max()), 1), "max_down_db": round(float(tot.min()), 1)}
    # ---- K5 อุดรูด้วยหาง noise-IR (คัดลอกตรง) ----
    from scipy.signal import oaconvolve
    ti = np.arange(int(1.2 * sr)) / sr
    irs = [np.random.default_rng(37 + c).standard_normal(len(ti)).astype(np.float32) * np.exp(-ti / 0.35).astype(np.float32) for c in range(2)]
    for ir in irs:
        ir[:int(0.01 * sr)] = 0
    rv = np.stack([oaconvolve(bs[:, c], irs[c], mode="full")[:n] for c in range(2)], 1).astype(np.float32)
    filled = 0
    for it2 in range(3):
        mxm = pm(vs + bs + fx)
        rvm = pm(rv)
        want = 10 ** ((lo + 0.5) / 10)
        gf = np.where(ok_ & (10 * np.log10(mxm + 1e-12) < lo - 0.5) & (rvm > 1e-12), np.sqrt(np.maximum(want - mxm, 0) / (rvm + 1e-12)), 0)
        gf = np.minimum(gf, 10 ** (30 / 20))
        gf = np.maximum(gf, np.maximum(np.concatenate([[0], gf[:-1]]), np.concatenate([gf[1:], [0]])))
        if not (gf > 0).any():
            break
        filled += int((gf > 0).sum())
        ff_ = np.concatenate([np.repeat(gf, w2), np.zeros(n - k2 * w2)]).astype(np.float32)
        kf = np.hanning(int(0.04 * sr)).astype(np.float32)
        bs = bs + rv * np.convolve(ff_, kf / kf.sum(), "same").astype(np.float32)[:, None]
    st["k5"] = bs.copy()
    # ---- K6 มิกซ์ + gain + alimiter (0.79, 5/60 ms) ----
    LA.write_wav(f"{R}/stem-music.wav", bs)
    LA.write_wav(f"{R}/stem-fx.wav", fx)
    LA.write_wav(f"{R}/mix-raw.wav", vs + bs + fx)
    I = loud(f"{R}/mix-raw.wav")
    G = -15.0 - I
    subprocess.run([FF, "-v", "error", "-y", "-i", f"{R}/mix-raw.wav", "-af",
                    f"aformat=sample_fmts=flt,volume={G:.2f}dB,alimiter=limit=0.79:attack=5:release=60:level=disabled:latency=1",
                    "-c:a", "pcm_f32le", f"{R}/mix.wav"], check=True)
    # ---- K7 AAC 320k (final mux) ----
    m, _ = sf.read(f"{R}/mix.wav", dtype="float32")
    LA.encode_aac(m, f"{R}/mix.m4a", 320)
    json.dump({"spec": "kodak-RC12-repro", "cues": [{"file": src, "start": 0.0, "end": DUR, "src_offset": off, "fade_in": 1.5, "fade_out": 3.5}],
               "master_gain_db": round(G, 2), "fade_zones": [(0, 1.5), (DUR - 3.5, DUR)], "aac_kbps": 320, "leveler": lev, "noise_fill_windows": filled},
              open(f"{R}/mix.json", "w"), indent=1)
    # ---- วัดทีละขั้น ----
    ref = LA.decode(master, ss=off, t=DUR)[:n]
    ref = ref * (st["k1"].std() / (ref.std() + 1e-12))
    skip = [(0, 1.6), (DUR - 3.6, DUR)]
    rep = {"leveler": lev, "noise_fill_windows": filled, "stages": {}}
    prev = ref
    for kname in ("k1", "k2", "k3", "k4", "k5"):
        y = st[kname]
        rep["stages"][kname] = {"vs_master": LA.music_report(y, ref, skip), "vs_prev_stage": LA.music_report(y, prev, skip)}
        prev = y
    mix_model = (vs + bs + fx) * 10 ** (G / 20)
    gr = 20 * np.log10(np.abs(m[:n]) / (np.abs(mix_model[:n]) + 1e-9) + 1e-12)
    big = np.abs(mix_model[:n]) > 0.5
    resid = m[:n] - mix_model[:n]
    rep["k6_limiter"] = {"max_gain_reduction_db": round(float(gr[big].min()), 2) if big.any() else 0.0,
                         "samples_limited": int(((gr < -0.1) & big).sum()),
                         "mix_vs_stems_sdr_db": round(float(10 * np.log10((mix_model ** 2).sum() / ((resid ** 2).sum() + 1e-20))), 1),
                         "true_peak_pre_aac": round(LA.true_peak(m), 2), "sample_peak": round(float(np.abs(m).max()), 3)}
    d = LA.decode(f"{R}/mix.m4a")
    rep["k7_aac"] = {"true_peak": round(LA.true_peak(d), 2), "overs": LA.overs(d), "lufs": round(LA.lufs(d), 2)}
    rep["source"] = {"mp3_kbps": mp3k, "hf_cutoff_master": round(LA.hf_cutoff(LA.decode(master)), 0),
                     "hf_cutoff_mp3": round(LA.hf_cutoff(LA.decode(src)), 0), "flat_tops_master": LA.flat_tops(LA.decode(master)),
                     "flat_tops_mp3": LA.flat_tops(LA.decode(src)), "mp3_decoded_overs": LA.overs(LA.decode(src))}
    json.dump(rep, open(f"{R}/stages.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(rep, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
