"""สร้าง upload.md (ชื่อ/คำอธิบาย/บท/แท็ก/เครดิต) จากไฟล์ที่ใช้จริงใน plates.json — python -X utf8 make_upload.py"""
import csv, json, os, re

H = os.path.dirname(os.path.abspath(__file__))
FOOT = "C:/Users/PC/Downloads/footage/kodak"
pl = json.load(open(os.path.join(H, "plates.json"), encoding="utf-8"))
sh = json.load(open(os.path.join(H, "shots.json"), encoding="utf-8"))["shots"]
pix = json.load(open(os.path.join(H, "pixabay-videos.json"), encoding="utf-8"))

CH = [(0.0, "เปิดเรื่อง: ห้องแล็บปี 1975"), (43.68, "ใครๆ ก็ถ่ายรูปได้ (1881–1900)"), (128.46, "ขายกล้องถูก ฟันกำไรที่ฟิล์ม"),
      (201.27, "คิดได้ก่อน แต่ไม่กล้าใช้ (1975)"), (281.02, "รู้แล้ว แต่ยังชิล (1981)"), (326.53, "เสียหน้ากลางบ้านตัวเอง (1984)"),
      (367.47, "ขายดี แต่ไม่รวย (1991–2005)"), (444.96, "มือถือมาตบทีเดียวสองต่อ (2007)"), (474.14, "วันที่ Kodak เจ๊ง (2012)"),
      (560.44, "เจ้าที่เอาตัวรอดได้: Fujifilm"), (644.84, "สรุปแล้วพังเพราะอะไร"), (712.09, "กุญแจที่ไม่เคยได้ใช้")]


V3 = bool(os.environ.get("KODAK_V3"))
V2 = bool(os.environ.get("KODAK_V2")) or V3
if V2:  # เวลาบทตาม voice_v2 (ตัด air) + intro 1 วิ (v2) หรือ cold open (v3)
    TMAP = json.load(open(os.path.join(H, "timemap.json"), encoding="utf-8"))["cuts"]

    def tm(t):
        s_ = 0.0
        for c in TMAP:
            if t >= c["t"] + c["len"]:
                s_ += c["len"]
            elif t > c["t"]:
                return c["t"] - s_
        return t - s_
    if V3:
        CJ = json.load(open(f"{FOOT}/render/cold/cold.json", encoding="utf-8"))
        V0, V1 = CJ["voice_span_v2"]
        mp = lambda t: 0.0 if t == 0 else (tm(t) + CJ["seconds"] - (V1 - V0 if tm(t) >= V1 else 0))
    else:
        mp = lambda t: 0.0 if t == 0 else tm(t) + 1.0
    CH = [(mp(t), n) for t, n in CH]
VER = "v3" if V3 else ("v2" if V2 else "")
FINAL = "KODAK-FINAL.mp4" if V3 else (f"kodak-long-final-{VER}.mp4" if VER else "kodak-long-final.mp4")
DUR = {"v3": 745.67, "v2": 736.3}.get(VER, 776.83)


