# ห้องตรวจอิสระ — dev long-v2

ตรวจ branch `claude/dev-long-v2` (diff กับ `origin/claude/stoic-cray-6z2ajs`, 71 ไฟล์ +3,938 บรรทัด) · 2026-12-02 · รันเองทุกอย่าง ไม่ใช้ผลจากรายงานของห้อง dev
สคริปต์ทดสอบของห้องตรวจ: `docs/review-assets/review-long-v2/` (ไม่ได้แก้โค้ดของห้อง dev)

## คำตัดสิน: **ยังรวมไม่ได้** — รวมได้เมื่อแก้ 🔴 R1 (1 ข้อ แก้ไม่กี่บรรทัด) · 🟡 ควรแก้ก่อนใช้กับคลิปยาวจริง

ส่วนที่ยืนยันได้ว่าถูก: ตัวเลข A ทำซ้ำได้ตรงทุกตัว, จำลองห่วงโซ่ Kodak ตรงโค้ดจริง, ด่าน M จับห่วงโซ่แย่ได้และไม่ FAIL ห่วงโซ่สะอาด, ตัวเลขบท C ถูก, แยกน้ำเสียงคลิปยาวออกจาก Short ชัด, ไม่มีความลับในไฟล์, เทสต์เดิมไม่ถอย
ปัญหาหลัก: `mix_long.py` **ทำเพลงกระโดดเองที่รอยต่อเพลง** เมื่อมีมากกว่า 1 cue (คลิปยาวทุกคลิปมีหลายเพลง; Kodak มี 8) — ห้อง dev ทดสอบแค่ cue เดียว

---

## 🔴 ต้องแก้ก่อนรวม

### R1 `tools/longaudio.py mix()`: หลาย cue → ระดับเพลงกระโดดที่รอยต่อ + `gain_db` ไม่มีผล
- โค้ด: หลัง `place_music()` รวมทุก cue เป็น `bed` แล้ว `bed[a:b] *= 10**(g/20)` ต่อ cue → gain ของ cue ถัดไปคูณ "หาง" ของ cue ก่อนหน้าด้วย (ช่วงครอสเฟดซ้อนกัน) และเปลี่ยนแบบขั้นบันไดที่ `start`/`end`
- ทดสอบ (`review-assets/review-long-v2/A/two-cues.json`): cue 1 `j.flac` 0-32 วิ, cue 2 เพลงเดียวกันเบาลง 15 dB 30-60 วิ (ครอสเฟด 2 วิ), `gain_db: -6`
  ```
  cd tools && python3 mix_long.py voice-tl.wav two-cues.json two
  → cue_gain_db [-10.53, 9.3]
  stem-music RMS 10 ms ก่อน/หลัง 30.0 วิ: -38.6 → -12.1 dB (กระโดด 26 dB, ตัวอย่างกระโดด 0.0069 เทียบปกติ 0.0012)
                       ก่อน/หลัง 32.0 วิ: -48.0 → -25.9 dB
  python3 tools/audio_gate_long.py two → M2 FAIL slew_max 537.8 dB/วิ ที่ 29.98, 29.99, 32.0 วิ · SDR<30 14 หน้าต่าง
  ```
  = ห่วงโซ่ใหม่ **ไม่ผ่านด่านของตัวเอง** และได้ยินเป็นเพลงกระโดด/คลิกที่จุดเปลี่ยนเพลง (สิ่งที่ผู้ใช้ติอยู่แล้ว)
- `gain_db`: ใส่ใน `place_music` ก่อนวัด LUFS แล้ว normalize ทับ → ถูกหักล้างหมด (cue 2 ใส่ -6 ได้ +9.3 ≈ ค่าที่ไม่ใส่ +6) แต่สเปก A3 บอก "ต่อ cue ปรับได้ด้วย gain_db"
- แก้: วัด LUFS/ตั้ง gain **ต่อ cue ก่อนรวม** (ต่อ `x` ใน `place_music`) แล้วบวก `gain_db` หลัง normalize; เพิ่มเทสต์ 2 cue ครอสเฟดความดังต่างกันใน `tests/test_longaudio.py` ที่ต้อง PASS ด่าน M2

---

## 🟡 ควรแก้

### Y1 motion lint หลบได้: tween ที่ไม่ได้อยู่บน `.cam` ไม่ถูกวัดความเร็ว
- `motion_lint_long.mjs` V2 สุ่มค่าเฉพาะ `.cam[id]` (scale/x/y) — ซูม `<img>` ข้างในตรงๆ ไม่ถูกนับ
- ทดสอบ `review-assets/review-long-v2/B/escape-cam` (แม่แบบ + `tl.fromTo("#s6cam img", {scale:1,rotation:0}, {scale:1.4, rotation:3, duration:1.5, ease:"power2.inOut"}, 32.5)` = ซูม 40% + หมุน 3° ใน 1.5 วิ ≈ 270%/10 วิ):
  `NODE_PATH=$(npm root -g) node tools/motion_lint_long.mjs .../escape-cam` → **V1-V5 PASS ทั้งหมด**
