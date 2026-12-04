# ซีรีส์ "เทียบให้เห็น" (ช่อง knowledge, Shorts ไทย, ไม่มีเสียงพากย์)

แนว: เทียบขนาด/จำนวนด้วยภาพเคลื่อนไหวข้อมูลจริง + ตัวหนังสือบนจอ + เพลง ต้องเข้าใจ 100% แบบปิดเสียง
EP1 = โปรเจกต์นี้ (`projects/2026-12-05-knowledge-truesize/`) ใช้เป็นแม่แบบตอนต่อไป

## Feedback ผู้ใช้ (EP1, 2026-12-04) — ใช้ทุกตอน
- "พรีเซนต์ดี" แต่**ตัวอักษรแนวแคปชันใหญ่/คำถาม/อุทาน/ป้ายชมพู = ดู AI presented** → ใช้แบบ v4: **แผงสถิติอย่างเดียว** (ชื่อ + ตัวเลข + แถบยาวตามสัดส่วน + ตัวคูณ) ไม่มีประโยคบรรยาย (`panels` ใน episode.json, `captions: []`)
- ชื่อคลิป/คำอธิบายแบบคนพิมพ์: สั้น ไม่อีโมจิ ไม่มีโครง "X vs Y:" (ดู `title-research.md`)
- EP1 = ตอนทดลอง; ตอนหน้า "หาอันที่น่าสนใจกว่านี้" → เลือกหัวข้อที่เทียบแล้วว้าวกว่า (ดูไอเดียข้างล่าง + รีเสิร์ชวิวจริงก่อนเลือก)

## โครงไฟล์ (EP1)
| ไฟล์ | หน้าที่ |
|---|---|
| `video/episode.json` | **ทุกอย่างของตอน**: ประเทศ/ลำดับฉาก (`steps`), แคปชัน (`captions`), ชิปตัวเลข (`chips`), ป้ายบนแผนที่, sfx — เวลาทั้งหมดเป็น "เลขจังหวะเพลง" |
| `video/template.tpl.html` | เอนจินแผนที่ (d3-geo + GSAP): projection, ย้ายรูปบนทรงกลม, กล้อง, เติมสีตามพื้นที่ — ไม่ต้องแก้ถ้าใช้ step แบบเดิม |
| `video/build.py` | episode.json + template → `index.html` + `timing.json` |
| `video/mix.py` | เพลง + sfx ตาม timing.json → mux กับวิดีโอเงียบ, วัด LUFS/TP |
| `video/cover.cjs` | ปกจากเฟรมจริง + ข้อความปก |
| `geo/build_geo.mjs` | สร้าง `video/assets/geo.js` จาก Natural Earth (world-atlas) + รายงาน `geo-check.json` (พื้นที่ geometry เทียบตัวเลข research ±3%) |

`video/assets/` และ mp3 ถูก .gitignore: สร้างใหม่ตามขั้นข้างล่าง (geo.js จาก build_geo.mjs; vendor = d3-array/d3-geo/gsap จาก npm; ฟอนต์ Kanit คัดลอกจาก `projects/_demo-v3.8/video/fonts/`; sfx จาก `.claude/skills/sound-effects/sfx/` ตามรายชื่อใน `assets/CREDITS.md`)

## ทำตอนใหม่ (เปลี่ยนแค่ข้อมูล)
1. คัดลอกโฟลเดอร์ `video/` `geo/` (ไม่เอา node_modules/renders) ไป `projects/<วันที่>-knowledge-<slug>/`
2. ข้อมูล: researcher ยืนยันตัวเลขกับ Factbook (สำเนา `raw.githubusercontent.com/factbook/factbook.json`; cia.gov เปิดจากเครื่องคลาวด์ไม่ได้) → `research.md`
3. `geo/build_geo.mjs`: ใส่ประเทศที่ใช้ (โค้ด 2 ตัวอักษรของเราเอง → ชื่อใน Natural Earth) + `cia` ตัวเลข → `npm i world-atlas@2 topojson-client@3 d3-geo@3 d3-array@3 gsap@3.15.0` แล้ว `node build_geo.mjs` → ดูตาราง diff ต้องอยู่ใน ±3%
   ระวัง: ดินแดนโพ้นทะเล (กรองรูปหลายเหลี่ยมเหมือนฝรั่งเศส), ไครเมีย (ตัดออกจากรัสเซีย), พื้นที่พิพาท (ไม่วาดพรมแดนพื้นหลัง)
