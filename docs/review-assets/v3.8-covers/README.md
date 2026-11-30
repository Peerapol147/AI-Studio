# v3.8 ปกภาพจริงตัดต่อ: ตัวอย่าง 3 ตอน (ก่อน/หลัง) · 2026-11-30

ผู้ใช้: "ปกโคตรจะกากเลยปกติอะ ใช้ภาพต่างๆ มาตัดต่อ ทำสี ลูกเล่นให้โดดเด่น วางจัด Layout ให้ดี" แบบที่ชอบ = ปกทะเลทราย (handoff `claude/sleepy-lovelace-ibes4q`) + ปก A never-colonized

ทำด้วยระบบใหม่ทั้งหมด: `tools/cover_photos.py` (หา/ไลเซนส์/ป้าย AI/ตัดพื้น) → `look.json` covers[] → `templates/brainrot-v3/cover.html` → `tools/cover_shot.js` → `tools/cover_check.py --final` (ผ่านทั้ง 3 ตอน)
ข้อความปก A ใช้ข้อความเดิมของตอน (ทะเลทรายใช้ข้อความที่ผู้ใช้อนุมัติ) เพื่อเทียบที่หน้าตาอย่างเดียว · **ไม่ได้แตะ `projects/` ของตอนเหล่านี้** ทำในโฟลเดอร์ชั่วคราวแล้วคัดลอกผลมาที่นี่

| ตอน | layout ปก A | ก่อน → หลัง | ปก B (แบบที่ 2 สำหรับ A/B) |
|---|---|---|---|
| ทะเลทรายหนาวตอนกลางคืน | `split` อูฐคร่อมรอยต่อ ฟ้าดาว (หนาว) / ทรายแดดจ้า (ร้อน) | `desert-before-after.jpg` | `hero` อูฐใต้ฟ้าดาว |
| แปรงฟันแล้วบ้วนน้ำ | `zoom` คนแปรงฟัน + วงซูมยาสีฟัน + ลูกศรวาดมือชี้ปาก | `brush-before-after.jpg` | `hero` |
| ขนลุก | `hero` แมวพองขนหลังโก่ง บนผิวขนลุก | `goosebumps-before-after.jpg` | `versus` ขนคน / ขนแมว |

ภาพรวม: `all-before-after.jpg` · ปกเต็ม: `*-after-a.jpg`, `*-after-b.jpg` · ย่อ 200 px: `*-after-*-200.png` · ปกเดิม: `*-before-a.jpg`
สเปก: `*-look-covers.json` (ใส่ใน look.json ของตอนได้เลย) · เครดิต/ไลเซนส์/ป้าย AI: `*-photos.json`

## เครดิตภาพ (Pixabay Content License ทั้งหมด, `isAiGenerated=false` ทุกภาพ)
- ทะเลทราย: อูฐ Alcantrez https://pixabay.com/photos/camel-desert-sahara-artiodactyla-5778750/ (ตัดพื้นหลัง) · ฟ้าดาว farahjamalalfatly https://pixabay.com/photos/astronomy-galaxy-moon-sky-space-3281138/ · เนินทราย Wolfgang_Hasselmann https://pixabay.com/photos/desert-sahara-sand-landscape-dry-4134918/
- แปรงฟัน: คนแปรงฟัน PublicDomainPictures https://pixabay.com/photos/brush-oral-care-clean-dental-18729/ (ตัดพื้นหลัง) · ห้องน้ำ 23555986 https://pixabay.com/photos/bathroom-real-estate-interior-house-8385147/ · แปรง+ยาสีฟัน AS_Photography https://pixabay.com/photos/toothpaste-toothbrush-white-1786388/
- ขนลุก: แมว artellliii72 https://pixabay.com/photos/cat-tabby-pet-feline-animal-fur-6522126/ (ตัดพื้นหลัง) · ผิวขนลุก physicsgirl https://pixabay.com/photos/goosebumps-cold-arm-885563/
ทุกภาพ: ครอป ปรับสี ตัดต่อรวมภาพ (ภาพประกอบปก ไม่ใช่ภาพถ่ายต่อเนื่องจริง)

## ผล cover_check (--final) และสิ่งที่ต้องรู้ตรงๆ
- ทั้ง 3 ตอน `cover: OK`; WARN: ขนลุก ปก A ฉากหลังผิวขยาย 2.1 เท่า, ปก B ภาพแมวเต็มขยาย 2.3 เท่า (Pixabay ให้ไม่เกิน 1280 px) เปิดดูเต็มขนาดแล้ว ฉากหลังมีเงา/เกรนกลบ ไม่เห็นแตก
- ปกเดิม 6 ภาพของ 3 ตอนนี้ **ตกเช็กใหม่ทุกภาพ** ด้วยเกณฑ์ภาพอย่างเดียว (พื้นเรียบ 30-57%, สีจืด 41-47, สว่างเฉลี่ย 0.60-0.81)
- ปกทะเลทรายแบบที่ผู้ใช้อนุมัติ (handoff) วัดได้ พื้นเรียบ 9% สี 95 → ผ่านเกณฑ์ใหม่ (เกณฑ์ตั้งจากของจริงที่ผู้ใช้ตีตก/อนุมัติ)
- ตัดพื้นใช้ rembg `birefnet-general-lite` (u2net ตัดแมว/เสื้อขาวเป็นรู) ขอบละเอียดพอที่ขนาดมือถือ แต่ซูมเต็มยังเห็นขอบขนแมว/ขนอูฐนุ่มกว่าจริงเล็กน้อย
- ปก B ขนลุก (versus) ข้อความ "ฟังเพลงแล้วขนลุก" ไม่ตรงกับภาพแมว: เป็นตัวอย่าง layout เท่านั้น ถ้าใช้จริงควรหาภาพคนใส่หูฟังมาแทนฝั่งซ้าย
