# QA Shorts (story v1) — ห้องตัดต่อ 2026-12-05

สร้างใหม่: `python3 video-short-a/build.py a|b` (เวลาช็อต = shotlist ลบ 0.08 วิ ก่อนตัวอักษรแรกของคำ cue, ซับจาก shorts/*.txt จับเวลาด้วย words json) → `npx hyperframes render` → `python3 video-short-a/mix.py a|b <silent.mp4> <out.mp4>`
เสียง: พากย์ผ่าน compressor 2:1 (เหนือ -14 dBFS) + เพลง "Dream keeper (dreamy version)" zero-project CC BY 3.0 (~89 BPM เปียโน) ต่ำกว่าเสียงพูด 20 LU ไม่ duck ไม่มี SFX → gain คงที่ + peak limiter เบา (ตัดเฉพาะยอด ~1.6 dB) ให้ได้ -14 LUFS

## Short A — renders/nokia-short-a-th.mp4
- ความยาว 74.60 วิ, 1080x1920 30fps, H.264 CRF18 + AAC 256k
- ebur128 ไฟล์สุดท้าย: I -14.1 LUFS, LRA 2.5 LU, true peak -2.0 dBTP
- blackdetect: ไม่มีจอดำ
- contact sheet: renders/frames-a/ (8 แผ่น ดูครบ) — ภาพนิ่ง >0.5 วิ: 49.0-50.0 (ช็อต 20 img45 ขยายมาก ภาพนุ่ม ซูมช้าเลยแทบไม่เห็นขยับ); "ภาพหลักค้าง >3 วิ" = ช็อตยาว 3.2-4.6 วิ ตาม shotlist (สูตร story v1 อนุญาต 1.2-5 วิ); "ภาพขุ่น" 26-29.75 (จอ LCD เกมงู) / 38.5-40.75 (N9) = ตัวภาพต้นฉบับ
- ภาพตรงคำ (cue+0.1 วิ, สุ่ม 6 ช็อต; renders/cuecheck-a/): #4 Stephen Elop=img45 ✓, #8 Nokia ใหญ่ขนาด=img52 ✓, #10 เกือบ 4 ใน 10=img10 ✓, #13 Android ตามมา=img42 ✓, #16 23.8%=img23 ✓, #24 ทั้งแอป=img38 ✓
- ซับ: ≤23 ตัวอักษรฐานต่อบรรทัด ตัดวลีเอง (ไม่ตัดกลางคำ) ไม่ล้นขอบ; hook 2 บรรทัดขึ้นครบที่เฟรม 0
- ปก covers/short-a.jpg = เฟรม 0 (243 KB)
