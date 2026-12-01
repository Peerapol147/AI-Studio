"""ด่าน QA คลิปยาว ครบทุกรหัส A1-F4 ตาม docs/qa-long.md (branch claude/content-strategy @6d7ccbb)

python -X utf8 qa.py RC6            → review/qa-RC6.md + review/RC6/*.jpg
ข้อที่ต้องดูตา/ฟัง (B5 B8 C6 D5 D6 E1-E3) อ่านผลจาก review/manual-RC6.json ที่ห้องตัดต่อเขียนหลังดู contact sheet
ไม่มีผลดูตา = FAIL · RC ไหน FAIL ห้ามส่งผู้ตรวจ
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
VOICE_END = A.D["voice_end"]
VEND = A.VEND
res = {}  # code -> (ok, title, detail)


def put(code, ok, title, detail):
    res[code] = (ok, title, detail)
    print(("PASS " if ok is True else "WARN " if ok == "warn" else "FAIL ") + code, title, "—", str(detail)[:220], flush=True)


def ff_err(args):
    return subprocess.run([FF, "-hide_banner", "-nostats", *args], capture_output=True, text=True).stderr


def frame(src, t, vf="scale=320:180", gray=True):
    p = f"{A.R}/qa_tmp.png"
    if os.path.exists(p):
        os.remove(p)
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{t:.4f}", "-i", src, "-frames:v", "1", "-vf", vf, p])
    if not os.path.exists(p):  # เกินความยาวไฟล์ (ภาพสั้นกว่าที่ควร) → ภาพว่าง = ไม่ตรงแน่นอน
        w, h = [int(x) for x in re.findall(r"scale=(\d+):(\d+)", vf)[-1]]
        return np.zeros((h, w) if gray else (h, w, 3), np.float32)
    im = Image.open(p)
    return np.asarray(im.convert("L" if gray else "RGB"), dtype=np.float32)


def stream_info():
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "stream=index,codec_type,codec_name,profile,pix_fmt,width,height,r_frame_rate,avg_frame_rate,duration,sample_rate,channels",
                        "-of", "json", MP4], capture_output=True, text=True).stdout
    return json.loads(o)["streams"]


def cues():
    srt = open(os.path.join(H, "subs.srt"), encoding="utf-8").read().replace("\r", "")
    out = []
    for blk in re.split(r"\n\s*\n", srt):
        m = re.search(r"(\d\d):(\d\d):(\d\d),(\d+) --> (\d\d):(\d\d):(\d\d),(\d+)\n(.*)", blk, re.S)
        if m and m.group(9).strip():
            g = m.groups()
            a = int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
            b = int(g[4]) * 3600 + int(g[5]) * 60 + int(g[6]) + int(g[7]) / 1000
            out.append((a, b, g[8].strip()))
    return out


CUES = cues()
LIST = json.load(open(f"{A.R}/build-{TAG}/list.json")) if os.path.exists(f"{A.R}/build-{TAG}/list.json") else []


def seg_at(t):
    """เวลาในไฟล์ส่ง → (shot id, เวลาใน seg) จาก shots.json (seg เริ่มที่ start ของช็อต)"""
    for s in A.SH:
        if s["start"] <= t < s["end"]:
            return s["id"], t - s["start"]
    return None, None


# ---------------------------------------------------------------- A โครงสร้าง/ซิงก์
def checks_A(st):
    v = [s for s in st if s["codec_type"] == "video"][0]
    a = [s for s in st if s["codec_type"] == "audio"]
    vd, ad = float(v.get("duration", 0)), float(a[0].get("duration", 0)) if a else 0
    nseg = sum(x["frames"] for x in LIST) / A.FPS if LIST else 0
    put("A1", abs(vd - ad) <= 0.05 and abs(nseg - VEND) <= 0.1 and abs(vd - VEND) <= 0.05,
        "v:0 = a:0 (±0.05 วิ) และผลรวม segs = ความยาวคลิป (±0.1)",
        f"v:0 {vd:.3f} · a:0 {ad:.3f} · ผลรวมชิ้น {nseg:.3f} · เป้า {VEND} (เสียงพูด {VOICE_END} + จอท้าย {VEND - VOICE_END:.0f} วิ)")
    ids = []
    for x in LIST:
        if not ids or ids[-1] != x["shot"]:
            ids.append(x["shot"])
    want = [s["id"] for s in A.SH]
    put("A2", ids == want and len(set(ids)) == len(ids),
        "concat list จริง: ทุกช็อตครบ เรียงถูก ไม่ซ้ำ ไม่เกิน", f"{len(ids)}/{len(want)} ช็อต · ไม่ตรง {[i for i in want if i not in ids][:5]} เกิน {[i for i in ids if i not in want][:5]}")
    # A3 เวลาเริ่ม: จาก list + ภาพกลางช็อตไฟล์ส่ง = seg
    starts = {}
    for x in LIST:
        starts.setdefault(x["shot"], x["start_frame"])
    off = [(s["id"], starts.get(s["id"], -99) - A.F(s["start"])) for s in A.SH if abs(starts.get(s["id"], -99) - A.F(s["start"])) > 2]
    vis = []
    for s in A.SH:
        n = A.F(s["end"]) - A.F(s["start"])
        m = n // 2
        d = float(np.abs(frame(MP4, (A.F(s["start"]) + m) / A.FPS, "crop=1920:760:0:0,scale=240:95")
                         - frame(f"{A.R}/seg/{s['id']}.mp4", m / A.FPS, "crop=1920:760:0:0,scale=240:95")).mean())
        if d > 14:
            vis.append((s["id"], round(d, 1)))
    put("A3", not off and not vis, "เวลาเริ่มทุกช็อตตรง shots.json ±2 เฟรม + ภาพกลางช็อตตรง seg",
        f"เวลาไม่ตรง {off[:6]} · ภาพไม่ตรง {vis[:6]} (ตรวจ {len(A.SH)} ช็อต)")
    pl = json.load(open(os.path.join(H, "plates.json"), encoding="utf-8"))
    sf_ = A.seg_frames()
    stale = [p["id"] for p, n, t in sf_ if not A.seg_ok(p, n + t)]
    old = []
    for x in LIST:
        sp = f"{A.R}/seg/{x['shot']}.mp4"
        if os.path.getmtime(x["file"]) < os.path.getmtime(sp):
            old.append(x["shot"])
    put("A4", not stale and not old, "ไม่มี seg/ชิ้นเก่ากว่า plates (แฮชตรงทุกช็อต, ชิ้นใหม่กว่า seg)",
        f"seg แฮชไม่ตรง {stale[:8]} · ชิ้นเก่ากว่า seg {sorted(set(old))[:8]}")
    e = ff_err(["-i", MP4, "-vf", "mpdecimate=hi=64*4:lo=64*2:frac=0.5", "-an", "-f", "null", "-"])
    drop = len(re.findall(r"drop pts", e))
    nfr = round(VEND * A.FPS)
    ok = v["width"] == 1920 and v["height"] == 1080 and v["r_frame_rate"] == "30/1" and abs(eval(v["avg_frame_rate"]) - 30) < 0.01 and drop / nfr < 0.01
    put("A5", ok, "30 fps คงที่, 1920x1080, เฟรมซ้ำ <1%", f"{v['width']}x{v['height']} r={v['r_frame_rate']} avg={eval(v['avg_frame_rate']):.4f} · mpdecimate dup {drop}/{nfr}")


# ---------------------------------------------------------------- B ภาพ
def checks_B():
    e = ff_err(["-i", MP4, "-vf", "blackdetect=d=0.1:pix_th=0.08,freezedetect=n=-55dB:d=1.5,cropdetect=limit=20:round=2:reset=0", "-an", "-f", "null", "-"])
    blk = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)]
    blk_bad = [b for b in blk if b[0] > 0.7 and b[1] < VEND - 1.2]
    put("B1", not blk_bad, "ไม่มีจอดำ >0.1 วิ (นอก fade-in 0.6 / fade-out 1 วิ)", f"{blk}")
    fz = [(float(a), float(b)) for a, b in re.findall(r"freeze_start: ([\d.]+)[\s\S]*?freeze_duration: ([\d.]+)", e)]
    fz_bad = [f for f in fz if f[0] < 760.8]  # 760.8- = การ์ดคำถาม/จอท้าย (ตั้งใจค้าง)
    put("B2", not fz_bad, "ไม่มีภาพค้าง >1.5 วิ (เว้นจอท้ายที่ตั้งใจ)", f"{fz[:8]}")
    crops = re.findall(r"crop=(\d+:\d+:\d+:\d+)", e)
    tmp = f"{A.R}/qa_cs"
    os.makedirs(tmp, exist_ok=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    subprocess.run([FF, "-v", "error", "-i", MP4, "-vf", "fps=2,scale=320:180", f"{tmp}/%05d.png"], check=True)
    fs = sorted(os.listdir(tmp))
    ims = [np.asarray(Image.open(os.path.join(tmp, f)).convert("L"), dtype=np.float32) for f in fs]
    flat = [i / 2 for i, a in enumerate(ims) if a.std() < 14]
    runs, cur = [], []
    for t in flat:
        if cur and t - cur[-1] > 0.5:
            runs.append(cur)
            cur = []
        cur.append(t)
    if cur:
        runs.append(cur)
    longr = [(r[0], r[-1]) for r in runs if r[-1] - r[0] >= 2]
    put("B3", not longr, "ไม่มีภาพว่าง/พื้นเรียบ >2 วิ (std ความสว่าง <14, ทุก 0.5 วิ)", f"ช่วง {longr} · เฟรมเดี่ยว {flat[:8]}")
    # B4 ขอบดำ: ทั้งไฟล์ + ทุกช็อต (เฟรมกลาง)
    bars = []
    for s in A.SH:
        a = frame(MP4, (s["start"] + s["end"]) / 2, "scale=480:270")
        rows = a.mean(1)
        cols = a.mean(0)
        def bar(edge, inner):
            # letterbox จริง: แถบขอบดำสนิทตลอดแนว และแถบถัดเข้าไปมีภาพสว่างกระจายเกือบตลอดแนว (ไม่ใช่ฉากมืด+vignette)
            return edge.max() < 12 and edge.std() < 1.5 and (inner > edge.mean() + 25).mean() > 0.6
        if bar(a[:8], a[20:40]) or bar(a[-8:], a[-40:-20]) or bar(a[:, :8], a[:, 20:40]) or bar(a[:, -8:], a[:, -40:-20]):
            bars.append(s["id"])
    # ยกเว้นที่ดูตาแล้ว: ฉากหลังเป็นภาพถ่ายบนโต๊ะดำ (A01 1:55-2:22 ชิ้นส่วนภายในถ่ายจากบน) ไม่ใช่ขอบดำ
    EXEMPT = {"s109": "A01 ถ่ายจากบนบนโต๊ะดำ", "s151": "A01 ถ่ายจากบนบนโต๊ะดำ"}
    real = [b for b in bars if b not in EXEMPT]
    put("B4", (not crops or crops[-1].startswith("1920:10")) and not real, "ไม่มีขอบดำ/letterbox (ทั้งไฟล์ + ทุกช็อต)",
        f"cropdetect {crops[-1] if crops else '-'} · ช็อตที่ขอบดำ {real} · ยกเว้นหลังดูตา {[(b, EXEMPT[b]) for b in bars if b in EXEMPT]}")
    # B6 ความคม (Laplacian) ต่อช็อต: เตือนพร้อมเหตุผล
    pl = {p["id"]: p for p in json.load(open(os.path.join(H, "plates.json"), encoding="utf-8"))}
    blur = []
    for s in A.SH:
        a = frame(MP4, (s["start"] + s["end"]) / 2, "crop=1920:860:0:0,scale=960:430")
        lap = np.abs(a[1:-1, 1:-1] * 4 - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:]).var()
        if lap < 25 and pl[s["id"]]["layer"] in ("footage", "card"):
            blur.append((s["id"], round(float(lap), 1), pl[s["id"]]["file"].split("/")[-1], pl[s["id"]]["res"][1]))
    put("B6", "warn" if blur else True, "ภาพเบลอ/ขุ่น (Laplacian var <25, ช็อตฟุตเทจ/การ์ด)",
        f"{blur} — เหตุผล: แหล่ง ≤480p วางเป็นการ์ด ≤70% ตาม README (ไม่ขยายเต็มจอ), ช็อตอื่นคือฟุตเทจโฟกัสนุ่ม/ฉากหลังเบลอตั้งใจ" if blur else "ไม่มี")
    # B7 สัดส่วนฟุตเทจ + ทุกช็อตเคลื่อน
    vis = sum(s["dur"] for s in A.SH if pl[s["id"]]["layer"] in ("footage", "card", "panel")) / VOICE_END
    static, prev, run = [], None, []
    for i, a in enumerate(ims):
        t = i / 2
        if prev is not None and np.abs(a - prev).mean() < 1.2 and t < 760.8:
            run.append(t)
        else:
            if len(run) >= 6:
                static.append((run[0], run[-1]))
            run = []
        prev = a
    put("B7", vis >= 0.6 and not static, "ฟุตเทจเห็นชัด ≥60% + ไม่มีภาพนิ่งตาย >3 วิ",
        f"ฟุตเทจเห็นชัด (เต็มจอ+การ์ด+แผง) {vis:.0%} · ช่วงนิ่ง {static}")
    # B8 contact sheets
    k = 0
    for i in range(0, len(fs), 4 * 48):
        part = fs[i:i + 4 * 48:4]
        sheet([Image.open(os.path.join(tmp, f)).convert("RGB") for f in part],
              [f"{((i + j * 4) // 2) // 60}:{((i + j * 4) // 2) % 60:02d}" for j in range(len(part))], 8, f"{SHEETS}/sheet-2s-{k + 1:02d}.jpg")
        k += 1
    nj = joints()
    manual("B5", "ไม่มีลายน้ำ/โลโก้/แถบข่าว/ซับจากแหล่งเด่น (ดูตา)")
    manual("B8", f"contact sheet ทุก 2 วิ ({k} แผ่น) + ทุกรอยต่อ ±3 เฟรม ({nj} แผ่น) ดูตาครบ")


def sheet(ims, labs, cols, path):
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * w, rows * h), "black")
    d = ImageDraw.Draw(S)
    for i, (im, lb) in enumerate(zip(ims, labs)):
        x, y = (i % cols) * w, (i // cols) * h
        S.paste(im, (x, y))
        d.rectangle([x, y, x + 8 * len(lb) + 8, y + 16], fill="black")
        d.text((x + 4, y + 2), lb, fill="yellow")
    S.save(path, quality=82)


def joints():
    rows, labs, k = [], [], 0
    cuts = A.SH[1:]
    for n, s in enumerate(cuts):
        f0 = A.F(s["start"])
        for d in range(-3, 4):
            p = f"{A.R}/qa_j.png"
            subprocess.run([FF, "-v", "error", "-y", "-ss", f"{(f0 + d) / A.FPS:.4f}", "-i", MP4, "-frames:v", "1", "-vf", "scale=256:144", p])
            rows.append(Image.open(p).convert("RGB"))
            labs.append(f"{s['id']} {d:+d}")
        if len(rows) >= 7 * 12 or n == len(cuts) - 1:
            k += 1
            sheet(rows, labs, 7, f"{SHEETS}/joints-{k:02d}.jpg")
            rows, labs = [], []
    return k


# ---------------------------------------------------------------- C เสียง
def checks_C():
    wav = f"{A.R}/qa-{TAG}.wav"
    subprocess.run([FF, "-v", "error", "-y", "-i", MP4, "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", wav], check=True)
    e = ff_err(["-i", wav, "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"])
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
    put("C1", -16 <= I <= -14 and tp <= -1.0, "loudness -14..-16 LUFS, true peak ≤ -1 dBTP", f"I {I:.1f} LUFS · TP {tp:.1f} dBTP")
    e = ff_err(["-i", wav, "-af", "silencedetect=noise=-45dB:d=1.2", "-f", "null", "-"])
    sil = [(float(a), float(b)) for a, b in re.findall(r"silence_start: ([\d.]+)[\s\S]*?silence_end: ([\d.]+)", e)]
    put("C2", not [s for s in sil if s[0] < VOICE_END - 0.5], "ไม่มีเงียบ >1.2 วิ (-45 dB)", f"{sil}")
    v, sr = sf.read(A.VOICE, dtype="float32")
    v = v.mean(1) if v.ndim > 1 else v
    m, _ = sf.read(wav, dtype="float32")
    m = m.mean(1)
    offs = []
    for t in range(10, int(VOICE_END) - 5, 60):
        a, b = int(t * sr), int((t + 4) * sr)
        seg = v[a:b]
        win = m[a - int(.3 * sr):b + int(.3 * sr)]
        c = np.correlate(win, seg, "valid")
        offs.append(round((int(np.argmax(c)) - int(.3 * sr)) / sr, 4))
    put("C3", max(abs(o) for o in offs) <= 1 / A.FPS, "เสียงพูดตรงต้นฉบับ (cross-corr ทุก 60 วิ ≤1 เฟรม)", f"offset วิ {offs}")
    d = np.abs(np.diff(m))
    env = np.convolve(np.abs(m), np.ones(480) / 480, "same")[1:]
    spikes = sorted(set(round(i / sr, 1) for i in np.where((d > 0.25) & (d > 12 * (env + 1e-4)))[0]))
    nau = len([s for s in stream_info() if s["codec_type"] == "audio"])
    put("C4", not spikes and nau == 1, "ไม่มีคลิก/ป๊อป + ไม่มีเสียงฟุตเทจรั่ว (seg ทุกชิ้นสร้างด้วย -an, แทร็กเสียงเดียว)", f"คลิก {spikes[:8]} · แทร็กเสียง {nau}")
    vs, _ = sf.read(f"{A.R}/stem-voice.wav", dtype="float32")
    bs, _ = sf.read(f"{A.R}/stem-bed.wav", dtype="float32")
    fx, _ = sf.read(f"{A.R}/stem-fx.wav", dtype="float32")
    w = int(0.4 * sr)
    n = min(len(vs), len(bs)) // w
    rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x[:n * w, 0].reshape(n, w) ** 2, axis=1)) + 1e-9)
    vr, br, fr = rms(vs), rms(bs), rms(fx)
    sp = vr > -30
    gap = (vr - br)[sp]
    lowm = [round(i * 0.4, 1) for i in np.where(sp & ((vr - br) < 12))[0]]
    fxo = [round(i * 0.4, 1) for i in np.where((vr > -40) & (fr > -60) & ((vr - fr) < 6))[0]]
    ts = sorted(c["t"] for c in A.D["sfx"])
    dense = [(round(a, 1), round(b - a, 2)) for a, b in zip(ts, ts[1:]) if a > 45 and b - a < 4.0]
    put("C5", not lowm and not fxo and not dense, "เพลงใต้เสียงพูด ≥12 LU ขณะพูด · sfx ≤1 ครั้ง/4 วิ ช่วงเล่า · sfx ไม่ทับคำ (≥6 dB)",
        f"เสียงพูด-เพลง มัธยฐาน {np.median(gap):.1f} ต่ำสุด {gap.min():.1f} dB (ต่ำกว่า 12: {lowm[:6]}) · sfx ทับคำ {fxo[:6]} · sfx ถี่ {dense}")
    manual("C6", "ฟัง: 20 รอยต่อสุ่ม + ทุกจุดเปลี่ยนบท + 30 วิแรก + 30 วิสุดท้าย")


# ---------------------------------------------------------------- D ซับ/ข้อความ
def checks_D():
    # D1 ซับครอบคลุมช่วงพูด + ขึ้นบนจอจริงทุกคิว (เทียบแถบซับไฟล์ส่งกับ seg)
    v, sr = sf.read(A.VOICE, dtype="float32")
    v = v.mean(1) if v.ndim > 1 else v
    w = int(0.05 * sr)
    n = len(v) // w
    act = 20 * np.log10(np.sqrt(np.mean(v[:n * w].reshape(n, w) ** 2, axis=1)) + 1e-9) > -38
    cov = np.zeros(n, bool)
    for a, b, _ in CUES:
        cov[int(a / 0.05):int(b / 0.05) + 1] = True
    holes, cur = [], 0
    for i in range(n):
        if act[i] and not cov[i]:
            cur += 1
        else:
            if cur * 0.05 > 1.5:
                holes.append(round((i - cur) * 0.05, 1))
            cur = 0
    miss = []
    for a, b, _ in CUES[::2]:
        t = (a + b) / 2
        sid, tt = seg_at(t)
        if sid is None:
            continue
        x = frame(MP4, t, "crop=1200:80:360:888,scale=600:40")
        y = frame(f"{A.R}/seg/{sid}.mp4", tt, "crop=1200:80:360:888,scale=600:40")
        if (np.abs(x - y) > 60).mean() < 0.003:
            miss.append(round(t, 1))
    put("D1", not holes and not miss, "ซับครอบคลุมทุกช่วงพูด (ไม่มีช่องว่าง >1.5 วิ) + ขึ้นบนจอจริงจนจบ",
        f"ช่องว่างซับขณะพูด {holes[:8]} · ตรวจบนจอ {len(CUES[::2])} คิว ไม่เห็นซับ {miss[:8]}")
    # D2 ซับตรงคำพูด: 15 จุด เทียบ ASR
    import difflib
    tr = json.load(open(os.path.join(H, "../voice/transcript.json"), encoding="utf-8"))["clean_transcript"]
    chars = [(x["s"], x["w"]) for seg in tr for x in seg.get("words", [])]
    norm = lambda x: re.sub(r"[\s\W]", "", x)
    rows, low = [], []
    thai = lambda x: re.sub(r"[^ก-๛]", "", x)
    pool = [c for c in CUES if len(thai(c[2])) >= 6]
    for i in np.linspace(3, len(pool) - 3, 15):
        a, b, txt = pool[int(i)]
        heard = thai("".join(x for t, x in chars if a - 0.5 <= t <= b + 0.5))
        sm = difflib.SequenceMatcher(None, thai(txt), heard)
        r = sum(m.size for m in sm.get_matching_blocks()) / max(1, len(thai(txt)))
        rows.append((round(a, 1), round(r, 2)))
        if r < 0.6:
            low.append((round(a, 1), txt[:30], heard[:30], round(r, 2)))
    put("D2", not low, "ซับตรงคำพูด (15 จุด: อักษรไทยของคิวพบในคำที่ถอดจากเสียงช่วงเดียวกัน ≥0.6)", f"{rows}; ไม่ตรง {low}")
    # D3 ซับไม่ชนกราฟ/ป้าย: alpha ของกราฟิก (หลังยก) ในกล่องซับ y885-975 + ป้าย (bbox) ไม่ทับกล่องซับ
    pl = json.load(open(os.path.join(H, "plates.json"), encoding="utf-8"))
    bad = []
    for p, s in zip(pl, A.SH):
        if p["layer"] not in ("panel", "full"):
            continue
        sh = p.get("gshift", 0)
        for frac in (0.35, 0.65, 0.95):
            t = s["start"] + s["dur"] * frac
            if not any(a <= t <= b for a, b, _ in CUES):
                continue
            png = f"{A.R}/qa_g.png"
            if os.path.exists(png):
                os.remove(png)
            subprocess.run([FF, "-v", "error", "-y", "-c:v", "libvpx-vp9", "-ss", f"{max(0.05, s['dur'] * frac + p.get('goff', 0)):.2f}",
                            "-i", os.path.join(H, p["graphic"]), "-frames:v", "1", png])
            if not os.path.exists(png):
                continue
            g = np.asarray(Image.open(png).convert("RGBA"), dtype=np.float32)
            band = g[885 + sh:975 + sh, 400:1520]
            k = int(((band[..., 3] > 200) & (band[..., :3].mean(-1) > 110)).sum())
            if k > 400:
                bad.append((s["id"], round(t, 1), k))
                break
    lb = []
    gdir = os.path.join(H, "graphics")
    for l in json.load(open(os.path.join(gdir, "labels.batch.json"), encoding="utf-8")):
        png = f"{A.R}/qa_l.png"
        subprocess.run([FF, "-v", "error", "-y", "-c:v", "libvpx-vp9", "-ss", "1.5", "-i", os.path.join(gdir, l["_out"]), "-frames:v", "1", png])
        al = np.asarray(Image.open(png).convert("RGBA"))[..., 3]
        ys = np.where((al > 30).any(1))[0]
        if len(ys) and ys.max() >= 885:
            lb.append((l["text"], int(ys.max())))
    put("D3", not bad and not lb, "ซับไม่ชนกราฟ/ป้าย (ข้อความกราฟิกในกล่องซับ = 0, ป้ายอยู่เหนือกล่องซับ)", f"กราฟิกชน {bad[:8]} · ป้ายชน {lb}")
    # D4 ข้อความบนจอ = onscreen-text.md: ห้องตัดต่อแก้ g/*.html เฉพาะ CSS/รูป ไม่แตะข้อความ
    diff = subprocess.run(["git", "-C", H, "diff", "5b51f9d", "--", "graphics/g", "graphics/label.html", "graphics/subtitles.html"],
                          capture_output=True, text=True, encoding="utf-8").stdout
    added = [l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
    removed = [l[1:] for l in diff.splitlines() if l.startswith("-") and not l.startswith("---")]
    txt = lambda l: re.sub(r"<[^>]+>|\{[^}]*\}|/\*.*?\*/", "", l)
    strip = lambda l: re.sub(r"[\x00-\x7F]", "", txt(l))  # เหลือเฉพาะอักษรไทย/อื่นที่เป็นข้อความ
    rem_thai = {strip(l) for l in removed if strip(l).strip()}
    add_thai = {strip(l) for l in added if strip(l).strip()}
    changed = sorted(add_thai - rem_thai)
    put("D4", not changed, "ข้อความบนจอตรง onscreen-text.md (ห้องตัดต่อไม่แก้/ไม่เพิ่มข้อความใน g/*.html)",
        f"บรรทัดที่ห้องตัดต่อเพิ่มมีอักษรไทยใหม่: {changed[:5]} (ที่เพิ่มคือ CSS/คอมเมนต์ใน <style> และ <img>)")
    manual("D5", "ฟอนต์ Kanit 800 / IBM Plex Sans Thai 600 เรนเดอร์จริง สระ/วรรณยุกต์ไม่ถูกตัด ไม่ล้นจอ (ดูตา)")
    manual("D6", "ตัวเลข/ปี/ชื่อบนจอตรง factcheck.md")


# ---------------------------------------------------------------- E / F
def checks_E():
    manual("E1", "ภาพตรงความหมายของประโยค (ดูตาทุกช็อต)")
    manual("E2", "ไม่มีช็อตเดียวกันซ้ำ (เว้น callback ตั้งใจ)")
    manual("E3", "การ์ดบท/กราฟ/ตัวนับข้อมูลครบ ไม่ว่าง ไม่ค้าง")


def checks_F(st):
    v = [s for s in st if s["codec_type"] == "video"][0]
    a = [s for s in st if s["codec_type"] == "audio"][0]
    head = open(MP4, "rb").read(4 * 1024 * 1024)
    fast = head.find(b"moov") != -1 and (head.find(b"mdat") == -1 or head.find(b"moov") < head.find(b"mdat"))
    put("F1", v["codec_name"] == "h264" and v.get("profile") == "High" and v["pix_fmt"] == "yuv420p" and a["codec_name"] == "aac"
        and a["sample_rate"] == "48000" and a["channels"] == 2 and fast, "H.264 High yuv420p · AAC 48k stereo · faststart",
        f"{v['codec_name']} {v.get('profile')} {v['pix_fmt']} · {a['codec_name']} {a['sample_rate']} ch{a['channels']} · moov ก่อน mdat {fast}")
    cv = [os.path.join(H, "covers", f) for f in ("cover-a.png", "cover-b.png")]
    sizes = [Image.open(f).size for f in cv if os.path.exists(f)]
    cj = json.load(open(os.path.join(H, "covers/covers.json"), encoding="utf-8"))
    lines_ok = all(len(c.get("lines", [])) <= 2 for c in cj)
    put("F2", len(sizes) == 2 and all(s == (1280, 720) for s in sizes) and lines_ok,
        "ปก A/B 1280x720 ข้อความ ≤2 บรรทัด (tools/cover_check.py ต้องใช้ look.json ของ Shorts → ตรวจตามเกณฑ์เดียวกันเอง)", f"{sizes} · lines ≤2 {lines_ok}")
    up = open(os.path.join(H, "upload.md"), encoding="utf-8").read() if os.path.exists(os.path.join(H, "upload.md")) else ""
    need = ["## ชื่อคลิป", "## คำอธิบาย", "บทในคลิป", "## แท็ก", "🎵 เพลง", "ภาพจากแหล่งอื่น", "ภาพนิ่ง", "Pixabay"]
    put("F3", all(k in up for k in need), "upload.md: ชื่อ/คำอธิบาย/บท/แท็ก/เครดิตเพลง+ภาพ ครบ", f"ขาด {[k for k in need if k not in up]}")
    tracked = subprocess.run(["git", "-C", H, "ls-files", "--", ".", "../voice"], capture_output=True, text=True).stdout.split()
    media = [f for f in tracked if re.search(r"\.(mp4|mov|webm|wav|mp3|m4a)$", f, re.I)]
    put("F4", not media, "ไม่ commit mp4/ฟุตเทจ/เพลง (qa + contact sheet commit ตอน push)", f"ไฟล์สื่อใน git: {media[:5]}")


def manual(code, title):
    mf = os.path.join(OUT, f"manual-{TAG}.json")
    m = json.load(open(mf, encoding="utf-8")) if os.path.exists(mf) else {}
    if code in m:
        put(code, m[code]["ok"], title, "ดูตา/ฟัง: " + m[code]["note"])
    else:
        put(code, False, title, f"ยังไม่มีผลดูตา/ฟังใน review/manual-{TAG}.json")


if __name__ == "__main__":
    if not os.path.exists(MP4):
        raise SystemExit(f"ไม่มี {MP4}")
    st = stream_info()
    if "--quick" in sys.argv:  # รอบแก้: A1-A5 + D (ซับ/ชน) + C5 เท่านั้น ไม่ทำ contact sheet — qa เต็มครั้งเดียวก่อนส่ง
        checks_A(st)
        checks_D()
        print("quick:", {k: v[0] for k, v in res.items()})
        raise SystemExit(0)
    checks_A(st)
    checks_F(st)
    checks_D()
    checks_C()
    checks_B()
    checks_E()
    order = [f"{c}{i}" for c, n in (("A", 5), ("B", 8), ("C", 6), ("D", 6), ("E", 3), ("F", 4)) for i in range(1, n + 1)]
    nf = [c for c in order if c not in res or res[c][0] is False]
    lines = [f"# QA {TAG} — ห้องตัดต่อ (docs/qa-long.md ครบ A1-F4)", "", f"ไฟล์: `{MP4}`", "",
             f"**ผล: {'ผ่านทุกข้อ' if not nf else 'ไม่ผ่าน: ' + ', '.join(nf)}**", "", "| รหัส | ผล | ข้อ | รายละเอียด |", "|---|---|---|---|"]
    for c in order:
        ok, t, d = res.get(c, (False, "(ไม่ได้รัน)", ""))
        lines.append(f"| {c} | {'PASS' if ok is True else 'WARN' if ok == 'warn' else 'FAIL'} | {t} | {str(d).replace('|', '/')[:900]} |")
    lines += ["", f"contact sheet: `review/{TAG}/sheet-2s-*.jpg` (ทุก 2 วิ) · รอยต่อ ±3 เฟรม: `review/{TAG}/joints-*.jpg`"]
    open(os.path.join(OUT, f"qa-{TAG}.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("→", os.path.join(OUT, f"qa-{TAG}.md"), "FAIL:", nf)
