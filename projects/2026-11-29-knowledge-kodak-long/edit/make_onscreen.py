#!/usr/bin/env python3
"""onscreen-text.md: เวลา | ผู้ใช้พูด | ข้อความบนจอ (จาก shots.json + graphics/g/*.html + labels) — รันหลัง graphics/build.py"""
import json, re, html, os
H = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(H, "shots.json"), encoding="utf-8"))
man = {g["shot"]: g["file"] for g in json.load(open(os.path.join(H, "graphics", "manifest.json"), encoding="utf-8"))["graphics"]}
def fmt(t):
    m, s = divmod(t, 60); return f"{int(m)}:{s:04.1f}"
def texts(f):
    s = open(os.path.join(H, "graphics", "g", f), encoding="utf-8").read()
    body = s.split('<div id="stage"', 1)[1].split("<script>", 1)[0]
    body = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
    body = re.sub(r"<span class=\"cnt\"[^>]*>([^<]*)</span>", r"\1", body)
    body = re.sub(r"<br>", " ", body)
    t = [html.unescape(x.strip()) for x in re.findall(r">([^<>]+)<", body) if x.strip()]
    t = [x for x in t if not re.fullmatch(r"[\d\s.,~%$:–\-→#]+", x) and not x.startswith("[")]
    return " · ".join(dict.fromkeys(t))
out = ["# ข้อความบนจอ (ภาษาพูด) — Kodak long", "",
       "ห้องวางแผน 2026-12-01 ตามผู้ใช้: \"เกลาคำ…ให้เหมือนคนพูด\" · กติกา: เสริมไม่ทวนคำพูด · ≤ ~8 คำ · ไม่มีอังกฤษนอกจากแบรนด์/ชื่อคน · ตัวเลข/ปี/ชื่อไม่เปลี่ยน (ตรง factcheck)",
       "แหล่งจริงของข้อความ = `onscreen_rewrite.py` (แก้ที่นั่น แล้ว `python3 make_shots.py && python3 graphics/build.py && python3 make_onscreen.py`) · กราฟิก `graphics/g/*` และป้าย `graphics/labels.json` ใช้ข้อความในตารางนี้แล้ว",
       "ตัวเลขล้วน (37, 5.1, 525 ฯลฯ) ไม่แสดงในคอลัมน์ขวา · ข้อความเล็กที่เป็นที่มา/คำเตือน ('ภาพจำลอง', 'ที่มา: …') คงไว้", "",
       "| เวลา | ช็อต | ผู้ใช้พูด | ข้อความบนจอ |", "|---|---|---|---|"]
for s in d["shots"]:
    parts = []
    if s["id"] in man:
        t = texts(man[s["id"]])
        if t: parts.append(t)
    for l in s["labels"]:
        parts.append(f"[ป้าย {fmt(l['start'])}] {l['text']}")
    if parts:
        out.append(f"| {fmt(s['start'])} | {s['id']} {s['asset']} | {s['text']} | {' · '.join(parts)} |")
cov = json.load(open(os.path.join(H, "covers", "covers.json"), encoding="utf-8"))
out += ["", "## ปก", ""] + [f"- ปก {c['id'].upper()}: {' / '.join(c['lines'])} · ป้าย {c['tag']} · {c['badge']}" for c in cov]
out += ["", "## ตรวจ \"คนไทยพูดแบบนี้จริงไหม\" (อ่านทวนทุกบรรทัดแล้ว)", "",
        "- ตัดป้ายที่ทวนคำพูดทิ้ง 6 ป้าย (สหรัฐอเมริกา, เทปคาสเซ็ต, สำหรับมืออาชีพ, มือถือมีกล้องตั้งแต่ราวปี 2000, 2000, ธุรกิจการแพทย์)",
        "- คำที่ผู้ใช้พูดตรงนั้นเป๊ะ (เช่น 'ขายได้ก็จริง แต่ไม่ควรขาย', 'ยังมีเวลา', 'กุญแจแห่งความผิดพลาดครั้งที่…', 'คุณแค่กดปุ่ม…', 'โดนตีสองทาง') เปลี่ยนเป็นคำเสริม ('ของดีนะ… แต่อย่าเพิ่งปล่อย', 'เดี๋ยวค่อยว่ากัน', 'กุญแจพลาด #1 เก็บเข้าลิ้นชัก', 'ไม่ได้ขายกล้อง แต่ขายความง่าย', 'ศึกสองด้าน')",
        "- คำแสลงที่ใช้: เจ๊ง, ชิล, ฟันกำไร, เหมาเข่ง, หายวับ, ท่อน้ำเลี้ยงขาด, เรือใหญ่เลี้ยวช้า — ระดับเพื่อนเล่า ไม่หยาบ",
        "- ชื่อเฉพาะอังกฤษที่คงไว้: Kodak, Fuji/Fujifilm, Sony, Apple, Google, Facebook, Amazon, Microsoft, Samsung, Shutterfly, Ofoto, Kodak Gallery, Brownie, Astalift, DCS-100, Rochester, Los Angeles, George Eastman, Steve Sasson, Vince Barabba, Willy Shih, Sony Mavica",
        "- ข้อความใหม่ที่ไม่ได้มาจากบท/research ตรงๆ แต่เป็นการตีความ: 'บริษัทร้อยกว่าปี' (1881→2012 = 131 ปี ✅), 'สั้น ออกเสียงง่าย จำติดหู' (เหตุผลตั้งชื่อที่ Eastman ให้ไว้ ⚠️ ไม่อยู่ใน research.md ถ้าไม่สบายใจเปลี่ยนเป็น 'คำที่ไม่มีใครเคยใช้'), 'ร้านประจำปากซอยสมัยก่อน' (ภาพจำ ไม่ใช่ข้อเท็จจริง)"]
open(os.path.join(H, "onscreen-text.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(out), "lines")
