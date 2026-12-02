# เครดิตไฟล์ตัวอย่าง dev long-v2

ไฟล์ในโฟลเดอร์นี้เป็นตัวอย่างทดสอบ (ไม่ใช่คลิปเผยแพร่)

## เพลง (อยู่ในไฟล์ `listen/music-in-mix-*.m4a`, `listen/music-only-*.m4a`, `B/motion-*.mp4`)
- "Upbeat Corporate" by Soundrider/Dope — Jamendo https://www.jamendo.com/track/1670486 — **CC BY 3.0** (https://creativecommons.org/licenses/by/3.0/)
  ตัดช่วง ปรับระดับ duck และผสมกับเสียงพูด (ดัดแปลง)

## เสียงพูด (ใน `listen/music-in-mix-*.m4a`)
- เสียงสังเคราะห์ ElevenLabs จาก `projects/2026-11-17-knowledge-nature/video/assets/vo-th.mp3` (เครดิตเดิมใน `projects/2026-11-17-knowledge-nature/assets/CREDITS.md`)

## ภาพ (ใน `B/motion-*.mp4` เท่านั้น — ไม่ commit ไฟล์ภาพเดี่ยว)
Pixabay Content License (https://pixabay.com/service/license-summary/) — รายการ `B/before-kodak-style/assets/stills/stills.json`,
โหลดเองด้วย `python3 tools/fetch_pixabay_stills.py <dir>/assets/stills`
| ไฟล์ | Pixabay ID | ผู้ถ่าย | หน้า |
|---|---|---|---|
| S04p-kodak-brownie-box.jpg | 2627941 | StockSnap | https://pixabay.com/photos/kodak-camera-brownie-box-2627941/ |
| S20a-film-roll.jpg | 4795539 | anaterate | https://pixabay.com/photos/film-roll-kleinbild-film-filmstrip-4795539/ |
| S26-photo-lab-prints.jpg | 1934381 | andreas160578 | https://pixabay.com/photos/photo-print-baryta-paper-photo-lab-1934381/ |
| S27-photo-album.jpg | 631084 | congerdesign | https://pixabay.com/photos/photo-album-old-pictures-photos-631084/ |

## ฟอนต์ / โค้ด
- IBM Plex Sans Thai, Prompt — SIL Open Font License 1.1 (ไฟล์ LICENSE อยู่ข้างฟอนต์)
- GSAP 3.15.0 (vendor ใน assets/vendor)
