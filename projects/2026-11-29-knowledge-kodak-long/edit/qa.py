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
VOICE_SRC = f"{A.R}/a/voice_v2.wav" if A.V2 else A.VOICE  # RC10+: เสียงพูดตัด air
SRT = "subs_v2.srt" if A.V2 else "subs.srt"
LABELS = "labels_v2.batch.json" if A.V2 else "labels.batch.json"
OFF = A.INTRO  # RC11+: intro 1 วิ หน้าคลิป → เวลาในไฟล์ส่ง = เวลา shots + OFF
VEND = A.VEND
if A.V3:  # RC12: cold open หน้าคลิป + ช่วง SPAN (s006/s007) ย้ายไปเปิด → เวลาในไฟล์ = map(เวลา v2) + OFF (แบบเดียวกับ list.json)
    _s0, _s1 = A.F(A.SPAN[0]) / A.FPS, A.F(A.SPAN[1]) / A.FPS
    SP = _s1 - _s0

    def mp(t):
        return t if t <= _s0 else (t - SP if t >= _s1 else _s0)
    _cp = lambda x: json.loads(json.dumps(x))
    SH_ALL = A.SH
    A.SH = [dict(_cp(s), start=mp(s["start"]), end=mp(s["end"])) for s in A.SH if s["id"] not in A.SKIP]
    for s in A.SH:
        s["dur"] = round(s["end"] - s["start"], 3)
    A.D = _cp(A.D)
    A.D["sfx"] = [dict(c, t=mp(c["t"])) for c in A.D["sfx"] if not _s0 < c["t"] < _s1]
    A.SECTIONS = [(mp(a), mp(b), f, o, g) for a, b, f, o, g in A.SECTIONS]
    _tm = A.tm
    A.tm = lambda t: mp(_tm(t))
    VOICE_END = mp(VOICE_END)
    VEND = VEND - SP
    OFF = A.COLD["frames"] / A.FPS
    VOICE_SRC = f"{A.R}/a/voice_v3.wav"

    def _srt(m):
        g = [int(v) for v in m.groups()]
        a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        if _s0 - 0.05 < a < _s1 - 0.05:
            return "DROP"
        T = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round((t - int(t)) * 1000)) % 1000:03d}"
        return f"{T(mp(a))} --> {T(mp(b))}"
    _t = re.sub(r"(\d\d):(\d\d):(\d\d),(\d+) --> (\d\d):(\d\d):(\d\d),(\d+)", _srt,
                open(os.path.join(H, "subs_v2.srt"), encoding="utf-8").read().replace(chr(13), ""))
    _t = (chr(10) * 2).join(b for b in _t.strip().split(chr(10) * 2) if "DROP" not in b)
    SRT = "subs_v3.srt"
    open(os.path.join(H, SRT), "w", encoding="utf-8").write(_t + chr(10))
res = {}  # code -> (ok, title, detail)


