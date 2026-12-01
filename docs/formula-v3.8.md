# สูตรถาวร v3.8 (ช่อง knowledge short) — ใช้ทุกตอนตั้งแต่ 2026-12-01

ผู้ใช้อนุมัติ 2026-12-01 ("โอนะ") หลังเดโม r3 (`projects/_demo-v3.8/`, branch stoic-cray @bf0e5bc).
ไฟล์นี้คือ **ค่าตายตัว** ที่ทุกห้องต้องใช้; กฎละเอียดอยู่ในไฟล์ที่อ้าง ถ้าไฟล์อื่นขัดกับหน้านี้ ให้ยึดหน้านี้แล้วแจ้งห้องวางแผน
แก้สูตร = ผู้ใช้สั่งเท่านั้น (จดวันที่ + คำพูดผู้ใช้ไว้ท้ายไฟล์)

| ขั้น | ค่าตายตัว | เครื่องมือ / เช็ก | กฎละเอียด |
|---|---|---|---|
| 0 เริ่ม | เช็กโควตา ElevenLabs (เหลือ ≥2 เท่าของบท) + `PIXABAY_API_KEY`; ติดตั้ง `librosa soundfile scipy matplotlib "opencv-python-headless<5"` | `curl …/v1/user/subscription` | make-clip ขั้น 0 |
| 2 หัวข้อ | **ด่านหัวข้อหลัง research ก่อนเขียนบท:** `## ด่านหัวข้อ` ใน research.md = ตัวเลขว้าว ✅ หน่วยไทย (°C บาท กม. …) + เดิมพันกับคนดูไทย + ภาพจริงของเรื่อง ≥3 ไฟล์ต่างกันที่โหลดมาแล้ว | `python3 tools/review_gate.py topic <project>` ต้อง `topic: OK` | make-clip "ด่านหัวข้อ", brief template `templates/brief.md.tpl` |
| 3 บท | 20-35 วิ ≈ **≤480 ตัวอักษร** (~15 ตัว/วิ); ขั้นเกลาภาษาพูด; hook มีเดิมพัน; เฟรม 0 = ภาพที่หยุดนิ้ว (ไม่ใช่ผิว/ขา/หลังคน) | `tools/pacing.py` | style.md, make-clip ขั้น 3 |
| 3 หน้าตา | `tools/look.py pick` → look.json มี `fx` (ชุดลูกเล่นต่อตอน); รูปแบบต่างจากแต่ละตอนใน 3 ตอนล่าสุด ≥3 ใน 11 ด้าน (สี/ฟอนต์ไม่นับ) | `tools/look.py check --final` | `templates/brainrot-v3/TEMPLATE.md` "Motion v3.8" |
| 4 เสียง | **Liam** `TX3LPaxmHKxFdv7VOQHJ` eleven_v3 เทคเดียว → `vo_finish.sh … look.json` = ตัดช่วงหยุด ≤0.2 วิ (-35 dB) + **atempo 1.2** (ตัวอย่าง C ที่ผู้ใช้เลือก) + -18 LUFS → words | `looks.json` channel_lock | voice.md |
| 4 เพลง | upbeat **110-140 BPM** มี drop, CC BY/CC0 (ห้าม Mixkit/NC) ไม่ซ้ำตอนก่อน; เริ่มที่ drop (`music_start`) | `python3 tools/beats.py … --dur --shots` ต้อง `music: OK` | MUSIC.md |
| 4 footage | ทุกช็อตภาพจริงตรง**ความหมาย**ของคำ; footage ไฟล์เดียวใช้ ≤2 plate; plate ทุกตัวจดใน `video/plates.json` | `python3 tools/plates.py <project>` (ไม่มี WARN) | footage.md, TEMPLATE.md |
| 5 motion | brainrot-v3 + `fx.js`: ซับขึ้นทีละคำ (ท่าหมุนตามช็อต), impact/คัต/ทรานซิชัน/กล้อง/กรอบ/สติกเกอร์หมุนในคลิปเดียว; ทุกช็อตมีลูกเล่นนอกจากกล้อง (≥0.5 ครั้ง/วิ); ภาพนิ่ง = parallax + ลูกเล่น; แผนภาพ/ภาพเดียว ≤3 วิติด ≤25%; สติกเกอร์หลบหน้า; ตัวนับปีไม่วิ่ง | build ไม่มี WARN ความหนาแน่น; `tools/contact_sheet.py make` ไม่มี WARN ค้าง/พื้นเรียบ/ภาพขุ่น ที่ไม่มีเหตุผล | TEMPLATE.md, make-clip "มาตรฐาน motion" |
| 5 มิกซ์ | เพลง **ต่ำกว่าพูด 16 LU** (วัดจริง ไม่ใช่ dB คงที่) duck **5 dB**, `--music-start` จาก beats.json; MP4 -16 LUFS peak < -4 | `tools/sound_pass_vo.py` (ค่าเริ่มต้น) + `tools/fx_cues.py` | make-clip "มิกซ์เสียง" |
| 5 ปก | ปก A/B แยกจากเฟรม 0 = **ภาพจริงตัดต่อ (v3.8)**: ตัวเด่นจริงตัดพื้น 1 ตัว/ปก, light wrap, ทำสี, Mitr 700, คำเด่นในกล่องเอียง, ลูกศรชี้สิ่งที่พูดถึง, พื้นเข้ม (`cover_palette`), edge sheet | `tools/cover_photos.py`, `tools/cover_check.py <project> --final` | style.md ข้อ 9a |
| 6 ตรวจ | ห้องตรวจอิสระตรวจ **MP4 ตัวสุดท้าย** (`reviewed_sha256`), **รอบคนดู Gen Z 6 ข้อ** (3 วิแรกหยุดไถ / ทุกช็อตน่าดู / ภาพตรงคำ / สนุก / ดูจบ / ส่งต่อ — ตอบจากการดูจริง มีเวลา), ตาราง**เทียบ palmaris**, คำตัดสินสุดท้าย `ผลตรวจ: ผ่าน`; 🔴/🟡 ลดได้เฉพาะใน review.md (reviewer รอบถัดไป / บันทึก "ผู้ใช้อนุมัติ YYYY-MM-DD") | `python3 tools/review_gate.py final <project> <mp4>` ต้อง `final: OK`; `tools/contact_sheet.py verify` | reviewer.md "กฎ v3.8" |
| 7 ส่งมอบ | DELIVERY.md มี sha256 ตรงกับไฟล์ที่ส่ง; ส่ง MP4 + ปก A/B + รายการ "ฟังก่อนอัปโหลด" | SendUserFile | make-clip ขั้น 7 |

