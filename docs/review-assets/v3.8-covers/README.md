# v3.8 ปกภาพจริงตัดต่อ: ตัวอย่าง 3 ตอน (ก่อน/หลัง) · 2026-11-30 (รอบ 4 follow-up หลังห้องตรวจรอบ 3)

ผู้ใช้: "ปกโคตรจะกากเลยปกติอะ ใช้ภาพต่างๆ มาตัดต่อ ทำสี ลูกเล่นให้โดดเด่น วางจัด Layout ให้ดี" แบบที่ชอบ = ปกทะเลทราย (handoff `claude/sleepy-lovelace-ibes4q`) + ปก A never-colonized
รอบ 4 (ห้องตรวจรอบ 3 @1beedd1): เลิกใช้ภาพเด็ก pixabay 694654 (บัญชีโปรโมตคลินิก เสี่ยงไลเซนส์) แปรงฟัน B = ผู้หญิงชุดคลุมแปรงฟัน, ทะเลทราย B = ผู้หญิงหมวกไหมพรมเป่ามือหนาว (ไม่หัวเราะ), แปรงฟัน A ครอปใหญ่ขึ้น, ใหม่ `*-edge-<a|b>.png` = ขอบตัวเด่น x2 ที่ดูด้วยตาแล้วทุกปก · รอบ 3 แก้ตามห้องตรวจรอบ 2 (@9ebfb85 เฉลี่ย 7.2): เปลี่ยนตัวเด่นแปรงฟัน A/B + ทะเลทราย B, ขนลุก A แมวครบตัว + วงซูมผิวขนลุกชัด, ทุก cut-out ถูก defringe (ไม่มีวงขาว/เทาจากพื้นสตูดิโอ) · รอบ 2 (5.8/10): **A/B คนละตัวเด่นทุกตอน**, ตัวเด่นกลืนฉาก (light wrap + ย้อมโทนฉาก + เงาสัมผัส แทนออร่าดำ), ลูกศรชี้สิ่งที่ข้อความพูดถึง, ภาพตรงความหมาย

ทำด้วยระบบใหม่ทั้งหมด: `tools/cover_photos.py` → `look.json` covers[] → `templates/brainrot-v3/cover.html` → `tools/cover_shot.js` → `tools/cover_check.py --final` (ผ่านทั้ง 6 ภาพ)
ข้อความใช้ข้อความเดิมของตอน (ทะเลทราย A = ข้อความที่ผู้ใช้อนุมัติ) · **ไม่ได้แตะ `projects/` ของตอนเหล่านี้** ทำในโฟลเดอร์ชั่วคราวแล้วคัดลอกผลมาที่นี่

| ตอน | ปก A | ปก B |
|---|---|---|
| ทะเลทราย | `split` อูฐคร่อมรอยต่อ ฟ้าดาว (ตอนดึก) / ทรายแดดจ้า (ตอนบ่าย) | `zoom` ผู้หญิงหมวกไหมพรมเป่ามือหนาวใต้ฟ้าดาว + วงซูมทรายร้อนตอนบ่าย ลูกศรจากวงไปที่คนหนาว |
| แปรงฟัน | `zoom` ผู้หญิงแปรงฟันไฟฟ้า (ครอปใหญ่) + วงยาสีฟัน ลูกศรชี้แปรงในปาก | `hero` ผู้หญิงชุดคลุมแปรงฟันในห้องน้ำ ป้าย "ถุยพอ ไม่ต้องบ้วน" ลูกศรชี้ปาก |
| ขนลุก | `zoom` แมวหลังโก่งขนพองครบตัว + วงซูมผิวคนขนลุก (ตุ่ม) ลูกศรจากวงไปขนแมว | `hero` คนฟังเพลงน้ำตาไหล ใส่หูฟัง ป้าย "ท่อนนี้แหละ!" ลูกศรชี้หูฟัง |

