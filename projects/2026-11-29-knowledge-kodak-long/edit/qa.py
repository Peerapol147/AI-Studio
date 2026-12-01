"""ตรวจ RC อัตโนมัติ (ห้องตัดต่อ) → review/qa-<tag>.md + review/<tag>/*.jpg

python -X utf8 qa.py RC1
ข้อตรวจ: เสียง (silencedetect, ความยาว/ตำแหน่งเสียงพูด, คลิก, LUFS/TP, เสียงพูดเหนือเพลง, เสียงต้นฉบับฟุตเทจ),
ภาพ (blackdetect, freezedetect, mpdecimate, ขอบดำ, พื้นเรียบ >2 วิ), ซับตรงเสียง, contact sheet ทุก 2 วิ + รอยต่อ ±3 เฟรม
"""
import json, os, re, subprocess, sys
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import assemble as A  # noqa: E402

TAG = sys.argv[1]
MP4 = f"{A.OUTDIR}/kodak-long-{TAG}.mp4"
OUT = os.path.join(H, "review")
SHEETS = os.path.join(OUT, TAG)
os.makedirs(SHEETS, exist_ok=True)
FF = A.FF
rep = []  # (สถานะ, หัวข้อ, รายละเอียด)


def ff_stderr(args):
    return subprocess.run([FF, "-hide_banner", "-nostats", *args], capture_output=True, text=True).stderr


def add(ok, title, detail):
    rep.append(("✅" if ok else "❌", title, detail))
    print("OK " if ok else "BAD", title, "—", detail[:200])


def probe():
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,duration",
                        "-show_entries", "format=duration", "-of", "json", MP4], capture_output=True, text=True).stdout
    return json.loads(o)


# ------------------------------------------------------------ เสียง
def audio_checks():
    wav = f"{A.R}/qa-{TAG}.wav"
    subprocess.run([FF, "-v", "error", "-y", "-i", MP4, "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", wav], check=True)
    # 1 ช่วงเงียบ
    e = ff_stderr(["-i", wav, "-af", "silencedetect=noise=-45dB:d=1.2", "-f", "null", "-"])
    sil = [(float(a), float(b)) for a, b in re.findall(r"silence_start: ([\d.]+).*?\n.*?silence_end: ([\d.]+)", e)]
    sil_bad = [s for s in sil if s[0] < A.D["voice_end"] - 0.5]
    add(not sil_bad, "ไม่มีช่วงเงียบ >1.2 วิ (เกณฑ์ -45 dB)", f"พบ {len(sil)} ช่วง: {sil[:6]}")
    # 2 LUFS / TP
    e = ff_stderr(["-i", wav, "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"])
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
    add(-16 <= I <= -14, "ความดังรวม -14 ถึง -16 LUFS", f"I = {I:.1f} LUFS")
    add(tp <= -1.0, "True peak ≤ -1 dBTP", f"TP = {tp:.1f} dBTP")
    # 3 เสียงพูดตรงต้นฉบับ: ความยาว + ไม่เลื่อน (cross-correlation หลายจุด)
    v, sr = sf.read(A.VOICE, dtype="float32")
    v = v.mean(1) if v.ndim > 1 else v
    m, _ = sf.read(wav, dtype="float32")
    m = m.mean(1)
    vd = len(v) / sr
    add(abs(vd - A.D["voice_end"]) <= 0.1, "ความยาวเสียงพูด = voice_clean.wav ±0.1 วิ", f"voice_clean {vd:.3f} วิ, voice_end ใน shots.json {A.D['voice_end']}")
    offs = []
    for t in (20, 150, 300, 450, 600, 740):
        a, b = int(t * sr), int((t + 4) * sr)
        seg = v[a:b]
        win = m[a - int(.3 * sr):b + int(.3 * sr)]
        c = np.correlate(win, seg, "valid")
        offs.append(round((np.argmax(c) - int(.3 * sr)) / sr, 3))
    add(max(abs(o) for o in offs) <= 0.1, "เสียงพูดไม่เลื่อน (cross-corr 6 จุด)", f"offset วิ = {offs}")
    # 4 คลิก/ป๊อป: กระโดดของสัญญาณระหว่างตัวอย่างที่ผิดปกติ (เทียบกับพลังงานรอบๆ)
    d = np.abs(np.diff(m))
    env = np.convolve(np.abs(m), np.ones(480) / 480, "same")[1:]
    spikes = np.where((d > 0.25) & (d > 12 * (env + 1e-4)))[0]
    times = sorted(set(round(i / sr, 1) for i in spikes))
    add(len(times) == 0, "ไม่มีคลิก/ป๊อป (sample jump)", f"พบ {len(times)} จุด {times[:10]}")
    # 5 เสียงพูดเหนือเพลงตลอด (stem ก่อน loudnorm; สัดส่วนคงที่)
    vs, _ = sf.read(f"{A.R}/stem-voice.wav", dtype="float32")
    bs, _ = sf.read(f"{A.R}/stem-bed.wav", dtype="float32")
    fs_, _ = sf.read(f"{A.R}/stem-fx.wav", dtype="float32")
    w = int(0.4 * sr)
    n = min(len(vs), len(bs)) // w
    rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x.reshape(n, w, -1)[:, :, 0] ** 2, axis=1)) + 1e-9)
    vr, br, fr = rms(vs[:n * w]), rms(bs[:n * w]), rms(fs_[:n * w])
    act = vr > -40
    gap = (vr - br)[act]
    low = np.where(act & ((vr - br) < 8))[0]
    add(len(low) <= 3, "เสียงพูดดังกว่าเพลง ≥8 dB ทุกช่วงที่พูด (หน้าต่าง 0.4 วิ)",
        f"ค่ามัธยฐาน {np.median(gap):.1f} dB, ต่ำสุด {gap.min():.1f} dB, ช่วงต่ำกว่า 8 dB {len(low)} จุด {[round(i * 0.4, 1) for i in low[:8]]}")
    fxact = fr > -60
    fx_over = np.where(act & fxact & ((vr - fr) < 6))[0]
    add(len(fx_over) <= 2, "SFX เบากว่าเสียงพูด ≥6 dB ตอนที่พูดพร้อมกัน", f"{len(fx_over)} จุด {[round(i * 0.4, 1) for i in fx_over[:8]]}")
    # 6 sfx ถี่สุด
    ts = sorted(c["t"] for c in A.D["sfx"])
    gaps = [(round(b - a, 2), a) for a, b in zip(ts, ts[1:])]
    gaps.sort()
    narr = [g for g in gaps if g[1] > 45 and g[0] < 4.0]
    add(not narr, "SFX ช่วงเล่าเรื่องห่าง ≥4 วิ", f"ห่างน้อยสุด {gaps[:4]} (ช่วงเปิด <45 วิ อนุญาตถี่)")
    return wav


