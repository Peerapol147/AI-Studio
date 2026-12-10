> ขั้นตอนละเอียดและบทเรียนล่าสุดอยู่ใน skill `make-clip` (`.claude/skills/make-clip/SKILL.md`) ถ้าขัดกัน ให้ยึด skill

# สายพานผลิตคลิป

ผู้กำกับ (ตัวคุมงานหลัก) เดินตามลำดับนี้ งานที่ไม่ขึ้นต่อกันให้สั่ง agent พร้อมกัน

| ขั้น | ใครทำ | ผลลัพธ์ใน `projects/<id>/` |
|---|---|---|
| 1. หัวข้อ + brief | ผู้กำกับ | `brief.md`: ช่อง, ภาษา, รูปแบบ short/long, มุมเล่า, คนดู, hook |
| 2. หาข้อมูล | `researcher` | `research.md`: ข้อเท็จจริงพร้อมลิงก์แหล่งที่มา |
| 3. บท + สตอรีบอร์ด + จังหวะ + หน้าตา | ผู้กำกับ + skill `yt-hook-scripter` (hook 3 วิ short / 30 วิ long) + คลัง `docs/hooks/` | `script.md` (บทพากย์แยกฉาก) — ช่อง knowledge: ผ่านขั้นเกลาภาษาพูด (channels/knowledge/style.md) ก่อนล็อกบท, `storyboard.md` (ฉาก, ภาพ, **คำที่ตัดเข้า**, motion, เสียง), `shots.json` (ช็อตละ 1 แถว: คำที่ตัดเข้า + คำที่ action ลง ทั้ง th/en + `beat`; `topic`), `look.json` (`tools/look.py pick`/`check`, ดู `docs/editing-v3.md`) |
| 4. footage และเสียง (พร้อมกัน) | `footage` + `voice` | `assets/footage/` + `footage.json` (`src`/`action_at` ต่อ id ช็อต), `assets/CREDITS.md` (สร้างจาก `assets/credits/*.json`), `assets/audio/` (vo + `words*.json` จาก `tools/words.sh`) |
| 5. motion + ตัดต่อ + ซับ + ภาพปก | `editor` (short ช่องความรู้: `templates/brainrot-v3/` ตาม look.json) (เฟรม 0 ข้อความ = `look.json` cover_text = `episode.json` title; **ปกที่อัป = 2 แบบ A/B แยกจากเฟรม 0** ตาม `look.json` covers: `video/cover.html` → `tools/cover_shot.js` → `tools/cover_check.py`, style.md 9a) | โปรเจกต์ HyperFrames ใน `video/`, ไฟล์ `renders/*.mp4` |
| 6. ตรวจ | `reviewer` | `review.md` (รวมเช็กลิสต์ตัดต่อ v3: `tools/look.py check --final`, `tools/pacing.py`, เล่นท้ายต่อหัว): ผ่าน หรือรายการที่ต้องแก้ (วนกลับไปขั้นที่เกี่ยวข้อง สูงสุด 2 รอบ) |
| 7. ส่งมอบ | ผู้กำกับ + skills `yt-title-optimizer`, `yt-description-writer` | `upload.md` (ไทย) + `upload-en.md` (อังกฤษ) แต่ละไฟล์แยก YouTube / TikTok: ชื่อคลิป 3 ตัวเลือก (แนะนำ 1), คำอธิบายพร้อม chapter (long) และเครดิต, แฮชแท็ก; TikTok: แคปชันสั้น ≤150 ตัวอักษร + แฮชแท็ก 3-5 |

คลิปภาษาไทยอย่างเดียวเป็นค่าเริ่มต้น ถ้าผู้ใช้สั่งอังกฤษด้วย: ทำบทไทยก่อน แล้วเขียนบทอังกฤษใหม่ให้เป็นธรรมชาติ (ไม่แปลตรงตัว) ใช้ภาพชุดเดิม
เรนเดอร์แยก `renders/<slug>-th.mp4` และ `renders/<slug>-en.mp4`

short กับ long จากหัวข้อเดียวกัน: ทำ long ก่อน แล้วตัด short จากช่วงที่แรงที่สุด พร้อม hook ใหม่ใน 2 วินาทีแรก

วางแผนรายสัปดาห์: สั่ง "วางแผนสัปดาห์หน้า ช่อง..." ผู้กำกับใช้ skill `yt-content-planner` (ข้ามส่วน community post ถ้าผู้ใช้ไม่ขอ) แล้วเขียน `plans/<YYYY-Www>-<channel>.md`

## ภาพตรงจังหวะพากย์ (เริ่ม ep 2 ตามที่ผู้ใช้ขอ)
ห้ามตั้งเวลาช็อตด้วยมือหรือตามความยาวฉาก ทุกช็อตผูกกับคำพูด:
1. ผู้กำกับเขียน `shots.json` ตอนขั้น 3: ช็อตละ 1 แถว `cue` = คำที่ภาพนี้ตัดเข้า (ภาพต้องแสดงสิ่งที่คำนั้นพูดถึงตรงๆ),
   `hit` = คำที่ action ในช็อตต้องลงพอดี (ยกแก้ว ล้ม หันหน้า ตัวเลขเด้ง) ไม่บังคับ
