# STATUS — ห้องตัดต่อ (เครื่องผู้ใช้)

อัปเดต: 2026-12-01

## ขั้น 0 — เสร็จ
- repo: clone branch `claude/ep-2026-11-29-kodak-long` ที่ `C:\Users\PC\Desktop\AI-Studio\kodak` (โฟลเดอร์เดิมว่าง ไม่มีงานให้ทับ); push ได้
- เครื่องมือ: ffmpeg 8.1.2, yt-dlp 2026.11.23, HyperFrames CLI 0.10.4 (npx), Chrome อยู่ที่ Program Files, node พร้อม
- เสียงพูด: `C:\Users\PC\Desktop\Godak\work\voice_clean.wav` มีอยู่ (อ่านอย่างเดียว ไม่แก้)
- motion v3.8: ดึง `templates/brainrot-v3` จาก `claude/stoic-cray-6z2ajs` ไปไว้นอก branch ที่ `C:\Users\PC\Desktop\AI-Studio\motion-v3` (ไม่ merge) จะคัดลอกเฉพาะไฟล์ที่ใช้ตอนประกอบ

## รับทราบคำสั่งเพิ่ม
- ข้ามขั้น 2 (ห้อง Footage fork โหลดฟุตเทจ) → รอ `edit/footage-manifest.md`
- ความยาวคลิปยืมตาม shots.json ไม่จำกัด 5-8 วิ
- ใช้ motion v3.8 ปรับ 16:9, ทุกช็อตต้องเคลื่อน
- sfx ไม่รก (≤1 ครั้ง/4-6 วิ ช่วงเล่าเรื่อง, -10~-14 dB ใต้เสียงพูด)

## ถัดไป
- รอ `edit/fetch-list.md`, `edit/shots.json`, `edit/graphics`, `edit/footage-manifest.md` (fetch ทุก ~10 นาที)

## รับทราบคำสั่ง QA (ห้องวางแผน, 2026-12-01)
- ขั้น 4 เปลี่ยน: เรนเดอร์ `kodak-long-RC1.mp4` → ตรวจอัตโนมัติ (เสียง/ภาพ/ซับ/contact sheet ทุก 2 วิ + รอยต่อ ±3 เฟรม) เขียนผลใน `edit/review/qa-RC1.md` → แก้ วน RC จนสะอาด
- ห้องนี้ไม่ตัดสิน final เอง: รอห้อง Footage (fork) เขียน "ผ่าน" ใน `edit/review/qa-independent.md` ก่อน จึงคัดลอกเป็น `kodak-long-final.mp4`

## รับทราบ: ฟุตเทจเป็นแกนหลัก (ห้องวางแผน, 2026-12-01)
- ฟุตเทจเคลื่อนไหวเป็นพื้นทั้งคลิป กราฟิก/ตัวเลข/ป้ายวางทับบนฟุตเทจ ไม่ใช้พื้นสีเรียบ
- การ์ดบทใช้ฟุตเทจเบลอ/มืดเป็นพื้น
- เพิ่มข้อตรวจ QA: ห้ามมีช่วงพื้นเรียบ/ภาพว่าง >2 วิ (ตรวจด้วยค่าความแปรปรวนของภาพต่อวินาที + ดู contact sheet)

## รับทราบ: ฟอนต์ (ห้องวางแผน, 2026-12-01)
- เตรียมไฟล์ฟอนต์ไว้แล้ว (Fontsource 5.3.0, OFL): Kanit 800 (thai+latin) สำหรับหัวข้อ/การ์ดบท, IBM Plex Sans Thai 600 (thai+latin) สำหรับซับ ขาว+เงานุ่ม — จะฝังด้วย @font-face ในโปรเจกต์ ไม่พึ่งฟอนต์ระบบ
- เพิ่มข้อตรวจ QA: ทุกป้าย/ซับเรนเดอร์ด้วยฟอนต์ที่กำหนดจริง (เช็ก document.fonts ใน Chrome + ใส่ fallback เป็นฟอนต์ที่ไม่มีอักษรไทย ถ้าหลุดจะเห็นเป็นกล่องทันที), สระ/วรรณยุกต์ไม่ลอยไม่ถูกตัด (line-height/padding บน-ล่าง + ดู crop ขยายทุกแบบป้าย)