- สไลด์ข้อความ `x:400→0` 0.35 วิ power2.out (ข้อที่ B6 ห้าม "สไลด์จากขวา") ก็ผ่าน V1 (ease อนุญาต) — จับได้แค่เพราะบังเอิญทับป้ายล่าง (V4)
- แก้: V2 สุ่ม transform (scale/x/y/rotation) ของ **ทุก target ที่มี tween** ไม่ใช่แค่ `.cam`; ข้อความเลื่อน >~40 px ให้ FAIL/WARN; rotation ≠0 บนภาพให้ FAIL

### Y2 lint ไม่โหลด sub-composition — และแม่แบบแถม block ที่ผิดกติกามาด้วย
- lint เปิด `index.html` แบบ `file://` ไม่มี runtime HyperFrames → `data-composition-src` ไม่ถูกโหลด/ตรวจ
- `templates/doc-long-v2/compositions/lt-kicker-name.html` ใช้ `back.out(2)`, `back.out(1.5)`, `power4.out`; `components/count-up.html` ใช้ `power3.out` + pulse scale 1.07 (B8 ห้ามทั้งหมด) และ `CLAUDE.md` ของแม่แบบบอก editor ให้ "ค้น registry ก่อนทำเอง"
- ทดสอบ `review-assets/review-long-v2/B/escape-subcomp` (แม่แบบ + `<div data-composition-src="compositions/lt-kicker-name.html">`) → **lint ผ่าน**
- แก้: lint FAIL เมื่อเจอ `data-composition-src` ที่ไม่ได้ตรวจ (หรือโหลดแล้วตรวจ timeline ของมัน) และแก้ ease ใน 2 block นี้ หรือเอาออกจากแม่แบบ (index ใช้ `DK.lowerThird`/`DK.countUp` อยู่แล้ว)

### Y3 M4 กับ `--final <mp4>` อ่าน bitrate ของ**วิดีโอ**
- `probe()` เอา stream แรกที่มี codec = h264: `LA.probe("B/motion-after.mp4")` → `{'codec': 'h264', 'kbps': 578}` → เสียง 128k ใน mp4 จะผ่านข้อ ≥256 kbps ถ้าวิดีโอ >250k (บรรทัด `pr = LA.probe(fa) if not fa.endswith(".mp4") else LA.probe(fa)` สองทางเหมือนกัน)
- เกณฑ์ในโค้ด `kbps >= 250` ไม่ตรงสเปก "≥256" (เล็กน้อย)
- แก้: `ffprobe -select_streams a:0`

### Y4 เทสต์ใหม่ล้มในเครื่องสะอาด (dependency ไม่ได้ประกาศ)
- `python3 -m pytest -q --ignore=tests/browser` (container นี้ ยังไม่ติดตั้ง scipy/soundfile) → **7 failed, 180 passed, 2 skipped** — ทั้ง 7 คือ `tests/test_longaudio.py` `ModuleNotFoundError` (scipy, soundfile)
- หลัง `pip install scipy soundfile`: 14 เทสต์ใหม่ → 14 passed (4.6 วิ) · เทสต์เดิม 173 ผ่านทั้งหมด = **ไม่ถอย**
- REPORT เขียน "187 passed" — จริงเฉพาะเครื่องที่ติดตั้งไว้แล้ว; repo ไม่มี requirements/คำสั่งติดตั้ง
- แก้: เพิ่ม `requirements.txt` (หรือบรรทัดติดตั้งใน formula/tools docstring) และ `pytest.importorskip("scipy")` หรือให้ fail พร้อมข้อความชัด

