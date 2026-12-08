#!/usr/bin/env python3
"""เช็กว่าบทพากย์ไทยอ่านแล้วเป็น "ภาษาพูดแบบครีเอเตอร์" หรือ "ภาษาเขียน/AI"

ใช้:  python3 tools/speech_check.py <บท.txt|script.md>
      (script.md แบบตาราง | ฉาก | บท | จะอ่านคอลัมน์บทให้เอง)

ค่าอ้างอิงมาจากบทพูดจริงของครีเอเตอร์ไทย 6 คลิป (รีวิว, สอน, ขายคอร์ส, บ่นฮา, เกม, เล่ามังฮวา; ~5,300 ตัวอักษร)
ถอดด้วย ElevenLabs Scribe เมื่อ 2026-12-08 ตัวเลขเป็น "ครั้งต่อ 1,000 ตัวอักษรไทย"
ดูคำอธิบายเต็มที่ docs/editing-school/01-ฮุค-บท-ภาษาพูด.md
"""
import re, sys

# คำที่ครีเอเตอร์ใช้ (ref) — บทเราควรได้อย่างน้อยครึ่งหนึ่งของค่านี้
GLUE = {"ก็": 8.9, "นี่": 4.0, "เขา": 2.8, "อย่าง": 2.1, "คือ": 1.5, "แบบ": 1.5, "เลย": 2.6, "นะ": 2.3}
# คำลงท้าย/คำเติม: ref 1 ตัวทุก 28-77 ตัวอักษร (มัธยฐาน ~55; เกมคุยกัน 28, สอนจริงจัง 77)
ENDERS = ["ครับ", "ค่ะ", "คะ", "นะ", "อ่ะ", "อะ", "เนี่ย", "จ้า", "จ้ะ", "แก", "ป่ะ", "ดิ", "ล่ะ", "แหละ", "ไรงี้", "เงี้ย", "เลย"]
# ภาษาเขียน / สำนวน AI ที่ไม่เจอในบทพูดจริงเลย
BANNED = ["ดังนั้น", "นอกจากนี้", "อย่างไรก็ตาม", "ได้แก่", "เป็นต้น", "จึง", "ทั้งนี้", "โดยเฉพาะอย่างยิ่ง",
          "ความจริงคือ", "รู้หรือไม่", "เพื่อนๆ รู้ไหมว่า", "มาดูกัน", "ในวันนี้", "สวัสดี", "กดติดตาม", "อย่าลืมกด"]
BAD_OPEN = ["สวัสดี", "วันนี้เราจะมา", "วันนี้จะพามา", "เพื่อนๆ รู้ไหม", "รู้หรือไม่"]


def load(path):
    t = open(path, encoding="utf-8").read()
    rows = [l.split("|")[2].strip() for l in t.splitlines() if l.startswith("|") and l.count("|") >= 3]  # คอลัมน์ที่ 2 = บท
    rows = [r for r in rows if re.search(r"[฀-๿]", r) and not set(r) <= set("-: ")]
    return " ".join(r for r in rows if not r.startswith("บท")) if rows else t


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    T = load(sys.argv[1])
    th = len(re.findall(r"[฀-๿]", T)) or 1
    per = lambda w: T.count(w) * 1000 / th
    print(f"ตัวอักษรไทย {th}  (พูดจริง 13-19 ตัว/วิ ≈ {th/19:.0f}-{th/13:.0f} วิ)")
    issues = 0
    print("\nคำเชื่อมภาษาพูด (ของเรา / ครีเอเตอร์ ต่อ 1,000 ตัวอักษร):")
    for w, ref in GLUE.items():
        v = per(w); flag = "  ← น้อยไป" if v < ref * 0.5 else ("  ← เยอะไป ฟังเหมือนแกล้งพูด" if v > ref * 2.2 else "")
        issues += bool(flag); print(f"  {w:6} {v:4.1f} / {ref:.1f}{flag}")
    n_end = sum(T.count(w) for w in ENDERS)
    gap = th / max(1, n_end)
    note = "  ← แข็งไป" if gap > 110 else ("  ← แน่นไป ฟังเหมือนพยายามเป็นวัยรุ่น" if gap < 30 else "")
    print(f"\nคำลงท้าย/คำเติม {n_end} ตัว = 1 ตัวทุก {gap:.0f} ตัวอักษร (ครีเอเตอร์ 28-77 มัธยฐาน ~55, รับได้ 30-110){note}")
    issues += bool(note)
    hits = [w for w in BANNED if w in T]
    if hits: print("\nภาษาเขียน/สำนวน AI ที่เจอ:", ", ".join(hits)); issues += len(hits)
    head = T.strip()[:40]
    if any(head.startswith(b) or b in head[:20] for b in BAD_OPEN):
        print("\nเปิดด้วยคำทักทาย/คำถามแบบ AI ← ประโยคแรกต้องเข้าเรื่องทันที"); issues += 1
    chunks = [c for c in re.split(r"\s+", T) if re.search(r"[฀-๿]", c)]
    L = sorted(len(c) for c in chunks)
    p90 = L[int(len(L) * .9)] if L else 0
    print(f"\nความยาววลี (ระหว่างเว้นวรรค) p90 = {p90} ตัวอักษร (ครีเอเตอร์ 41: พูดยาวต่อกันด้วย ก็/แล้วก็/ซึ่ง ไม่หั่นทุกวลี)"
          + ("  ← หั่นสั้นเกิน อ่านแล้วเหมือนหุ่นยนต์" if p90 < 28 else ""))
    issues += p90 < 28
    print(f"\nสรุป: {'ผ่าน' if issues == 0 else f'ต้องแก้ {issues} จุด'}  (ตัวเลขเป็นตัวช่วย ไม่ใช่เป้า: อ่านออกเสียงจริงทุกครั้ง)")


if __name__ == "__main__":
    main()
