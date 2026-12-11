# Vision Map: สไตล์ "แผนที่ดาวเทียม" (ใช้ซ้ำได้)

ฉากเดียวทั้งคลิป = ลูกโลกดาวเทียมสีจริง (NASA) กล้องบินต่อเนื่องตามบท ไม่มีตัดแข็ง
ข้อมูลปักบนแผนที่ตรงพิกัด: เส้นสินค้า/เส้นทาง (ดับได้), หมุด + ป้ายชื่อ, การ์ดตัวเลขเหลืองนับขึ้น + ไอคอน + ปีที่มา,
ป้ายหัวเรื่อง, ซับบรรทัดเดียว ตอนแรกของสไตล์: `projects/2026-12-13-knowledge-thai-export-stop/`

## ตอนใหม่ = เขียนแค่ `map.json` (+ บท/เสียงตามปกติ)
```bash
# ต้องมีใน projects/<id>/ : vo.txt (บทพากย์ 1 บรรทัด = 1 ประโยค), assets/audio/vo.mp3, assets/audio/words.json (tools/words.sh)
# และ subs.txt (ไม่บังคับ: ข้อความเดียวกับ vo.txt แต่เว้นวรรคตรงที่ให้ซับตัดบรรทัด)
python3 tools/vision-map/build.py projects/<id>                 # map.json -> video/ (+ video/timeline.txt ไว้ตรวจเวลา)
node tools/vision-map/snap.cjs projects/<id>/video /tmp/snap 0 5 12.5   # ดูเฟรมเร็วๆ (ไม่ต้องเรนเดอร์)
node tools/vision-map/camcheck.cjs projects/<id>/video          # กล้องลื่นไหม (ห้ามเกิน 45 px/เฟรม, ซูม 6%/เฟรม)
python3 tools/vision-map/audio.py projects/<id> --bpm 112 --key A   # เพลง+SFX ทำเอง + มิกซ์ -14 LUFS -> assets/audio/mix.wav
python3 tools/vision-map/build.py projects/<id>                 # รันซ้ำให้ก๊อปเสียงมิกซ์เข้า video/
cd projects/<id>/video && npx --yes hyperframes@0.10.33 render --output ../renders/<slug>-th.mp4 --crf 18
node tools/vision-map/cover.cjs projects/<id>/video cover/cover-A.json cover/cover-A.jpg   # ปกจากเครื่องเดียวกัน
```
เพลงอย่าใช้ค่าเดิมติดกัน 2 ตอน (เปลี่ยน `--bpm`/`--key`/`--seed`)

## map.json
เวลาเขียนเป็นวินาที หรือ **คำในบท** (เวลาเริ่มพูดคำนั้น): `"น้ำท่วม"`, ครั้งที่ 2 `"จากไทย#2"`, ตอนพูดจบ `"หนึ่งในสี่^"`, เลื่อน `"ราคา+0.3"`
```jsonc
{
  "title": "...", "tail": 1.0,                 // ความยาว = เสียงพากย์ + tail
  "vfov": 46, "subtitle_file": "subs.txt", "subtitleY": 1395,
  "subtitle_replace": {"หนึ่งในสี่": "1 ใน 4"},   // ซับเขียนตัวเลข ส่วนเสียงอ่านเป็นคำ
  "subtitle_highlight": ["1 ใน 4"],              // คำสีเหลืองในซับ
  "credit": "ภาพดาวเทียม: NASA Blue Marble", "watermark": "VISION",   // ใช้ fx.night = ใส่ "/ Earth at Night" ด้วย
  "camera": [   // จุดที่กล้อง "ถึง" ตามเวลา; ระหว่างจุดเคลื่อนนุ่ม (monotone cubic) ไม่มีเด้งเกิน
    {"t": 0, "lat": 14, "lon": 100.5, "alt": 2.35, "tilt": 0, "heading": 0, "dy": 120}
    // alt = ความสูงเป็นรัศมีโลก (3.3 = เห็นทั้งลูก, 0.5 = ประเทศไทยเต็มจอ, ต่ำกว่า ~0.4 ภาพเริ่มเบลอ)
    // tilt = เอียงกล้อง (องศา), heading = หมุนแผนที่, dy = เลื่อนจุดโฟกัสลง (px) ให้ว่างด้านบนสำหรับการ์ด
  ],
  "fx": {   // ค่าตามเวลา [{t, v}]
    "highlight": [...], "outline": [...],  // ไทยเรืองเหลือง + เส้นขอบ (ประเทศอื่น: เปลี่ยน geo/geo.js ด้วย prepare_geo.mjs)
    "dim": [...], "borders": [...], "night": [...],   // หรี่ประเทศอื่น, เส้นพรมแดน, ผสมภาพกลางคืน
    "spot": {"lat": 14.15, "lon": 100.55, "radius": 1.3, "color": [0.32,0.5,0.62], "amt": [...]}  // วงสี (เช่น น้ำท่วม) มีระลอก
  },
  "elements": [
    {"type": "arcs", "from": [13.08, 100.88], "to": [[31.2, 121.5], ...], "in": -1.4, "draw": 1.0, "cut": "หยุดหมด", "out": "...", "color": "#FF4D4D"},
    //   เส้นโค้งวิ่งออกจาก from ทีละเส้น (stagger) มีจุดสินค้าวิ่งบนเส้น; ถึง cut = กะพริบแดงแล้วหดกลับ (= ส่งของไม่ได้)
    {"type": "pin", "lat": 14.2, "lon": 100.64, "in": "...", "out": "...", "label": "อยุธยา", "side": "right|left|up"},
    {"type": "stat", "badge": 1, "title": "ยางพารา", "icon": "droplet", "value": 30, "prefix": "~", "suffix": "%", "dec": 0,
     "text": "1 ใน 3" /* แทนตัวนับ */, "caption": "...", "source": "ปี 2567 (2024) · ที่มา", "in": "...", "out": "...", "countEnd": "สามในสิบ^"},
    {"type": "banner", "lines": ["บรรทัด 1", "บรรทัด 2"], "hiLine": 1, "in": ..., "out": ...},   // ข้อความใหญ่ด้านบน (เฟรม 0 = ชื่อคลิป)
    {"type": "chip", "text": "สมมุติ", "in": ..., "out": ..., "y": 1240, "bg": "rgba(255,77,77,.92)", "color": "#fff"}
  ]
}
```
ไอคอน = ชื่อไฟล์ใน `icons/` (lucide-static, ISC) เพิ่มได้จาก npm `lucide-static/icons/*.svg`