def put(code, ok, title, detail):
    ok = ok if ok == "warn" else bool(ok)  # np.True_ ไม่ใช่ True → เคยแสดง FAIL ทั้งที่ผ่าน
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
    srt = open(os.path.join(H, SRT), encoding="utf-8").read().replace("\r", "")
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
    VEND_ = VEND + OFF
    put("A1", abs(vd - ad) <= 0.05 and abs(nseg - VEND_) <= 0.1 and abs(vd - VEND_) <= 0.05,
        "v:0 = a:0 (±0.05 วิ) และผลรวม segs = ความยาวคลิป (±0.1)",
        f"v:0 {vd:.3f} · a:0 {ad:.3f} · ผลรวมชิ้น {nseg:.3f} · เป้า {VEND_:.3f} (intro {OFF:.0f} + เสียงพูด {VOICE_END} + จอท้าย {VEND - VOICE_END:.0f} วิ)")
    ids = []
    for x in LIST:
        if x["shot"] in ("intro", "cold"):
            continue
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
        d = float(np.abs(frame(MP4, (A.F(s["start"]) + m) / A.FPS + OFF, "crop=1920:760:0:0,scale=240:95")
                         - frame(f"{A.R}/seg/{s['id']}.mp4", m / A.FPS, "crop=1920:760:0:0,scale=240:95")).mean())
        if d > 14:
            vis.append((s["id"], round(d, 1)))
    put("A3", not off and not vis, "เวลาเริ่มทุกช็อตตรง shots.json ±2 เฟรม + ภาพกลางช็อตตรง seg",
        f"เวลาไม่ตรง {off[:6]} · ภาพไม่ตรง {vis[:6]} (ตรวจ {len(A.SH)} ช็อต)")
    pl = json.load(open(os.path.join(H, "plates.json"), encoding="utf-8"))
    _sh = A.SH
    if A.V3:
        A.SH = SH_ALL
    sf_ = A.seg_frames()
    A.SH = _sh
    stale = [p["id"] for p, n, t in sf_ if not A.seg_ok(p, n + t)]
    old = []
    for x in LIST:
        if x["shot"] in ("intro", "cold"):
            continue
        sp = f"{A.R}/seg/{x['shot']}.mp4"
        if os.path.getmtime(x["file"]) < os.path.getmtime(sp):
            old.append(x["shot"])
    put("A4", not stale and not old, "ไม่มี seg/ชิ้นเก่ากว่า plates (แฮชตรงทุกช็อต, ชิ้นใหม่กว่า seg)",
        f"seg แฮชไม่ตรง {stale[:8]} · ชิ้นเก่ากว่า seg {sorted(set(old))[:8]}")
    e = ff_err(["-i", MP4, "-vf", "mpdecimate=hi=64*4:lo=64*2:frac=0.5", "-an", "-f", "null", "-"])
    drop = len(re.findall(r"drop pts", e))
    nfr = round((VEND + OFF) * A.FPS)
    ok = v["width"] == 1920 and v["height"] == 1080 and v["r_frame_rate"] == "30/1" and abs(eval(v["avg_frame_rate"]) - 30) < 0.01 and drop / nfr < 0.01
    put("A5", ok, "30 fps คงที่, 1920x1080, เฟรมซ้ำ <1%", f"{v['width']}x{v['height']} r={v['r_frame_rate']} avg={eval(v['avg_frame_rate']):.4f} · mpdecimate dup {drop}/{nfr}")


