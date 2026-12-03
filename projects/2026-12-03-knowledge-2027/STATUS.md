# STATUS: 5 เรื่องปี 2027 (2026-12-03)

**เสร็จ รอผู้ใช้อัปโหลดเอง** (ทีมไม่อัป)

- คลิป: `renders/2027-th.mp4` 93.9 วิ 1080x1920 76 MB (AAC 256k, -15.5 LUFS, TP -1.6 dBTP, ไม่มี limiter, เพลงต่ำกว่าเสียงพูด 19 LU)
- ปก A/B: `covers/cover-a.jpg`, `covers/cover-b.jpg` (cover_check --final OK)
- ข้อความอัป + เครดิต + แหล่งอ้างอิง: `upload.md`
- QA ห้องตัดต่อ: `review.md` · ห้องตรวจอิสระ (Footage room): ดูท้ายไฟล์นี้
- ตัดต่อซ้ำได้: `video/` (episode.json + plates.json + epgfx.py → build_index.py แล้ว epgfx.py → hyperframes render → mix.py)
  footage ต้นฉบับอยู่บนคอมผู้ใช้ `C:\Users\PC\Downloads\footage\y2027\` (ไม่อยู่ใน git) `video/assets/` สร้างใหม่ด้วย `tools/plates.py`
- ก่อนอัป: เช็กรายงาน ENSO ของ NOAA CPC รอบ 10 ธ.ค. 2026 และสถานะวันแข่งเอเชียนคัพ (รอ FIFA อนุมัติ)
- ห้องตรวจอิสระ (Footage room 2) 2026-12-03: **PASS** ตรวจครบ 376 เฟรม (ทุก 0.25 วิ) ตัวเลขบนจอตรง research.md, เครดิตครบ, ซับไม่ช้ากว่าเสียง (ค่ากลาง +0.01 วิ), "ปี 2028" ที่ 35.7 วิ ฟังซ้ำแล้วถูก
  ข้อสังเกตไม่บล็อก: 7.0-7.75 วิ ข้อความวันเดิมบนปฏิทินแน่น; 75.5-77.5 วิ ภาพ El Niño 3D ดูนามธรรม