### Y5 M1 ไม่จับมาสเตอร์ที่ยอดแตกจากต้นทาง + ตัวอย่าง 30 วิ เป็น AAC 192k
- เพลงทดสอบ FLAC ผ่าน M1 ทั้งที่ `flat_tops_90s 5,881`, `decoded_overs_90s 3,386` (ประเภทเดียวกับ m6 ของ Kodak ที่ 7,508 จุด) — ถ้า "แตก" ที่ผู้ใช้ได้ยินมาจากต้นทางบางส่วน ด่านนี้ไม่เห็น (ห้อง dev ยอมรับไว้ในข้อ 4 ของ "ยังไม่แน่ใจ")
- spectrogram ของ `music-in-mix-30s-before/after` (ห้องตรวจสร้างด้วย `showspectrumpic`): ทั้งคู่ถูก AAC 192k ตัดที่ ~17.6 kHz → ความต่าง M1 (128k ตัด 16.7 kHz) แทบมองไม่เห็นในไฟล์ที่ให้ผู้ใช้ฟัง; 10 วิแรก (เพลงล้วน) ระดับ 50 ms std 2.6/2.6 dB, |Δ| p95 7.25/7.15 dB เกือบเท่ากัน (leveler ของ Kodak ไม่ทำงานช่วงไม่พูด) → ความต่างอยู่ช่วงพูดทับซึ่งเสียงพูดกลบบางส่วน — **ผู้ใช้อาจฟัง before/after แล้วไม่ต่าง** ไม่ได้แปลว่าวิเคราะห์ผิด
- แก้: M1 WARN เมื่อ flat-tops ต่อนาทีสูง (เช่น >500/นาที) ให้หาเพลงอื่น; `preview()` เข้ารหัส 320k เท่ากับไฟล์จริง

### Y6 เกณฑ์ `script_style_long.py` style_distance ≤0.40 ตีตกบทของผู้ใช้เอง
- ทำซ้ำตาราง C/script-test (ตัวเลขตรงทุกช่อง) — แต่ฉบับผู้ใช้ P1 วัดเทียบโปรไฟล์ได้ **0.405 (> 0.40 = ไม่ผ่าน)**, P2 0.357; ส่วนรอบ 2 ของ agent ได้ 0.264/0.316 = "ใกล้โปรไฟล์กว่าผู้ใช้เอง" → ตัววัดให้รางวัลการเลียนค่าเฉลี่ย ไม่ใช่ความเป็นธรรมชาติ
- โปรไฟล์ fit จาก Kodak ทั้งเรื่อง (`USER_PROFILE` = ค่าจาก `subs.srt` ตรงทุกตัว) แล้วทดสอบบนช่วงใน Kodak เอง (in-sample) — ห้อง dev ยอมรับไว้ข้อ 6
- แก้: ใช้เป็น "รายงาน" ไม่ใช่ด่าน จนกว่าจะเทียบกับตอนที่ 2 ที่ผู้ใช้อัด; ถ้าจะเป็นด่านให้ตั้ง ≤0.45 และดูรายการ `far` เป็นหลัก

### Y7 อ้างอิงไฟล์ที่ไม่มีบน branch: `docs/qa-long.md`
- formula หมวด Q และบรรทัดใหม่ใน `.claude/agents/reviewer.md` ("ตรวจตาม formula-long-v2 หมวด Q") พึ่ง `docs/qa-long.md` ซึ่งไม่มีทั้งบน branch นี้และฐาน stoic-cray (อยู่ `claude/content-strategy`) → ถ้ารวมก่อน reviewer จะหาไฟล์ไม่เจอ
- แก้: ห้องวางแผนกำหนดลำดับรวม (content-strategy ก่อน) หรือคัดลอก qa-long.md มาไว้

### Y8 ลิขสิทธิ์/สัญญาอนุญาตของไฟล์ตัวอย่างใน repo สาธารณะ
- เพลง "Upbeat Corporate" (Soundrider/Dope, CC BY 3.0) ถูก commit อยู่ใน `music-in-mix-30s-*.m4a` และเสียงใน `B/motion-*.mp4` — CC BY ต้องให้เครดิตกับไฟล์ แต่ไม่มีไฟล์ CREDITS/README ข้างไฟล์ (ชื่อเพลงอยู่ใน REPORT บรรทัดเดียว)
- ภาพ Pixabay 4 ภาพ commit ซ้ำ 2 ที่ (`templates/doc-long-v2/assets/stills/` และ `B/before-kodak-style/assets/stills/`) เป็นไฟล์เดี่ยวใน repo สาธารณะ — สัญญา Pixabay ห้ามแจกจ่ายเนื้อหาแบบ standalone; ไม่มีแหล่งที่มา/ID ของภาพ
- ฟอนต์ IBM Plex Sans Thai / Prompt: OFL 1.1 มีไฟล์ LICENSE ✅ · gsap vendor ✅ (ไม่โหลดจากเน็ต)
- ไม่มีโลโก้สโมสร/ลีก/ภาพถ่ายทอดสด ✅ (ภาพกล้อง Brownie มีชื่อ Kodak บนตัวสินค้า = ภาพสินค้า ไม่ขัด CLAUDE.md)
- แก้: เพิ่ม `CREDITS.md` ใน review-assets/dev-long-v2 (ชื่อเพลง ศิลปิน ลิงก์ Jamendo CC BY 3.0, ID ภาพ Pixabay) และให้แม่แบบใช้ภาพผ่าน `.gitignore` + ไฟล์รายการให้ footage agent โหลด (หรืออย่างน้อยเก็บชุดเดียว)

