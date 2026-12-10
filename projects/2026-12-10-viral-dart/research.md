# research.md: NASA DART ชนดาวเคราะห์น้อย Dimorphos

วันที่หาข้อมูล: 2026-12-10
ป้าย: ✅ = เปิดอ่านต้นฉบับจาก nasa.gov / science.nasa.gov แล้วตรงตามนี้ | ⚠️ = ยืนยันไม่ครบ (ระบุเหตุผล)

หมายเหตุเครือข่าย: เปิดต้นฉบับไม่ได้ (DNS ถูกบล็อก) คือ jhuapl.edu, dart.jhuapl.edu, nature.com, ntrs.nasa.gov, jpl.nasa.gov, esa.int, pubmed. ข้อมูลที่มาจากเว็บเหล่านี้รู้จากสรุปผลค้นหาเท่านั้น จึงติด ⚠️ พร้อมลิงก์ให้ผู้กำกับเปิดเองด้วย `tools/get.sh`
ข้อเท็จจริงที่ได้จาก nasa.gov / science.nasa.gov เปิดอ่านจริงสำเร็จหมดแล้ว

---

## ข้อเท็จจริงเรียงตามลำดับเล่า

### 1. วันเวลาชน
- ✅ ชนวันที่ 26 ก.ย. 2022 เวลา 19:14 น. EDT (NASA: "announced the successful impact at 7:14 p.m. EDT")
  - แหล่ง: https://www.nasa.gov/news-release/nasas-dart-mission-hits-asteroid-in-first-ever-planetary-defense-test/
- ✅ วันที่ 26 ก.ย. 2022 ยืนยันซ้ำที่ https://science.nasa.gov/mission/dart/
- แปลงเวลาไทย (คำนวณเอง): EDT = UTC-4 ดังนั้น 19:14 EDT = 23:14 UTC = **06:14 น. วันที่ 27 ก.ย. 2022 เวลาไทย (UTC+7)** (การแปลงเป็นเลขคำนวณ ตัวเวลา EDT ✅)
- ⚠️ เวลา UTC แบบละเอียด 23:14:24.183 มาจากหน้า APL (jhuapl.edu เปิดไม่ได้): https://dart.jhuapl.edu/Mission/index.php

### 2. ความเร็วตอนชน
- ✅ NASA: "roughly 14,000 miles (22,530 kilometers) per hour" = **ราว 22,500 กม./ชม.**
  - แหล่ง: https://www.nasa.gov/news-release/nasas-dart-mission-hits-asteroid-in-first-ever-planetary-defense-test/ และ https://www.nasa.gov/solar-system/early-results-from-nasas-dart-mission/
- ⚠️ ค่า ~6.1 กม./วิ (6.1449 ± 0.0003 กม./วิ) มาจาก NTRS / APL (เปิดไม่ได้): https://ntrs.nasa.gov/citations/20230000707
  - เช็กหน่วย: 6.1449 กม./วิ x 3,600 = 22,122 กม./ชม. ขัดกับ NASA 22,530 กม./ชม. เล็กน้อย (ต่างราว 2%) ถ้าพูดในคลิปให้พูดกลมๆ "กว่า 22,000 กม./ชม." ปลอดภัยทั้งสองแหล่ง
  - ห้ามใช้ "6.1 กม./วิ" บนจอ จนกว่าจะเปิดต้นฉบับยืนยัน