## หลักการภาพ (ผู้ใช้เน้น "โฟลวสวย")
- 5 วิแรกต้องเห็นผลบนแผนที่ (เช่น เส้นสินค้าทั่วโลกดับ) ไม่ใช่แค่ตัวเลข; เฟรม 0 = ชื่อคลิป + ภาพผลกระทบ
- ทุกการเปลี่ยน = กล้องเคลื่อน ไม่มีตัด; ของใหม่ไม่เกิน 2 อย่างต่อครั้ง; มีของขยับทุก ≤3 วิ
- การ์ดตัวเลข: นับจบตรงคำที่พูดตัวเลข (`countEnd`), บอกปี + ที่มาทุกใบ; จุดโฟกัสแผนที่อยู่ใต้การ์ด เหนือซับ
- ปลายคลิปกลับมุมเดียวกับเฟรม 0 (วนลูปได้)

## ไฟล์
| ไฟล์ | หน้าที่ |
|---|---|
| `engine.js` | WebGL ลูกโลก (ray-sphere + texture LOD + บรรยากาศ + ดาว) + Canvas 2D overlay ทั้งหมด, ฟังก์ชันของเวลาล้วน (HyperFrames seek ได้ทุกเฟรม) |
| `build.py` | map.json + vo.txt + words.json -> `video/` (แปลงคำ -> เวลา ด้วยการจับคู่ตัวอักษรบทกับเสียงถอด) |
| `index.template.html` | หน้า HyperFrames (โหลดฟอนต์ Kanit, texture, ลงทะเบียน timeline) |
| `audio.py` | เพลง/SFX สังเคราะห์ + มิกซ์ (SFX วางเองจาก data.js: เส้นดับ, การ์ด, กล้องบิน) |
| `snap.cjs`, `camcheck.cjs`, `cover.cjs` | ดูเฟรม, ตรวจกล้อง, ทำปก |
| `textures/` | `day-4096.jpg` NASA Blue Marble, `night-4096.jpg` NASA Earth at Night (city lights) — public domain (NASA), ไฟล์ 4096x2048 ชุดเดียวกับตัวอย่างของแพ็กเกจ npm `three-globe` |
| `geo/geo.js` | เส้นพรมแดน (Natural Earth 110m) + โครงประเทศไทย (50m) จาก npm `world-atlas` (public domain) สร้างด้วย `prepare_geo.mjs` |

## ข้อจำกัด / ต่อยอด
- texture 4096 px (~10 กม./พิกเซล): ซูมได้ถึงระดับภาค/จังหวัดใหญ่ (alt ≥ ~0.4) ใกล้กว่านั้นเบลอ
  (2026-12-11 เวอร์ชัน 21600 px บน Wikimedia `File:Land_shallow_topo_2048.jpg` โดน 429; ถ้าโหลดได้ ใส่ `textures/` แล้วตั้ง `"textures": {"day": "<ไฟล์>", "night": "night-4096.jpg"}` ใน map.json)
- ไฮไลต์ได้ทีละประเทศ (ไทย) ถ้าเป็นประเทศอื่นแก้ `prepare_geo.mjs` ชื่อประเทศ
- เรนเดอร์ใช้ software GL (SwiftShader) ~1-2 เฟรม/วิ: คลิป 50 วิ ≈ 15-25 นาที