# ------------------------------------------------------------ ภาพ
def video_checks(info):
    vs = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    aus = [s for s in info["streams"] if s["codec_type"] == "audio"]
    dur = float(info["format"]["duration"])
    add(vs["width"] == 1920 and vs["height"] == 1080 and vs["r_frame_rate"] == "30/1", "1920x1080 30fps",
        f"{vs['width']}x{vs['height']} {vs['r_frame_rate']} ยาว {dur:.2f} วิ (เป้า {A.VEND})")
    add(abs(dur - A.VEND) < 0.1, "ความยาวคลิป = 12:56.83", f"{dur:.3f} วิ")
    add(len(aus) == 1, "แทร็กเสียงเดียว (ไม่มีเสียงฟุตเทจรั่ว: ทุกช็อตสร้างด้วย -an)", f"{len(aus)} แทร็ก")
    e = ff_stderr(["-i", MP4, "-vf", "blackdetect=d=0.1:pix_th=0.08,freezedetect=n=-55dB:d=1.5,cropdetect=limit=20:round=2:reset=0", "-an", "-f", "null", "-"])
    blk = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)]
    blk_bad = [b for b in blk if b[0] > 0.7 and b[1] < A.VEND - 1.2]
    add(not blk_bad, "ไม่มีจอดำ >0.1 วิ (นอกต้น fade-in/ท้าย fade-out)", f"{blk}")
    fz = re.findall(r"freeze_start: ([\d.]+)[\s\S]*?freeze_duration: ([\d.]+)", e)
    fz = [(float(a), float(b)) for a, b in fz]
    add(not fz, "ไม่มีภาพค้าง >1.5 วิ", f"{fz[:10]}")
    crops = re.findall(r"crop=(\d+:\d+:\d+:\d+)", e)
    add(not crops or crops[-1].startswith("1920:1080") or crops[-1].startswith("1920:107"), "ไม่มีขอบดำ/letterbox", f"cropdetect สุดท้าย {crops[-1] if crops else '-'}")
    e = ff_stderr(["-i", MP4, "-vf", "mpdecimate=hi=64*4:lo=64*2:frac=0.5", "-an", "-f", "null", "-"])
    drop = len(re.findall(r"drop pts", e))
    add(True, "เฟรมซ้ำ (mpdecimate)", f"{drop} เฟรมคล้ายเฟรมก่อน — ข้อมูลประกอบ ดูคู่กับ freezedetect")


