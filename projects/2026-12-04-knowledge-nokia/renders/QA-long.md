# QA คลิปยาว Nokia (RC1) — `renders/nokia-long-th.mp4`

ตรวจ 2026-12-05 · สูตร `docs/formula-long-v2.md` หมวด Q (+ `docs/qa-long.md`) · ตัวเลขดิบ: `edit-long/qa-measure.json`, `edit-long/audio-gate.json`, `edit-long/motion-lint-part{1-4}.json`

## ไฟล์
- `renders/nokia-long-th.mp4` 6:56.95 (416.95 วิ) 1920x1080 30 fps H.264 High yuv420p 1.45 Mbps + AAC 48 kHz stereo 335 kbps · 93.3 MB · faststart
- `renders/nokia-long-th.srt` 149 วลี (ข้อความ `long/lines.json` field `display`) · `covers/long-a.jpg`, `covers/long-b.jpg` (1280x720, 86/111 KB)
- โค้ด: `video-long/` (สร้าง `index.html` จาก `video-long/build/build.py` + `template.html`; เวลาทุกช็อต/ป้าย/ซับอ้างคำใน `words-long.json` ผ่าน `build/timing.py`)
- เสียง: `edit-long/mix/mix.m4a` (mix_long.py) mux ด้วย `-c:a copy` — md5 สตรีมเสียงใน mp4 = mix.m4a (`99ae963d…`)
- วิดีโอเข้ารหัส 2 รอบ: เรนเดอร์ HyperFrames CRF 20 (128 MB) → x264 2-pass 1450k ให้ไฟล์ส่ง <100 MB (ขีดจำกัดไฟล์เดี่ยวของ GitHub) — เสียงไม่ถูกเข้ารหัสซ้ำ

## สิ่งที่ตั้งใจเปลี่ยนจากเสียงต้นฉบับ
- **ริงโทนนำ 3.4 วิ ก่อนเสียงพากย์** (บทเขียนไว้ "ถ้าใส่ริงโทน/ช่วงหายใจตอนตัดต่อ ให้บวกเวลาตามจริง"): เสียงพากย์ทั้งก้อนเลื่อน +3.4 วิ ไม่ตัด/ไม่ retime ภายใน (`edit-long/voice-pre3.4.wav` = long.mp3 + adelay 3400 ms, float)
- chapters ใหม่ (เวลาบนวิดีโอ): `0:00 ริงโทนที่ทั้งโลกจำได้ · 0:35 จากโรงงานกระดาษ สู่มือถือเบอร์ 1 · 2:11 สายเรียกเข้าสายที่ 1: iPhone · 3:08 สายที่ 2 และจดหมาย "แท่นที่ไฟไหม้" · 4:35 ขายให้ Microsoft · 5:32 สายสุดท้าย: Nokia วันนี้`
- การ์ดท้าย 4 วิหลังเสียงจบ (เพลงเฟดออก)

## MV — motion lint (`tools/motion_lint_long.mjs`)
| รหัส | ผล | หมายเหตุ |
|---|---|---|
| V1 easing | PASS | sine.inOut / power2.* / none เท่านั้น |
| V2 กล้อง | PASS | ทุกช็อตเฉลี่ย ≤7.1%/10 วิ ยอด ≤10.1% · ไม่มีหมุน |
| V3 ทรานซิชัน | PASS | dip 5 ครั้ง = จุดเปลี่ยนบท 2-6 เท่านั้น · dissolve 0.5 วิ · นอกนั้น cut |
| V4 เคลื่อนพร้อมกัน | PASS | สูงสุด 2 กลุ่ม |
| V5 ช็อตนิ่ง | PASS | ช็อตนิ่งตั้งใจ 30+ จาก 82 (`data-hold`) |
| V6 ข้อความเลื่อน | PASS | ข้อความเข้าด้วย opacity/เบลอเท่านั้น |
| V7 sub-composition | PASS | ไม่มี `data-composition-src` |

**วิธีรัน (ต่างจากปกติ):** ตัวตรวจกับ `index.html` ทั้งคลิป (82 ช็อต × 12,500 เฟรม) ล้มด้วย `Execution context was destroyed` (ข้อมูลตัวอย่างส่งกลับจาก Chromium ไม่ไหว — ไม่ใช่ error ของหน้า: ตรวจแยกแล้วหน้าโหลด/seek ครบ 12,500 เฟรมใน 0.3 วิ ไม่มี pageerror) → `build.py` สร้าง `video-long/lint/part1-4.html` = ช็อตที่ทับช่วง 0-112 / 100-216 / 204-320 / 308-417 วิ (ช่วงซ้อนกัน 12 วิ ครอบรอยต่อ) + tween ที่อ้าง element ในช่วงนั้น เวลาเดิม · **ทั้ง 4 ส่วน PASS ทุกข้อ** (รัน `NODE_PATH=$(npm root -g) node tools/motion_lint_long.mjs video-long/lint/partN.html`)
- `npx hyperframes lint`: 0 error · warning: nested_structure 82 (ตั้งใจ — สูตรห้าม sub-composition), ไฟล์ใหญ่/ไทม์ไลน์หนาแน่น, duplicate_media 2 (ภาพเดียวกันใช้ซ้ำแบบ callback)