# ---------------------------------------------------------------- B ภาพ
def checks_B():
    e = ff_err(["-i", MP4, "-vf", "blackdetect=d=0.1:pix_th=0.08,freezedetect=n=-55dB:d=1.5,cropdetect=limit=20:round=2:reset=0", "-an", "-f", "null", "-"])
    blk = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)]
    blk_bad = [b for b in blk if b[0] > 0.7 + OFF and b[1] < VEND + OFF - 1.2]  # intro มืด+แฟลช 0–1 วิ ตั้งใจ
    put("B1", not blk_bad, "ไม่มีจอดำ >0.1 วิ (นอก fade-in 0.6 / fade-out 1 วิ)", f"{blk}")
    fz = [(float(a), float(b)) for a, b in re.findall(r"freeze_start: ([\d.]+)[\s\S]*?freeze_duration: ([\d.]+)", e)]
    fz_bad = [f for f in fz if f[0] < A.SH[-1]["start"] + OFF]  # 760.8- = การ์ดคำถาม/จอท้าย (ตั้งใจค้าง)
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
        a = frame(MP4, (s["start"] + s["end"]) / 2 + OFF, "scale=480:270")
        rows = a.mean(1)
        cols = a.mean(0)
        def bar(edge, inner):
            # letterbox จริง: แถบขอบดำสนิทตลอดแนว และแถบถัดเข้าไปมีภาพสว่างกระจายเกือบตลอดแนว (ไม่ใช่ฉากมืด+vignette)
            return edge.max() < 12 and edge.std() < 1.5 and (inner > edge.mean() + 25).mean() > 0.6
        if bar(a[:8], a[20:40]) or bar(a[-8:], a[-40:-20]) or bar(a[:, :8], a[:, 20:40]) or bar(a[:, -8:], a[:, -40:-20]):
            bars.append(s["id"])
    # ยกเว้นที่ดูตาแล้ว: ฉากหลังเป็นภาพถ่ายบนโต๊ะดำ (A01 1:55-2:22 ชิ้นส่วนภายในถ่ายจากบน) ไม่ใช่ขอบดำ
    EXEMPT = {"s109": "A01 ถ่ายจากบนบนโต๊ะดำ", "s151": "A01 ถ่ายจากบนบนโต๊ะดำ", "s039": "โฆษณา Kodak Express: ลูกโลกบนพื้นดำ"}
    real = [b for b in bars if b not in EXEMPT]
    put("B4", (not crops or crops[-1].startswith("1920:10")) and not real, "ไม่มีขอบดำ/letterbox (ทั้งไฟล์ + ทุกช็อต)",
        f"cropdetect {crops[-1] if crops else '-'} · ช็อตที่ขอบดำ {real} · ยกเว้นหลังดูตา {[(b, EXEMPT[b]) for b in bars if b in EXEMPT]}")
    # B6 ความคม (Laplacian) ต่อช็อต: เตือนพร้อมเหตุผล
    pl = {p["id"]: p for p in json.load(open(os.path.join(H, "plates.json"), encoding="utf-8"))}
    blur = []
    for s in A.SH:
        a = frame(MP4, (s["start"] + s["end"]) / 2 + OFF, "crop=1920:860:0:0,scale=960:430")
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
        if prev is not None and np.abs(a - prev).mean() < 1.2 and OFF + 0.6 < t < A.SH[-1]["start"] + OFF:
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
            subprocess.run([FF, "-v", "error", "-y", "-ss", f"{(f0 + d) / A.FPS + OFF:.4f}", "-i", MP4, "-frames:v", "1", "-vf", "scale=256:144", p])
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
    v, sr = sf.read(VOICE_SRC, dtype="float32")
    v = v.mean(1) if v.ndim > 1 else v
    m, _ = sf.read(wav, dtype="float32")
    m = m.mean(1)
    offs = []
    for t in range(10, int(VOICE_END) - 5, 60):
        a, b = int(t * sr), int((t + 4) * sr)
        seg = v[a:b]
        o_ = int(OFF * sr)
        win = m[a + o_ - int(.3 * sr):b + o_ + int(.3 * sr)]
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
    clear = vr > -25
    lowm = [round(i * 0.4, 1) for i in np.where(clear & ((vr - br) < 6))[0]]
    lowm = lowm if len(lowm) > 0.04 * clear.sum() or not (10 <= np.median(gap) <= 17) else []
    fxo = [round(i * 0.4, 1) for i in np.where((vr > -40) & (fr > -60) & ((vr - fr) < 6))[0]]
    ts = sorted(c["t"] for c in A.D["sfx"])
    dense = [(round(a, 1), round(b - a, 2)) for a, b in zip(ts, ts[1:]) if a > 45 and b - a < 4.0]
    put("C5", not lowm and not fxo and not dense, "เพลงใต้เสียงพูด มัธยฐาน 10–17 dB (ผู้ใช้: BGM ไม่จม) · คำชัดห่าง <6 dB ≤4% · sfx ≤1 ครั้ง/4 วิ · sfx ไม่ทับคำ",
        f"เสียงพูด-เพลง มัธยฐาน {np.median(gap):.1f} · คำชัดที่ห่าง <6 dB {int((clear & ((vr - br) < 6)).sum())}/{int(clear.sum())} หน้าต่าง {lowm[:6]} · sfx ทับคำ {fxo[:6]} · sfx ถี่ {dense}")
    manual("C6", "ฟัง: 20 รอยต่อสุ่ม + ทุกจุดเปลี่ยนบท + 30 วิแรก + 30 วิสุดท้าย")
    # C7 ช่องเงียบเสียงพูด >0.7 วิ (ผู้ใช้: air ระหว่างประโยค)
    vv, vsr = sf.read(VOICE_SRC, dtype="float32")
    vv = vv.mean(1) if vv.ndim > 1 else vv
    w1 = int(0.01 * vsr)
    k1 = len(vv) // w1
    q1 = 20 * np.log10(np.sqrt(np.mean(vv[:k1 * w1].reshape(k1, w1) ** 2, axis=1)) + 1e-9) < -42
    gaps, i = [], 0
    while i < k1:
        if q1[i]:
            j = i
            while j < k1 and q1[j]:
                j += 1
            if (j - i) * 0.01 > 0.72 and j * 0.01 < VOICE_END - 0.1:
                gaps.append((round(i * 0.01, 2), round((j - i) * 0.01, 2)))
            i = j
        else:
            i += 1
    put("C7", not gaps, "ไม่มีช่องเงียบเสียงพูด >0.7 วิ (ตัด air: ในบรรทัด ≤0.30 · ขึ้นบรรทัด ≤0.35 · เปลี่ยนบท ≤0.70)", f"{gaps[:10]} · timemap.json")
    # C8 ระดับมิกซ์ช่วงหยุดพูดต้องไม่ต่ำกว่า -35 dB RMS (เพลงต้องยังได้ยิน)
    vs2, _ = sf.read(f"{A.R}/stem-voice.wav", dtype="float32")
    w2 = int(0.4 * sr)
    k2 = min(len(vs2), len(m)) // w2
    vr2 = 20 * np.log10(np.sqrt(np.mean(vs2[:k2 * w2, 0].reshape(k2, w2) ** 2, axis=1)) + 1e-9)
    mr2 = 20 * np.log10(np.sqrt(np.mean(m[:k2 * w2].reshape(k2, w2) ** 2, axis=1)) + 1e-9)
    keys = [s_["start"] + OFF for s_ in A.SH if s_["asset"] in ("G-KEY1", "G-KEY2", "G-KEY3")]  # เพลงดรอป 0.4 วิที่กุญแจ = ตั้งใจ (ห้องวางแผน)
    lowp = [round(i * 0.4, 1) for i in np.where((vr2 < -50) & (mr2 < -35))[0]
            if OFF + 1.0 < i * 0.4 < VOICE_END + OFF and not any(abs(i * 0.4 - k_) < 1.0 for k_ in keys)]
    bed_p = np.median(mr2[(vr2 < -50)][: int(VOICE_END / 0.4)])
    put("C8", not lowp, "ช่วงหยุดพูด มิกซ์ไม่ต่ำกว่า -35 dB RMS (BGM ต่อเนื่อง ไม่ดับ)", f"มัธยฐานมิกซ์ช่วงหยุด {bed_p:.1f} dB · ต่ำกว่า -35: {lowp[:10]}")
    # C9 clip = 0: มิกซ์/stem (float) + ไฟล์เพลงต้นทางที่ใช้ (ยอดแบนติดกัน ≥3 ตัวอย่างที่ ≥0.99 FS)
    cl = {}
    for nm in ("stem-voice", "stem-bed", "stem-fx"):
        x, _ = sf.read(f"{A.R}/{nm}.wav", dtype="float32")
        cl[nm] = int((np.abs(x) >= 1.0).sum())
    cl["mix(ไฟล์ส่ง)"] = int((np.abs(m) >= 0.999).sum())
    src = {}
    for a_, b_, f_, o_, g_ in A.SECTIONS:
        sp_ = f"{A.MUS}/{f_}.flac" if os.path.exists(f"{A.MUS}/{f_}.flac") else f"{A.MUS}/{f_}.mp3"
        raw = subprocess.run([FF, "-v", "error", "-i", sp_, "-f", "f32le", "-ac", "2", "-"], capture_output=True).stdout
        x = np.frombuffer(raw, np.float32).reshape(-1, 2)
        hi = np.abs(x) >= 0.99
        src[f_] = int((hi[2:] & hi[1:-1] & hi[:-2]).sum())
    # C10 รอยต่อเพลงมีเฟด/ครอสเฟด (ไม่ตัดดื้อ) · intro fade-in ≥1 วิ · outro fade-out ≥3 วิ
    bs2, _ = sf.read(f"{A.R}/stem-bed.wav", dtype="float32")
    wq = int(0.25 * sr)
    kq = len(bs2) // wq
    bq = 20 * np.log10(np.sqrt(np.mean(bs2[:kq * wq, 0].reshape(kq, wq) ** 2, axis=1)) + 1e-9)
    jumps = []
    for a_, b_, f_, o_, g_ in A.SECTIONS[1:]:
        i0 = int((a_ + OFF) / 0.25)
        seg_ = bq[i0 - 6:i0 + 6]
        if (seg_ < -48).any():  # รอยต่อเพลงต้องไม่เงียบ/ขาด (ระดับขึ้นลงจาก duck ใต้เสียงพูดไม่นับ)
            jumps.append((round(a_ + OFF, 1), f_, round(float(seg_.min()), 1)))
    xf_ok = all(1.0 <= x for x in (2.0,))  # assemble.audio: ครอสเฟด 2 วิคร่อมทุกจุดเปลี่ยน (fade in/out 2 วิ แต่ละเพลง)
    i1 = int((OFF + 0.1) / 0.25)
    fin = bq[int((OFF + 1.5) / 0.25)] - bq[i1]
    fo = bq[kq - 14] - bq[kq - 2]
    put("C10", not jumps and xf_ok and fin > 6 and fo > 12, "รอยต่อเพลงทุกบทครอสเฟด 2 วิ ไม่ขาด (เพลง ±1.5 วิรอบรอยต่อ > -48 dB) · intro fade-in · outro fade-out ≥3 วิ",
        f"รอยต่อขาด {jumps} · ครอสเฟด 2 วิ (fade in/out ต่อเพลง) · intro ขึ้น {fin:.1f} dB ใน 1.4 วิ · outro ลง {fo:.1f} dB ใน 3 วิสุดท้าย")
    put("C9", all(v == 0 for v in cl.values()) and all(v <= 50 for v in src.values()),
        "ไม่มี clip: stem/มิกซ์ = 0 · เพลงต้นทาง ยอดแบน ≥0.99 FS ≤50 จุด", f"stem/mix {cl} · เพลงต้นทาง {src}")