ภาพรวม: `all-before-after.jpg` (ปกเดิม / A / B) · ต่อตอน: `*-before-after.jpg` (มีขนาด 200 px) · ปกเต็ม: `*-after-a.jpg`, `*-after-b.jpg` · ปกเดิม: `*-before-a.jpg`
สเปก: `*-look-covers.json` (ใส่ใน look.json ของตอนได้เลย) · เครดิต/ไลเซนส์/ป้าย AI: `*-photos.json` (`covers/photos/` ไม่อยู่ใน git: `python3 tools/cover_photos.py restore <project>`)

## เครดิตภาพ (Pixabay Content License ทั้งหมด, `isAiGenerated=false` ทุกภาพ; ครอป ปรับสี ตัดต่อรวมภาพ; "ตัดพื้น" = ตัดพื้นหลัง)
- ทะเลทราย: อูฐ Alcantrez https://pixabay.com/photos/camel-desert-sahara-artiodactyla-5778750/ (ตัดพื้น) · ฟ้าดาว farahjamalalfatly https://pixabay.com/photos/astronomy-galaxy-moon-sky-space-3281138/ · เนินทราย Wolfgang_Hasselmann https://pixabay.com/photos/desert-sahara-sand-landscape-dry-4134918/ · ผู้หญิงหนาว PublicDomainPictures https://pixabay.com/photos/girl-cold-freeze-woman-hat-winter-15715/ (ตัดพื้น)
- แปรงฟัน: ผู้หญิงแปรงฟัน slavoljubovski https://pixabay.com/photos/teeth-brushing-teeth-dentist-4818757/ (ตัดพื้น) · ผู้หญิงชุดคลุมแปรงฟัน Tumisu https://pixabay.com/photos/brushing-teeth-tooth-brush-woman-4808503/ (ตัดพื้น, `--shrink 3`) · ห้องน้ำ 23555986 https://pixabay.com/photos/bathroom-real-estate-interior-house-8385147/ · แปรง+ยาสีฟัน AS_Photography https://pixabay.com/photos/toothpaste-toothbrush-white-1786388/
- ขนลุก: แมว artellliii72 https://pixabay.com/photos/cat-tabby-pet-feline-animal-fur-6522126/ (ตัดพื้น) · ผิวขนลุก kropekk_pl https://pixabay.com/photos/leather-shell-skin-goose-418266/ · ไฟประดับ Mylene2401 https://pixabay.com/photos/fairy-lights-christmas-template-7664142/ · คนฟังเพลง Alessandra_Ceja19 https://pixabay.com/photos/woman-tears-headphones-cry-music-5725319/ (ตัดพื้น) · แสงฟ้าพื้นหลัง PublicDomainPictures https://pixabay.com/photos/abstract-background-blue-bright-19187/

## ผล cover_check (--final) และสิ่งที่ต้องรู้ตรงๆ
- ทั้ง 6 ภาพ `cover: OK`; WARN 1 จุด: ขนลุก B ขอบผม/หูฟังวัดได้ว่า "เอียงไปทางสีพื้นเดิม" (66) เปิดดูขอบบนพื้นมืดแล้วสะอาด (เป็นขอบสว่างของหูฟัง/ผมเอง) = WARN ทำงานตามที่ออกแบบ (ให้คนดู ไม่บล็อก)
- ปกเดิม 6 ภาพของ 3 ตอนนี้ตกเกณฑ์ภาพใหม่ทุกภาพ; เปิดดูเต็มขนาดทุกภาพแล้ว
- ขอบตัวเด่นทุกปกดูจาก `*-edge-*.png` แล้ว (`edge_checked: true`): แปรงฟัน B เจอเส้นขาวทึบที่ขอบซ้ายชุดคลุม + ชิ้นผ้าลายจากพื้นเดิม → `--shrink 3` + เลื่อนให้พ้นกรอบ ก่อนส่ง
- จุดอ่อนที่รู้: ทะเลทราย B ความหมาย "บ่ายร้อน→คืนหนาว" ต้องอ่านป้าย+วงคู่กัน
- คะแนน ≥8 เป็นเป้า ยังไม่ได้วัดโดยห้องตรวจ/ผู้ใช้
