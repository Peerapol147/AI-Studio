# เรนเดอร์บนเครื่องผู้ใช้ (Windows, Node 26, Chrome มีอยู่แล้ว)

ตอน: จัดอันดับมีมแมว (Short 1080x1920 ~56.7 วิ, เสียงรอบ 3 แก้ปี Keyboard Cat) ใช้คลิปมีมจริงที่มีเฉพาะในเครื่องคุณ
คำสั่งทั้งหมดพิมพ์ใน **PowerShell** ทีละบรรทัด ต้องมี `ffmpeg` และ `python` ใน PATH (เช็ก: `ffmpeg -version`, `python --version`)
ถ้ายังไม่มี ffmpeg: `winget install Gyan.FFmpeg` แล้วปิด/เปิด PowerShell ใหม่

## 0. ดาวน์โหลดเพลง + วางคลิปมีม
เพลง **ไม่อยู่ใน repo** (ไลเซนส์ Mixkit ห้ามแจกไฟล์ซ้ำ) ดาวน์โหลดเองครั้งเดียว (อยู่ที่โฟลเดอร์ repo):
```powershell
Invoke-WebRequest https://assets.mixkit.co/music/595/595.mp3 -OutFile projects\2026-11-29-knowledge-cat-meme-ranking\assets\audio\music-mixkit-595.mp3
```
ถ้าไม่มีไฟล์นี้ `prep_assets.py` / `build_index.py` / `build_ffmpeg_fallback.py` จะหยุดพร้อมข้อความ `STOP: ... music ... missing` และบอกคำสั่งนี้

ถ้า `git pull` แล้ว build บอกว่า `shots-th.json is stale` ทั้งที่ไม่ได้แก้อะไร: ตอนนี้ build เทียบ hash แบบตัด CRLF แล้ว และโฟลเดอร์ตอนมี `.gitattributes` (`*.json`/`*.txt` = LF) ถ้ายังขึ้น ให้รัน `git add --renormalize projects\2026-11-29-knowledge-cat-meme-ranking` ไม่ต้องแก้ไฟล์เอง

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
  - คลิป interlaced (เช่น M03 Keyboard Cat มีเส้นสแกน) ใส่ `yadif` ให้เอง เฉพาะไฟล์ที่ ffprobe/idet บอกว่า interlaced
  - ขอบดำในเฟรม (M05 Pop Cat / M01 Nyan Cat 960x720 มีขอบดำซ้ายขวา) ครอปออกเองด้วย `cropdetect` (บรรทัด `clean M05.mp4 crop=...`)
  - เขียน `video\assets\durations.json` (ความยาวจริงจาก ffprobe) ให้ build ใช้
- `build_index.py` พิมพ์บรรทัด `footage fit:` = ช่วงคลิปที่แต่ละช็อตใช้: คลิปสั้นกว่าช่วงที่ต้องใช้ (M03 ~7 วิ แต่ r3-r3c รวม ~11.8 วิ, M02 5 วิ ใช้ r2+r2c ~5.6 วิ) จะเล่นต่อจากช็อตก่อน / ช้าลงนุ่มๆ (`x0.9`) / เริ่มใหม่ด้วยครอปคนละมุม (`alt1`) ไม่มีเฟรมค้างนิ่ง
- สคริปต์ทุกตัวอ่าน/เขียนไฟล์เป็น UTF-8 แล้ว (ไม่พังกับ cp874 ของ Windows ภาษาไทย)
- `--footage real` = ถ้าขาดคลิปไหน **หยุด** (ไม่แอบใช้ placeholder) / `--footage auto` (ค่าเริ่มต้น) = ใช้ placeholder แทนแล้วขึ้น `WARN PLACEHOLDER` / `--footage placeholder` = บังคับใช้ placeholder ทั้งหมด
- ถ้าขึ้น `WARN PLACEHOLDER` ห้ามเอาไฟล์ที่ได้ไปอัป