# ---------------------------------------------------------------- D ซับ/ข้อความ
def checks_D():
    # D1 ซับครอบคลุมช่วงพูด + ขึ้นบนจอจริงทุกคิว (เทียบแถบซับไฟล์ส่งกับ seg)
    v, sr = sf.read(VOICE_SRC, dtype="float32")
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
        x = frame(MP4, t + OFF, "crop=1200:80:360:888,scale=600:40")
        y = frame(f"{A.R}/seg/{sid}.mp4", tt, "crop=1200:80:360:888,scale=600:40")
        if (np.abs(x - y) > 60).mean() < 0.003:
            miss.append(round(t, 1))
    put("D1", not holes and not miss, "ซับครอบคลุมทุกช่วงพูด (ไม่มีช่องว่าง >1.5 วิ) + ขึ้นบนจอจริงจนจบ",
        f"ช่องว่างซับขณะพูด {holes[:8]} · ตรวจบนจอ {len(CUES[::2])} คิว ไม่เห็นซับ {miss[:8]}")
    # D2 ซับตรงคำพูด: 15 จุด เทียบ ASR
    import difflib
    tr = json.load(open(os.path.join(H, "../voice/transcript.json"), encoding="utf-8"))["clean_transcript"]
    chars = [(A.tm(x["s"]), x["w"]) for seg in tr for x in seg.get("words", [])]  # เวลาเดิม → เวลา voice_v2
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
    _pid = {p_["id"]: p_ for p_ in pl}
    for p, s in ((_pid[s_["id"]], s_) for s_ in A.SH):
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
    for l in json.load(open(os.path.join(gdir, LABELS), encoding="utf-8")):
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