def ts(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


used = {p["file"] for p in pl}
# ฟุตเทจยืม (YouTube)
src = {}
for f in (f"{FOOT}/SOURCES.tsv", f"{FOOT}/lib/SOURCES.tsv"):
    for r in csv.reader(open(f, encoding="utf-8", errors="replace"), delimiter="\t"):
        if r and not r[0].startswith(("#", "id")):
            src[r[0]] = r
cut = {l.split("\t")[0]: l.split("\t")[1] for l in open(f"{FOOT}/shot-cuts.tsv", encoding="utf-8") if l.strip() and not l.startswith("#")}
yt = set()
for p in pl:
    f = p["file"]
    if f.startswith("shots/"):
        f = cut[p["id"]]
    k = os.path.basename(f).replace(".mp4", "")
    if k in src:
        r = src[k]
        t = r[4].replace("�", "'").strip()
        if len(re.sub(r"[^A-Za-z฀-๿]", "", t)) < 4 or re.search(r"[^ -~฀-๿]", t):
            t = "(ชื่อคลิปดูที่ลิงก์)"  # ชื่อภาษาญี่ปุ่น/ไทยในไฟล์ต้นทางเสีย encoding
        c = r[5].strip() if not r[5].strip().isdigit() else "TV Tokyo BIZ"
        yt.add((t, c, r[1]))
# Pixabay video
pv = set()
for p in pl:
    m = re.match(r"pixabay/P\d+-(\d+)", p["file"]) or re.match(r"lib/P\d+_.*_(\d+)", p["file"])
    if m:
        vid = int(m.group(1))
        for v in pix.values():
            for c in v["clips"]:
                if c["id"] == vid:
                    pv.add((c["user"], c["page"]))
music = ["Documentary Suspense — leberch", "Vintage transport 1 Piano Only — Billy_Ziogas", "Investigation - Investigation Music — leberch",
         "Innovation — AtlasAudio", "Tension — Sub_Clair", "Mysterious Dark Ambient — everything_is_dead",
         "Hopeful — AtlasAudio", "Light And Shade: Heartfelt — AlesiaDavina"]

L = ["# Upload: ทำไม Kodak ล้มละลาย ทั้งที่คิดกล้องดิจิทัลเอง (คลิปยาว 16:9, " + ts(DUR) + ")", "",
     "ไฟล์: `C:\\Users\\PC\\Desktop\\Godak\\" + FINAL + "` (หลังผ่าน QA อิสระ) · ปก: `edit/covers/cover-a.png`, `cover-b.png` (A/B)", "",
     "## ชื่อคลิป (เลือก 1, ทดสอบ A/B ได้)",
     "1. ทำไม Kodak ล้มละลาย ทั้งที่คิดกล้องดิจิทัลเอง",
     "2. Kodak คิดกล้องดิจิทัลได้ก่อนใคร แต่ทำไมถึงเจ๊ง?",
     "3. บริษัทที่ถือ “อนาคต” ไว้ในมือ แต่เลือกเก็บเข้าลิ้นชัก | เรื่องของ Kodak", "",
     "## คำอธิบาย", "```",
     "ปี 1975 วิศวกรของ Kodak สร้างกล้องดิจิทัลตัวแรกของโลกได้ แต่อีก 37 ปีต่อมา Kodak กลับต้องยื่นล้มละลาย เพราะกล้องดิจิทัลนี่แหละ",
     "คลิปนี้ไล่ดูทีละช่วงว่า Kodak พลาดตรงไหน และทำไม Fujifilm ที่โดนพายุลูกเดียวกันถึงรอดมาได้", "",
     "บ้านใครยังมีอัลบั้มรูปจากร้านล้างฟิล์มอยู่บ้าง? หรืออยากให้เล่าแบรนด์ไหนต่อ เมนต์บอกกันหน่อย", "",
     "⏱️ บทในคลิป"] + [f"{ts(t)} {n}" for t, n in CH] + [
     "", "📚 แหล่งข้อมูลหลัก: Harvard Business School (Willy Shih), เอกสารยื่นศาล Chapter 11 ของ Kodak (2012), IDC, คำบอกเล่าของ Steve Sasson",
     "", "🎵 เพลง (Pixabay Content License)"] + [f"- {m}" for m in music] + ["- เสียงประกอบ: Pixabay (Pixabay Content License)",
     "", "🎞️ ภาพจากแหล่งอื่น (ใช้เพื่อการอธิบาย/วิจารณ์)"] + [f"- {t} — {c} ({u})" for t, c, u in sorted(yt)] + [
     "", "📷 ภาพนิ่ง: Wikimedia Commons / Pixabay — รายละเอียดผู้ถ่ายและไลเซนส์ใน edit/stills/CREDITS.md",
     "🎥 วิดีโอสต็อก Pixabay: " + ", ".join(sorted({u for u, _ in pv})), "```", "",
     "## แท็ก", "Kodak, โคดัก, Fujifilm, ฟูจิฟิล์ม, กล้องดิจิทัล, ล้มละลาย, ธุรกิจ, เรื่องเล่าธุรกิจ, Steve Sasson, ประวัติแบรนด์, Disruption, ความรู้",
     "", "## หมายเหตุ Content ID",
     "เพลง Pixabay 6 ใน 8 เพลงขึ้น Content ID Registered → ถ้าโดน claim ให้ dispute พร้อมแนบ license จากหน้าเพลง (ไม่ใช่ strike)"]
open(os.path.join(H, "upload.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("upload.md", len(yt), "YouTube sources,", len(pv), "Pixabay videos")