### Y9 ขั้นที่ให้ผู้ใช้ทำเพิ่ม (ตัดสินโดยห้องวางแผน/ผู้ใช้)
- S0 (ผู้ใช้อนุมัติบทก่อนอัด) และ M0 (ผู้ใช้ฟังตัวอย่าง 30 วิ ก่อนเรนเดอร์ — `audio_gate_long.py --pre-render` คืนค่า 2 "รอ" จนกว่าจะมี approvals.json) เพิ่มจุดรอผู้ใช้ 2 จุด ซึ่ง CLAUDE.md บอก "ผู้ใช้สั่งหัวข้อแล้วรอรับ MP4 ทีมทำทุกอย่างที่เหลือ" — สมเหตุสมผลเพราะผู้ใช้อัดเสียงเองแล้ว แต่ formula ยัง "ร่างรออนุมัติ" → ต้องให้ผู้ใช้ยืนยันว่ารับ 2 จุดนี้ก่อนเปลี่ยนเป็นสูตรถาวร

---

## ⚪ เล็กน้อย

- Z1 ประสิทธิภาพ `longaudio.align()`: `np.convolve(..., np.ones(4*48000), "valid")` แบบตรง O(n·192,000) — วัด: เสียง 15 วิ ใช้ 8.1 วิ → คลิป 12.5 นาที ประมาณ 9-10 นาทีต่อการรันด่าน 1 ครั้ง (ใช้ได้แต่ช้า; ตอนรันพร้อมงานอื่น 60 วิ ใช้ >8 นาที) · สูตร cumsum ให้ผลเท่ากัน: `review-assets/review-long-v2/A/fast_run.py` ทำให้ด่าน 60 วิ เหลือ 3.8 วิ และได้ตัวเลขตรงกับ REPORT ทุกตัว
- Z2 ห่วงโซ่จำลอง Kodak เทียบ `assemble.py` จริง (บรรทัด 683-843 + 905-1047): `BED_LUFS -20`, sidechain `threshold=0.04:ratio=3:attack=60:release=350:knee=4:makeup=1` + `atrim=start=0.15`, กด 0.22 ทีละ 1.2 วิ เกลี่ย 150 ms, leveler 50 ms 14 รอบ ยก ≤24 กด ≤-20 พื้น -33/-34, noise-IR 1.2 วิ seed 37, `alimiter=limit=0.79:attack=5:release=60:level=disabled:latency=1`, AAC 320k — **ตรงทุกค่า** · ที่ไม่ได้จำลอง: ดรอปกุญแจ 0.06×0.45 วิ, ครอสเฟดหลายเพลง, sfx, `dips` → ของจริงแย่กว่าจำลอง (จำลองฝั่งอนุรักษ์ ไม่ทำให้ข้อสรุปผิด)
- Z3 เฟรมจาก `motion-after.mp4` (ทุก 0.25 วิ รอบทรานซิชัน 7.0/13.5/20.5/27.9/31.2) ไม่มีภาพสั่น/กระตุก/ข้อความเด้ง · frame-diff ทั้งไฟล์: spike เฉพาะคัต 13.5 วิ และต้น dip 27.97 วิ (before: 5 spike รวม whip 20.5 วิ diff 206) — แต่ 20.5-21.1 วิ dissolve ทำให้หัวข้อ "Kodak ใน 4 วันสำคัญ" ซ้อนทับ "37 ปี" (ข้อความทับข้อความ) และ 13.5-14.25 วิ หน่วย "ปี" ขึ้นก่อนตัวเลข (ตัวเลข opacity 0) → ควรให้ข้อความช็อตเก่าออกก่อน dissolve และให้หน่วยขึ้นพร้อมตัวเลข
- Z4 แม่แบบใช้ `.shade` linear-gradient ใต้ป้ายล่าง แต่ formula เขียน "ห้าม glow/gradient บนกราฟิก" — เขียนให้ชัดว่าเงาไล่บนภาพได้
- Z5 regex ใน `script_style_long.py`: `นะ(?!ครับ)` นับ "ชนะ" (ช่องฟุตบอลใช้บ่อย), `กลับ` นับ "กลับมา", `เขา` นับ "ภูเขา", `มัน` นับ "มันฝรั่ง"
- Z6 บรรทัดใหม่ใน `.claude/agents/{editor,reviewer,voice}.md` เขียน "คลิปยาว 16:9" ไม่ระบุช่อง แต่ formula-long-v2 เป็นของช่อง knowledge → คลิปยาวช่อง football จะถูกดึงมาใช้ด้วย (make-clip ระบุ "ช่อง knowledge" ถูกแล้ว)
- Z7 C10 ห้ามตัวดึง "รอดูตอนท้าย" แต่ skill `yt-hook-scripter` แนะนำ cold-open payoff tease → เขียนใน formula ว่าคลิปยาวช่องนี้ C10 ชนะ
- Z8 พรอมพ์เกลาเขียน "ผู้ชายไทย ~28" (อายุผู้ใช้) ใน repo สาธารณะ — แนะนำ "ผู้ชายไทยวัยทำงาน"
- Z9 M3 ปล่อย limiter ที่กด 0.3 dB ผ่าน (SDR 57.8) — ยอมรับได้ (ไม่ได้ยิน) แต่ข้อความ "ไม่มี limiter" ในสเปกควรเป็น "ไม่มี limiter ที่กดเกิน ~0.5 dB"
- Z10 สเปก A5 "ดรอปตั้งใจอยู่ใน fade zone ที่ประกาศ" แต่ `mix_long.py` ประกาศ fade zone ได้แค่จาก fade_in/out ของ cue — ดรอปกลางเพลง (ทดสอบ quietdrop -12 dB ramp 50 ms) FAIL M2 ถูกต้อง แต่ไม่มีทางทำดรอปตั้งใจที่ผ่าน
- Z11 ไบนารีที่ commit ~10 MB (mp4 2 ไฟล์ 8.4 MB, m4a 1.5 MB, ภาพ/ฟอนต์ซ้ำ 2 ชุด ~1.2 MB) — สมเหตุสมผลสำหรับหลักฐาน แต่ชุดซ้ำลดได้