## 1b. ปรับ key M04 (Maxwell กรีนสกรีน) — ทำครั้งแรก และทุกครั้งที่เปลี่ยนไฟล์ M04
`prep_assets.py` ไม่ใช้คลิปเขียวตรงๆ อีกแล้ว: key สีเขียวออก (ffmpeg `chromakey` + `despill`) แล้วเขียน
`video\assets\M04.webm` (VP9 มีช่อง alpha: ตัวแมววางบนไล่เฉด palette ของการ์ด `var(--bg)`→`var(--bg2)`) และ `video\assets\M04.flat.mp4` (key แล้ววางบนไล่เฉดเดียวกันใน ffmpeg)
ถ้า key พลาด (แทบไม่โปร่งใส / เหลือสีเขียวเกิน 3 %) สคริปต์ **หยุด** พร้อม `STOP: ...` และลบไฟล์ผลลัพธ์ทิ้ง build จะไม่ยอมใช้คลิปเขียวแทน
```powershell
python prep_assets.py --key-test
```
เปิด `video\key-test\M04-key-1.png` `-2` `-3` (ซ้าย = ต้นฉบับเขียว, ขวา = หลัง key บนสีการ์ด) และดูบรรทัด `key check: xx% transparent, y% still key colour`
- ยังมีขอบ/เงาเขียวรอบตัวแมว → เพิ่ม `CHROMA_SIM` ทีละ 0.02 หรือเพิ่ม `DESPILL_MIX`
- ขนดำ/ตาแมวเป็นรู โปร่งใส → ลด `CHROMA_SIM`
- ขอบหยักแข็ง → เพิ่ม `CHROMA_BLEND` (0.06→0.1)
- `CHROMA_COLOR auto found no green` → ใส่สีเขียวของฉากเอง เช่น `CHROMA_COLOR = '00B140'`
ลองค่าได้ทันทีโดยไม่แก้ไฟล์: `python prep_assets.py --key-test --sim 0.2 --blend 0.08 --despill-mix 0.7` ได้ค่าที่ชอบแล้วเขียนลงค่าคงที่หัวไฟล์ `prep_assets.py` (`CHROMA_COLOR/CHROMA_SIM/CHROMA_BLEND/DESPILL_MIX`) แล้วรัน `python prep_assets.py` + `python build_index.py --footage real` ใหม่
ถ้าเรนเดอร์ HyperFrames แล้วการ์ด M04 เป็นสีดำ/เขียว (เครื่องถอด alpha ไม่ได้): แก้ `episode.json` `"keyed": {"M04": "flat"}` แล้ว build ใหม่ (ใช้ `M04.flat.mp4` ไม่ต้อง prep ใหม่)

