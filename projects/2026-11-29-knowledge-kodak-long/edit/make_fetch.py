#!/usr/bin/env python3
"""รวม shots.json (ช็อต archive/news) + fetch-list-archive.draft.md (แหล่งที่ค้นแล้ว) → fetch-list.md, news-shots.tsv, news-shots-backup.tsv"""
import json, re, os
H = os.path.dirname(os.path.abspath(__file__))
shots = json.load(open(os.path.join(H, "shots.json"), encoding="utf-8"))["shots"]
draft = open(os.path.join(H, "fetch-list-archive.draft.md"), encoding="utf-8").read()
tsv = re.search(r"```tsv\n(.*?)```", draft, re.S).group(1).strip().splitlines()[1:]
rows = {r.split("\t")[0]: r.split("\t") for r in tsv}
# ช็อตที่ใช้ ID เดิมซ้ำ → ใช้คนละแหล่ง/ช่วง เพื่อไม่ยืมคลิปเดียวยาวเกิน
USE = {}
seen = {}
for s in shots:
    if s["type"] not in ("archive", "news"):
        continue
    a = s["asset"]; n = seen.get(a, 0); seen[a] = n + 1
    choice = a if n == 0 else f"{a}b{n}"
    if choice not in rows:
        choice = a
    USE[s["id"]] = choice
def fmt(t):
    m, x = divmod(t, 60); return f"{int(m)}:{x:05.2f}"
out = ["# Fetch list — ฟุตเทจยืม (archive/news) สำหรับห้องบนเครื่องผู้ใช้", "",
       "คลิปยาวธุรกิจ: ผู้ใช้ยอมรับความเสี่ยงใช้ภาพข่าว/สารคดีของคนอื่น (style-long.md ข้อ 5b) · ความยาวต่อช่วงตาม shots.json (ห้องวางแผนยกเลิกเพดาน 5-8 วิ) · ตัดเสียงเดิมทิ้งเสมอ · ทำสี/ครอปโลโก้สถานี/การ์ดขอบมน/มีกราฟิกทับ · ห้ามใช้ทั้งก้อน",
       "", "## วิธีโหลด (บนเครื่องผู้ใช้)", "",
       "```bash", "bash tools/fetch-shots.sh projects/2026-11-29-knowledge-kodak-long/edit/news-shots.tsv ./footage-news --max-height=1080   # ลอง --dry-run ก่อน",
       "# ถ้าแถวไหนเสีย/ภาพไม่ตรง → ใช้แถวสำรองใน news-shots-backup.tsv (รหัสเดียวกัน + b1/b2)", "```", "",
       "- `tools/fetch-shots.sh` อยู่บน branch `claude/ep-2026-11-27-never-colonized` (ยังไม่ merge) — `git show origin/claude/ep-2026-11-27-never-colonized:tools/fetch-shots.sh > tools/fetch-shots.sh`",
       "- เวลา in-out ส่วนใหญ่ **ประมาณ** (หน้า watch ของ YouTube เปิดจากคลาวด์ไม่ได้) → เปิดดูก่อนตัด แล้วเลื่อนช่วงให้ได้ภาพที่ตรง 'ภาพ' ในตาราง ความยาวที่ต้องใช้จริงดูคอลัมน์ 'วิที่ใช้'",
       "- ลิงก์ทุกอันตรวจด้วย YouTube oEmbed แล้ว (HTTP 200, 2026-12-01) รายละเอียดชื่อคลิป/ช่อง/โลโก้ที่ต้องครอป/คำค้นสำรอง อยู่ในส่วน 'รายละเอียดแหล่ง' ด้านล่าง",
       "- จดทุกไฟล์ใน `assets/CREDITS.md` หัวข้อ 'ภาพข่าว/สารคดี (ผู้ใช้รับความเสี่ยง)' + ใส่เครดิตในคำอธิบายคลิป", "",
       "## ช็อตที่ต้องใช้ (เวลา voice_clean)", "",
       "| ช็อต | เวลาในคลิป | วิที่ใช้ | ภาพ | แถว TSV | ลิงก์ | in-out (ประมาณ) |", "|---|---|---|---|---|---|---|"]