## ทำไมเป็นค่านี้ (ย่อ)
- คลิปปังของช่อง: palmaris "ร่างกายมีอะไหล่สำรอง" 50K วิว Stayed 75.8% (ช็อต ~1.35 วิ, เกี่ยวกับตัวคนดู, CTA ตอบได้ทันที) และ brainrot v2
- คลิปที่ผู้ใช้ว่า "โคตรกาก" (ทะเลทราย 2026-11-30): แผนภาพพื้นเรียบ ~49%, ภาพค้านคำ, ไม่มีตัวเลขหนาว ✅, °F, reviewer ไม่ได้ตรวจไฟล์สุดท้าย, ผู้กำกับยอมรับ 🟡 เอง
- ห้องตรวจ v3.8-B: เดโม 6/10 → r3 แก้ hook/ภาพซ้ำ/กรอบเป็นสูตร/ตัวนับปี/เพลงเบา; คอขวดคือ "ภาพแรก + footage ที่หาได้" ไม่ใช่ลูกเล่น

## ยังเปิดอยู่ (ไม่ใช่ส่วนของสูตร)
- ยังไม่มีใครฟังระดับเพลง 16 LU / duck 5 dB จริง — ผู้ใช้ฟังตอนแรกที่ใช้สูตรแล้วจดผล
- ห้องตรวจยังไม่ได้ให้คะแนนเดโม r3 (เป้า ≥8 เทียบ palmaris ~8)

## ประวัติแก้สูตร
- 2026-12-01: สร้าง (ผู้ใช้อนุมัติ "โอนะ"; ความเร็วเสียง C)