---

## หลักฐานที่รันเอง

### A. เพลง (เพลงทดสอบเดียวกับห้อง dev: Jamendo 1670486 FLAC โหลดเองได้ · เสียงพูด `projects/2026-11-17-knowledge-nature/video/assets/vo-th.mp3` วางที่ 18 วิ)
```
python3 docs/review-assets/dev-long-v2/kodak_chain_repro.py j.flac vo-th.mp3 kodak128 --mp3k 128   (และ 320)
python3 tools/audio_gate_long.py kodak128 / kodak320
python3 tools/mix_long.py voice-tl.wav cues.json new ; python3 tools/audio_gate_long.py new --pre-render
```
(รันผ่าน `review-assets/review-long-v2/A/fast_run.py` เพื่อความเร็ว — แทนแค่ `align()` ด้วยสูตรเดียวกัน; ตรวจแล้วตัวเลขตรงกับรันตรง)

| ด่าน | Kodak 128k | Kodak 320k | ใหม่ (`mix_long.py`, 1 cue) |
|---|---|---|---|
| M1 | FAIL mp3 128, ตัด 16,717 Hz | PASS 20,133 Hz | PASS FLAC 21,316 Hz |
| M2 | FAIL slew p99.9 792.7 / max 1,438, pump 93/นาที, SDR<30 57 หน้าต่าง | FAIL 778.6 / 1,300, pump 94 | PASS 18.7 / 26.9, pump 0, SDR p1 62.2 |
| M3 | FAIL SDR 26.4, กด 3.66 dB | FAIL 26.4, 3.65 | PASS 69.0, 0 |
| M4 | PASS TP -1.91, overs 0 | PASS -1.92 | PASS -1.77, 337 kbps, -15.52 LUFS |
| M5 | FAIL duck 11.8 | FAIL 11.9 | PASS 7.3, พูด−เพลง 12.8 |
| M0 | — | — | WAIT |
ทีละขั้น K1-K5 (เทียบขั้นก่อน) ตรงกับ `A/kodak-chain-mp3-128k-stages.json` ทุกค่า (pump ต่าง ±1 จากการปัด) · leveler ยก +20.5 dB, limiter 13,335 ตัวอย่าง ตรง REPORT

