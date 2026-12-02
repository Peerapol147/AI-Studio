# Brainrot v3 (editing v3, 2026-11-22): แม่แบบเดียว หน้าตาเปลี่ยนตาม `look.json`

ใช้แทน brainrot-v2 สำหรับตอนใหม่ทุกตอน (v2 ยังอยู่ ตอนเก่าไม่พัง) สรุปกฎทั้งหมด: `docs/editing-v3.md`

## ไฟล์ที่ต้องมีก่อน build
| ไฟล์ | ใครเขียน | คืออะไร |
|---|---|---|
| `projects/<x>/look.json` | ผู้กำกับ ขั้น 3 (`python3 tools/look.py pick <project> --write` แล้วแก้) | palette / font / caption / opening / cover / transition (+ music_mood, voice, music_file สำหรับขั้นเสียง, cover_text = ข้อความเฟรม 0) ค่าจาก `templates/looks/looks.json` |
| `projects/<x>/shots.json` | ผู้กำกับ | เหมือนเดิม + `"topic"` + `"beat"` ทุกช็อต (hook setup explain reveal twist share cta loop) |
| `assets/audio/shots-th.json` | `tools/shot_times.py` | เวลาช็อต (ห้ามแก้มือ) |
| `video/episode.json` | editor | `title` (= คำพูด hook คำต่อคำ, `*คำ*` = สี accent; สั้น ~≤12 ตัวไทยต่อบรรทัด 1-3 บรรทัด ยาวกว่านี้ build อาจหยุดเพราะตัวจะเล็กกว่า 72/60 px), `kicker` (POV: … หรือ ตัวเลขจาก research.md), `caps` (1-3 คำ; ถ้า words.json สะกดต่างจากบท เขียน `"คำในบท|คำที่ถอดได้"` เช่น `"*โครกคราก*|คร่ำคร่าก"`: จอแสดงซ้าย หาเวลาด้วยขวา), `plates` (ช็อต → `assets/x.mp4` / `.jpg` / `"graphic"`), `vo`, `icons` (lucide ไม่บังคับ) |

## ขั้นตอน (editor)
1. `cp -r templates/brainrot-v3 projects/<x>/video`
2. (v3.8 r3) จด plate ทุกช็อตใน `video/plates.json` (ไฟล์ footage ไหน ตัดวินาทีไหน ยาวเท่าไร) แล้ว `python3 ../../../tools/plates.py <project>` ทำให้ (ห้องตรวจทำซ้ำได้; footage เดียวกัน >2 plate = WARN) — หรือแบบเดิม: ทำ plate ทุกช็อตลง `video/assets/` ด้วย ffmpeg (1080x1920 30fps) เกรดสีทั้งคลิปชุดเดียวตาม `grade` ของ palette ใน looks.json
   (`hyperframes media-use resolve --type grade --intent "<grade>"`) ดูตัวอย่างคำสั่ง ffmpeg ใน `templates/brainrot-v2/prep_assets.sh`
   คัดลอก vo + เพลง (`look.json` `music_file`) ไป `video/assets/`
3. เขียน `episode.json` แล้ว `python3 build_index.py`
4. กราฟิกเฉพาะตอน: ใส่ใน `index.html.tpl` ตรง `EPISODE CSS` / `EPISODE GRAPHICS` / `function episode(t)` (ช็อต `"graphic"` มีช่อง `#g-<id>` ให้วาด)
   ใช้สีจากตัวแปร `var(--accent)` ฯลฯ ห้ามฝังสี hex ใหม่ (ไม่งั้นหน้าตาไม่เปลี่ยนตาม look)
5. `npm run check` → snapshot → render → `python3 tools/contact_sheet.py make renders/<slug>-th.mp4 renders/frames-th` แล้วดูทุกแผ่น → `tools/sound_pass_vo.py` (make-clip "มิกซ์เสียง")
6. เฟรม 0 ยังต้องเข้าใจใน 1 วิแบบปิดเสียง (ฟีด Shorts) แต่**ปกที่อัปทำแยก 2 แบบ** (style.md 9a, ผู้ใช้ 2026-11-26 "ปกชีพ ไม่น่ากด"):
   ข้อความ A/B ≤2 บรรทัดอยู่ใน `look.json` `"covers"` เท่านั้น (ฟอนต์ปกล็อก Mitr 700; สีปกจาก `cover_palette` (พื้นเข้มเสมอ) ถ้ามี ไม่งั้น palette ของ look: accent = สีกล่องคำ/ป้าย/วง ถ้าสว่างพอ และ bg/bg2 ผสมเข้าโทนสี grade; `cover_shot.js` ใส่ให้ ห้ามพิมพ์ข้อความใน cover.html) + ภาพจริง: `tools/cover_photos.py` get/cutout → `covers/photos.json`, look.json covers[] `layout`/`photos`/`tags`/`grade` (ไม่ต้องแก้ cover.html, ดู style.md 9a v3.8) → `node ../../../tools/cover_shot.js cover.html ../covers a,b` → `python3 tools/cover_check.py <project> --final` → ดู `covers/compare.png`