### 3. มวลและขนาดยาน
- ✅ NASA: "1,260-pound (570-kilogram) box-shaped spacecraft" = **ราว 570 กก.** (https://www.nasa.gov/news-release/nasas-dart-mission-hits-asteroid-in-first-ever-planetary-defense-test/)
- ⚠️ ค่าละเอียดตอนชน 579.4 ± 0.7 กก. (NTRS, เปิดไม่ได้) และ APL ระบุราว 580 กก. ค่าใช้ 570 หรือ "ราว 570-580 กก." ได้
- ❌ ขนาดยานเทียบตู้เย็น/รถกอล์ฟ/ตู้กดน้ำ: หาไม่เจอในหน้า NASA ที่เปิดได้ ไม่พบแหล่งที่เปรียบเทียบ ห้ามใช้คำเปรียบเทียบจนกว่าจะหาได้ (NASA บอกแค่ "box-shaped")
  - เทียบมวลได้ปลอดภัย: 570 กก. ≈ มวลรถเล็กราว 1 ใน 2 (ไม่ใช่ข้อมูลจากแหล่ง ผู้กำกับตัดสินใจเอง)

### 4. ขนาดเป้าหมาย
- ✅ Dimorphos "just 530 feet (160 meters) in diameter" และ Didymos "2,560-foot (780-meter)" ที่ https://science.nasa.gov/mission/dart/
- ✅ ยืนยันซ้ำ: Dimorphos ~525 ฟุต (160 ม.), Didymos ~2,500 ฟุต (780 ม.) ที่ https://www.nasa.gov/solar-system/darts-final-images-prior-to-impact/
- ⚠️ แหล่งขัดกัน: หน้า https://science.nasa.gov/solar-system/asteroids/didymos/ (อัปเดตทีหลัง) ให้ Dimorphos ~170 ม. (560 ฟุต) และ Didymos ~805 ม. (ครึ่งไมล์) แนะนำพูด "ราว 160 เมตร" หรือ "ราว 160-170 เมตร" และ Didymos "ราว 800 เมตร"
- เทียบ (ไม่ใช่ข้อมูลจากแหล่ง): สนามฟุตบอลมาตรฐานยาวราว 105 ม. 160 ม. ≈ 1.5 สนาม

### 5. รอบโคจรเปลี่ยนเท่าไร
- ✅ ก่อนชน: Dimorphos โคจรรอบ Didymos 11 ชม. 55 นาที
- ✅ ประกาศเบื้องต้น (ต.ค. 2022): สั้นลงเหลือ 11 ชม. 23 นาที เปลี่ยน 32 นาที ± ราว 2 นาที
  - แหล่ง: https://www.nasa.gov/news-release/nasa-confirms-dart-mission-impact-changed-asteroids-motion-in-space/
- ✅ ค่าหลังวิเคราะห์ต่อ: สั้นลง 33 นาที (หน้า https://science.nasa.gov/solar-system/asteroids/didymos/ และ https://www.nasa.gov/solar-system/early-results-from-nasas-dart-mission/)
- ⚠️ ค่า paper Nature 2023: −33.0 ± 1.0 นาที (3σ) (Thomas et al.) https://www.nature.com/articles/s41586-023-05805-2 (เปิดไม่ได้ เห็นผ่านผลค้นหา) และ JPL: 33 นาที 15 วินาที https://www.jpl.nasa.gov/news/nasa-study-asteroids-orbit-shape-changed-after-dart-impact/ (เปิดไม่ได้)
- แนะนำในบท: "สั้นลงราว 32-33 นาที" หรือ "ราว 33 นาที"
- ✅ เป้าขั้นต่ำ NASA: "minimum successful orbit period change ... 73 seconds or more" (= 1 นาที 13 วินาที)
- ✅ NASA: "DART surpassed this minimum benchmark by more than 25 times" (ต้นฉบับ: https://www.nasa.gov/news-release/nasa-confirms-dart-mission-impact-changed-asteroids-motion-in-space/)
  - เช็กเลข (คำนวณเอง): 32 นาที = 1,920 วิ / 73 = 26.3 เท่า; 33 นาที = 1,980 วิ / 73 = 27.1 เท่า ตรงกับ "มากกว่า 25 เท่า" ใช้ **"เกินเป้ากว่า 25 เท่า"** ✅ ปลอดภัยสุด

### 6. ระยะห่างจากโลกตอนชน
- ✅ "within 7 million miles (11 million kilometers) of Earth" (https://www.nasa.gov/news-release/nasas-dart-mission-hits-asteroid-in-first-ever-planetary-defense-test/)
- ✅ Dimorphos "about 6.8 million miles (11 million kilometers)" ตอนชน (https://science.nasa.gov/solar-system/asteroids/didymos/)
- = **ราว 11 ล้าน กม.** (เทียบ: ไกลกว่าดวงจันทร์ราว 29 เท่า คำนวณเอง จากระยะดวงจันทร์ ~384,400 กม. ซึ่งไม่ได้เปิดยืนยันในงานนี้ ⚠️)

### 7. ไม่เป็นภัยต่อโลก / ภาพสุดท้าย
- ✅ "Neither asteroid poses a threat to Earth." (https://www.nasa.gov/news-release/nasas-dart-mission-hits-asteroid-in-first-ever-planetary-defense-test/)
- ✅ กล้อง DRACO (กล้องตัวเดียวของยาน) ช่วยแยกสองดวงและเลือกดวงเล็กเป็นเป้า (ลิงก์เดียวกัน)
- ✅ ภาพสุดท้ายก่อนชน (https://www.nasa.gov/solar-system/darts-final-images-prior-to-impact/):
  - ~2.5 นาทีก่อนชน ที่ 570 ไมล์ (920 กม.): เห็น Didymos กับ Dimorphos เป็นจุดสว่าง (เห็นทั้งคู่ครั้งสุดท้าย)
  - 11 วินาทีก่อนชน ที่ 42 ไมล์ (68 กม.): เห็น Dimorphos ทั้งดวงครั้งสุดท้าย
  - 2 วินาทีก่อนชน ที่ ~7 ไมล์ (12 กม.): ภาพเต็มภาพสุดท้าย เห็นพื้นที่กว้าง ~100 ฟุต (31 ม.)
  - 1 วินาทีก่อนชน ที่ ~4 ไมล์ (~6 กม.): ภาพสุดท้าย (ไม่ครบ ชนระหว่างส่งภาพ) กว้าง ~51 ฟุต (16 ม.)
- ⚠️ "ส่งภาพทุก ~1 วินาที": หน้า NASA ไม่ได้ระบุช่วงเวลาชัด ห้ามพูดเป็นข้อเท็จจริง
- ⚠️ "ไม่มีใครเคยเห็น Dimorphos ชัดๆ ก่อนนาทีสุดท้าย": ไม่มีประโยคนี้ในแหล่งที่เปิดได้ ใช้ได้เฉพาะ "จุดแสงเล็กๆ ก่อนชนไม่ถึง 3 นาที" (ตาม ✅ ภาพ 2.5 นาที)

### 8. หลังชน
- ✅ LICIACube (Light Italian CubeSat for Imaging of Asteroids จาก ASI) แยกจาก DART 15 วันก่อนชน (https://www.nasa.gov/news-release/nasas-dart-mission-hits-asteroid-in-first-ever-planetary-defense-test/)
- ✅ ภาพ LICIACube หลังชน ~2 นาที 40 วินาที ("2 to 3 minutes") ที่ระยะ 53 ไมล์ (85.3 กม.) จากผิว Dimorphos; ดาวเทียมขนาด "shoebox-sized" (https://science.nasa.gov/missions/dart/close-up-views-of-nasas-dart-impact-to-inform-planetary-defense/)
  - ขัดกับ NTRS (ผ่านผลค้นหา ⚠️): ใกล้สุดที่ 168 วิ ที่ ~58 กม. ใช้ "ราว 3 นาทีหลังชน" ได้ ไม่ใช้ตัวเลขยิบย่อย
- ✅ หางเศษหิน: NASA "tens of thousands of miles in length" (https://www.nasa.gov/solar-system/early-results-from-nasas-dart-mission/) เทียบ: ยาวกว่าความยาวเส้นรอบวงโลก (~40,000 กม.)? ต้องไม่สรุปเกินนี้ เพราะ "หลายหมื่นไมล์" ≈ มากกว่า 16,000 กม.
- ⚠️ ">10,000 กม." (Hubble ต.ค. 2022) มาจากผลค้นหา ไม่ได้เปิดหน้าต้นทางที่ระบุตัวเลขนี้ และ ESA (esa.int เปิดไม่ได้) ใช้ "more than 10,000 km" ถ้าจะใช้ ให้พูด "ยาวหลายหมื่นไมล์" หรือ "ยาวกว่า 10,000 กม." (ค่าต่ำสุดปลอดภัยกว่า)
- ✅ เศษหิน: NASA early results: "over two million pounds (one million kilograms)" ที่ถูกขุดกระเด็น (https://www.nasa.gov/solar-system/early-results-from-nasas-dart-mission/) = **อย่างน้อย 1 ล้าน กก.**
- ⚠️ แหล่งขัดกัน: https://science.nasa.gov/missions/dart/close-up-views-of-nasas-dart-impact-to-inform-planetary-defense/ ให้มวลเศษ "35.3 million pounds (16 million kilograms)" (และ 45% ถูกบังไว้ในกลุ่มเมฆ) ตัวเลขต่างกัน 16 เท่า ใช้ได้เฉพาะ "อย่างน้อย 1 ล้านกิโลกรัม" ✅ จนกว่าจะรู้ว่าสองค่าวัดอะไร
- ✅ Hubble เห็นหินลอย 37 ก้อน ขนาด 3-22 ฟุต (~1-7 ม.) ไหลออกจาก Dimorphos ด้วยความเร็ว "little more than a half-mile per hour" (ราว 0.8-1 กม./ชม.) (https://science.nasa.gov/missions/hubble/hubble-sees-boulders-escaping-from-asteroid-dimorphos/)
- ✅ การถ่ายโอนโมเมนตัมแรงกว่าการชนแบบไม่มีเศษหิน "roughly 3.6 times" (ลิงก์ early results) ตรงกับ Nature (β ≈ 3.6 ⚠️ ผ่านผลค้นหา)

### 9. ค่าใช้จ่าย
- ⚠️ ไม่มีหน้า NASA ที่เปิดอ่านได้ระบุราคา
  - APL ว่า ~$325 ล้าน (ผ่านผลค้นหา เปิดไม่ได้)
  - NASA OIG รายงาน IG-22-017: life-cycle ~$330.6 ล้าน (ผ่านผลค้นหา) https://oig.nasa.gov/wp-content/uploads/2024/02/ig-22-017.pdf
  - ค่าปล่อย ~$69 ล้าน (ข่าว NASA 2019 ผ่านผลค้นหา) https://www.nasa.gov/news-release/nasa-awards-launch-services-contract-for-asteroid-redirect-test-mission/
- แปลงบาท (คำนวณเอง สมมติอัตรา 35 บาท/ดอลลาร์ ⚠️ ไม่ใช่อัตราจริงวันนี้ ผู้กำกับตรวจก่อนใช้): 325 ล้านดอลลาร์ ≈ 11,375 ล้านบาท ≈ **ราว 1.1 หมื่นล้านบาท** (330.6 ล้านดอลลาร์ ≈ 11,570 ล้านบาท ผลเดียวกันถ้าปัดเป็น "ราว 1.1 หมื่นล้านบาท")
- ห้ามขึ้นตัวเลขนี้บนจอจนกว่าจะเปิดต้นฉบับ (OIG อยู่ใน nasa.gov แต่ยังไม่ได้ลองเปิดตรงๆ ในรอบนี้)

### 10. Hera (ESA) ข้อมูล ณ 2026-12-10
- ✅ NASA 2022: "Roughly four years from now, the European Space Agency's Hera project is also planned to conduct detailed surveys of both Dimorphos and Didymos." (https://www.nasa.gov/news-release/nasa-confirms-dart-mission-impact-changed-asteroids-motion-in-space/)
- ⚠️ ข้อมูลล่าสุดทั้งหมดมาจาก ESA (esa.int เปิดไม่ได้ เห็นผ่านผลค้นหา):
  - ปล่อย ต.ค. 2024: https://www.esa.int/Space_Safety/Hera/Hera_takes_flight_Didymos_here_we_come
  - ESA ว่าจะถึง Didymos ราว พ.ย. 2026 (เร็วกว่าแผนเดิม 1 เดือน): https://www.esa.int/Space_Safety/Hera/ESA_s_Hera_targets_early_arrival_at_Didymos_asteroids
  - ภาพแรกเห็น Didymos ต.ค. 2026 ที่ ~236,500 กม.: https://esa.int/ESA_Multimedia/Images/2026/10/Destination_sighted_Hera_s_first_glimpse_of_Didymos
  - มีบทความ ESA ไม่ระบุวันที่ว่า Hera อยู่ห่าง ~25-30 กม. ในวงโคจรทรงสี่เหลี่ยม: https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-spacecraft-in-rectangular-orbit-around-target-asteroids
  - จึงยังไม่รู้ว่า ณ วันนี้ Hera ถึงแล้วหรือยัง **ผู้กำกับเปิดเช็กก่อน ห้ามพูดว่า "ถึงแล้ว"** ใช้ได้เฉพาะ "ยานฮีรา (ESA) กำลังไปสำรวจผลที่ตามมา"

### 11. ข้อเท็จจริงแปลก "หา? จริงดิ"
1. ✅ ยานขับเองตอนท้าย ไม่มีคนบังคับ: อัลกอริทึม SMART Nav (Small-body Maneuvering Autonomous Real Time Navigation) นำทางเอง กล้อง DRACO แยกสองดวงแล้วเลือกดวงเล็ก (https://www.nasa.gov/news-release/nasas-dart-mission-hits-asteroid-in-first-ever-planetary-defense-test/) (สัญญาณจากโลกถึงยานช้าเกินคุมสด: ข้อนี้ NASA เขียน "ไม่มี latency ของการนำทางจากพื้นดิน" ตามผลค้นหา ⚠️)
2. ✅ ชนแล้วรูปร่างเปลี่ยน: Dimorphos จากค่อนข้างกลมสมมาตร กลายเป็น "something more like an oblong watermelon" (ลูกแตงโมรี) (https://science.nasa.gov/solar-system/asteroids/didymos/)
3. ✅ ผลแรงกว่ายานเปล่าๆ 3.6 เท่า เพราะเศษหินที่พุ่งออกไปดันกลับ (early results ลิงก์ข้างบน)
4. ✅ Dimorphos เป็น "rubble pile" กองหินหลวมๆ คล้าย Bennu ไม่ใช่ก้อนหินตัน (ลิงก์ Didymos ข้างบน)
5. ✅ ปี 2026 ผลศึกษาพบวงโคจรของคู่ Didymos รอบดวงอาทิตย์เปลี่ยนเพียง "เสี้ยววินาที" (ตามหน้า science.nasa.gov/solar-system/asteroids/didymos/ ที่เปิดอ่านแล้ว แต่ไม่ได้อ่าน paper ต้นฉบับ)
6. ✅ LICIACube ดาวเทียมจิ๋วขนาดกล่องรองเท้า ตามถ่ายชนได้ที่ระยะ ~85 กม.
7. ✅ ผ่านไป ~285 ชั่วโมง Hubble ยังเห็นหางเศษ (ภาพ 8 ต.ค. 2022; https://www.nasa.gov/news-release/nasa-confirms-dart-mission-impact-changed-asteroids-motion-in-space/)

---

## ประเด็นน่าสนใจสำหรับ hook (3-5)
1. ยาน 570 กก. ชนก้อนหินที่ความเร็วกว่า 22,000 กม./ชม. แล้ว "ทำให้ดาวเคราะห์น้อยรูปร่างเปลี่ยน" (✅)
2. เป้าหมาย NASA แค่ 73 วินาที แต่ทำได้ราว 33 นาที = เกินกว่า 25 เท่า (✅)
3. ชนที่ระยะ 11 ล้าน กม. ยานขับเองตอนท้าย ไม่มีคนในห้องควบคุมกดสั่ง (✅)
4. วินาทีสุดท้าย: ภาพสุดท้ายถ่ายก่อนชน 1 วินาที แล้วสัญญาณตัด (✅ "ชนระหว่างส่งภาพ")
5. ถ้าวันหนึ่งมีก้อนหินพุ่งเข้าหาโลก นี่คือการซ้อมครั้งแรกของมนุษย์ (✅ NASA เรียก first-ever planetary defense test)

## ภาพที่ควรใช้ (คำค้นอังกฤษสำหรับ footage)
- asteroid in space close up
- spacecraft launch Falcon 9 night
- Earth from space rotating
- Hubble telescope space
- asteroid impact explosion space
- NASA DART final image Dimorphos (ภาพ NASA โดเมนสาธารณะ ตรวจไลเซนส์ก่อนใช้ ห้ามโลโก้ NASA/APL ตามกฎ channel)
- debris tail asteroid comet
- satellite orbiting planet
- stopwatch countdown close up

หมายเหตุ: ห้ามภาพถ่ายทอดสด/โลโก้/เพลงติดลิขสิทธิ์ตาม CLAUDE.md

## ด่านหัวข้อ
ตัวเลขว้าว: ยาน 570 กก. ชน Dimorphos ที่กว่า 22,000 กม./ชม. วงโคจรสั้นลงราว 33 นาที เกินเป้า 73 วินาทีกว่า 25 เท่า (✅ NASA: 22,530 กม./ชม.; 32-33 นาที; >25 เท่า) ส่วน "6.1 กม./วิ" และ "ราคา ~1.1 หมื่นล้านบาท" ยังเป็น ⚠️
เดิมพัน: ถ้ามีก้อนหินพุ่งเข้าหาโลกจริง มนุษย์ต้องรู้ล่วงหน้าและเบี่ยงทัน นี่คือการซ้อมจริงครั้งแรก (ไม่มีภัยต่อโลกในการทดสอบนี้ ✅)
ภาพ: assets/footage/draco.mp4, assets/footage/liciacube.mp4, assets/footage/hubble_tail.mp4, assets/footage/launch.mp4

- ✅ ช่วงท้ายยานเล็งเองด้วย SMART Nav ไม่มีคนบังคับ: https://www.nasa.gov/solar-system/smart-nav-giving-spacecraft-the-power-to-guide-themselves/ (เพิ่มโดยผู้กำกับตาม gate2)
- ✅ ภาพห้องควบคุม APL คืนชน 26 ก.ย. 2022 (NASA DART Recap Video, ป้าย "DART impacts asteroid Dimorphos")
