# รายงานเรนเดอร์บนเครื่องผู้ใช้ (ห้อง Footage, 2026-11-30)

commit ที่ใช้: 76d639c, ฟุตเทจจริง M01–M05 (ดู `footage-sources.tsv`), HyperFrames 0.9.104 (Windows 11, GPU ฮาร์ดแวร์)

## ผลลัพธ์
- ไฟล์สุดท้าย (เครื่องผู้ใช้เท่านั้น ไม่ commit): `projects/2026-11-29-knowledge-cat-meme-ranking/renders/cat-meme-ranking-th.mp4`
  - 1080x1920, 30 fps, H.264 + AAC, **56.333 วิ**, 24.6 MB, ถอดรหัสทั้งไฟล์ไม่มี error
  - ตัวไม่มีเสียง: `renders/cat-meme-ranking-th-silent.mp4` (เรนเดอร์ 1 นาที 29 วิ)
- `check`: 0 error, 24 warning (ทั้งหมดเป็น `line_unread` ซับขึ้นสั้นกว่าเวลาอ่าน รวมบรรทัดท้าย "เมนต์บอกหน่อย" 0.81 วิ และชื่อเรื่องตอนลูป 0.23 วิ)
- เสียง (`renders/sound-th/SOUND.md`): สุดท้าย **-16.3 LUFS, true peak -4.9 dBFS**; เพลง -41.2 LUFS (ต่ำกว่าพากย์ 25.8 LU)
  - WARN "voice is -15.4 LUFS, not ~-18" → จดไว้ตามที่แจ้ง ไม่แก้
  - cut-to-beat: 16.78 วิ คลาด 252 ms (ที่อื่น ≤74 ms)
- contact sheet ทุก 0.25 วิ: `review/render-sheet-01..06.jpg` (ย่อครึ่ง) — ภาพนิ่งเกิน 0.5 วิ: ไม่มี

## ตรวจภาพ
- ป้ายอันดับขึ้นตรงคำ "อันดับ…" ทั้ง 5; รายการด้านบนเติมถูก; ครึ่งล่างไม่ว่าง; ซับไม่ล้น; คลิปมีมไม่มีเสียงเดิม; เฟรม 56.0 วิ ต่อกับเฟรม 0 (ลูป) ✅
- การ์ดครอป cover ยังเห็นตัวมีมครบทุกช็อต (หัวแมวไม่หาย) ✅
- ควรแก้:
  1. **ป้ายปี (ปี2017 / ปี2022 / ปี1984 / ปี2011) ชิดขอบซ้ายการ์ด คำว่า "ปี" โดนตัดครึ่ง** — เลื่อนเข้าด้านใน ~24px
  2. M03 Keyboard Cat (ต้นฉบับ 320x240 interlaced) ขยายแล้วเห็นเส้นสแกนแนวนอนชัด — พิจารณา deinterlace (`yadif`) ใน prep_assets หรือการ์ดเล็กลง
  3. M02 German cat เบลอตามต้นฉบับ (ยอมรับได้สำหรับมีม)
  4. M05 Popcat มีผ้าม่านดำขอบขวาในต้นฉบับ (ครอปแล้วยังเห็นบางส่วน) — `object-position: 35% 50%` ช่วยได้

## บั๊กเครื่องมือที่เจอบน Windows (แก้ชั่วคราวในเครื่อง ไม่ commit)
- `build_index.py` อ่านไฟล์ด้วย encoding ระบบ (cp874) → UnicodeDecodeError; รันด้วย `PYTHONUTF8=1` ได้ → ควรใส่ `encoding='utf-8'` ทุก `read_text()`
- `shots-th.json is stale` เพราะ git `core.autocrlf=true` แปลง `shots.json`/`words.json` เป็น CRLF → hash ไม่ตรง (เนื้อหาเหมือนเดิม) → ควร hash หลังแปลง CRLF→LF หรือเพิ่ม `.gitattributes` `*.json text eol=lf`
- skill launcher ปัก hyperframes 0.9.106 ที่ยังไม่มีบน npm → ใช้ `npx --yes hyperframes@0.9.104` ตรงๆ