4. เพลง: Jamendo CC BY ผ่าน Openverse (`source=jamendo`) → เปิดหน้า track ยืนยันไอคอน cc-by ด้วย Playwright (หน้าเป็น JS) → `python3 tools/beats.py <mp3> --out assets/audio/beats.json --dur 35` (110-140 BPM) ห้ามซ้ำเพลงตอนก่อน
5. แก้ `video/episode.json`:
   - `steps`: `hold` (ค้าง+push-in ช้า) สลับ `move` (ย้ายรูปบ้านไปประเทศถัดไป, กล้องตาม) ; `proj` = `az` (equal-area เทียบขนาด) หรือ `mix` (`m`: 0 = Mercator, 1 = Equal Earth; move ระหว่าง m ต่างกัน = แปลงร่างแผนที่); `fill` = เติมสีประเทศใหญ่ตามจำนวนเท่า + ตัวนับ
   - `at` = รูปบ้านไปวางที่ (โค้ดประเทศ = centroid, `pt:lon,lat`, `home`), `fit` = สิ่งที่ต้องอยู่ในเฟรม (`@` = รูปบ้านที่ย้ายแล้ว), `boxh`/`dy` ปรับกรอบ/เลื่อนแผนที่
   - `captions` ≤12 ตัวไทย/บรรทัด, `*คำ*` เหลือง 1 คำ, `#คำ#` ป้ายชมพู, `stamp` = ตัวคูณ; `chips` = ชื่อ + ตัวเลขพื้นที่
   - ช็อตละ 2-4 วิ ตัดบนจังหวะเพลง (เลขจังหวะ: 4 จังหวะ ≈ 1.9 วิ ที่ 129 BPM)
6. `python3 build.py` → `npx hyperframes snapshot --at ...` ดูภาพ → `render -q delivery` (~7 นาที) → `python3 tools/contact_sheet.py make` ดูทุกแผ่น
7. `python3 mix.py ../renders/<silent>.mp4 ../renders/<slug>-th.mp4 -4.5` (เป้า -14..-16 LUFS, TP ≤ -1.5)
8. ปก: `NODE_PATH=/opt/node-tools/node_modules node video/cover.cjs <วินาที> covers/cover.png "<บรรทัด1>" "<กล่องเหลือง>" "<บรรทัดล่าง>"`
9. ห้องตรวจอิสระ → upload.md → ส่ง

หมายเหตุ `tools/contact_sheet.py` จะ WARN "ภาพหลักไม่เปลี่ยน/พื้นเรียบ" เพราะซีรีส์นี้เป็นแผนที่ต่อเนื่องบนพื้นดำโดยตั้งใจ (ของขยับตลอด ไม่มีเฟรมนิ่ง) — สิ่งที่ต้องเช็กจริงคือกรอบแดง "นิ่งเกิน 0.5 วิ"

## ไอเดียตอน 2-6 (ข้อมูลยืนยันได้จาก Factbook/Natural Earth, เทียบด้วยพื้นที่)
2. **ไทยใส่ในอเมริกาได้กี่ประเทศ** (สหรัฐฯ 9,833,517 ÷ ไทย 513,120 ≈ 19.2) + ไทย vs เท็กซัส (ต้องยืนยันพื้นที่เท็กซัสจาก US Census) — เฉลยคำถามปักหมุด EP1
3. **ไทย vs ยุโรป**: ไทยวางทับเยอรมนี (357,022) / อิตาลี (301,340) / สเปน (505,370 ≈ ไทยพอดี) — "สเปนกับไทยแทบเท่ากัน" (ตัวเลขยืนยันใหม่ก่อนใช้)
4. **กรุงเทพฯ ใหญ่แค่ไหน**: เทียบสิงคโปร์ (Factbook 719 ตร.กม.) กับกรุงเทพฯ (~1,569 ตร.กม. ต้องหาแหล่งทางการ) — วางกรุงเทพฯ ทับสิงคโปร์/ฮ่องกง
5. **แผนที่หลอกตา ภาค 2**: แอฟริกา vs กรีนแลนด์ (~14 เท่า) + แคนาดา/รัสเซียบน Mercator vs Equal Earth (ใช้ step `mix` แปลงร่างแผนที่ตลอดคลิป)
6. **ทะเลสาบ/เกาะ**: เกาะภูเก็ต vs สิงคโปร์, ทะเลสาบสงขลา vs ... (ต้องมี geometry ระดับเมือง/เกาะ: Natural Earth 10m มีเกาะใหญ่ ต้องเช็กก่อน)
