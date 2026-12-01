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
