# เรนเดอร์บนเครื่องผู้ใช้ (Windows, Node 26, Chrome มีอยู่แล้ว)

ตอน: จัดอันดับมีมแมว (Short 1080x1920 ~56.3 วิ) ใช้คลิปมีมจริงที่มีเฉพาะในเครื่องคุณ
คำสั่งทั้งหมดพิมพ์ใน **PowerShell** ทีละบรรทัด ต้องมี `ffmpeg` และ `python` ใน PATH (เช็ก: `ffmpeg -version`, `python --version`)
ถ้ายังไม่มี ffmpeg: `winget install Gyan.FFmpeg` แล้วปิด/เปิด PowerShell ใหม่

## 0. วางคลิปมีม
ใส่ไฟล์ที่ห้อง Footage ส่งมาไว้ตามชื่อนี้ (แนวตั้งหรือแนวนอนก็ได้ ยาว ~5-7 วิ เสียงในคลิปจะถูกตัดทิ้งเอง):
```
projects\2026-11-29-knowledge-cat-meme-ranking\assets\footage\M01.mp4   (Nyan Cat)
...\M02.mp4 (แมวเยอรมัน)  ...\M03.mp4 (Keyboard Cat)  ...\M04.mp4 (Maxwell)  ...\M05.mp4 (Pop Cat)
```

## 1. เตรียมไฟล์ + สร้างหน้าคอมโพสิชัน
```powershell
cd <ที่อยู่ repo>\projects\2026-11-29-knowledge-cat-meme-ranking\video
python prep_assets.py
python build_index.py --footage real
```
- `prep_assets.py` เกรดสีคลิปจริงชุดเดียว (mint-paper) ลง `video\assets\M0x.mp4` และตัดเสียงเดิม (`-an`)
- `--footage real` = ถ้าขาดคลิปไหน **หยุด** (ไม่แอบใช้ placeholder) / `--footage auto` (ค่าเริ่มต้น) = ใช้ placeholder แทนแล้วขึ้น `WARN PLACEHOLDER` / `--footage placeholder` = บังคับใช้ placeholder ทั้งหมด
- ถ้าขึ้น `WARN PLACEHOLDER` ห้ามเอาไฟล์ที่ได้ไปอัป

## 2. ติดตั้ง HyperFrames (ครั้งแรกครั้งเดียว)
```powershell
npx --yes hyperframes@0.9.104 --version
npx --yes hyperframes@0.9.104 doctor
```
ถ้า doctor บอกว่าไม่มี Chrome สำหรับเรนเดอร์: `npx --yes hyperframes@0.9.104 browser --help` แล้วติดตั้งตามที่บอก (ใช้ Chrome ที่มีอยู่ได้)

## 3. ตรวจ + ดูตัวอย่าง + เรนเดอร์
```powershell
npx --yes hyperframes@0.9.104 check
npx --yes hyperframes@0.9.104 preview
npx --yes hyperframes@0.9.104 render -o ..\renders\cat-meme-ranking-th-silent.mp4
```
- `check` ต้องไม่มี error (warning เรื่องซับสั้น/ขอบจอ เป็นค่าที่รู้อยู่แล้ว)
- `preview` เปิดในเบราว์เซอร์ ดูว่าคลิปจริงอยู่ในการ์ดขอบมน **ทรงสูง 960x880 (เกือบสี่เหลี่ยมจัตุรัส, Y 612-1492)** คลิปแนวนอน 16:9/4:3 จะถูกครอปซ้าย-ขวา (object-fit: cover) ดูว่าไม่โดนครอปหัวแมวหาย (ถ้าโดน แจ้ง editor ให้ตั้ง `object-position` ต่อคลิป)
- เลย์เอาต์ (รอบ 2): แถบหัว + รายการอันดับ 1-5 ด้านบน, การ์ดมีมกลางจอ, ป้ายปีซ้อนมุมล่างซ้ายของการ์ด, ตัวนับ "กด ×" มุมล่างขวา, ซับใต้การ์ด (~Y 1540-1650); ซับไม่ขึ้น "ปี XXXX" ซ้ำกับป้าย

## 4. มิกซ์เสียง (เพลง -24 dB duck 8 dB ใต้พากย์, -16 LUFS)
```powershell
cd ..
pip install --user librosa soundfile scipy matplotlib
python video\sound\make_cues.py
python ..\..\tools\sound_pass_vo.py --video renders\cat-meme-ranking-th-silent.mp4 --voice assets\audio\vo-th.mp3 --cues video\sound\cues-th.json --music assets\audio\music-mixkit-595.mp3 --manifest ..\..\.claude\skills\sound-effects\sfx\manifest.json --out renders\sound-th --music-source "Secret Garden by Eugenio Mininni, Mixkit #595" --music-license "Mixkit Stock Music Free License"
copy renders\sound-th\after.mp4 renders\cat-meme-ranking-th.mp4
```
เปิด `renders\sound-th\SOUND.md`: ถ้ามี `WARN` (พากย์ไม่ใกล้ -18 LUFS / เพลงต่ำกว่าพูดไม่ถึง 12 LU) ต้องแก้ก่อนอัป ห้ามเพิ่ม `--music-db` เกิน -24

## 5. ตรวจภาพทุกเฟรม
```powershell
python ..\..\tools\contact_sheet.py make renders\cat-meme-ranking-th.mp4 renders\frames-th
```
เปิด `renders\frames-th\sheet-*.jpg` ทุกแผ่น: ป้ายอันดับขึ้นตรงคำ "อันดับ…", ป้ายปีขึ้นตรงตัวเลขปี (มุมล่างซ้ายการ์ด ไม่ทับข้อความ), ครึ่งล่างไม่ว่าง, ซับไม่ล้นจอ, คลิปมีมไม่มีเสียงเดิม, เฟรมสุดท้ายต่อกับเฟรมแรก (ลูป)

## สำรอง: ถ้าติดตั้ง/เรนเดอร์ HyperFrames ไม่ได้
ทำข้อ 0-1 ก่อน (ต้องมี `index.html` จาก `build_index.py` เพราะสคริปต์อ่านเวลาจากในนั้น) แล้ว:
```powershell
python build_ffmpeg_fallback.py --out ..\renders\cat-meme-ranking-th-fallback.mp4
```
ได้ MP4 ใช้ได้แบบเรียบ: การ์ดคลิปมีมทรงสูง 960x880 (ครอป cover) + แถบหัว + ป้าย "อันดับ N ชื่อ" ตรงคำ + ป้ายปีตรงคำ + คำถามท้าย + พากย์ + เพลง (-24 dB, sidechain duck, loudnorm -16 LUFS / TP -4)
ไม่มีซับเคลื่อนไหวและกราฟิกช็อต (r4a/r4b/r2b/r1b) ฟอนต์ใช้ Leelawadee UI ของ Windows (`--font C:\Windows\Fonts\LeelawUI.ttf` ถ้าหาไม่เจอ)
ffmpeg บางรุ่นวางสระ/วรรณยุกต์ไทยเพี้ยนเล็กน้อย (ไม่มี text shaping) ให้เปิดดูก่อนใช้ ใช้เป็นทางสำรองเท่านั้น