### ค่ากรอบภาพต่อคลิป (`episode.json` → `footage_frame`, build ใหม่ได้เลย ไม่ต้อง prep)
- `"M05": {"pos": "35% 50%", "zoom": 1.25, "origin": "15% 50%", "alt_origin": "15% 40%"}` = Pop Cat: ซูมเพิ่ม 1.25 เท่าโดยยึดซ้าย เพื่อตัดผ้าม่านดำขวาของฉากจริงออก ถ้ายังเห็นม่าน เพิ่ม `zoom` (1.3) หรือลด `origin` (10%) / ถ้าหน้าแมวโดนตัดซ้าย เพิ่ม `origin`
- `"zoom_cap": [[300, 1.15], [480, 1.25]]` = คลิปที่ด้านสั้น ≤300 px (M03 Keyboard Cat 320x240) ซูมในการ์ดไม่เกิน 1.15 เท่า, ≤480 px ไม่เกิน 1.25 (ขนาดจริงจาก ffprobe ใน `assets\footage_info.json`) ช็อตเล่นซ้ำ (`alt`) ของคลิปพวกนี้เล่น **ย้อนหลัง** (`M03.rev.mp4`) และครอปฝั่งซ้าย/ขวาสลับกันแทนการซูม (บรรทัด `footage fit:` ขึ้น `alt1 rev zmax1.15`)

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
- `preview` เปิดในเบราว์เซอร์ (ช่วง Keyboard Cat เป็นคลิป M03 เดียวยาว ~11.8 วิ: ต้องเห็นขยับตลอด มีตัดครอปตอนเริ่มคลิปใหม่) ดูว่าคลิปจริงอยู่ในการ์ดขอบมน **ทรงสูง 960x880 (เกือบสี่เหลี่ยมจัตุรัส, Y 612-1492)** คลิปแนวนอน 16:9/4:3 จะถูกครอปซ้าย-ขวา (object-fit: cover) ดูว่าไม่โดนครอปหัวแมวหาย (ถ้าโดน แจ้ง editor ให้ตั้ง `object-position` ต่อคลิป)
- รอบ 3: M04 Maxwell ต้องเป็นตัวแมวบนพื้นไล่เฉดเขียวมิ้นต์อ่อนของการ์ด (ไม่ใช่เขียวสด), M05 ไม่เห็นผ้าม่านดำขวา, Keyboard Cat ช่วง 31.8-37.5 วิไม่แตกเป็นบล็อก (ซูมน้อย เล่นย้อน), ป้ายปีห่างขอบซ้ายการ์ด ~57 px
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
เปิด `renders\frames-th\sheet-*.jpg` ทุกแผ่น: ป้ายอันดับขึ้นตรงคำ "อันดับ…", ป้ายปีขึ้นตรงตัวเลขปี (มุมล่างซ้ายการ์ด คำว่า "ปี" ไม่โดนขอบตัด ไม่ทับข้อความ)
Keyboard Cat (~28-37 วิ): ป้าย 1984 ตอน "ถ่ายราว" → 2007 ตอน "อัปยูทูบ" → 2009 ตอน "แต่มาดังจริง" + แถบบนการ์ด `1984 ถ่าย → 2007 อัปยูทูบ → 2009 ดังจริง` แล้ว "เจ้าของขยับให้" ตอน "เจ้าของ"; คลิป M03 ไม่มีเส้นสแกน, M05/M01 ไม่มีขอบดำ, ครึ่งล่างไม่ว่าง, ซับไม่ล้นจอ, คลิปมีมไม่มีเสียงเดิม, เฟรมสุดท้ายต่อกับเฟรมแรก (ลูป)

## สำรอง: ถ้าติดตั้ง/เรนเดอร์ HyperFrames ไม่ได้
ทำข้อ 0-1 ก่อน (ต้องมี `index.html` จาก `build_index.py` เพราะสคริปต์อ่านเวลาจากในนั้น) แล้ว:
```powershell
python build_ffmpeg_fallback.py --out ..\renders\cat-meme-ranking-th-fallback.mp4
```
ได้ MP4 ใช้ได้แบบเรียบ: การ์ดคลิปมีมทรงสูง 960x880 (ครอป cover, ช่วงคลิปเดียวกับ index.html) + แถบหัว + ป้าย "อันดับ N ชื่อ" ตรงคำ + ป้ายปีตรงคำ (1984/2007/2009 แบบเดียวกับข้างบน) + ไทม์ไลน์ Keyboard Cat + "เจ้าของขยับให้" + คำถามท้าย + พากย์ + เพลง (-24 dB, sidechain duck, loudnorm -16 LUFS / TP -4)
ไม่มีซับเคลื่อนไหวและกราฟิกช็อต (r4a/r4b/r2b/r1b) ฟอนต์ใช้ Leelawadee UI ของ Windows (`--font C:\Windows\Fonts\LeelawUI.ttf` ถ้าหาไม่เจอ)
ffmpeg บางรุ่นวางสระ/วรรณยุกต์ไทยเพี้ยนเล็กน้อย (ไม่มี text shaping) ให้เปิดดูก่อนใช้ ใช้เป็นทางสำรองเท่านั้น