## M — เสียง (`tools/audio_gate_long.py edit-long/mix --final renders/nokia-long-th.mp4`)
| รหัส | ผล | ค่า |
|---|---|---|
| M0 | **WAIT** | `edit-long/mix/preview-30s.m4a` (sha256 `ca0ca4bc…`) ทำแล้ว ยังไม่มีผู้ใช้อนุมัติ — ห้องวางแผนสั่งทำต่อไม่ต้องรอ |
| M1 | PASS | FLAC ต้นฉบับ Jamendo 918 kbps สเปกตรัมถึง 21.6 kHz ยอดแบน 0 |
| M2 | PASS | SDR p1 104.8 dB · slew p99.9 6.6 / max 21.7 dB/วิ · pumping 0 |
| M3 | PASS | มิกซ์ = stems × gain คงที่ SDR 85.3 dB (ไม่มี limiter) |
| M4 | PASS | TP หลังถอด AAC -1.64 dBTP · overs 0 · 335 kbps · -15.0 LUFS |
| M5 | **FAIL (โครงสร้าง)** | speech−music ขณะพูด 12.5 dB (≥12 ผ่าน) แต่ duck depth -0.4 dB: เสียง ElevenLabs มีช่องหยุดระหว่างบรรทัด 93 ช่อง ≤0.7 วิ (ยาวกว่า 0.7 วิ มีแค่ต้น/ท้ายคลิป) → hold 0.7 วิของสเปกไม่ปล่อยเพลงขึ้นเลย เพลงจึงอยู่ระดับ duck (-7 dB) คงที่ทั้งคลิป ไม่มี pumping · แก้ได้ด้วยการลด hold (ขัดสเปก A4 และเสี่ยง pumping) หรือให้เสียงพากย์มีช่วงหายใจ — ขอห้องวางแผนตัดสิน |

