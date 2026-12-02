# dev long-v2 — รายงาน (กำลังทำ)

สถานะ: เริ่ม 2026-12-02 · branch `claude/dev-long-v2` · ห้ามรวมเข้า stoic-cray เอง (ห้องตรวจอิสระตรวจก่อน)

## ความคืบหน้า
- [ ] A เพลงไม่แตก — กำลังวัด
- [ ] B Motion สารคดี
- [ ] C บทแบบคนเล่า

## A. ข้อสังเกตแรกจากโค้ด Kodak (`edit/assemble.py` บน branch kodak-long) — ยังไม่ใช่ข้อสรุป รอตัวเลข
ห่วงโซ่เพลงจริงของ RC12 (คำสั่ง `assemble.py audio`):
1. เพลง Pixabay mp3 (m1 ผ่าน `adeclip` เป็น FLAC เพราะต้นทางยอดแตก 76 จุด; m6 เดิมแตก 7,508 จุด เปลี่ยนเพลง)
2. ffmpeg: resample 48k → gain → afade → `sidechaincompress` (threshold 0.04, ratio 3, attack 60, release 350)
3. numpy รอบ 2: กดเพลง -13 dB ทีละหน้าต่าง 1.2 วิ (เกลี่ย 150 ms) + ดรอปกุญแจ -24 dB ใน 60 ms
4. **leveler 50 ms**: ยก/กดเพลงทีละหน้าต่าง 50 ms (ยกได้ถึง +24 dB / กด -20 dB) วน 14 รอบ เกลี่ยแค่ 50 ms
5. **"อุดรูเพลง"**: เพลง ⊛ IR สุ่ม (white noise) 1.2 วิ บวกเข้าทีละหน้าต่าง 50 ms ยกได้ถึง +30 dB
6. มิกซ์ → gain → `alimiter` (limit 0.79, attack 5 ms, release 60 ms) → AAC 320k
7. qa.py C9 นับแค่ตัวอย่างที่ ≥0.999 FS (clip ดิจิทัล) — ไม่ได้วัด gain modulation / สิ่งที่บวกเพิ่ม / เทียบกับต้นทาง
