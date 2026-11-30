# v3.8 ปกภาพจริงตัดต่อ: ตัวอย่าง 3 ตอน (ก่อน/หลัง) · 2026-11-30 (รอบ 2 หลังห้องตรวจ)

ผู้ใช้: "ปกโคตรจะกากเลยปกติอะ ใช้ภาพต่างๆ มาตัดต่อ ทำสี ลูกเล่นให้โดดเด่น วางจัด Layout ให้ดี" แบบที่ชอบ = ปกทะเลทราย (handoff `claude/sleepy-lovelace-ibes4q`) + ปก A never-colonized
รอบ 2 แก้ตามห้องตรวจ (`docs/review-v3.8-covers.md` บน `claude/review-v3.8-covers`, เฉลี่ย 5.8/10): **A/B คนละตัวเด่นทุกตอน**, ตัวเด่นกลืนฉาก (light wrap + ย้อมโทนฉาก + เงาสัมผัส แทนออร่าดำ), ลูกศรชี้สิ่งที่ข้อความพูดถึง, ภาพตรงความหมาย

ทำด้วยระบบใหม่ทั้งหมด: `tools/cover_photos.py` → `look.json` covers[] → `templates/brainrot-v3/cover.html` → `tools/cover_shot.js` → `tools/cover_check.py --final` (ผ่านทั้ง 6 ภาพ)
ข้อความใช้ข้อความเดิมของตอน (ทะเลทราย A = ข้อความที่ผู้ใช้อนุมัติ) · **ไม่ได้แตะ `projects/` ของตอนเหล่านี้** ทำในโฟลเดอร์ชั่วคราวแล้วคัดลอกผลมาที่นี่

| ตอน | ปก A | ปก B | แก้จากรอบ 1 |
|---|---|---|---|
| ทะเลทราย | `split` อูฐคร่อมรอยต่อ ฟ้าดาว (ตอนดึก) / ทรายแดดจ้า (ตอนบ่าย) | `zoom` ผู้หญิงห่มผ้ากอดตัวหนาวใต้ฟ้าดาว + วงซูมทรายร้อนตอนบ่าย ลูกศรจากวงไปที่คนหนาว | B เดิมอูฐตัวเดิม + ลูกศรชี้ตาอูฐ |
| แปรงฟัน | `zoom` คนแปรงฟัน + วงยาสีฟัน ลูกศรชี้ปาก/แปรง | `hero` คู่รักแปรงฟันตอนเช้า (คนละคนกับ A) ป้าย "ถุยพอ ไม่ต้องบ้วน" ลูกศรชี้ปาก/แปรง | B เดิมคนเดียวกับ A |
| ขนลุก | `zoom` แมวหลังโก่งขนพอง + วงซูมผิวคนขนลุก (ขนตั้ง/ตุ่ม) ลูกศรจากวงไปขนแมว | `hero` คนฟังเพลงน้ำตาไหล ใส่หูฟัง ป้าย "ท่อนนี้แหละ!" ลูกศรชี้หูฟัง | A เดิมผิวขยายเป็นผนังส้ม, B เดิม "ขนคน" เป็นขาแมว |

ภาพรวม: `all-before-after.jpg` (ปกเดิม / A / B) · ต่อตอน: `*-before-after.jpg` (มีขนาด 200 px) · ปกเต็ม: `*-after-a.jpg`, `*-after-b.jpg` · ปกเดิม: `*-before-a.jpg`
สเปก: `*-look-covers.json` (ใส่ใน look.json ของตอนได้เลย) · เครดิต/ไลเซนส์/ป้าย AI: `*-photos.json` (`covers/photos/` ไม่อยู่ใน git: `python3 tools/cover_photos.py restore <project>`)

## เครดิตภาพ (Pixabay Content License ทั้งหมด, `isAiGenerated=false` ทุกภาพ; ครอป ปรับสี ตัดต่อรวมภาพ)
- ทะเลทราย: อูฐ Alcantrez https://pixabay.com/photos/camel-desert-sahara-artiodactyla-5778750/ (ตัดพื้น) · ฟ้าดาว farahjamalalfatly https://pixabay.com/photos/astronomy-galaxy-moon-sky-space-3281138/ · เนินทราย Wolfgang_Hasselmann https://pixabay.com/photos/desert-sahara-sand-landscape-dry-4134918/ · ผู้หญิงห่มผ้า Surprising_Media https://pixabay.com/photos/woman-pretty-portrait-looking-side-7607695/ (ตัดพื้น)
- แปรงฟัน: คนแปรงฟัน PublicDomainPictures https://pixabay.com/photos/brush-oral-care-clean-dental-18729/ (ตัดพื้น) · ห้องน้ำ 23555986 https://pixabay.com/photos/bathroom-real-estate-interior-house-8385147/ · แปรง+ยาสีฟัน AS_Photography https://pixabay.com/photos/toothpaste-toothbrush-white-1786388/ · คู่รักแปรงฟัน Icons8_team https://pixabay.com/photos/morning-young-couple-woman-man-3436657/ (ตัดพื้น)
- ขนลุก: แมว artellliii72 https://pixabay.com/photos/cat-tabby-pet-feline-animal-fur-6522126/ (ตัดพื้น) · ผิวขนลุก physicsgirl https://pixabay.com/photos/goosebumps-cold-arm-885563/ · ไฟประดับ Mylene2401 https://pixabay.com/photos/fairy-lights-christmas-template-7664142/ · คนฟังเพลง Alessandra_Ceja19 https://pixabay.com/photos/woman-tears-headphones-cry-music-5725319/ (ตัดพื้น) · แสงฟ้าพื้นหลัง PublicDomainPictures https://pixabay.com/photos/abstract-background-blue-bright-19187/

## ผล cover_check (--final) และสิ่งที่ต้องรู้ตรงๆ
- ทั้ง 6 ภาพ `cover: OK` ไม่มี WARN; ปกเดิม 6 ภาพของ 3 ตอนนี้ตกเกณฑ์ภาพใหม่ทุกภาพ
- เปิดดูเต็มขนาดทุกภาพแล้ว; ที่ยังรู้สึกว่าอ่อนสุด: ทะเลทราย B (ความหมาย "บ่ายร้อน → คืนหนาว" อยู่ที่วงซูม+ป้าย ต้องอ่านป้ายถึงเข้าใจ) และแปรงฟัน B (ห้องน้ำค่อนข้างสว่าง ผ่านเกณฑ์แต่ไม่เข้มเท่าภาพอื่น)
- วงซูมขนลุก A: ตุ่มขนลุกเห็นชัดที่ขนาดเต็ม ที่ 200 px เห็นเป็นผิวมีขนตั้ง
- ผู้ใช้ยังไม่ได้ให้คะแนนรอบนี้ (คะแนน ≥8 เป็นเป้าของห้องวางแผน ไม่ใช่ผลวัด)
