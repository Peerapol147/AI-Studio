# editor-notes: organs-spare (ภาคต่อ palmaris "ร่างกายมีอะไหล่สำรอง")

## รอบ 2 (2026-12-09, review r1 ไม่ผ่าน + เสียงพากย์ใหม่ hook "อวัยวะบางอย่างหมอตัดทิ้งได้…")
ผลลัพธ์: `renders/organs-spare-th.mp4` (25.63 วิ) + `-silent.mp4`; contact sheet ใหม่ `renders/frames-th/` ดูครบทุกแผ่น
- เวลา: ใช้ shots-th.json / words.json ใหม่เท่านั้น; overlay ทั้งหมดเขียนเวลา r1 ไว้ แล้ว `OLD(t)` ใน episode.js แปลงเวลาใหม่ -> r1 ด้วยจุดยึด (คำ/ช็อต r1, r2) ทุกคำที่ใช้ จึงลงตรงคำใหม่
- 🔴 hook เฟรม 0: วงเรือง 3 จุดมี "?" ไม่บอกชื่อ/ไม่บอกว่าตัดได้ทั้งสาม; หัวข้อคง "ตัดทิ้งได้ / *แต่ยังอยู่ได้*"; ซับแรก "อวัยวะบางอย่าง"; loop ใช้ฟังก์ชันเดียวกัน (t-25.8 ของเวลา r1) เฟรมท้ายต่างจากเฟรม 0 เฉลี่ย 1.1/255
- sick (7.58-9.24) = การ์ด 3 ช่อง (พื้นแดง การ์ดใหญ่ขอบแดง) ป้าย "ป่วย" "พัง" แล้วเส้นตัดพาดทั้งสามใบตรง "ตัด"; ไม่มีป้าย "ตัดออก" (ซับพูดแล้ว) ช่วงไส้ติ่งเหลือ app+noneed+safe 9.24-12.18
- safe: ครึ่งล่างภาพวาดเฟดเข้าพื้น palette (Y 1080-1420) ไม่ขาวโล่ง (`FADE_LOW` ใน prep_assets.py)
- vax: ซับ #c28/#c29 + แถบซับขึ้นบน (Y ~330) ปลายเข็มโล่ง; ลบป้าย "ฉีดวัคซีน/ก่อนผ่าตัด" (ซ้ำซับ) เหลือลูกศร + วงที่ปลายเข็ม
- ป้ายซ้ำซับตัดออก: q_app "ไส้ติ่ง", q_gb "ถุงน้ำดี", app "ไส้ติ่ง", wbc "สู้เชื้อโรค", blood "ในเลือด"; ซับ "ม้าม" สั้น 0.36 วิ -> รวม "ม้าม ถุงน้ำดี"
- ⚪ liver: ไอคอนม้ามย้ายไปขวาจอ (ซ้ายของคน)
- เครดิต: `assets/CREDITS.md` จาก tools/credits.py (footage 13 + music + SFX 7 จาก manifest skill sound-effects, CC0); แปลง assets/credits/footage.json เป็นรูปแบบ {path: บรรทัด} ที่ tools/credits.py อ่านได้
- `video/cover.html` ย้ายไป `covers/cover-card.html` -> `npm run check` ผ่าน (Check passed)
- เสียง: cues เลื่อนตามเวลาใหม่ (6.48 / 7.00 / 7.20 / 11.58 / 17.58 / 24.22 / 24.56); stem เพลง -38.0 vs พูด -18.5 = **ต่ำกว่า 19.5 LU** ไม่ duck
  **MP4: -14.0 LUFS, TP -2.0 dBTP, LRA 2.0, AAC 258 kb/s**
### ยังไม่ดี (รอบ 2)
- pacing/contact_sheet WARN: กราฟิกการ์ด which+reveal+sick ติดกัน 3.7 วิ และกราฟิกรวม 25% (sick เป็นการ์ดตามที่สั่ง; เปลี่ยนพื้น/ขนาดแล้ว แต่ตัวตรวจยังมองเป็นภาพเดิม)
- การ์ดไส้ติ่งลายเส้นยังอ่านยากที่ขนาดเล็ก; ปก A/B ยังไม่ทำ (ใช้เฟรม 0)

## รอบ 1 (2026-12-09)
ผลลัพธ์: `renders/organs-spare-th.mp4` (25.80 วิ, 1080x1920 30fps, H.264 + AAC 256k 48 kHz) + `renders/organs-spare-th-silent.mp4`
contact sheet ทุก 0.25 วิ: `renders/frames-th/sheet-0{1,2,3}.jpg` (ดูครบทุกแผ่นแล้ว)

### สิ่งที่ทำ
- `video/` = สำเนา video/ ของ palmaris แก้ต่อ: look เดิม (sunrise-coral / sarabun / pop / question / card / slide) ฟอนต์ ซับ pop การ์ดหัวข้อเฟรม 0 เหมือนเดิม
  ลบของเฉพาะ palmaris: `episode/hand.js` (มือ rig, hookRig/HCARD/HOOKCAM), ป้าย "ลองทำตาม #1" (`#badge` ใน index.html.tpl), plates/caps เดิม, music-jamendo