## คอมโพเนนต์
- `compositions/components/hand-rig/`: มือ SVG ข้อนิ้วหมุนได้ (ซีรีส์ "ลองทำตามเดี๋ยวนี้", ผู้ใช้อนุมัติ 2026-11-25) อ่าน README ในนั้น; `demo.html?pose=test` ดูท่าตัวอย่าง
- `cover.html`: ปก A/B แยกจากเฟรม 0 = ภาพจริงตัดต่อ 4 layout (split/hero/zoom/versus) ฟอนต์ Mitr 700 (`fonts/mitr-*`, OFL) (ดูขั้นตอนข้อ 6)

## Motion v3.8: คลังลูกเล่น (ผู้ใช้ 2026-11-30 "ใส่ Motion ให้หลากหลาย มีลูกเล่นเยอะๆ ให้ Gen Z ดูแล้วสนุก")
โค้ดอยู่ใน `fx.js` + `fx.css` (build_index.py ฝังลง index.html เอง) ทุกค่าเป็นฟังก์ชันของเวลา t (seek-safe) สีจากตัวแปร look เท่านั้น
ตัวอย่างเรนเดอร์จริง: `docs/review-assets/dev-v3.8-fx-smoke.jpg`

**อัตโนมัติทุกตอน (ชุดสุ่มต่อตอนใน `look.json` `"fx"` จาก `tools/look.py pick`, ต่างจากตอนก่อนทุกช่อง):**
| ช่อง | ตัวเลือก | ทำอะไร |
|---|---|---|
| `text` | pop / bounce / typewriter / slam / scalein | ซับขึ้น**ทีละคำ** ตรงเวลาที่พูดคำนั้น (แยกคำที่ช่องว่างและขอบ `*ไฮไลต์*`) |
| `hit` | slam / pop / scalein / bounce | ท่าของคำ `*สำคัญ*` + ส่ายหลังลง |
| `impact` | shake / punch / glitch | ตรงคำ `*สำคัญ*` หลัง hook ห่าง ≥1.2 วิ ≤12 ครั้ง; 2 ใน 3 ใช้ท่าหลัก อีก 1 สลับท่าอื่น (คลิปเดียวมีหลายแบบ) |
| `cut` | 2-3 ใน kick / blur / glitch / whip | ทุก**คัตแข็ง**มีจังหวะเข้า สลับกันไปทั้งคลิป |
| `ramp` | on / off | กล้อง speed ramp: พุ่งออกจากจุดตัด ช้ากลางช็อต เร่งเข้าคัตถัดไป |
| `beat` | pulse / edge | ภาพเต้น / ขอบจอเรืองตามจังหวะเพลง (ต้องมี `assets/audio/beats.json` จาก `tools/beats.py`) |
| `sticker` | badge / tag / burst | ทรงสติกเกอร์: เหรียญกลมมันวาว / การ์ดมุมมนเอียง + ป้ายแคปซูล / ดาวระเบิด |
**ความต่างระหว่างตอน (ผู้ใช้ 2026-11-30 "มันซ้ำและไม่หลากหลาย … เปลี่ยนรูปเฉยๆ มันก็น่าเบื่อ"):** `tools/look.py check` ERROR ถ้า**รูปแบบ**ต่างจากตอนใดใน 3 ตอนล่าสุดไม่ถึง 3 ด้าน (caption, transition, opening, cover, fx text/hit/impact/sticker/cut — สี/ฟอนต์ไม่นับ); `pick` เลือกค่าที่ไม่ได้ใช้ใน 3 ตอนล่าสุดก่อน
ทรานซิชันของ look เพิ่ม `wipe` (mask เฉียงกวาด) และ `iris` (วงกลมขยายจากกลางจอ)
**ในคลิปเดียว (r3 หลังห้องตรวจ v3.8-B):** ชุดย่อยที่หมุนในคลิปสุ่ม**ขนาด**ต่อตอน (ท่าคำ 2-3, ท่าคำสำคัญ 1-2, ทรงสติกเกอร์ 1-3) ไม่ใช่ครบทุกแบบทุกตอน;
กรอบ (`fx.frame`) ≤3 ช็อตต่อคลิป ห่างกัน ≥3 ช็อต ตำแหน่งสุ่มต่อตอน ไม่ใส่ภาพเดิมซ้ำในกรอบ; สติกเกอร์ที่ไม่ระบุ x/y หมุน 4 จุด (ขวาบน/ซ้ายบน/ขวากลาง/ซ้ายกลาง) จุดเริ่มสุ่มต่อตอน;
กล้องเริ่มวงจรที่ท่าต่างกันต่อตอน; ซับ `box` ไม่ใช้ typewriter (กล่องว่างก่อนตัวอักษร); ท่าคำสำคัญ ≠ ท่าคำปกติ; counter ที่เป็นปี (1800-2100) ไม่วิ่งผ่านปีปลอม
**ทรานซิชันตามความหมาย (ผู้ใช้ 2026-12-01 "ใส่ transition ในบางจังหวะที่เหมาะสม เช่น ซูม"):** `episode.json` `"enter": {"<shot id>": "zoom"}` ตั้งทางเข้ารายช็อต
— `zoom` (zoom-through: ภาพเก่าพุ่งเข้าจอ ภาพใหม่ลงจาก 1.3x) ตอนบทพาเข้าใกล้/เข้าข้างใน ("ที่โคนขน", "ในสมอง"), `whip` ตอนเปลี่ยนที่/เวลา/เรื่อง, `flash` ตอนเฉลย, `wipe`/`iris`/`slide` เปิดช่วงใหม่, `cut` คัตแข็ง;
ไม่ตั้ง = อัตโนมัติ: ชุดหมุนของ look มี **zoom เสมอ** + ทุกคัตที่ 3 ในช่วงเดียวกันเป็น zoom (ช่วง explain ไม่คัตแข็งล้วน); build พิมพ์ `transitions: ...`; ห้องตรวจเขียน `ทรานซิชัน:` ใน review.md
**ป้ายระบบเดียว (review round 4, ผู้ใช้ "ฟอนต์บางช็อตไม่เข้า"):** ทุกป้าย (สติกเกอร์ ตัวนับ จอแบ่ง kicker) ใช้คลาส `.lab` = สไตล์เดียวกับซับของ look (box = กล่อง panel เหมือนซับ, stroke = ตัวขาวขอบดำ) ต่างแค่สี `.acc`; ซับ box คำสำคัญเป็นสีตัวอักษร (ไม่มีกล่องซ้อน);
build หยุดถ้าป้าย/หน่วยตัวนับมีภาษาอังกฤษ (ยกเว้นตัวย่อใน `looks.json` `label_abbr` เช่น DNA, UV, CO2; หน่วยต้องไทย ห้าม °F/km), ซ้ำคำกับซับที่ขึ้นพร้อมกัน, หรือกว้างเกินจอ; สติกเกอร์ถูกดึงเข้าในจอเอง; ซับเด้งจาก ~90% ไม่เริ่มจากเล็กมาก
**สติกเกอร์หลบหน้า (followup 2026-12-01):** build ตรวจหน้าคนใน plate ตรงเวลาสติกเกอร์ (OpenCV Haar, ต้องมี `opencv-python-headless<5`) จุดอัตโนมัติที่ทับหน้าจะย้ายไปจุดอื่น; ระบุ x/y เองแล้วทับ = WARN
**ภาพนิ่งทุกภาพ = parallax 2.5D อัตโนมัติ** (ชั้นหลังเบลอ + ชั้นตัวเด่นมาสก์วงรีขอบนุ่ม ขยับสวนกัน) ตั้งจุดตัวเด่นได้ `{"src": "assets/x.jpg", "parallax": [x, y, r]}` (สัดส่วนของจอ) ปิดด้วย `"parallax": "off"`