ตัวอย่างค้าน (`review-assets/review-long-v2/A/counterexamples.py`, ผล `counterexamples-result.txt`) เริ่มจากมิกซ์ใหม่ที่ผ่าน แล้วทำให้แย่ทีละอย่าง:
| กรณี | ผล | ตัวเลข |
|---|---|---|
| baseline (ไม่แก้) | PASS ทุกข้อ | — |
| limiter กด 0.3 dB บนมิกซ์ | PASS | M3 SDR 57.8 (ยอมรับได้) |
| limiter กด 1 dB | **M3 FAIL** | SDR 45.2 |
| limiter กด 3 dB | **M3 FAIL** | SDR 23.4 |
| duck เร็ว sidechaincompress ratio 2 att 20/rel 150 | **M2 FAIL** | slew p99.9 407, pump 102/นาที |
| soft clip (tanh) บนเพลง | **M2 FAIL** | SDR<30 549 หน้าต่าง |
| ดรอป -12 dB ใน 50 ms กลางเพลง | **M2 FAIL** | slew max 333 |
| 2 cue ครอสเฟด (ผลจาก `mix_long.py` เอง) | **M2 FAIL** | ดู R1 |
→ เกณฑ์ไม่หลวม (ห่วงโซ่แย่ทุกแบบ FAIL) และไม่เข้มเกิน (มิกซ์สะอาด + limiter แตะยอด 0.3 dB ผ่าน) — ปัญหาอยู่ที่ตัวมิกซ์หลาย cue ไม่ใช่ด่าน

### B. Motion
```
NODE_PATH=$(npm root -g) node tools/motion_lint_long.mjs docs/review-assets/dev-long-v2/B/before-kodak-style → V1-V4 FAIL, V5 WARN
NODE_PATH=$(npm root -g) node tools/motion_lint_long.mjs templates/doc-long-v2 → V1-V5 PASS (กล้อง s1 7.3%/10.3%, s3 4.8%/7.5%, s6 8.0%/11.2%)
cd templates/doc-long-v2 && npx --yes hyperframes@0.10.8 check → Check passed, 0 error (warning film_silent อย่างเดียว)
grep URL ใน html/js ของแม่แบบ → ไม่มี (ไม่พึ่งเน็ตตอนเรนเดอร์; `registry` ใน hyperframes.json ใช้แค่ตอน `add`)
```
ตัวอย่าง "ก่อน" สร้างใหม่ใน HyperFrames ตามโค้ด Kodak (ไม่ใช่ไฟล์ Kodak จริง) — ห้อง dev ระบุไว้แล้ว

### C. บท (ไฟล์จริงจาก `origin/claude/ep-2026-11-29-kodak-long`)
| | ห้อง dev | ห้องตรวจวัดเอง |
|---|---|---|
| "ครับ" ต่อ 1,000 ตัวอักษร ร่าง / ผู้ใช้ | 0.12 / 4.64 | `script-record.md` 0.12 (`script.md` 0.11) / `subs.srt` **4.64** ✅ |
| นะครับ / นะห้วน (ผู้ใช้) | 1.66 / 0.22 | 1.66 / 0.22 ✅ · ร่าง นะห้วน 1.10 (dev 1.05) |
| เนี่ย, ซะงั้น…, กลับ, ก็คือ, โดย (ผู้ใช้) | 1.55, 0.55, 1.77, 1.10, 0.77 | 1.55, 0.55, 1.77, 1.11, 0.77 ✅ |
| จำนวนตัวอักษร | 8,574 / 9,050 | script-record 8,158, script.md 9,138 / subs.srt 9,048 (นับต่างวิธี ไม่กระทบอัตรา) |
| บรรทัดคงคำ ≥80% | 136/167 | 139/167 (จับคู่ตัวอักษรทั้งเรื่องด้วย difflib — คนละวิธี ใกล้เคียง) |
| ตาราง script-test P1/P2 (ระยะสไตล์, 3-gram, ครับ) | — | ตรงทุกช่อง |
- `voice/diff.md` ของ Kodak ยืนยันว่าผู้ใช้ตัด teaser บท 1, บท 12, คำถามชวนเมนต์ และใช้ motif "กุญแจแห่งความผิดพลาด" ✅
- แยก Short/Long: `formula-v3.8.md` (Short) ไม่ถูกแก้; บรรทัดใน make-clip ระบุ "คลิปยาว 16:9 (ช่อง knowledge)… น้ำเสียง ครับ/นะครับ ไม่ใช่ short" ชัด → ไม่ทำ Short เพี้ยน ✅ (ข้อสังเกต Z6, Z7)
- ไม่ขัด CLAUDE.md: C12 ข้อเท็จจริงจาก research.md ตรงกฎ yt-*, ไม่มีขั้นอัปโหลด ✅ (ดู Y9)

### ทั่วไป
- เทสต์: ดู Y4 (เดิม 173 ผ่าน ไม่ถอย; ใหม่ 14 ผ่านหลังติดตั้ง scipy/soundfile)
- ความลับ: `git grep` คำว่า api_key/secret/token/password ในไฟล์ที่เปลี่ยน → ไม่พบ ✅
- make-clip / agents: อ้าง `templates/doc-long-v2/`, `tools/motion_lint_long.mjs`, `tools/mix_long.py`, `tools/audio_gate_long.py`, `docs/formula-long-v2.md`, `tools/words.sh` → มีจริงทุกไฟล์ ยกเว้น `docs/qa-long.md` (Y7)