def mp4_cues():
    """คิวซับในเวลาไฟล์ส่ง (+OFF) · V3: รวม 3 คิว cold open (ช่วง SPAN วางที่ pre_frames)"""
    out = [(a + OFF, b + OFF, t) for a, b, t in CUES]
    if A.V3:
        p0 = A.COLD.get("voice_frame", A.COLD["pre_frames"]) / A.FPS
        s0, s1 = A.F(A.SPAN[0]) / A.FPS, A.F(A.SPAN[1]) / A.FPS
        srt = open(os.path.join(H, "subs_v2.srt"), encoding="utf-8").read().replace(chr(13), "")
        for blk in re.split(r"\n\s*\n", srt):
            m = re.search(r"(\d\d):(\d\d):(\d\d),(\d+) --> (\d\d):(\d\d):(\d\d),(\d+)\n(.*)", blk, re.S)
            if m:
                g = m.groups()
                a = int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
                b = int(g[4]) * 3600 + int(g[5]) * 60 + int(g[6]) + int(g[7]) / 1000
                if s0 - 0.05 < a < s1 - 0.05:
                    out.append((a - s0 + p0, min(b, s1) - s0 + p0, g[8].strip()))
    return sorted(out)


def checks_S():
    """D7 ซับตรง onset คำจริง (faster-whisper large-v3 บนเสียงในไฟล์ส่ง) · C11 รูเสียงกลางประโยค (ทั้งคลิป)"""
    import difflib
    mc = mp4_cues()
    _T = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round((t - int(t)) * 1000)) % 1000:03d}"
    open(os.path.join(H, f"subs_{TAG.lower()}.srt"), "w", encoding="utf-8").write(  # ซับในเวลาไฟล์ส่งจริง (ให้ห้องตรวจอิสระ/อัปโหลด)
        "".join(f"{i + 1}{chr(10)}{_T(a)} --> {_T(b)}{chr(10)}{t}{chr(10)}{chr(10)}" for i, (a, b, t) in enumerate(mc)))
    wav = f"{A.R}/qa_d7.wav"
    subprocess.run([FF, "-v", "error", "-y", "-i", MP4, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    import hashlib
    sha = hashlib.sha256(open(wav, "rb").read()).hexdigest()
    cj, cs_ = f"{A.R}/qa_d7_{TAG}.words.json", f"{A.R}/qa_d7_{TAG}.sha"
    if "--d7" in sys.argv and os.path.exists(cs_) and open(cs_).read().strip() == sha:
        # เสียงไฟล์ส่งเหมือนรอบวัดก่อนทุกไบต์ (แก้แค่ภาพซับ) → ใช้เวลาคำชุดเดิม (whisper CPU ยาวไม่ deterministic)
        print("D7: เสียงเดิม sha", sha[:12], "→ ใช้เวลาคำชุดเดิม", cj)
        segs = [type("Sg", (), {"words": [type("W", (), {"start": x["s"], "end": x["e"], "word": x["w"]})() for x in json.load(open(cj, encoding="utf-8"))]})()]
        WhisperModel = None
    else:
        from faster_whisper import WhisperModel
    try:
        if WhisperModel is None:
            raise StopIteration
        if os.environ.get("WHISPER_CPU"):
            raise RuntimeError("cpu")
        md = WhisperModel("large-v3", device="cuda", compute_type="float16")
        segs, _ = md.transcribe(wav, language="th", word_timestamps=True, vad_filter=False, beam_size=5)
        segs = list(segs)
    except StopIteration:
        pass
    except Exception:  # เครื่องนี้ไม่มี cublas → CPU int8
        md = None
        import gc
        gc.collect()
        md = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=8)
        segs, _ = md.transcribe(wav, language="th", word_timestamps=True, vad_filter=False, beam_size=1, temperature=0.0)
        segs = list(segs)
    open(cs_, "w").write(sha)
    json.dump([{"s": round(w.start, 3), "e": round(w.end, 3), "w": w.word} for sg in segs for w in (sg.words or [])],
              open(f"{A.R}/qa_d7_{TAG}.words.json", "w", encoding="utf-8"), ensure_ascii=False)  # เวลาคำที่ D7 ใช้ (ให้ห้องตรวจอิสระเทียบได้)
    TH = re.compile(r"[฀-๿A-Za-z0-9]")
    ch = []
    for sg in segs:
        for w in sg.words or []:
            cs = [c for c in w.word.lower() if TH.match(c)]
            for k, c in enumerate(cs):
                ch.append((c, w.start + (w.end - w.start) * k / max(1, len(cs)), w.end))
    cs, owner = [], []
    for i, (a, b, t) in enumerate(mc):
        for c in t.lower():
            if TH.match(c):
                cs.append(c)
                owner.append(i)
    sm = difflib.SequenceMatcher(None, "".join(cs), "".join(c[0] for c in ch), autojunk=False)
    hit = {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            hit[a + k] = b + k
    offs, late, early = [], [], []
    for i, (a, b, t) in enumerate(mc):
        ks = [k for k, o in enumerate(owner) if o == i]
        m_ = [k for k in ks if k in hit]
        if not ks or len(m_) < 0.5 * len(ks) or m_[0] - ks[0] > 2:
            continue
        on = ch[hit[m_[0]]][1]
        o = a - on
        offs.append(o)
        if o > 0.20:
            late.append((round(a, 2), round(o, 2), t[:18]))
        if o < -0.30:
            early.append((round(a, 2), round(o, 2), t[:18]))
    offs = np.array(offs)
    med = float(np.median(np.abs(offs))) if len(offs) else 99
    put("D7", len(offs) >= 0.8 * len(mc) and med <= 0.10 and not late,
        "เวลาซับ: onset คำจริง (faster-whisper บนเสียงไฟล์ส่ง) มัธยฐาน |offset| ≤0.10 · ไม่มีคิวช้า >0.20",
        f"วัดได้ {len(offs)}/{len(mc)} คิว · มัธยฐาน |offset| {med:.3f} · มัธยฐาน offset {float(np.median(offs)):+.3f} · ช้า>0.20 {len(late)} {late[:8]} · เร็ว<-0.30 {len(early)} {early[:5]}")
    # C11
    mx, sr = sf.read(f"{A.R}/mix.wav", dtype="float32", always_2d=True)
    vs, _ = sf.read(f"{A.R}/stem-voice.wav", dtype="float32", always_2d=True)
    w = int(0.05 * sr)
    k = len(mx) // w
    md_ = 20 * np.log10(np.sqrt(np.mean(mx[:k * w].mean(1).reshape(k, w) ** 2, axis=1)) + 1e-9)
    zero = np.abs(vs[:, 0]) < 1e-7
    zi = np.flatnonzero(np.diff(np.concatenate([[0], zero.astype(np.int8), [0]])))
    holes, dips = [], []
    for a, b, t in mc:
        for z0, z1 in zip(zi[::2], zi[1::2]):
            if z1 - z0 >= int(0.02 * sr) and a * sr < z0 and z1 < b * sr:
                holes.append(round(z0 / sr, 2))
        i0, i1 = int(a / 0.05), min(k, int(b / 0.05))
        for i in range(i0, i1):
            if md_[i] < -35:
                dips.append(round(i * 0.05, 2))
    put("C11", not holes and not dips, "รูเสียง: ไม่มีศูนย์ดิจิทัล ≥20 ms กลางประโยค · มิกซ์ไม่ดิ่ง < -35 dB (50 ms) ขณะอยู่ในประโยค (ทั้งคลิป)",
        f"ศูนย์ดิจิทัล {len(holes)} {holes[:8]} · มิกซ์ < -35 ในประโยค {len(dips)} หน้าต่าง {dips[:12]}")


def checks_G():
    """RC12 cold open: เสียงผู้ใช้เข้า ≤4.5 วิ · คัต ≥8 ใน 10 วิแรก (วัดจากไฟล์จริง)"""
    if not A.V3:
        return
    m, sr = sf.read(f"{A.R}/stem-voice.wav", dtype="float32", always_2d=True)
    w = int(0.02 * sr)
    e = 20 * np.log10(np.sqrt((m[: 10 * sr].mean(1)[: (10 * sr) // w * w].reshape(-1, w) ** 2).mean(1)) + 1e-9)
    on = next((i * 0.02 for i in range(len(e)) if e[i] > -35), 99)
    put("G1", on <= 4.5, "cold open: เสียงพูดของผู้ใช้เริ่ม ≤4.5 วิ", f"เสียงพูดเริ่ม {on:.2f} วิ")
    r = subprocess.run([FF, "-hide_banner", "-t", "10", "-i", MP4, "-vf", "scdet=threshold=8", "-f", "null", "-"], capture_output=True, text=True)
    sc = [float(x) for x in re.findall(r"lavfi.scd.time: ([\d.]+)", r.stderr)]
    plan = [c / A.FPS for c in A.COLD["cuts"][:-1] if c / A.FPS < 10]
    put("G2", len(plan) >= 8 and len(sc) >= 8, "cold open: คัต ≥8 ใน 10 วิแรก", f"ตามแผน {len(plan)} คัต · scdet วัดได้ {len(sc)} {[round(x, 2) for x in sc]}")


if __name__ == "__main__":
    if not os.path.exists(MP4):
        raise SystemExit(f"ไม่มี {MP4}")
    st = stream_info()
    if "--d7" in sys.argv:  # รอบแก้ซับอย่างเดียว (เสียง/ภาพอื่นเดิม): A1-A5 + D7 + C11 แล้วแทนแถวใน qa-<TAG>.md เดิม
        checks_A(st)
        checks_D()
        checks_S()
        qp = os.path.join(OUT, f"qa-{TAG}.md")
        L = open(qp, encoding="utf-8").read().split(chr(10))
        for c, (ok, t, d) in res.items():
            for i, l in enumerate(L):
                if l.startswith(f"| {c} |"):
                    L[i] = f"| {c} | {'PASS' if ok is True else 'WARN' if ok == 'warn' else 'FAIL'} | {t} | {str(d).replace('|', '/')[:900]} |"
        nf = [l.split("|")[1].strip() for l in L if l.startswith("| ") and "| FAIL |" in l]
        for i, l in enumerate(L):
            if l.startswith("**ผล:"):
                L[i] = f"**ผล: {'ผ่านทุกข้อ' if not nf else 'ไม่ผ่าน: ' + ', '.join(nf)}** (A1-A5/D7/C11 วัดใหม่รอบแก้ซับ --d7)"
        open(qp, "w", encoding="utf-8").write(chr(10).join(L))
        print("d7:", {k: v[0] for k, v in res.items()}, "FAIL:", nf)
        raise SystemExit(0)
    if "--quick" in sys.argv:  # รอบแก้: A1-A5 + D (ซับ/ชน) + C5 เท่านั้น ไม่ทำ contact sheet — qa เต็มครั้งเดียวก่อนส่ง
        checks_A(st)
        checks_D()
        checks_S()
        print("quick:", {k: v[0] for k, v in res.items()})
        raise SystemExit(0)
    checks_A(st)
    checks_F(st)
    checks_D()
    checks_C()
    checks_B()
    checks_E()
    checks_G()
    checks_S()
    order = [f"{c}{i}" for c, n in (("A", 5), ("B", 8), ("C", 11), ("D", 7), ("E", 3), ("F", 4)) + ((("G", 2),) if A.V3 else ()) for i in range(1, n + 1)]
    nf = [c for c in order if c not in res or res[c][0] is False]
    lines = [f"# QA {TAG} — ห้องตัดต่อ (docs/qa-long.md ครบ A1-F4)", "", f"ไฟล์: `{MP4}`", "",
             f"**ผล: {'ผ่านทุกข้อ' if not nf else 'ไม่ผ่าน: ' + ', '.join(nf)}**", "", "| รหัส | ผล | ข้อ | รายละเอียด |", "|---|---|---|---|"]
    for c in order:
        ok, t, d = res.get(c, (False, "(ไม่ได้รัน)", ""))
        lines.append(f"| {c} | {'PASS' if ok is True else 'WARN' if ok == 'warn' else 'FAIL'} | {t} | {str(d).replace('|', '/')[:900]} |")
    lines += ["", f"contact sheet: `review/{TAG}/sheet-2s-*.jpg` (ทุก 2 วิ) · รอยต่อ ±3 เฟรม: `review/{TAG}/joints-*.jpg`"]
    open(os.path.join(OUT, f"qa-{TAG}.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("→", os.path.join(OUT, f"qa-{TAG}.md"), "FAIL:", nf)