**ผู้กำกับ/editor ใส่เองใน `episode.json` `"fx"`** (`"at"` = ข้อความซับตามลำดับพูด หรือวินาที):
- `{"do": "focus", "x": .6, "y": .4, "r": 170}` ซูมเข้าจุด 1.32 เท่า + มืดรอบนอกขอบนุ่ม + วงไฮไลต์วาดตัวเอง
- `{"do": "counter", "to": 33, "suffix": "°C", "label": "ร้อนกว่ากรุงเทพ"}` ป้ายตัวเลขวิ่ง (ตัวเลขจาก research.md หน่วยไทยเท่านั้น)
- `{"do": "sticker", "icon": "flame", "label": "..."}` ไอคอนในเหรียญมันวาว ขอบขาวแบบสติกเกอร์ไดคัท (lucide ใน `assets/vendor/lucide`) หรือ `"src": "assets/x.png"` = ภาพจริงไดคัท — **ห้ามคลิปอาร์ตการ์ตูนแบน**
- `{"do": "shake" | "glitch" | "punch"}` ใส่เพิ่มตรงจุดใดก็ได้
- split screen: `"plates": {"<id>": {"split": ["assets/a.mp4", "assets/b.jpg"], "labels": ["ก่อน", "หลัง"]}}` สองครึ่งสไลด์เข้าสวนกัน
- speed ramp บนวิดีโอจริง: `bash ../../../tools/speed_ramp.sh in.mp4 out.mp4` (เร็ว-ช้า-เร็ว) ก่อนทำ plate

