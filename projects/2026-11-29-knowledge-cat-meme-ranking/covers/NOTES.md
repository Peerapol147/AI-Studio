# ปก v3.8: จัดอันดับมีมแมว (A/B, 2026-12-01)

| ไฟล์ | ขนาด | แนว |
|---|---|---|
| `cover-a.jpg` / `cover-a-1280x720.jpg` | 1080x1920 / 1280x720 | **rank**: ควันม่วง, แมวเยอรมันตัดพื้นใหญ่ล่าง (#2), Pop Cat #5 / Maxwell #4 / Keyboard Cat #3 ตัดพื้นวางซ้อน, การ์ด "?" เรืองแสง = #1 · "จัดอันดับ*มีมแมว* / ที่ 1 คือใคร?" |
| `cover-b.jpg` / `cover-b-1280x720.jpg` | 1080x1920 / 1280x720 | **popnyan**: ฟ้าดาว, Pop Cat ตัดพื้นใหญ่, Nyan Cat บินผ่านเหนือหัว + ลูกศรชี้ · "มีมดังทั่วโลก / บางตัว*ไม่ใช่แมวจริง*" (จริงตาม research: Nyan = ภาพวาด, Maxwell = โมเดล 3 มิติ) |

ทำซ้ำ (เครื่องมือจาก `claude/stoic-cray-6z2ajs` @f0b204d, ไม่ merge):
`tools/cover_photos.py restore` ใช้ไม่ได้กับภาพนิ่งมีม → คัดลอกจาก `review/cover-stills/` ลง `covers/photos/` (popcat ครอป x<560 เพราะติดขอบประตู) แล้ว cutout
(popcat/german: rembg birefnet-general, keyboard: u2net, maxwell: alpha green screen เดิม + defringe, nyan: key สีฟ้า)
→ `node <stoic>/tools/cover_shot.js video/cover-v38.html covers a,b` → `node video/cover_land.js video/cover-v38.html covers` (1280x720)
→ `python3 <stoic>/tools/cover_check.py <project> --final`

ผล cover_check --final: ข้อความ/layout/ขนาด 200 px/contrast/สี/ความสว่าง **ผ่าน**, ดูขอบ edge-a/edge-b แล้ว (edge_checked)
ERROR ที่เหลือ (รู้แล้ว ไม่ใช่ปัญหาที่แก้ได้ในปก):
- `source` ภาพมีม = `youtube-still` (เครื่องมือรู้จักแค่ pixabay/smithsonian/wikimedia; ตัวมีมเองหาในคลังฟรีไม่ได้ ใช้ฟุตเทจเดียวกับในคลิป ดู footage-sources.tsv)
- แมวเยอรมัน "looks like flat clip-art": ต้นฉบับเป็นวิดีโอเบลอ (ภาพจริง ไม่ใช่คลิปอาร์ต) เพิ่มความคมแล้ว; ถ้าอยากคมกว่านี้ต้องได้เฟรมที่ชัดกว่าจากห้อง Footage
WARN: Nyan ขยาย 2.0x (pixel art ใช้ `image-rendering: pixelated` ไม่แตก)

เครดิตพื้นหลัง (ใส่ใน upload.md):
- ปก: Milky Way in the night sky photo by Pexels via Pixabay (Pixabay Content License) https://pixabay.com/photos/stars-sky-night-starry-night-1845852/
- ปก: Abstract purple smoke background photo by valoivsku via Pixabay (Pixabay Content License) https://pixabay.com/photos/disco-party-smoke-stage-4721188/
