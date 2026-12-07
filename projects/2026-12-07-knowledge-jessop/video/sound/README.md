# sound/: เพลงประกอบ (ยังไม่มี)

เพลง = เพลงที่ห้องดึงฟุต/ฝ่ายเสียงส่งมา (FOOTAGE-REQUEST ข้อ 3) ห้าม Mixkit

## ขั้นตอนตอนเพลงมาถึง
1. วางไฟล์ไว้ที่ `projects/2026-12-07-knowledge-jessop/assets/audio/music.<ext>` (mp3 โดน gitignore อยู่แล้ว) จดชื่อเพลง/ศิลปิน/ลิงก์/ไลเซนส์ใน `urls.tsv`
2. beat grid: `python3 tools/beats.py ...` → `assets/audio/beats.json`
3. เลื่อนจุดตัดลงจังหวะ: แก้ `start`/`end` ใน `video/shots.json` (ช็อตต้องต่อกันพอดี; build จะหยุดถ้าไม่ต่อ) ขยับได้ไม่เกิน ~0.15 วิจากเวลาเดิม และอย่าข้ามคำที่ช็อตนั้นพูดถึง (ดู `say`) → `python3 build.py`
4. มิกซ์จริงทำหลังเรนเดอร์ด้วย `tools/sound_pass_vo.py` (ดั๊กใต้เสียงพากย์ตามสูตร ~20 dB ต่ำกว่าเสียงพูด)
5. (ไม่บังคับ) ถ้าอยากได้ยินเพลงใน preview: สร้าง `video/sound/music.json`
   `{"file": "assets/music.mp3", "volume": 0.08, "start": 0, "media_start": 0}` และคัดลอกเพลงไป `video/assets/music.mp3`
   build จะใส่ `<audio id="music">` ให้ — ลบไฟล์นี้ก่อนเรนเดอร์ส่ง ถ้าจะมิกซ์ด้วย sound_pass_vo.py (กันเพลงซ้อนสองชั้น)
