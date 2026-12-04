# เพลงพื้นหลัง: ถ้ำหลวง (short 60-90 วิ)

โจทย์: บรรเลงไม่มีร้อง, จังหวะคงที่ ~80-90 BPM, ตึงเครียดแต่อบอุ่น/มีหวัง, ไม่ epic/ไม่กลองหนัก/ไม่ horror, ยาว ≥90 วิ, CC BY หรือ CC0 เท่านั้น
ค้นเมื่อ 2026-12-04 · แหล่ง: Jamendo (Openverse 429, Commons 429)

## วิธียืนยันไลเซนส์
- หน้า track บน jamendo.com เปิดได้ (HTTP 200 ตาม redirect) แต่เนื้อหาเรนเดอร์ด้วย JS: HTML ที่ดึงได้ไม่มีช่องไลเซนส์
- ไลเซนส์จึงอ่านจากแท็ก ID3 `WCOP`/copyright ที่ Jamendo ฝังในไฟล์ `prod-1.storage.jamendo.com/?trackid=<id>&format=mp31` (ตรวจซ้ำด้วย ffprobe ในไฟล์ที่โหลดมาแล้ว)
- **ข้อควรระวัง:** Blue Dot Sessions ปล่อยเพลงบางชุดเป็น CC BY-NC (ใน Jamendo ชุดเดียวกัน id 1366305-1366309 เป็น BY-NC) และบนเว็บอื่นของศิลปินก็เป็น BY-NC เพลง 4 เพลงข้างล่าง Jamendo ระบุ CC BY 3.0 แต่ก่อนปล่อยคลิป ควรให้คนเปิดหน้า track ในเบราว์เซอร์ดูช่องไลเซนส์ด้วยตา 1 ครั้ง
- ตัดออก (ไลเซนส์ยืนยันไม่ได้): MADS / Maciej Kulesza "Ants" (1304984, 89 BPM, LRA 1 LU, ไฟล์บอก CC BY 3.0) และ "Focus" (1304980) หน้า track ตอบ 404 = ถูกถอดจากเว็บ ลบไฟล์แล้ว
- ตัดออก (ไลเซนส์ห้ามใช้): DHDMusic, BDKSonic, makesound, ProductionMusic, FollowMe, ANtarcticbreeze = BY-NC / BY-NC-ND

## ตัวเลือก

วัดด้วย librosa (beat_track + autocorrelation ของ onset) และ ffmpeg ebur128 (ความดัง short-term ทุก 5 วิ) · beats.py เตือน "นอก 110-140 BPM / energy ต่ำ" ทุกเพลง เพราะเกณฑ์นั้นเป็นของสูตร v3.8 (เพลงสนุก) ใช้ไม่ได้กับสูตร story นี้

| ไฟล์ | ชื่อเพลง | ศิลปิน | ไลเซนส์ + ลิงก์ยืนยัน | ยาว | BPM | อารมณ์ (จากการวัด) | เหมาะไหม |
|---|---|---|---|---|---|---|---|
| `assets/audio/music-illway.mp3` | Illway | Blue Dot Sessions | CC BY 3.0 · https://www.jamendo.com/track/1366273/illway | 4:08 | **86** (ทั้งสองค่าเริ่มได้ 86.1; autocorr 86-90) | คีย์ F major (อบอุ่น), พัลส์ชัดมาก (pulse 8.7 สูงสุดในชุด), ส่วนเพอร์คัสชันแค่ 4% = ไม่มีกลองหนัก, เบสหนา (23% ใต้ 150 Hz) · -12.4 LUFS, LRA 7 LU ใน 100 วิแรก; ช่วง 0-100 วิ ระดับ -9 ถึง -14 มีจุดเบาลงที่ ~30 วิ (-18.5) ไม่มีเงียบยาว ไม่มีพีคใหญ่ | **ดีที่สุด** จังหวะตรงโจทย์และสม่ำเสมอ อบอุ่น/มีหวังมากกว่าตึงเครียด |
| `assets/audio/music-helmersprak.mp3` | Helmer Sprak | Blue Dot Sessions | CC BY 3.0 · https://www.jamendo.com/track/1366301/helmer-sprak | 3:32 | ~80-84 (autocorr) แต่ beat_track ได้ 123 = ยังกำกวม | คีย์ D minor (ตึงกว่า), เพอร์คัสชัน ~1% = บางมาก เป็นแนว ambient · -15.4 LUFS, LRA 5.4 LU, 0-130 วิ อยู่ -13 ถึง -20 สม่ำเสมอ | สำรอง 1: อารมณ์ตึงเครียดเข้าโจทย์กว่า แต่พัลส์อ่อน ต้องฟังยืนยัน BPM |
| `assets/audio/music-temporalslip.mp3` | Temporal Slip | Blue Dot Sessions | CC BY 3.0 · https://www.jamendo.com/track/1366288/temporal-slip | 3:51 | 86 (prior 85; autocorr 86-90) | คีย์ F, เพอร์คัสชัน ~1% · -17.1 LUFS, **LRA 12.7 LU**: ช่วง 60-100 วิ ลดลงเหลือ -22 ถึง -27 | สำรอง 2: จังหวะตรง แต่ความดังไม่สม่ำเสมอ ใช้ได้ถ้าคลิป ≤60 วิ (ตัดช่วง 20-58 วิ) |
| `assets/audio/music-whitefilament.mp3` | White Filament | Blue Dot Sessions | CC BY 3.0 · https://www.jamendo.com/track/1366292/white-filament | 3:43 | 89 (beat_track) หรือ 60/120 (autocorr) = กำกวม | คีย์ D minor (ตึงเครียด) · -14.6 LUFS, **LRA 14.7 LU**: ยุบลง -27 ที่ 60-85 วิ แล้วกลับ -12 ช่วง 90-130 วิ | ไม่แนะนำ: มีช่วงยุบกลางเพลง ใช้ได้เฉพาะช่วง 90-135 วิ (45 วิ) |

## แนะนำ: Illway (Blue Dot Sessions)

- เริ่มเพลงที่ 0 วิ ใช้ได้ทั้ง 60-90 วิ โดยไม่ต้องตัด · ปู bed ตามสูตร (16 LU ใต้เสียงพากย์)
- อารมณ์ออกอบอุ่น/มีหวัง (คีย์เมเจอร์) ความตึงมาจากพัลส์ที่เดินสม่ำเสมอมากกว่าจากเมโลดี้ ถ้าห้องวางแผนอยากได้ตึงกว่านี้ ให้ฟัง Helmer Sprak (ไมเนอร์)
- ยังไม่มีคนฟังจริง: อารมณ์ในตารางอ่านจากคีย์/สเปกตรัม/ความดังที่วัดได้

เครดิตพร้อมใช้:

```
"Illway" by Blue Dot Sessions (CC BY 3.0) https://www.jamendo.com/track/1366273/illway
```