2. footage ดูคลิปจริงแล้วเขียน `footage.json` = `{"<id ช็อต>": {"src": "assets/footage/x.mp4", "action_at": 2.4}}`
   (ไฟล์ของ footage คนเดียว แยกจาก shots.json ของผู้กำกับ รวมกันด้วย id: ผู้กำกับแก้ cue/เขียน shots.json ใหม่ได้ ไม่ทับข้อมูล footage)
3. voice ทำ `words.json` / `words-en.json` ด้วย `tools/words.sh`
4. `python3 tools/shot_times.py <project> th|en` → `assets/audio/shots-<lang>.json` (start, end, hit_at, media_start)
   ตัดก่อนคำ 0.08 วิ (2-3 เฟรม ตาเห็นว่า "ตรงคำ") และเลือกช่วงในคลิปให้ action ลงตรง `hit`
   `media_start` เลือกตามลำดับ: (1) `media_start` ที่ผู้กำกับใส่เองใน shots.json (เช่นเฟรมแรกของ hook จาก contact sheet) ชนะเสมอ
   (2) คำนวณจาก `action_at` ให้ action ลงตรง `hit` (3) ไม่มีทั้งคู่ = เล่นจาก 0
   **ล้มทันที (exit 1 และลบ shots-<lang>.json เก่าทิ้ง):** ไม่มีช็อต, id ซ้ำ/ไม่มี id, cue ว่าง/หาไม่เจอ (cue ที่เหลือแต่วรรคตอน เช่น "!" = ว่าง),
   hit หาไม่เจอหรือหลุดช็อต, lead/media_start/action_at ไม่ใช่ตัวเลขจริง (สตริง, NaN, Infinity), media_start ติดลบ
   shots-<lang>.json จด hash ของ shots.json/footage.json/words ไว้ `build_index.py` ไม่ยอมใช้ถ้าไฟล์พวกนั้นเปลี่ยนหลังรัน = แก้อะไรแล้วต้องรัน shot_times ใหม่
   ช็อตยาว/สั้นนอก 0.6-2.7 วิ เป็นแค่ WARN (ใส่ `long_ok` ได้)
5. editor อ่าน shots-<lang>.json เท่านั้น ห้ามแก้เวลาเอง ถ้าช็อตสั้น/ยาวเกิน (tool เตือน) ให้แก้ `cue` ใน shots.json แล้วรันใหม่
6. reviewer เปิดเฟรมที่ `word_at + 0.1` ของทุกช็อต: ภาพต้องตรงกับคำ และเฟรม `hit_at` ต้องเห็น action

## ชุดเครื่องมือเสริม (ใช้เมื่อช่วยงานได้ ไม่บังคับ)
- `tools/tiktok_study.py`: เรียน hook/โครงจากช่อง TikTok (Apify + ถอดเสียง) ผลเขียนลง `docs/hooks/` ดู `docs/hooks/README.md`
- `tools/trim_silence.sh in.mp3 out.mp3`: ตัดช่วงเงียบในเสียงพากย์ให้กระชับ **ทำก่อน `tools/words.sh` เสมอ**
- `assets/vendor/`: rough.js (ลายเส้นวาดมือ), flubber (morph รูปทรง), d3-shape (กราฟ/โดนัท), ไอคอน lucide ~70 อัน ดู `assets/vendor/README.md`
- ถอดเสียงมีอยู่แล้ว (ElevenLabs scribe ใน `words.sh`) และจังหวะเพลงอยู่ใน skill `sound-effects` จึงไม่เพิ่ม faster-whisper/librosa

**สูตรถาวร v3.8 (ผู้ใช้อนุมัติ 2026-12-01): `docs/formula-v3.8.md`** = ค่าตายตัวทุกขั้น (ด่านหัวข้อ, เสียง Liam ตัดช่วงหยุด + atempo 1.2, เพลง 110-140 BPM ต่ำกว่าพูด 16 LU duck 5 dB, motion v3.8, ปกภาพจริงตัดต่อ, ห้องตรวจ Gen Z 6 ข้อ + review_gate) อ่านก่อนเริ่มทุกตอน; ถ้ากฎในไฟล์นี้ขัดกับสูตร ให้ยึดสูตรแล้วแจ้งห้องวางแผน

## ด่าน v3.8 (2026-11-30 หลังห้องตรวจเข้มตอนทะเลทราย)
- หลัง research ก่อนเขียนบท: `python3 tools/review_gate.py topic <project>` (ตัวเลขว้าวหน่วยไทย ✅ + เดิมพัน + ภาพจริง ≥3)
- ก่อนส่งผู้ใช้: `python3 tools/review_gate.py final <project> <mp4>` (reviewer ตรวจไฟล์นี้จริง sha256 ตรง, รอบคนดู Gen Z 6 ข้อ, เทียบ palmaris, ผลตรวจ: ผ่าน, ผู้กำกับไม่ลดระดับเอง)
- ภาพนิ่ง/แผนภาพ ≤3 วิติดกัน ≤25% ของคลิป (`tools/pacing.py`, `tools/contact_sheet.py`); เพลง 110-140 BPM (`tools/beats.py`) ต่ำกว่าพูด 16 LU (duck 5 dB)