need = []
for s in shots:
    if s["id"] in USE:
        r = rows[USE[s["id"]]]
        need.append(USE[s["id"]])
        out.append(f"| {s['id']} | {fmt(s['start'])}-{fmt(s['end'])} | {s['dur']:.1f} | {s['visual']} | {USE[s['id']]} | {r[1]} | {r[2]}-{r[3]} |")
out += ["", "ID ที่ไม่มีในตารางช็อต แต่หาไว้เป็นทางเลือก: A06 (Sony Mavica, แทนภาพนิ่ง S09 ที่ 4:54), A12 (ข่าวขายสิทธิบัตร/Kodak Gallery, แทน G-SALE ที่ 8:17), A16 (Willy Shih, แทน S30 ที่ 11:10), A17 (Fujifilm การแพทย์, แทน S18 ที่ 10:25)", "",
        "---", "", "## รายละเอียดแหล่ง (จากการค้น 2026-12-01)", ""]
body = draft.split("\n---\n", 1)[1] if "\n---\n" in draft else draft
out.append(body.replace("# Fetch list (archive footage) — DRAFT", ""))
open(os.path.join(H, "fetch-list.md"), "w", encoding="utf-8").write("\n".join(out))
hdr = "# รหัส\tลิงก์\tเริ่ม\tจบ\tหมายเหตุ (kodak-long; เวลา ประมาณ ดูก่อนตัด)\n"
used = list(dict.fromkeys(need))
with open(os.path.join(H, "news-shots.tsv"), "w", encoding="utf-8") as f:
    f.write(hdr + "".join("\t".join(rows[k]) + "\n" for k in used))
with open(os.path.join(H, "news-shots-backup.tsv"), "w", encoding="utf-8") as f:
    f.write(hdr + "".join("\t".join(v) + "\n" for k, v in rows.items() if k not in used))
# ---- fetch-list.tsv (ห้อง Footage fork): ทุกช็อตมีฟุตเทจพื้น, เวลาเป็นวินาที, แถวสำรอง _alt1/_alt2 ----
import layers
lines = ["# รหัส\tลิงก์\tเริ่ม\tจบ\tหมายเหตุ  (kodak-long; รหัส=ช็อตใน shots.json; YouTube = เวลาประมาณ ดูก่อนตัด เลื่อนช่วงได้; Pixabay = mp4 ตรง ใช้ได้ทันที ไลเซนส์ Pixabay)"]
for sh in json.load(open(os.path.join(H, "shots.json"), encoding="utf-8"))["shots"]:
    b = sh["base"]; d = sh["dur"]
    lines.append(f"{sh['id']}\t{b['url']}\t{b['start']:.2f}\t{b['end']:.2f}\t{sh['layer']} · {b['code']} · {sh['visual'][:70]}" + (f" · speed ×{b['rate']}" if b.get('rate', 1) != 1 else ""))
    if b["kind"] == "borrowed":
        alts = [c for c in (b["src"], b["src"] + "b1", b["src"] + "b2") if c != b["code"] and c in layers.AR]
        for i, c in enumerate(alts[:2], 1):
            r = layers.AR[c]
            lines.append(f"{sh['id']}_alt{i}\t{r['url']}\t{r['in']:.2f}\t{r['in'] + d:.2f}\tสำรอง {c}")
    else:
        clips = [c for c in layers.PIX[b["src"]]["clips"] if c["url"] != b["url"]]
        for i, c in enumerate(clips[:2], 1):
            lines.append(f"{sh['id']}_alt{i}\t{c['url']}\t0.00\t{min(d, c['dur']):.2f}\tสำรอง Pixabay {c['id']}")
open(os.path.join(H, "fetch-list.tsv"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(len(lines) - 1, "rows in fetch-list.tsv")
print(len(USE), "shots;", len(used), "tsv rows;", sum(1 for k in rows if k not in used), "backup rows")