**ความหนาแน่น:** build พิมพ์ `fx: N events ...` และ WARN ถ้าช็อต >2.5 วิไม่มีลูกเล่น, ภาพนิ่งไม่มีลูกเล่น, หรือ <1 ลูกเล่นต่อ 2 วิ → เพิ่มใน `"fx"` หรือไฮไลต์คำ
**กฎ:** ทุกช็อตต้องมีของขยับนอกจากกล้อง; แผนภาพ/ภาพเดียวห้ามเกิน 3 วิ หรือ 25% ของคลิป (`tools/pacing.py`, `tools/contact_sheet.py` เตือน)

## สิ่งที่แม่แบบทำให้เอง
- กล้อง (dev v3.7): **ทุกช็อตขยับตามความยาวจริงของช็อต** (`camera()` ใน build_index.py: push 10-17% + แพนขึ้น/ลง 24 px ยิ่งช็อตสั้นยิ่งเร็ว 1 วิ ≈ 10%/วิ, 2 วิ ≈ 6.5%/วิ, 4 วิ ≈ 4.3%/วิ; ออกตัวแรง 2.2 เท่าของความเร็วเฉลี่ยตรงจุดตัดแล้วผ่อน แต่ไม่ต่ำกว่า 40%; หมุน ±0.6° สลับทิศทีละช็อต + ส่าย 10 px ไม่หยุด; hook/twist แรงขึ้น ×1.3 + ส่าย 14 px) ความรู้สึกแบบ brainrot v2 ไม่มีเฟรมนิ่ง >0.5 วิ; ทรานซิชันของ look (look.py สุ่มเหมือนเดิม) เล่นทุกครั้งที่เปลี่ยนช่วงเรื่อง และใน hook/หักมุม ช็อตอื่นในช่วงเดียวกัน = **คัตแข็ง** (v3.7 #18 แบบ brainrot v2; เดิมครอสเฟด 0.1 วิ) ช็อต loop = ครอสเฟดเข้าภาพ hook; **zoom punch** (เด้งเข้า ~8% แล้วคืน ภาพเท่านั้น หัวข้อ/ซับไม่ขยับ) ตรงซับที่มี `*คำสำคัญ*` หลังช่วง hook ห่างกัน ≥1.5 วิ ไม่ทับ 0.3 วิแรกของช็อตที่เพิ่งเข้า ไม่เกิน 8 ครั้งต่อคลิป (กระจายทั้งคลิป) แรง 6-10% และความยาวต่างกันตาม look (`episode.json` `"punch": "off"` ปิด หรือ `["ข้อความซับ", ...]` เลือกเอง)
- เฟรม 0: หัวข้อ hook เต็มตั้งแต่เฟรมแรก (ไม่มี fade) หายใจ 1.0↔1.04 หายตอนจบช่วง hook แล้วเด้งกลับ 0.3 วิสุดท้าย
- ลูป: ช็อตสุดท้าย (beat `loop`) เล่น plate ของ hook ให้จบที่ `media_start` ของ hook = เฟรม 0 (ต้องตั้ง `media_start` ของ hook ≥ ความยาวช็อต loop)
- ซับ 4 แบบ (`stroke` `box` `pop` `underline`) ก้อนละ ≥0.4 วิ ไฮไลต์ `*คำสำคัญ*`, เปิด 4 แบบ (`question` `midstory` `pov` `number`) × จัดวางเฟรม 0 3 แบบ (`stack` `card` `tilt`), ทรานซิชัน 5 แบบ (`whip` `zoom` `match` `flash` `slide`)

ทดสอบ: `tests/test_build_index_v3.py` (fixture `tests/fixtures/v3/`; motion v3.8: `test_motion_v38_library`, `test_density_warns_on_empty_long_shot`)