## ขั้น 1 → 3 (2026-12-01 13:10)
- ได้ shots.json / graphics / subs.srt / music.md แล้ว
- ทดสอบเรนเดอร์กราฟิก: ProRes 4444 = 1 GB ต่อ 6 วิ (ดิสก์ C: ว่าง 38 GB ไม่พอ 90 ไฟล์) → **ใช้ WebM VP9 alpha (`--format webm -q delivery`) แทน** ~3.6 MB/6 วิ, alpha ครบ (ถอดด้วย libvpx-vp9) · ~1 นาที/ไฟล์
- `graphics/assets/stills` เป็น symlink ที่ git บน Windows เช็กเอาต์เป็นไฟล์ข้อความ → แทนด้วยสำเนาโฟลเดอร์ `stills/` เฉพาะในเครื่อง (skip-worktree ไม่ commit)
- **รอ `edit/onscreen-text.md`** (ห้องรายการช็อตรีไรต์ข้อความบนจอเป็นภาษาพูด) ก่อนเรนเดอร์กราฟิกทั้งชุด จะใช้ข้อความจากไฟล์นั้นเท่านั้น ไม่แต่งเอง
- ⚠️ **ภาพนิ่งยังขาด 20 ID**: S01 S02 S03 S04 S06 S07 S09 S10 S11 S12 S13 S14 S15 S16 S17 S18 S19 S28 S30 S31 S32 (ใน `edit/stills/` มีแค่ S20a S20b S21 S22 S23 S24b S26 S27 S29) และยังไม่มี `stills.json`/`CREDITS.md` → ใครหา? ถ้าไม่มีใครรับ ห้องนี้จะหาเองจาก Wikimedia Commons/Pixabay (ไลเซนส์เปิด) ตอนประกอบ แล้วจดเครดิต

## ขั้น 3 กำลังประกอบ (2026-12-01 ~18:10)
- **ตัวประกอบ:** `edit/assemble.py` (plates → segs → join → audio → final) + `edit/plates.json` (ช็อต → ไฟล์ฟุตเทจ/ช่วง/ครอป/โหมด) · ตรวจ `edit/qa.py`
- ฟุตเทจ: ช็อตหลักใช้ `shots/sXXX.mp4` ของห้อง Footage · พื้นใต้การ์ด/แผง/กราฟิกจาก A* ใช้ช่วงที่ใช้ได้ใน footage-manifest (ไม่ซ้ำช่วงหลัก) + lib L* · Pixabay ตาม shots.json
- ภาพข่าว <600p (s007 s031 s076 s096 s102 s112) วางเป็นการ์ดขอบมน 70% บนตัวเองเบลอ · ครอปลายน้ำ/แถบ: A02 (MyFootage+timecode), A07 ห่วง, A08 แถบเหลือง, A10 แถบสถานี, A14 ซับญี่ปุ่น, A15b1, L1x ซับเหลือง, L19/L2x NYT, L44-49 Vox, L53 แถบข่าว WROC · ตรวจ/ครอปขอบดำฝังอัตโนมัติ (cropdetect)
- **เปลี่ยนฟุตเทจจาก shots.json (ตรวจ contact sheet):** P01-23083 / P01-55196 = กรอบฟิล์มเปล่า (พื้นว่าง) และ P01-4050 = เครื่องฉายการ์ตูนแบน → s037 L14, s055 L53, s118 L23, s137 L15, s152 L53, s120 L24, s158 L53 · s011 P06-3451 (กล้องบนพื้นขาว การ์ดบังหมด) → L22 · s161 → lib P05 เลื่อนดูรูป · P26-247684 จอเขียว → P26-3174 (s058)
- motion v3.8 ปรับ 16:9 ด้วย ffmpeg: ramp-push (rampU ของ fx.js) ทุกช็อต, การ์ดภาพนิ่ง parallax +4% + เงา, แผง/เต็มจอจาก HyperFrames (WebM alpha), impact shake+แฟลชที่กุญแจ 1/2/3, glitch-in ข่าว, focus zoom 118%, ทรานซิชัน whip=hblur 0.3 · zoom=zoomin 0.4 · flash=fadewhite 0.3 · fade 0.6
- เสียง: เพลง Pixabay 8 เพลงตาม music.md (primary ทุกช่วง, ตรวจป้าย AI ซ้ำแล้ว ไม่มี) + SFX 56 จุดตาม shots.json (สลับ A/B ชัตเตอร์/บูม/ติ๊ก) · เพลง -29 LUFS ก่อน duck, sidechain duck ใต้เสียงพูด · รวม **-15.0 LUFS, TP -1.7** · ไฟล์เพลง/sfx อยู่ `Downloads\footage\kodak\music\` (ไม่ commit)
- กราฟิก WebM: 25/89 เสร็จ (รันต่อเนื่อง ~40 วิ/ไฟล์) แล้วป้าย 28 + ซับทั้งคลิป → join → RC1 → qa
