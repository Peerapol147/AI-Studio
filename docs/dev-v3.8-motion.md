# dev v3.8: Motion หลากหลาย / เพลงสนุก / พูดเร็ว / ระบบตรวจ (2026-11-30)

ที่มา: ผู้ใช้ 2026-11-30 "ตอนทำคลิปด้วย ทำให้มันสวย ใส่ Motion ให้หลากหลาย มีลูกเล่นเยอะๆ ให้ Gen Z ดูแล้วสนุก ใช้เพลงค่อนข้างสนุก
และจังหวะพูดเร็วๆ หน่อย … คลิปโคตรกาก" + ห้องตรวจเข้มตอนทะเลทราย (`review-strict.md` บน `claude/review-strict-desert-2026-11-30`)
Branch: `claude/dev-v3.8-motion` (ฐาน stoic-cray @ad78ed1) — **ยังไม่ merge** (ห้ามห้องนี้ merge เอง)
เทสต์: `pytest tests/` **139 passed** (เดิม 124 passed 1 skipped; ติดตั้ง librosa แล้ว เทสต์มิกซ์ที่เคย skip รันจริง) + เทสต์ใหม่ 15 ตัว

## สรุปต่อข้อ
| ข้อ | commit | ทำอะไร | ไฟล์ |
|---|---|---|---|
| 4 พูดเร็ว | `4ce886b` | ตัดช่วงหยุดกลางประโยคเหลือ ≤0.2 วิ (-35 dB) + atempo **1.2** (เดิม 1.1 ไม่ตัด) ใน `vo_finish.sh` อ่านจาก look.json; ล็อกช่อง `pause_max 0.2, pause_db -35, atempo 1.2`; ~15 ตัวอักษร/วิ (บท ≤480 ตัว สำหรับ 20-35 วิ); `tts.sh` รับ `TTS_STABILITY/TTS_SPEED/TTS_SEED` | `tools/vo_finish.sh`, `tools/tts.sh`, `looks.json` channel_lock, style.md, voice.md, make-clip |
| 1 คลัง motion | `32cd962`, `313f671` | `fx.js`/`fx.css` (build ฝังเอง, seek-safe, สีตาม look): ซับ**ทีละคำ** 5 แบบ (pop/bounce/typewriter/slam/scalein) + คำสำคัญอีกท่า; impact บนคำแรง shake/punch/**glitch RGB split** (SVG filter) สลับกันในคลิปเดียว ≤12 ครั้ง; ทุก**คัตแข็ง**มี accent (kick/blur/glitch/whip); ทรานซิชันใหม่ **wipe / iris** (mask); **focus** ซูมเข้าจุด + มืดรอบนอกขอบนุ่ม + วงวาดตัวเอง; **counter** ตัวเลขวิ่ง; **sticker** เหรียญไอคอนมันวาว/ภาพจริงไดคัท (ไม่ใช่คลิปอาร์ตแบน); **split screen**; **parallax 2.5D อัตโนมัติทุกภาพนิ่ง** (ชั้นหลังเบลอ/ชั้นตัวเด่นมาสก์); กล้อง **speed ramp**; ภาพเต้นตาม**จังหวะเพลง** (beats.json); `tools/speed_ramp.sh` (เร่ง-ช้า-เร่ง บนวิดีโอจริง); `tools/fx_cues.py` (ทุกลูกเล่นมีเสียง); `look.py pick` สุ่มชุด `fx` {text, hit, impact, cut, ramp, beat} ต่างจากตอนก่อนทุกช่อง, `check` ERROR ค่านอกคลัง / WARN ซ้ำตอนก่อน; build WARN ช็อต >2.5 วิไม่มีลูกเล่น, ภาพนิ่งไม่มีลูกเล่น, <1 ลูกเล่น/2 วิ | `templates/brainrot-v3/{fx.js,fx.css,build_index.py,index.html.tpl,TEMPLATE.md}`, `tools/look.py`, `looks.json` fx |
| 2 ภาพนิ่ง/แผนภาพห้ามครอง | `9baeb5d` | `pacing.py` (จาก episode.json): แผนภาพ/ภาพเดียว >3 วิติดกัน (แผนภาพติดกันนับรวม), แผนภาพ >25%, ภาพเดียว >25%, ภาพนิ่งปิด parallax = WARN; `contact_sheet.py`: พื้นเรียบ/แผนภาพ (≥70% ของจอสีเดียว) >3 วิ หรือ >25%, ภาพค้างรวม >25% = WARN (ทั้ง make และ verify) | `tools/pacing.py`, `tools/contact_sheet.py`, make-clip |
| 3 เพลงสนุก | `983993e` | `tools/beats.py`: BPM 110-140 (นับ half/double), พลังงาน, drop → `music: OK/WARN` + `beats.json` (beat/downbeat, drop, `music_start` ให้ drop ลงตรง hook และดึงคัตเข้าจังหวะ); `sound_pass_vo.py` ตั้งเพลง **ต่ำกว่าพูด 19 LU จากการวัดจริง** (`--music-lu`, เดิม -24 dB คงที่) + `--music-start`, WARN นอก 17-21 LU; build ใช้ beats.json เต้นตามจังหวะ + จุดเริ่มเพลงใน preview; เกณฑ์ใน MUSIC.md / voice.md / make-clip | `tools/beats.py`, `tools/sound_pass_vo.py`, MUSIC.md |
| 5 ระบบตรวจ | `6118475` | `tools/review_gate.py topic` (ก่อนเขียนบท: `## ด่านหัวข้อ` ตัวเลขว้าวหน่วยไทย ✅ ไม่ใช่ °F/ไมล์/ปอนด์ + เดิมพัน + ภาพจริง ≥3 ไฟล์) และ `final` (review.md `reviewed_sha256` = MP4 ที่ส่ง, DELIVERY.md ตรงกัน, `## รอบคนดู Gen Z` 6 ข้อมีเวลาในคลิป, `## เทียบ palmaris` ≥4 แถว, `ผลตรวจ: ผ่าน`, DELIVERY/HANDOFF/STATUS ห้าม "ยอมรับ" 🔴🟡 เอง); reviewer.md หัวข้อ "กฎ v3.8"; make-clip + pipeline.md | `tools/review_gate.py`, `.claude/agents/reviewer.md` |
| 6 ตัวอย่างจริง | `bed2e18` | `projects/_demo-v3.8/` บทขนลุกเดิม ทำใหม่ทั้งระบบ เรนเดอร์ มิกซ์ ส่งผู้ใช้ | ด้านล่าง |

## ข้อ 4: ตัวอย่างเสียง (ส่งผู้ใช้แล้ว ให้เลือก)
บทขนลุก 460 ตัวอักษร Liam eleven_v3 เทคเดียว (ใช้โควตา ~570 ตัว เหลือ ~1,200/10,000 รีเซ็ต ~2026-12-19)
| ไฟล์ (`projects/_demo-v3.8/voice-samples/`) | ความยาว | ตัว/วิ | ถอดเสียงตรงบท |
|---|---|---|---|
| A เดิม atempo 1.1 | 32.8 วิ | 14.0 | 100% |
| B ตัดช่วงหยุด + 1.1 | 30.5 | 15.1 | 100% |
| **C ตัดช่วงหยุด + 1.2 (ล็อกตอนนี้)** | **28.0** | **16.4** | 99.8% |
| D ตัดช่วงหยุด + 1.3 | 25.8 | 17.8 | 99.8% |
| E Creative (stability 0) + 1.2 (สั้น) | 6.2 | — | — |
เทคดิบมีช่วงหยุด 17 ครั้งรวม 6.6 วิ (ที่ -35 dB) = ตัวทำให้ช้ามากกว่า atempo. ผู้ใช้เลือกระดับอื่น: แก้ `atempo` ใน `looks.json` channel_lock ที่เดียว (+ test_look)

## ข้อ 6: ตัวอย่าง (เทียบตอนขนลุกเดิม)
| | ขนลุกเดิม (11-28) | demo v3.8 |
|---|---|---|
| ความยาว | 37.6 วิ | **27.9 วิ** (บทเดียวกัน) |
| ช็อต / เฉลี่ย | 19 / 1.98 วิ | **22 / 1.27 วิ** (palmaris ~1.35-1.4) |
| แผนภาพ (graphic) | 9 ช็อต 17.9 วิ = **48%** | **0%** |
| ลูกเล่น | กราฟิกรากขน morph | 14 events (focus 3, sticker 8, counter 1, shake, glitch, punch) + 6 impact + 9 cut accent = 0.72/วิ, ซับทีละคำ, parallax ภาพนิ่งทุกภาพ, wipe |
| เพลง | Metamorphosis (cinematic) | Upbeat Corporate 117.5 BPM `music: OK`, เริ่มที่ drop, ต่ำกว่าพูด 19.0 LU (ถ้า -24 dB แบบเดิม = ~29 LU ไม่ได้ยิน) |
| เสียง | George 1.1 | Liam ตัดช่วงหยุด + 1.2; MP4 -16.3 LUFS peak -5.1 |
| ตรวจ | reviewer ตามเช็กลิสต์ | ห้องตรวจอิสระ (subagent) ตามกฎ v3.8: **ผ่าน** (5 🟡), `review_gate final: OK`, `frames: OK`, sha256 `f3b4676a…74e9` |
contact sheets: `docs/review-assets/dev-v3.8-demo-sheet-0{1,2,3}.jpg`; ภาพทดสอบคลังลูกเล่น: `docs/review-assets/dev-v3.8-fx-smoke.jpg`

🟡 จากห้องตรวจ (ยังไม่แก้ เพราะเป็นเดโม): เฟรม 0 ภาพแขนดูเหมือนผิวส้ม; ภาพนิ่งแขน/ผิวใช้ 6/22 ช็อตซ้ำ; ตัวนับปีวิ่งผ่าน 2005/2017 ดูเป็นปีจริง (บทเรียน: ตัวเลขที่เป็นปีใช้ `from` = `to` หรือไม่ใช้ counter); ภาพมือ/หนู/สมองขุ่น; คัตห่างจังหวะเพลง ~0.2 วิที่ 3.6/17.2 วิ + sfx 26 ตัวอาจรก (ไม่มีใครฟังจริง)
**ด่านหัวข้อ: `review_gate topic` = FAIL** — research ขนลุกไม่มีตัวเลขว้าว ✅ (ห้ามทุก %) → ถ้าเป็นตอนจริงจะถูกตีกลับก่อนเขียนบท (ทำงานตามที่ตั้งใจ)

## ข้อจำกัด / ยังไม่ทำ
- ไม่มีใครฟังเสียงเดโมจริง (Claude ฟังไม่ได้) — ผู้ใช้ควรฟัง 3.6 วิ, 17.2 วิ
- parallax เป็นแบบมาสก์วงรี (ไม่มีโมเดลแยกตัวเด่นในเครื่อง) ได้ผลดีกับภาพที่ตัวเด่นอยู่กลาง; ระบุ `[x, y, r]` เองเมื่อไม่อยู่กลาง
- gate "ตัวเลขว้าว" เช็กได้แค่รูปแบบ (✅ + หน่วยไทย) ความ "ว้าว" ยังต้องคนตัดสิน; "ปี" นับเป็นหน่วยไทย
- กฎซับ ≥0.4 วิ ชนกับเสียงที่เร็วขึ้นบ่อย (เดโมต้องรวม 5 ก้อน) — ซับทีละคำช่วยให้อ่านทัน แต่ยังไม่ลดเกณฑ์
- ภาพ footage เพิ่มบางไฟล์ไม่ได้ใช้ (เครดิตยังอยู่ใน `projects/_demo-v3.8/assets/CREDITS.md`)
- `hyperframes` 0.9.61 (มี 0.10.2) ไม่ได้อัปเกรด; เรนเดอร์ 28 วิ ~7 นาทีในคอนเทนเนอร์นี้

## เพิ่ม (ห้องวางแผน 2026-11-30 หลังผู้ใช้ดูปก: "มันซ้ำและไม่หลากหลาย … เปลี่ยนรูปเฉยๆ มันก็น่าเบื่อ")
- `look.py check` ERROR ถ้ารูปแบบต่างจาก**แต่ละ**ตอนใน 3 ตอนล่าสุดไม่ถึง 3 ใน 9 ด้าน (caption, transition, opening, cover, fx.text, fx.hit, fx.impact, fx.sticker, fx.cut) — สี/ฟอนต์ไม่นับ; ตอนเก่าไม่มี fx = ต่างด้าน fx
- `pick` ทุกช่อง fx เลือกค่าที่ไม่ได้ใช้ใน 3 ตอนล่าสุดก่อน (เดิมแค่ไม่ซ้ำตอนก่อน) — เทสต์: pick ต่อกัน 6 ตอน ทุกตอนต่างจาก 3 ตอนก่อน ≥3 ด้าน, ลอกตอนก่อนเปลี่ยนแค่สี/ฟอนต์ = ERROR "in only 0 of 9 ways"
- ช่อง fx ใหม่ `sticker`: badge (เหรียญ) / tag (การ์ดเอียง + ป้ายแคปซูล) / burst (ดาวระเบิด)
- เดโม 2 ตอนติดกัน (pick จริงจากประวัติช่อง, เสียงเดโมเดิม ไม่ใช้โควตา ElevenLabs) ต่างกันครบ 9/9 ด้าน: `docs/review-assets/dev-v3.8-variety-AB.jpg`
  A: ocean-teal / box / pov / card / wipe / typewriter+slam / shake / cut blur,kick / tag
  B: sunrise-coral / pop / midstory / stack / zoom / pop+scalein / punch / cut whip,glitch,kick / burst