---

# รอบ 2 (ตรวจการแก้ของห้อง dev @ `ebdc244`: 4b6bca7, 49f0f24, ebdc244)

ตรวจใน worktree แยกของ `origin/claude/dev-long-v2` @ebdc244 · รันเองทุกข้อ ไม่ใช้ตัวเลขจาก REPORT · ผลดิบ: `docs/review-assets/review-long-v2/round2/`

## คำตัดสินรอบ 2: **รวมได้** ✅
🔴 R1 แก้แล้วและยืนยันด้วยตัวเลข · 🟡 Y1-Y8 แก้ครบ · ไม่มีอะไรถอย (เครื่องสะอาด `pip install -r requirements.txt` → **197 passed, 0 skipped, 0 failed**)
เหลือ 🟡 ใหม่ 1 ข้อ (ช่องโหว่ lint ที่แคบลงมาก ไม่บล็อก) และ ⚪ 4 ข้อ — แก้ภายหลังได้

## ผลทีละข้อ
| ข้อ | ผลรอบ 2 | หลักฐาน (รันเอง) |
|---|---|---|
| 🔴 R1 หลาย cue | ✅ แก้แล้ว | `two-cues.json` เดิม (cue 2 เบาลง 15 dB, `gain_db -6`, ครอสเฟด 30-32 วิ) → `cue_gain_db [-10.67, -1.63]` (= -10.67 + 15 − 6 ≈ -1.67 → **gain_db มีผลแล้ว**) · **M2 PASS** slew p99.9 18.8 / max 26.9, SDR<30 0 หน้าต่าง · ขั้นระดับ 50 ms ช่วง 28-34 วิ สูงสุด 13.4 dB = เท่าช่วงอื่นของเพลง (p99 13.8) ไม่มีกระโดด · ด่านใหม่รันกับมิกซ์**ที่มีบั๊กเดิม** ยัง FAIL (slew max 537 ที่ 29.98/32.0 วิ) = ด่านยังจับบั๊กนี้ได้ถ้ากลับมา · `drops` ที่ประกาศ (-12 dB ramp 0.15 วิ ที่ 10 วิ): stem ลดจริง -12.0 dB และ M2 PASS |
| A ทั้งชุดหลังแก้ | ✅ ไม่ถอย | Kodak 128k: M1/M2/M3/M5 FAIL · 320k: M2/M3/M5 FAIL (M1 = WARN มาสเตอร์ยอดแตก) · ห่วงโซ่ใหม่ PASS M2-M5, M0 WAIT · ตัวอย่างค้าน: limiter 0.3 dB PASS, 1 dB/3 dB → M3 FAIL (SDR 45.1/23.3), duck เร็ว/soft clip/ดรอปไม่ประกาศ → M2 FAIL — ตรงรอบ 1 ทุกค่า |
| Y1 lint วัดทุกภาพ | ✅ | `escape-cam` (ซูม img 40% + หมุน 3°) → **V2 FAIL** · ห่วงโซ่ "ก่อน" FAIL V1/V2/V3/V4/V6, แม่แบบ PASS ทุกข้อ |
| Y2 sub-composition | ✅ | `escape-subcomp` → **V7 FAIL** · block `lt-kicker-name`/`count-up` ถูกลบออกจากแม่แบบ |
| Y3 M4 อ่านเสียง | ✅ | mp4 วิดีโอ 2 Mbps + เสียง AAC 128k → `--final` **M4 FAIL kbps 133** (เดิมอ่านได้ 578 ของวิดีโอ) · เกณฑ์ ≥256 ตรงสเปก |
| Y4 requirements | ✅ | venv ใหม่ + `requirements.txt` → 197 passed (4:38) |
| Y5 M1 + คู่ฟัง | ✅ | เพลงทดสอบ → M1 **WARN** "ยอดแบน 3,921/นาที เปลี่ยนเพลง" (WARN ไม่ทำให้ด่านล้ม) · preview 320k · คู่ฟังใหม่ `listen/music-only-20s-*` ห้องตรวจวัดเอง (before เทียบ after ตัวอย่างต่อตัวอย่าง lag 0, ความดังเท่ากัน -20.03 LUFS ทั้งคู่): **gain แกว่ง 39.3 dB, ขยับ >40 dB/วิ 661 ครั้ง, สูงสุด 1,877 dB/วิ, SDR<30 ครบ 200/200 หน้าต่าง** (REPORT: 656 ครั้ง, 38.1 dB — ใกล้เคียง) → ความต่างวัดได้ชัดจริง ⚪ ไฟล์ "เพลงอย่างเดียว" ของ Kodak รวมการ duck ใต้เสียงพูดด้วย ซึ่งในมิกซ์จริงเสียงพูดกลบบางส่วน — ฟังเป็นตัวชี้ ไม่ใช่สิ่งที่ผู้ชมได้ยินตรงๆ |
| Y6 style = รายงาน | ✅ | docstring/formula "รายงาน ไม่ใช่ด่าน" · Z5 regex: "ชนะ", "กลับมา", "ภูเขา" ไม่ถูกนับแล้ว |
| Y7 qa-long.md | ✅ | คัดลอกมาจาก content-strategy ตรงทุกบรรทัด (+2 บรรทัดหัวไฟล์บอกที่มา) |
| Y8 ลิขสิทธิ์ | ✅ | `docs/review-assets/dev-long-v2/CREDITS.md` (เพลง CC BY 3.0 + ลิงก์, เสียงพูด, ภาพ Pixabay ID/ผู้ถ่าย) · ไม่มีภาพ Pixabay เดี่ยวใน tree แล้ว (เหลือ contact sheet 2 ไฟล์ = ภาพประกอบ) · `tools/fetch_pixabay_stills.py` อ่าน key จาก env/.env ไม่มี key ในไฟล์ |
| Y9 ขั้นรอผู้ใช้ | ⏳ ห้องวางแผน | formula ระบุ S0/M0 ชัด และสถานะ "ร่าง… ห้องวางแผนตัดสิน" → ยังต้องให้ผู้ใช้ยืนยันว่ารับ 2 จุดรอนี้ (ไม่บล็อกการรวม) |
| Z1 align ช้า | ✅ | ด่าน 60 วิ: 4.3 วิ (เดิม >8 นาทีตอนเครื่องมีงานอื่น) |
| Z3 ข้อความซ้อน | ✅ | เฟรม `motion-after.mp4` 13.5-14.5 และ 19.75-21.25 ทุก 0.25 วิ: ตัวเลข+หน่วย+คำอธิบายขึ้นพร้อมกัน (14.25), "37 ปี" ออกหมดก่อน 20.5 แล้วค่อย dissolve หัวข้อเส้นเวลา — ไม่ซ้อน · frame-diff: spike เฉพาะคัต 13.5 / ตัวเลขนับ 14.9 (1.1) / dip 27.97 |
| Z4, Z6-Z10 | ✅ | formula: เงาไล่บนภาพได้, agents ระบุ "ช่อง knowledge", C10 ชนะ hook tease, "ผู้ชายไทยวัยทำงาน", M3 "~0.5 dB", `drops` ประกาศได้ |