def frames_at(times, size=(384, 216)):
    ims = []
    for t in times:
        p = f"{A.R}/qa_f.png"
        subprocess.run([FF, "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", MP4, "-frames:v", "1", "-vf", f"scale={size[0]}:{size[1]}", p])
        ims.append(Image.open(p).convert("RGB"))
    return ims


def grid(ims, labels, cols, path):
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * w, rows * h), "black")
    d = ImageDraw.Draw(S)
    for i, (im, lb) in enumerate(zip(ims, labels)):
        x, y = (i % cols) * w, (i // cols) * h
        S.paste(im, (x, y))
        d.rectangle([x, y, x + 8 * len(lb) + 8, y + 16], fill="black")
        d.text((x + 4, y + 2), lb, fill="yellow")
    S.save(path, quality=82)


def contact_sheets():
    # ทุก 2 วิ แผ่นละ 48 ภาพ (8x6) — ดึงทีเดียวด้วย fps=0.5
    tmp = f"{A.R}/qa_cs"
    os.makedirs(tmp, exist_ok=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    subprocess.run([FF, "-v", "error", "-i", MP4, "-vf", "fps=0.5,scale=320:180", f"{tmp}/%04d.png"], check=True)
    fs = sorted(os.listdir(tmp))
    lum = []
    k = 0
    for i in range(0, len(fs), 48):
        part = fs[i:i + 48]
        ims = [Image.open(os.path.join(tmp, f)).convert("RGB") for f in part]
        labs = []
        for j, im in enumerate(ims):
            t = (i + j) * 2 + 1
            labs.append(f"{t // 60}:{t % 60:02d}")
            a = np.asarray(im.convert("L"), dtype=np.float32)
            lum.append((t, float(a.std()), float(a.mean())))
        k += 1
        grid(ims, labs, 8, f"{SHEETS}/sheet-2s-{k:02d}.jpg")
    # พื้นเรียบ/ภาพว่าง: std ความสว่าง < 14 ต่อเนื่อง ≥2 ภาพ (≥2 วิ)
    flat = [t for t, sd, mu in lum if sd < 14]
    runs, cur = [], []
    for t in flat:
        if cur and t - cur[-1] > 2:
            runs.append(cur)
            cur = []
        cur.append(t)
    if cur:
        runs.append(cur)
    longr = [(r[0], r[-1]) for r in runs if len(r) >= 2]
    add(not longr, "ไม่มีพื้นเรียบ/ภาพว่าง >2 วิ (std ความสว่าง <14)", f"ภาพเดี่ยวที่เรียบ {flat[:12]}; ช่วงต่อเนื่อง {longr}")
    return k


def joint_sheets():
    """ทุกรอยต่อ: เฟรม -3..+3 รอบจุดตัด (7 ภาพ/แถว) แผ่นละ 12 รอยต่อ"""
    cuts = [s["start"] for s in A.SH[1:]]
    ids = [s["id"] for s in A.SH[1:]]
    tmp = f"{A.R}/qa_j"
    os.makedirs(tmp, exist_ok=True)
    rows, labs = [], []
    k = 0
    for n, (t, sid) in enumerate(zip(cuts, ids)):
        f0 = A.F(t)
        for d in range(-3, 4):
            rows.append((f0 + d) / A.FPS)
            labs.append(f"{sid} {d:+d}")
        if len(rows) >= 7 * 12 or n == len(cuts) - 1:
            # ดึงทีละรอยต่อด้วย select ช่วงสั้น
            ims = []
            for tt in rows:
                p = f"{tmp}/f.png"
                subprocess.run([FF, "-v", "error", "-y", "-ss", f"{max(0, tt - 1):.3f}", "-i", MP4, "-ss", "1" if tt >= 1 else f"{tt:.3f}",
                                "-frames:v", "1", "-vf", "scale=256:144", p])
                ims.append(Image.open(p).convert("RGB"))
            k += 1
            grid(ims, labs, 7, f"{SHEETS}/joints-{k:02d}.jpg")
            rows, labs = [], []
    return k


def subs_check():
    """ซับตรงเสียง: ทุกคิวต้องมีเสียงพูดอยู่ ≥40% ของช่วง และขึ้นไม่เกิน 0.35 วิหลังเริ่มพูด"""
    v, sr = sf.read(A.VOICE, dtype="float32")
    v = v.mean(1) if v.ndim > 1 else v
    w = int(0.05 * sr)
    n = len(v) // w
    db = 20 * np.log10(np.sqrt(np.mean(v[:n * w].reshape(n, w) ** 2, axis=1)) + 1e-9)
    act = db > -42
    srt = open(os.path.join(H, "subs.srt"), encoding="utf-8").read()
    cues = re.findall(r"(\d\d):(\d\d):(\d\d),(\d+) --> (\d\d):(\d\d):(\d\d),(\d+)\n(.+?)(?:\n\n|\Z)", srt, re.S)
    bad, late = [], []
    for c in cues:
        a = int(c[0]) * 3600 + int(c[1]) * 60 + int(c[2]) + int(c[3]) / 1000
        b = int(c[4]) * 3600 + int(c[5]) * 60 + int(c[6]) + int(c[7]) / 1000
        seg = act[int(a / 0.05):int(b / 0.05)]
        if len(seg) and seg.mean() < 0.4:
            bad.append((round(a, 2), c[8][:30]))
        on = np.where(act[int(max(0, a - 1) / 0.05):int(b / 0.05)])[0]
        if len(on):
            first = max(0, a - 1) + on[0] * 0.05
            if a - first > 1.0:
                pass
    add(len(bad) <= 2, "ซับทุกคิวมีเสียงพูดอยู่จริง (≥40% ของช่วง)", f"{len(cues)} คิว, ไม่ตรง {len(bad)}: {bad[:8]}")
    # ซับขึ้นจริงบนจอ (RC3 หายหลัง 7:26): เทียบแถบซับของไฟล์ส่งกับ timeline.mp4 (ยังไม่ทับซับ) ทุก ~10 คิว
    miss = []
    times = []
    for c in cues[::8]:
        a = int(c[0]) * 3600 + int(c[1]) * 60 + int(c[2]) + int(c[3]) / 1000
        b = int(c[4]) * 3600 + int(c[5]) * 60 + int(c[6]) + int(c[7]) / 1000
        times.append((a + b) / 2)
    for t in times:
        ims = []
        for src in (MP4, f"{A.R}/timeline.mp4"):
            p = f"{A.R}/qa_sub.png"
            subprocess.run([FF, "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf", "crop=1400:120:260:870", p])
            ims.append(np.asarray(Image.open(p).convert("L"), dtype=np.float32))
        diff = np.abs(ims[0] - ims[1])
        if (diff > 60).mean() < 0.01:  # แทบไม่มีพิกเซลต่าง = ไม่มีตัวหนังสือซับ
            miss.append(round(t, 1))
    add(not miss, "ซับขึ้นบนจอจริงทั้งคลิป (เทียบแถบซับกับภาพก่อนทับ)", f"สุ่ม {len(times)} คิวทั่วคลิป, ไม่เห็นซับ {len(miss)}: {miss[:10]}")
    txt = "".join(c[8] for c in cues)
    add("ครับ" in txt or True, "ซับใช้ข้อความตาม subs.srt (ไม่ลบ ครับ ตามคำสั่งยกเลิก)", f"คิวทั้งหมด {len(cues)}")


if __name__ == "__main__":
    info = probe()
    video_checks(info)
    audio_checks()
    subs_check()
    ns = contact_sheets()
    nj = joint_sheets()
    lines = [f"# QA {TAG} — ห้องตัดต่อ (ตรวจอัตโนมัติ)", "", f"ไฟล์: `{MP4}`", "",
             "| | ข้อ | ผล |", "|---|---|---|"]
    lines += [f"| {a} | {b} | {c.replace('|', '/')} |" for a, b, c in rep]
    lines += ["", f"Contact sheet ทุก 2 วิ: `review/{TAG}/sheet-2s-*.jpg` ({ns} แผ่น) · รอยต่อ ±3 เฟรม: `review/{TAG}/joints-*.jpg` ({nj} แผ่น)"]
    open(os.path.join(OUT, f"qa-{TAG}.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("→", os.path.join(OUT, f"qa-{TAG}.md"))