## Q / qa-long
| รหัส | ผล | หมายเหตุ |
|---|---|---|
| 0.1/A1 | PASS | v 416.967 / a 416.949 วิ ต่างกัน 0.018 วิ · = เสียงพากย์ 409.548 + นำ 3.4 + ท้าย 4.0 |
| A2-A4 | N/A | ไม่มี seg/concat (เรนเดอร์ composition เดียว) · เวลาช็อตจาก words-long.json ผ่าน `build/plan.json` |
| A5 | PASS | 30 fps คงที่ 1920x1080 |
| B1 | PASS (ตั้งใจ) | ดำ ≥0.1 วิ 6 จุด = dip เปลี่ยนบท 5 จุด (35.97, 131.73, 188.97, 275.93, 332.47) + 207.8 (การ์ดคำพูดพื้นเข้มกำลังเฟดเข้า 0.1 วิ) |
| B2/B7 | PASS ตามสูตร v2 | ภาพค้าง >1.5 วิ 53 ช่วง (สูงสุด 4.2 วิ) = ช็อตนิ่งตั้งใจ (กราฟ/ภาพที่ต้องอ่าน, B3 ของ formula) · ไม่มีฟุตเทจเคลื่อนไหว (ไม่มีคลิปยืมตามคำสั่ง) |
| B3 | WARN | contact_sheet: พื้นเรียบ/แผนภาพรวม 32% (เกณฑ์ short 25%) — กราฟ/เส้นเวลาบนพื้นกระดาษ + จอ 3310 motif ตามสูตร B6 ช่วงยาวสุด 260-276 วิ (กราฟ Windows Phone 3% ต่อด้วยกราฟส่วนแบ่ง 2006-2012) |
| B4 | PASS | ไม่มีขอบดำ (ภาพแนวตั้งใช้ contain บนสีขอบภาพจริงหรือครอป) |
| B5 | PASS | ไม่มีลายน้ำ/แถบข่าว · โลโก้แบรนด์ในภาพจริง (Nokia, Microsoft อาคาร) ตามข้อยกเว้นคลิปธุรกิจ |
| B6 | PASS | ภาพขุ่น/เบลอ: ไม่มี |
| B8 | PASS | contact sheet ทุก 0.25 วิ 42 แผ่น `renders/frames-long/` เปิดดูครบทุกแผ่น (รอบแรก 42 แผ่น + รอบแก้ แผ่น 20, 28) — ที่แก้: ชื่อบท 4 ทับคำ NOKIA บนจอเวที (ย้ายลงล่างซ้าย), ชื่อบท 5 ซ้อนป้ายวันที่ (ตัดป้าย), ป้ายบนพื้นสว่างอ่านยาก (เปลี่ยนเป็นตัวเข้ม), ป้าย/ตัวเลขบนพื้นเทาอ่อน, ลำดับแท่ง $7.6B/$7.2B ให้ตรงคำพูด, ป้าย Samsung ทับ 19.1% |
| C1 | PASS | -15.0 LUFS, TP -1.64 dBTP (หลังถอด AAC) |
| C2 | PASS (ตั้งใจ) | เงียบ >1.2 วิ เฉพาะการ์ดท้าย 412.9-417 (เพลงเฟดออก) |
| C3 | PASS | เสียงพากย์ = long.mp3 เลื่อน 3.4 วิทั้งก้อน (ไม่ retime) |
| C4 | PASS | ไม่มีรอยต่อเสียงพูด · ไม่มีเสียงฟุตเทจ |
| C5 | PASS | speech−music 12.5 dB · sfx = ริงโทน 2 ครั้ง (0:00 ก่อนพูด, 6:32 แผ่วใต้เสียง -17 dB) |
| C6 | **ไม่ได้ฟัง** | เครื่องนี้ฟังเสียงไม่ได้ — ริงโทนสังเคราะห์ตรวจด้วยสเปกตรัม (ยอดความถี่ตรงโน้ต 13 ตัว) เท่านั้น ต้องมีคนฟัง 0:00-0:07 และ 6:31-6:38 |
| C7/C11 | รายงาน | ช่องหยุดเป็นของเสียง ElevenLabs เดิม ไม่แตะ |
| C8-C10 | ตาม M2/M5 | crossfade เพลง 2 วิที่เปลี่ยนบท 4 (188.5 วิ), fade-in 1.5 วิหลังริงโทน, fade-out 3 วิท้าย |
| D1 | PASS | ซับต่อเนื่องทุกบรรทัด (149 วลี) จนจบ |
| D2 | PASS | ข้อความ = `display` ทุกบรรทัด (สร้างอัตโนมัติ) |
| D3 | PASS | ซับแถบล่าง (bottom 92 px, title-safe) · ป้ายชื่อ/ป้ายมุมอยู่สูงกว่า (bottom ≥236 px) ไม่ชน (ดูจาก contact sheet) |
| D4/D6 | PASS | ตัวเลขบนจอทุกตัวจาก research.md (F07-F10, F12, F14, F27, F32, F34/35, F39, F41, F44, F46, A-3) — ไม่มีปี 1989/1990 ในเส้นเวลา (research ไม่มี), "6 ปี 8 เดือน" = 9 ม.ค. 2007 → 3 ก.ย. 2013, Windows Phone "~3%" + หมายเหตุ Q3 2013 3.6% |
| D5 | PASS | Noto Sans Thai 400/700 (ซับ/เนื้อ) + Prompt 700 (หัวข้อ) จาก assets/fonts ไม่ fallback |
| D7 | PASS | เวลาซับ = เวลาตัวอักษรใน words-long.json (+3.4) offset 0 โดยโครงสร้าง |
| E1 | PASS | สุ่ม 10 บรรทัด (seed 20261205: s1-01, s1-02, s3-06, s3-07, s4-01, s4-09, s5-01, s5-02, s5-08, s6-08) เปิดเฟรมกลางบรรทัด ภาพตรงคำทุกจุด |
| E2 | PASS | ภาพซ้ำเฉพาะ callback ตั้งใจ (img56 โรงงานกระดาษ, img03 3310 เปิด/ปิด, img52 HQ, img16/img27/img37/img29/img35/img68/img69 ในช่วงสรุป) |
| E3 | PASS | กราฟ/ตัวนับครบไม่ว่าง |
| F1 | PASS | H.264 High yuv420p, AAC 48k stereo, faststart |
| F2 | PASS (ตาเปล่า) | 1280x720 ≤2 MB, ดูที่ 214x120: 3310 + "เคยครองโลก" / หน้า Elop + Nokia→Microsoft + "ขายทั้งแผนก" อ่านออก · `cover_check.py` ใช้ไม่ได้ (ต้องมี look.json ของ short) |
| F3 | ผู้กำกับ | upload.md อยู่ในความดูแลห้องวางแผน — ต้องเพิ่มเครดิตเพลง "Dream keeper (dreamy version)" zero-project CC BY 3.0 + chapters ใหม่ (+3.4 วิ) |
| F4 | ตามคำสั่ง | commit mp4 + srt ตามคำสั่งงานนี้ (ขัด F4 เดิม) · ไม่ commit เพลง FLAC/เสียง/วิดีโอกลาง |