- `prep_assets.py` (แทน prep_assets.sh): plate ทุกช็อต 1080x1920 เกรด WARM ชุดเดียวกับ palmaris; เขียน `episode/plates.js` = ตำแหน่งภาพนิ่งบน plate
  overlay ใน `episode/episode.js` เขียนเป็นพิกัดในไฟล์ footage ต้นฉบับ (วัดเอง) จึงวงตรงอวัยวะ
  - 40607 (ลายเส้น): ทาป้ายอังกฤษทั้งหมดทับด้วยสีกระดาษ + พื้นดำนอกตัวคน -> สีกระดาษ (opening 11 px) ไม่มีตัวหนังสืออังกฤษบนจอ
  - 1463369 "safe": ไส้ติ่งจางหาย = plate ที่สองที่ปะผิวขาวใต้ไส้ใหญ่ทับไส้ติ่ง (`safe2.jpg`) ครอสเฟดทับ
  - ม้าม hook/ribs/liver/germ = cutout 9333958 (`spleen-cut.png`); hook วางท้องบนซ้ายของคน (ขวาจอ) ใต้ซี่โครง
  - vax: v72551 plate เริ่ม source 7.68 วิ ให้ `media_start` 1.52 (shot_times จาก footage.json action_at) = source 9.2 = เข็มเข้าต้นแขน
- template (`index.html.tpl`): ตัดชนทุกช็อต; ทรานซิชันแค่ "เฉลย" 6.34 = flash, "แต่ม้าม" 17.86 = slide (ของ look); ซูมเดียว = hook push 1.00->1.06;
  loop ค้าง scale 1.0 = เฟรม 0; หัวข้อ hook หายที่คัทแรก (1.58) ไม่ค้างทับช็อตร่างกายโปร่ง
- ซับ 34 ก้อน ตามวลีจาก words.json ≤14 ตัว/บรรทัด (ตัด "เนี่ย/เขา" ตามคู่มือ 03), คำเด่น accent
- การ์ดทาย 3 ช่อง (guess/which/reveal/score) ภาพจริง; ✓ ติดตรง "ได้หมด" 7.10/7.24/7.40; ตัวนับ ?->0->1->2->3 (24.42-24.76)
- `assets/audio/shots-th.json` รันใหม่ด้วย tools/shot_times.py (hash footage.json เปลี่ยน) เวลาช็อตเท่าเดิมทุกช็อต เพิ่มแค่ vax media_start 1.52

### เสียง (`video/sound/mix.py`, cues `video/sound/cues-th.json`)
- เพลง `music-el-organs.mp3` เปิดตลอด ไม่ duck: stem เพลง -38.0 LUFS vs stem พูด -18.5 LUFS = **เพลงต่ำกว่าพูด 19.5 LU** (gain เพลง -14.4 dB)
- SFX 7 จุด (CC0 Kenney/Freesound จากคลัง sound-effects): flash เฉลย 6.34, ✓ 7.08, ✓ 7.38, "ไม่อันตราย ✓" 11.68, ⚠ 17.92, ตัวนับ 24.40, 24.74; ไม่มี whoosh ไม่มี anime wow
- มาสเตอร์: gain +4.7 dB + alimiter เบา (attack 1 ms, ceiling -2 dBFS, oversample 4x) จับแค่ยอด ~1.7 dB ของพยัญชนะ (premaster TP -4.9)
- **วัดจาก MP4 จริง (ebur128): -14.0 LUFS integrated, true peak -1.8 dBTP, LRA 2.2 LU**, AAC 257 kb/s

### ตรวจ
- `npm run check`: 0 error ด้านเลย์เอาต์/คอนทราสต์; error เดียว `multiple_root_compositions` เพราะ `cover.html` (ของเดิมจาก palmaris ไว้ทำปก) ไม่กระทบเรนเดอร์
- `tools/pacing.py`: OK (WARN reveal อยู่ 25% ของคลิป = โครงบทเดิมแบบ palmaris)
- loop: เฟรมสุดท้ายเทียบเฟรม 0 ต่างเฉลี่ย 1.1/255 (ซับ/แถบซับจางออกก่อนจบ หัวข้อเด้งกลับ 0.3 วิสุดท้าย); คำสุดท้าย "มา" 25.66 จบ 25.80 ไม่มีเฟดดำ
- contact_sheet WARN 19.75-21.0 ภาพเบลอ = v21617/v83237 ชัดตื้นของต้นฉบับ (ตั้งใจ)

### ยังไม่ดี
- การ์ดไส้ติ่ง (ลายเส้น 40607) อ่านยากที่ขนาดการ์ด ต้องอาศัยวงเหลือง; ภาพสีจาก 1463369 จะชัดกว่าแต่ brief สั่ง 40607
- ช็อต sick / safe ครึ่งล่างจอเป็นพื้นขาวว่าง (ไส้ติ่งอยู่ขอบล่างของภาพวาดต้นฉบับ)
- vax: ปลายเข็มอยู่ Y ~1100 ชิดแถบซับ ซับทับด้ามเข็มบางส่วน (ภาพเต็มความสูงอยู่แล้ว เลื่อนไม่ได้)
- ป้าย ≠ ซับบางช็อตพูดคำเดียวกันซ้ำ (เช่น q_app "ไส้ติ่ง" ทั้งป้ายและซับ)
- ปก A/B (editor.md 9a) ยังไม่ได้ทำ: brief รอบนี้ไม่สั่ง; เฟรม 0 ใช้เป็นปกได้
- check ยังเตือน "ไม่ฟรี!" 2.1:1 ที่ 18.63 (วัดตอนป้ายกำลังเด้งเข้า opacity <1; ค้างแล้วขาวบนแดงเข้มอ่านชัดใน contact sheet); --warn/--paper เป็นสีผสมจากตัวแปร look + แดง (brief สั่ง ⚠ แดง)