## ที่เหลือ
- 🟡 **N1 lint ยังหลบได้ 2 ทาง (แคบกว่ารอบ 1)**: `kindOf()` นับเป็น "ภาพ" เฉพาะ element ที่เป็น/มี `<img|video|canvas>`
  - `review-assets/review-long-v2/B/escape-bg`: div ที่ใช้ CSS `background:url(...)` ซูม 1.0→1.4 + หมุน 3° ใน 1.5 วิ → **ผ่านทุกข้อ** (จัดเป็น "shape" แล้วข้าม)
  - `escape-textpop`: ชื่อบท scale 0.4→1.15→1 ใน 0.4 วิ (power2.out/in) → **ผ่าน** (V6 วัดแค่ x/y ของข้อความ ไม่วัด scale)
  - แก้: นับ element ที่ `getComputedStyle().backgroundImage !== "none"` เป็นภาพ; ข้อความ scale เปลี่ยน >5% = FAIL/WARN — editor ปกติใช้ `DK.*` อยู่แล้ว จึงไม่บล็อกการรวม
- ⚪ แม่แบบบนเครื่องใหม่: `npx hyperframes@0.10.8 check` → **1 error `missing_local_asset`** (ภาพ 4 ไฟล์ไม่ commit แล้ว) จนกว่าจะรัน `fetch_pixabay_stills.py` (ต้องมี `PIXABAY_API_KEY`) — ผลข้างเคียงที่ถูกต้องของ Y8; ควรเขียนใน formula ว่า error นี้ปกติสำหรับแม่แบบเปล่า (motion lint ยัง PASS ได้โดยไม่มีภาพ)
- ⚪ ภาพ Pixabay ยังอยู่ใน**ประวัติ git** ของ branch (commit fe575fa) — ถ้าต้องการให้หายจาก repo สาธารณะจริง ให้รวมแบบ squash
- ⚪ M1 WARN ไม่ทำให้ exit code ล้ม (0) — ผู้กำกับต้องอ่าน WARN เอง; ควรให้ `mix_long.py` พิมพ์เตือนตอนมิกซ์ด้วย
