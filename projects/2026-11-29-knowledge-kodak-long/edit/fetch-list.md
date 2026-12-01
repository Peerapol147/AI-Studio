# Fetch list — ฟุตเทจยืม (archive/news) สำหรับห้องบนเครื่องผู้ใช้

คลิปยาวธุรกิจ: ผู้ใช้ยอมรับความเสี่ยงใช้ภาพข่าว/สารคดีของคนอื่น (style-long.md ข้อ 5b) · ความยาวต่อช่วงตาม shots.json (ห้องวางแผนยกเลิกเพดาน 5-8 วิ) · ตัดเสียงเดิมทิ้งเสมอ · ทำสี/ครอปโลโก้สถานี/การ์ดขอบมน/มีกราฟิกทับ · ห้ามใช้ทั้งก้อน

## วิธีโหลด (บนเครื่องผู้ใช้)

```bash
bash tools/fetch-shots.sh projects/2026-11-29-knowledge-kodak-long/edit/news-shots.tsv ./footage-news --max-height=1080   # ลอง --dry-run ก่อน
# ถ้าแถวไหนเสีย/ภาพไม่ตรง → ใช้แถวสำรองใน news-shots-backup.tsv (รหัสเดียวกัน + b1/b2)
```

- `tools/fetch-shots.sh` อยู่บน branch `claude/ep-2026-11-27-never-colonized` (ยังไม่ merge) — `git show origin/claude/ep-2026-11-27-never-colonized:tools/fetch-shots.sh > tools/fetch-shots.sh`
- เวลา in-out ส่วนใหญ่ **ประมาณ** (หน้า watch ของ YouTube เปิดจากคลาวด์ไม่ได้) → เปิดดูก่อนตัด แล้วเลื่อนช่วงให้ได้ภาพที่ตรง 'ภาพ' ในตาราง ความยาวที่ต้องใช้จริงดูคอลัมน์ 'วิที่ใช้'
- ลิงก์ทุกอันตรวจด้วย YouTube oEmbed แล้ว (HTTP 200, 2026-12-01) รายละเอียดชื่อคลิป/ช่อง/โลโก้ที่ต้องครอป/คำค้นสำรอง อยู่ในส่วน 'รายละเอียดแหล่ง' ด้านล่าง
- จดทุกไฟล์ใน `assets/CREDITS.md` หัวข้อ 'ภาพข่าว/สารคดี (ผู้ใช้รับความเสี่ยง)' + ใส่เครดิตในคำอธิบายคลิป

## ช็อตที่ต้องใช้ (เวลา voice_clean)

| ช็อต | เวลาในคลิป | วิที่ใช้ | ภาพ | แถว TSV | ลิงก์ | in-out (ประมาณ) |
|---|---|---|---|---|---|---|
| s001 | 0:00.00-0:06.40 | 6.4 | Sasson กับกล้องต้นแบบ 1975 (ช่วงเห็นตัวกล้อง/มือกดชัตเตอร์) เกรดมืดอุ่น การ์ดขอบมน | A01 | https://www.youtube.com/watch?v=nU9dXqjdRNI | 00:00:40-00:00:48 |
| s007 | 0:30.40-0:35.10 | 4.7 | ข่าวทีวี Kodak ยื่น Chapter 11 (ม.ค. 2012) ครอปโลโก้สถานี การ์ดขอบมน | A10 | https://www.youtube.com/watch?v=FdlwRJcyYkE | 00:00:03-00:00:10 |
| s012 | 0:48.63-0:51.31 | 2.7 | ฟุตเทจเก่ายุคแรกของ Eastman/Kodak (โรงงาน/แผ่นกระจกรับภาพ) | A02 | https://www.youtube.com/watch?v=PeS4D8En6jw | 00:00:05-00:00:12 |
| s024 | 1:44.62-1:49.60 | 5.0 | ฟุตเทจคนยุคเก่าถ่ายรูปด้วย Brownie | A03 | https://www.youtube.com/watch?v=qmspSKv9oU8 | 00:00:10-00:00:17 |
| s031 | 2:15.26-2:20.64 | 5.4 | โฆษณาฟิล์ม Kodak ทางทีวียุค 60s-80s (ครอบครัวถ่ายรูป) | A04 | https://www.youtube.com/watch?v=DtFwLNBTjBA | 00:00:20-00:00:28 |
| s039 | 2:58.73-3:04.57 | 5.8 | ร้านล้างรูป/มินิแล็บยุค 90 (ถ้ามีโฆษณาไทยยิ่งดี) | A05 | https://www.youtube.com/watch?v=B5IUIKLPJNA | 00:00:04-00:00:11 |
| s047 | 3:33.16-3:39.53 | 6.4 | Sasson โชว์กล้องต้นแบบ (ช่วงเห็นชิ้นส่วน/ด้านข้าง) | A01b1 | https://www.youtube.com/watch?v=wfnpVRiiwnM | 00:01:00-00:01:08 |
| s053 | 4:05.36-4:09.60 | 4.2 | Sasson ให้สัมภาษณ์ (ช่วงพูดถึงผู้บริหาร) | A01b2 | https://www.youtube.com/watch?v=2yDLEBsThvk | 00:13:16-00:13:24 |
| s071 | 5:30.53-5:35.26 | 4.7 | พิธีเปิดโอลิมปิก LA 1984 | A07 | https://www.youtube.com/watch?v=QcWF96wSjGM | 00:00:05-00:00:12 |
| s076 | 5:56.19-6:00.50 | 4.3 | โฆษณา/บอลลูน Fuji ในโอลิมปิก 1984 | A07b1 | https://www.youtube.com/watch?v=KwRntVMOZRQ | 00:00:20-00:00:28 |
| s085 | 6:34.50-6:39.03 | 4.5 | โฆษณาทีวี Kodak EasyShare | A08 | https://www.youtube.com/watch?v=aErkioNmz68 | 00:00:10-00:00:17 |
| s089 | 6:55.92-7:00.35 | 4.4 | EasyShare โฆษณา ช่วงสดใส | A08b1 | https://www.youtube.com/watch?v=ROaXDvyyum0 | 00:00:05-00:00:12 |
| s096 | 7:27.60-7:31.61 | 4.0 | Steve Jobs เปิดตัว iPhone (Macworld 2007) | A09 | https://www.youtube.com/watch?v=MnrJzXM7a6o | 00:02:25-00:02:32 |
| s100 | 7:50.82-7:54.14 | 3.3 | ตึกใน Kodak Park ถูกระเบิดรื้อถอน | A15 | https://www.youtube.com/watch?v=GKGz52xmtx8 | 00:01:00-00:01:07 |
| s102 | 7:57.40-8:02.79 | 5.4 | ข่าวทีวี Kodak ยื่นล้มละลาย ซูมพาดหัว/ตัววิ่ง | A10b1 | https://www.youtube.com/watch?v=FlDOWwdAdTs | 00:00:05-00:00:12 |
| s110 | 8:45.00-8:49.47 | 4.5 | Kodak Park รื้อถอน อีกช่วง | A15b1 | https://www.youtube.com/watch?v=daT7id6021w | 00:00:08-00:00:15 |
| s112 | 8:55.63-9:00.60 | 5.0 | ข่าวทีวี Facebook ซื้อ Instagram | A11 | https://www.youtube.com/watch?v=rcGgPoGDTOY | 00:00:03-00:00:10 |
| s123 | 9:55.42-9:59.35 | 3.9 | Komori/Fujifilm สารคดีหรือสัมภาษณ์ | A14 | https://www.youtube.com/watch?v=6sE1Oe_9Tv0 | 00:00:05-00:00:12 |
| s128 | 10:17.92-10:23.30 | 5.4 | โฆษณา Astalift | A13 | https://www.youtube.com/watch?v=u0QkR4snxzA | 00:00:04-00:00:11 |

ID ที่ไม่มีในตารางช็อต แต่หาไว้เป็นทางเลือก: A06 (Sony Mavica, แทนภาพนิ่ง S09 ที่ 4:54), A12 (ข่าวขายสิทธิบัตร/Kodak Gallery, แทน G-SALE ที่ 8:17), A16 (Willy Shih, แทน S30 ที่ 11:10), A17 (Fujifilm การแพทย์, แทน S18 ที่ 10:25)

---

## รายละเอียดแหล่ง (จากการค้น 2026-12-01)


## A01 — Steve Sasson ถือ/สาธิตกล้องต้นแบบ 1975 (cold open 0:00-0:20, บท 4 ~3:25-4:05)

Query: `Steve Sasson first digital camera Kodak 1975` / `Steve Sasson digital camera prototype demonstration`

| | ข้อมูล |
|---|---|
| **Primary** | The Digital Camera \| INVENTORS \| PBS Digital Studios — InventorSeries |
| URL | https://www.youtube.com/watch?v=nU9dXqjdRNI (3:32) |
| oEmbed | The Digital Camera \| INVENTORS \| PBS Digital Studios \|\| InventorSeries |
| In-out | 00:40-00:48 — Sasson ถือกล้องต้นแบบ (กล่องขนาดเครื่องปิ้งขนมปัง + เทปคาสเซ็ต) ที่ Kodak Rochester |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (Fast Company อธิบายว่าเป็นสารคดี 3 นาทีของ David Friedman ที่ Sasson พาชมกล้องตัวจริงใน Kodak HQ = ยืนยันว่ามีภาพกล้อง แต่ไม่รู้วินาที) |
| หมายเหตุ | อาจมี bug PBS Digital Studios มุมจอ |

| | Backup 1 |
|---|---|
| Title / Channel | Steve Sasson, Digital Camera Inventor — **Kodak** (ช่องทางการ) |
| URL | https://www.youtube.com/watch?v=wfnpVRiiwnM (8:00) |
| oEmbed | Steve Sasson, Digital Camera Inventor \|\| Kodak |
| In-out | 01:00-01:08 — Sasson กับกล้องต้นแบบ (ช็อตสัมภาษณ์/ช็อตกล้อง) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (คลิปปี ~2008 ความละเอียดต่ำ อาจต้อง upscale) |

| | Backup 2 |
|---|---|
| Title / Channel | Inventor Steve Sasson discusses the first digital camera — **George Eastman Museum** |
| URL | https://www.youtube.com/watch?v=2yDLEBsThvk (14:49) |
| oEmbed | Inventor Steve Sasson discusses the first digital camera \|\| George Eastman Museum |
| In-out | 13:16-13:24 — chapter "Conclusion and unveiling" ช่วงเปิดตัวกล้องบนเวที (บรรยาย Chautauqua 2010) |
| เวลา | ยืนยันแล้ว (จุดเริ่ม chapter จากคำบรรยายคลิป; ภาพในช่วงนั้นยังต้องดูว่าเห็นกล้องชัดแค่ไหน) |

อื่นๆ ที่ verify แล้วถ้าต้องการเพิ่ม: `okuUU6WXsYI` Progress Through Disruption: The Steve Sasson Story — National Inventors Hall of Fame - NIHF (4:39)

---

## A02 — George Eastman / Kodak ยุคแรก 1880s-1900s (บท 2 ~0:45-1:05)

Query: `George Eastman archive film footage` / `1920s George Eastman Kodak film`

| | Primary |
|---|---|
| Title / Channel | 1920s George Eastman Kodak Film — My Footage |
| URL | https://www.youtube.com/watch?v=PeS4D8En6jw (0:21) |
| oEmbed | 1920s George Eastman Kodak Film \|\| My Footage |
| In-out | 00:05-00:12 — ฟิล์มขาวดำยุค 1920s ของ George Eastman |
| เวลา | ยืนยันแล้วว่าทั้งคลิป (21 วิ) คือฟุตเทจนี้; ช็อตที่ดีที่สุดในช่วงไหน ให้ห้องบนเครื่องเลือก |
| หมายเหตุ | ช่อง stock footage มักมี watermark กลางจอ ต้องดู ถ้ามีลายน้ำใหญ่ให้ใช้ backup |

| | Backup 1 |
|---|---|
| Title / Channel | George Eastman "The Wizard of Photography" Documentary (Part 1/3) — yestobeatrice |
| URL | https://www.youtube.com/watch?v=1i78MPxT0oU (14:20) |
| oEmbed | George Eastman "The Wizard of Photography" Documentary (Part 1/3) \|\| yestobeatrice |
| In-out | 02:00-02:08 — ภาพนิ่ง/ฟุตเทจเก่าของ Eastman และโรงงาน Kodak ยุคแรก |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (re-upload ของสารคดี PBS American Experience) |

| | Backup 2 |
|---|---|
| Title / Channel | The 1960 George Eastman House (Kodak) - Vintage News Film Clip — Little Kodaks |
| URL | https://www.youtube.com/watch?v=88mhQWme0tk (3:46) |
| oEmbed | The 1960 George Eastman House (Kodak) - Vintage News Film Clip \|\| Little Kodaks |
| In-out | 00:10-00:17 — ข่าวฟิล์มปี 1960 ภายนอกคฤหาสน์ Eastman House |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

Fallback กราฟิก: ภาพถ่าย George Eastman (public domain, ก่อน 1930) จาก Wikimedia Commons + Ken Burns zoom

---

## A03 — Kodak Brownie ยุคเก่า / คนถ่ายรูปด้วย Brownie (บท 2 ~1:37-2:02)

Query: `Kodak Brownie camera vintage commercial` / `Kodak Brownie 1900 vintage footage`

| | Primary |
|---|---|
| Title / Channel | 1950s Kodak Brownie Starmatic Camera TV Commercial — My Footage |
| URL | https://www.youtube.com/watch?v=qmspSKv9oU8 (1:06) |
| oEmbed | 1950s Kodak Brownie Starmatic Camera TV Commercial \|\| My Footage |
| In-out | 00:10-00:17 — ครอบครัวถ่ายรูปด้วยกล้อง Brownie ในโฆษณาขาวดำ |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (อาจมี watermark) |
| หมายเหตุ | เป็น Brownie ยุค 1950s ไม่ใช่ 1900 — ถ้าบทพูดถึงปี 1900 ให้ใส่ caption "Brownie รุ่นหลัง" หรือใช้ backup 1 |

| | Backup 1 |
|---|---|
| Title / Channel | The History of the Kodak Brownie — Oshawa Museum |
| URL | https://www.youtube.com/watch?v=U4qXLLb9yi0 (6:40) |
| oEmbed | The History of the Kodak Brownie \|\| Oshawa Museum |
| In-out | 00:30-00:37 — ภาพกล้อง Brownie รุ่นแรก (1900) / โฆษณาสิ่งพิมพ์ Brownie ยุคแรก |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (พิพิธภัณฑ์ ไม่ใช่ re-upload) |

| | Backup 2 |
|---|---|
| Title / Channel | 1960s Kodak Brownie Starmite Camera Commercial — Daniel Melzer Photography |
| URL | https://www.youtube.com/watch?v=ZEYYdX5rRyA (1:19) |
| oEmbed | 1960s Kodak Brownie Starmite Camera Commercial \|\| Daniel Melzer Photography |
| In-out | 00:15-00:22 — คนถ่ายรูปด้วย Brownie Starmite |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

---

## A04 — โฆษณาฟิล์ม Kodak ทางทีวี 1960s-1980s (บท 3 ~2:15-2:45)

Query: `Kodak commercial 1970s families` / `1960s Kodak film commercial`

| | Primary |
|---|---|
| Title / Channel | Kodak Christmas 1976 Times of Your Life TV commercial — robatsea2009 |
| URL | https://www.youtube.com/watch?v=DtFwLNBTjBA (1:01) |
| oEmbed | Kodak Christmas 1976 Times of Your Life TV commercial \|\| robatsea2009 |
| In-out | 00:20-00:28 — ครอบครัวช่วงคริสต์มาส ถ่ายรูป/ดูรูป ชุด "Times of Your Life" |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |
| หมายเหตุ | เพลง "Times of Your Life" ติดลิขสิทธิ์ ต้องตัดเสียงทิ้ง (ตามแผนอยู่แล้ว) |

| | Backup 1 |
|---|---|
| Title / Channel | Kodak film 1975 TV commercial — Osco Sav-on Alumni |
| URL | https://www.youtube.com/watch?v=H7gkl5A52wI (2:08) |
| oEmbed | Kodak film 1975 TV commercial \|\| Osco Sav-on Alumni |
| In-out | 00:30-00:38 — กล่องฟิล์ม Kodak สีเหลือง / ครอบครัวถ่ายรูป |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (อาจเป็นโฆษณาร่วมร้าน Osco มีชื่อร้าน) |

| | Backup 2 |
|---|---|
| Title / Channel | Kodak Film, 1970s - Film 99792 — HuntleyFilmArchives |
| URL | https://www.youtube.com/watch?v=vNAstsq0E2I (0:31) |
| oEmbed | Kodak Film, 1970s - Film 99792 \|\| HuntleyFilmArchives |
| In-out | 00:08-00:15 — โฆษณาฟิล์ม Kodak ยุค 70s |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |
| หมายเหตุ | Huntley มี timecode burn-in + watermark ต้อง crop/ใช้สั้น (Huntley ขาย license จริง ถ้าอยากถูกต้องสามารถซื้อได้) |

---

## A05 — ร้านอัดรูป/มินิแล็บ 1980s-90s, ถ้าได้ Kodak Express ไทย (บท 3 ~2:53-3:05)

Query: `Kodak Express โฆษณา` / `โฆษณา โกดัก เก่า` / `minilab photo processing 1980s`

| | Primary |
|---|---|
| Title / Channel | โฆษณา Kodak EXPRESS พ.ศ. 2536 — Methee Kachapai |
| URL | https://www.youtube.com/watch?v=B5IUIKLPJNA (0:16) |
| oEmbed | โฆษณา Kodak EXPRESS พ.ศ. 2536 \|\| Methee Kachapai |
| In-out | 00:04-00:11 — โฆษณา Kodak Express ไทยปี 2536 (ร้าน/ป้าย Kodak Express) |
| เวลา | ยืนยันแล้วว่าทั้งคลิป 16 วิเป็นโฆษณานี้; ช็อตหน้าร้าน/เครื่องอัดรูปอยู่วินาทีไหน ให้ห้องบนเครื่องดู |
| หมายเหตุ | re-upload จาก VHS อาจมีโลโก้ช่องทีวีไทยมุมจอ ต้อง crop |

| | Backup 1 |
|---|---|
| Title / Channel | โฆษณา Kodak Express ปี 2543 ชุด ทะเล \| ย้อนรอยโฆษณาไทย — Anusorn Channel Official |
| URL | https://www.youtube.com/watch?v=_rczD232o5g (0:16) |
| oEmbed | โฆษณา Kodak Express ปี 2543 ชุด ทะเล \| ย้อนรอยโฆษณาไทย \|\| Anusorn Channel Official |
| In-out | 00:08-00:15 — ช่วงท้ายโฆษณา (มักเป็น packshot ร้าน/โลโก้ Kodak Express) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 2 (ภาพเครื่องมินิแล็บจริง) |
|---|---|
| Title / Channel | Behind-the-scenes look at photo development — saukvalleynews |
| URL | https://www.youtube.com/watch?v=CudIYZuhv_k (2:28) |
| oEmbed | Behind-the-scenes look at photo development \|\| saukvalleynews |
| In-out | 00:30-00:37 — เครื่องมินิแล็บกำลังพิมพ์รูปออกมา |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (ฟุตเทจข่าวท้องถิ่นสหรัฐ ~2012 ไม่ใช่ยุค 80s แต่เครื่องหน้าตาใกล้เคียง) |

อื่นๆ ไทยที่ verify แล้ว (ฟิล์ม Kodak ไม่ใช่ร้าน): `cs9yuady2fo` โฆษณา ฟิล์มสี โกดัก ชุดสมนาคุณ (2537) — NEWBIE 9 Channel; `LRXtUb1cMwo` โฆษณา ฟิลม์สีโกดัก Gold 2 1994 — TVC Retro; `Q9E6HcKSX7U` Kodak Royal Paper - Thailand - 1992 — ADLORD (1:02, กระดาษอัดรูป — เข้ากับเรื่องร้านอัดรูปด้วย)

---

## A06 — Sony Mavica 1981 (บท 5 ~4:51-4:58)

Query: `Sony Mavica prototype 1981 demo` / `Mavica 1981 Sony announcement news`

| | Primary |
|---|---|
| Title / Channel | Sony CEO Akio Morita Unveils the Mavica Camera (August 26, 1981) — Foggy Melson's Breakdown |
| URL | https://www.youtube.com/watch?v=3t7svq2kXGI (1:16) |
| oEmbed | Sony CEO Akio Morita Unveils the Mavica Camera (August 26, 1981) \|\| Foggy Melson's Breakdown |
| In-out | 00:10-00:17 — Akio Morita ถือ/โชว์ Mavica ต้นแบบในงานแถลงข่าว |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |
| หมายเหตุ | ช่องไม่ใช่ทางการ ต้องเช็กว่าเป็นฟุตเทจจริงปี 1981 ไม่ใช่ภาพ AI/สร้างใหม่ |

| | Backup 1 |
|---|---|
| Title / Channel | Breaking News Sony Mavica and how it still lives today (1981) — David Gutel |
| URL | https://www.youtube.com/watch?v=zepUAfea03I (1:03) |
| oEmbed | Breaking News Sony Mavica and how it still lives today (1981) \|\| David Gutel |
| In-out | 00:05-00:12 — ข่าว/ภาพ Mavica 1981 |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (ต้องเช็กว่าเป็นฟุตเทจจริง) |

| | Backup 2 (ไม่ใช่ปี 1981 — Digital Mavica 1997) |
|---|---|
| Title / Channel | Sony Digital Mavica TV Ad — Casual Photophile |
| URL | https://www.youtube.com/watch?v=hkrmDKj_IV8 (0:31) |
| oEmbed | Sony Digital Mavica TV Ad \|\| Casual Photophile |
| In-out | 00:05-00:12 — กล้อง Digital Mavica บันทึกลงแผ่น floppy (ประมาณ — ให้ห้องบนเครื่องดูยืนยัน) |
| หมายเหตุ | คนละรุ่นกับต้นแบบ 1981 ใช้ได้เฉพาะถ้าบทพูดถึง Mavica โดยรวม |

Fallback กราฟิก: ภาพนิ่ง Mavica 1981 (Wikimedia Commons มีภาพพิพิธภัณฑ์ CC) + caption "Sony Mavica, 1981"

---

## A07 — โอลิมปิก LA 1984 / Fuji ฟิล์มทางการ (บท 6 ~5:30-6:04)

Query: `1984 Olympics opening ceremony Los Angeles` / `Fuji film commercial 1984` / `Fuji blimp`

| | Primary (พิธีเปิด) |
|---|---|
| Title / Channel | Opening Ceremony Highlights - Los Angeles 1984 Olympic Games — **Olympic Games** (ทางการ) |
| URL | https://www.youtube.com/watch?v=QcWF96wSjGM (1:37) |
| oEmbed | Opening Ceremony Highlights - Los Angeles 1984 Olympic Games \|\| Olympic Games |
| In-out | 00:05-00:12 — สนาม LA Coliseum ช่วงพิธีเปิด (มุมกว้าง/คนเต็มสนาม) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |
| หมายเหตุ | มีโลโก้ "Olympic" มุมจอ ต้อง crop; ห่วงโอลิมปิกเป็นเครื่องหมายคุ้มครอง อย่าเอามาเป็นจุดเด่น |

| | Backup 1 (โฆษณา Fuji ผูกโอลิมปิก 1984) |
|---|---|
| Title / Channel | Canadian Television Ad for FujiColor HR Film - 1984 Olympic Torch Ad — jhmed |
| URL | https://www.youtube.com/watch?v=KwRntVMOZRQ (0:31) |
| oEmbed | Canadian Television Ad for FujiColor HR Film - 1984 Olympic Torch Ad \|\| jhmed |
| In-out | 00:20-00:28 — ช่วงท้ายโฆษณา (packshot กล่องฟิล์ม Fujicolor HR + ข้อความโอลิมปิก) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 2 |
|---|---|
| Title / Channel | Fuji Film 1984 Commercial — Gen X TV Memories |
| URL | https://www.youtube.com/watch?v=fub_s58gmWg (0:30) |
| oEmbed | Fuji Film 1984 Commercial \|\| Gen X TV Memories |
| In-out | 00:20-00:28 — packshot ฟิล์ม Fuji (ต้องดูว่ามีข้อความ "Official Film of the 1984 Olympics" หรือไม่) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

เพิ่มเติม: `lgJZFYntFNw` Fujicolor camera film ad from 1984 — VintageCommercials (0:31); เรือเหาะ Fuji (ไม่ใช่ปี 84): `eF5mZ-twQ0A` Flying The Fuji Blimp — Aviation Theater (26:10)
ไม่พบคลิปเรือเหาะ Fuji ในโอลิมปิก 1984 โดยตรง; WebSearch ยืนยันเพียงว่า Fuji เป็น "Official Film of the Los Angeles 1984 Olympics"

---

## A08 — โฆษณา Kodak EasyShare 2003-2006 (บท 7 ~6:29-6:50)

Query: `Kodak EasyShare commercial` / `Kodak Easyshare commercial 2005`

| | Primary |
|---|---|
| Title / Channel | 2005 Kodak EasyShare Camera & Base Printer Commercial — Sam's VHS Vault 27 |
| URL | https://www.youtube.com/watch?v=aErkioNmz68 (0:31) |
| oEmbed | 2005 Kodak EasyShare Camera & Base Printer Commercial \|\| Sam's VHS Vault 27 |
| In-out | 00:10-00:17 — วางกล้อง EasyShare บนแท่นพิมพ์ แล้วรูปพิมพ์ออกมา |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 1 |
|---|---|
| Title / Channel | Kodak Easy Share Commercial (2004) — The Old VCR |
| URL | https://www.youtube.com/watch?v=ROaXDvyyum0 (0:31) |
| oEmbed | Kodak Easy Share Commercial (2004) \|\| The Old VCR |
| In-out | 00:05-00:12 — ฉากใช้งานกล้อง EasyShare |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 2 |
|---|---|
| Title / Channel | Kodak Easyshare (2003) — UKAdvertsChannel |
| URL | https://www.youtube.com/watch?v=31tWNsBQR-s (0:33) |
| oEmbed | Kodak Easyshare (2003) \|\| UKAdvertsChannel |
| In-out | 00:20-00:27 — packshot กล้อง/แท่น EasyShare |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

เพิ่มเติม: `-fi0dbgVcVw` Kodak Easyshare Digital Camera commercial 2002 — carma91; `1nQg9jrZyek` Kodak Easy Share Digital Camera -2006 Vintage Commercial — Retro Dog (มีแบรนด์ช่องทับ)

---

## A09 — Steve Jobs เปิดตัว iPhone, Macworld 9 ม.ค. 2007 (บท 8 ~7:25-7:32)

Query: `Steve Jobs iPhone introduction 2007 full`
ไม่พบอัปโหลดของ Apple เองบน YouTube (Apple ไม่ได้ลง keynote 2007) ใช้ mirror ยอดวิวสูง

| | Primary |
|---|---|
| Title / Channel | Steve Jobs introduces iPhone in 2007 — John Schroter |
| URL | https://www.youtube.com/watch?v=MnrJzXM7a6o (10:20, ~51M views) |
| oEmbed | Steve Jobs introduces iPhone in 2007 \|\| John Schroter |
| In-out | 02:25-02:32 — Jobs บนเวทีช่วง "an iPod, a phone, and an internet communicator… are you getting it?" |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (คำพูดยืนยันจาก transcript ใน Macworld live update/Poynter แต่ไม่มีเวลา) |

| | Backup 1 |
|---|---|
| Title / Channel | iPhone 1 - Steve Jobs MacWorld keynote in 2007 - Full Presentation, 80 mins — Protectstar Inc. |
| URL | https://www.youtube.com/watch?v=VQKMoT-6XSg (1:19:11) |
| oEmbed | iPhone 1 - Steve Jobs MacWorld keynote in 2007 - Full Presentation, 80 mins \|\| Protectstar Inc. |
| In-out | 02:25-02:32 — ช่วงเดียวกัน (ต้นคลิปคือช่วงเปิดตัว iPhone) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 2 |
|---|---|
| Title / Channel | Steve Jobs Keynote 2007 – First iPhone Presentation (Full 80 Min. MacWorld) — Techgarage |
| URL | https://www.youtube.com/watch?v=2MlSJLPxGYs (1:19:11) |
| oEmbed | Steve Jobs Keynote 2007 – First iPhone Presentation (Full 80 Min. MacWorld) \|\| Techgarage |
| In-out | 02:25-02:32 — ช่วงเดียวกับ backup 1 (ประมาณ — ให้ห้องบนเครื่องดูยืนยัน) |

---

## A10 — ข่าว Kodak ยื่น Chapter 11, 19 ม.ค. 2012 (บท 9 ~7:55-8:03)

Query: `Kodak files for bankruptcy 2012 news` / `Kodak chapter 11 January 19 2012`

| | Primary |
|---|---|
| Title / Channel | Kodak Files for Ch. 11 Bankruptcy Protection — **Associated Press** |
| URL | https://www.youtube.com/watch?v=FdlwRJcyYkE (0:49) |
| oEmbed | Kodak Files for Ch. 11 Bankruptcy Protection \|\| Associated Press |
| In-out | 00:03-00:10 — ภาพตึก Kodak/ป้าย Kodak ในข่าว AP |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |
| หมายเหตุ | มี bug AP มุมจอ ต้อง crop |

| | Backup 1 |
|---|---|
| Title / Channel | Former Trailblazer Kodak Files for Chapter 11 — **Associated Press** |
| URL | https://www.youtube.com/watch?v=FlDOWwdAdTs (1:08) |
| oEmbed | Former Trailblazer Kodak Files for Chapter 11 \|\| Associated Press |
| In-out | 00:05-00:12 — ภาพสำนักงานใหญ่ Kodak Rochester |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 2 |
|---|---|
| Title / Channel | Kodak files for bankruptcy protection — ABC News (Australia) |
| URL | https://www.youtube.com/watch?v=mHUorihuyd8 (4:41) |
| oEmbed | Kodak files for bankruptcy protection \|\| ABC News (Australia) |
| In-out | 00:10-00:17 — ข่าวเปิดด้วยภาพ Kodak |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

เพิ่มเติม: `FsS0iF6kW28` WPTV News (0:54); `YZpIzStAfTw` BBC World News 19 Jan 2012 (re-upload โดยผู้ให้สัมภาษณ์ Chris Roebuck มีกราฟิก BBC ต้อง crop)

---

## A11 — ข่าว Facebook ซื้อ Instagram $1B, เม.ย. 2012 (บท 9 ~8:52-9:07)

Query: `Facebook buys Instagram 1 billion news 2012`

| | Primary |
|---|---|
| Title / Channel | Facebook Buying Instagram for $1 Billion — **Associated Press** |
| URL | https://www.youtube.com/watch?v=rcGgPoGDTOY (0:49) |
| oEmbed | Facebook Buying Instagram for $1 Billion \|\| Associated Press |
| In-out | 00:03-00:10 — ภาพแอป Instagram บนมือถือ / โลโก้ Facebook |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 1 |
|---|---|
| Title / Channel | Why Facebook bought Instagram — **CNN Business** |
| URL | https://www.youtube.com/watch?v=WH6h3ImVn0U (2:30) |
| oEmbed | Why Facebook bought Instagram \|\| CNN Business |
| In-out | 00:05-00:12 — ผู้ประกาศ CNN + กราฟิกดีล $1 billion |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (มี bug CNN) |

| | Backup 2 |
|---|---|
| Title / Channel | The Morning Show - Facebook buys Instagram for $1 billion — Global News |
| URL | https://www.youtube.com/watch?v=4IlnpJgYzxM (1:25) |
| oEmbed | The Morning Show - Facebook buys Instagram for $1 billion \|\| Global News |
| In-out | 00:05-00:12 — ผู้ประกาศ Global News รายงานดีล (ประมาณ — ให้ห้องบนเครื่องดูยืนยัน) |

---

## A12 — ข่าว Kodak ขายสิทธิบัตร ~$525M (ธ.ค. 2012) / Kodak Gallery → Shutterfly (optional)

Query: `Kodak patents sale December 2012 Apple Google` / `Kodak Gallery Shutterfly 2012`

| | Primary |
|---|---|
| Title / Channel | Apple and Google Team Up for Kodak Patents — **Bloomberg** (ช่อง Bloomberg Originals) |
| URL | https://www.youtube.com/watch?v=KcBnw7VtOjo (1:01) |
| oEmbed | Apple and Google Team Up for Kodak Patents \|\| Bloomberg Originals |
| In-out | 00:05-00:12 — ข่าว Bloomberg เรื่องกลุ่ม Apple/Google ซื้อสิทธิบัตร Kodak |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |
| หมายเหตุ | ต้องเช็กวันที่ข่าว: อาจเป็นข่าวช่วงยื่นประมูล (ส.ค.-พ.ย. 2012) ไม่ใช่วันปิดดีล ธ.ค. 2012 — ใช้เป็นภาพประกอบได้ ห้ามขึ้น caption วันที่ผิด |

| | Backup 1 |
|---|---|
| Title / Channel | Google, Apple Buying Kodak's Digital Photo Patents — Bloomberg Originals |
| URL | https://www.youtube.com/watch?v=Snt_oh0As-I (0:32) |
| oEmbed | Google, Apple Buying Kodak's Digital Photo Patents \|\| Bloomberg Originals |
| In-out | 00:05-00:12 |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 2 (Kodak Gallery) |
|---|---|
| Title / Channel | Shutterfly Snaps Up Kodak Gallery — **The Wall Street Journal** |
| URL | https://www.youtube.com/watch?v=TK7OLP-zMgE (2:51) |
| oEmbed | Shutterfly Snaps Up Kodak Gallery \|\| The Wall Street Journal |
| In-out | 00:05-00:12 — ช่วงเปิดข่าว WSJ เรื่อง Shutterfly ซื้อ Kodak Gallery |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

---

## A13 — โฆษณาเครื่องสำอาง Fujifilm Astalift (ญี่ปุ่น 2007+) (บท 10 ~10:18-10:26)

Query: `アスタリフト CM` / `Astalift commercial`

| | Primary |
|---|---|
| Title / Channel | アスタリフト ジェリー15周年 『エイジングケアにハリ科学』編 16秒（横型）／富士フイルム — **FUJIFILMjapan** (ทางการ) |
| URL | https://www.youtube.com/watch?v=u0QkR4snxzA (0:17) |
| oEmbed | アスタリフト ジェリー15周年 『エイジングケアにハリ科学』編　16秒（横型）／富士フイルム \|\| FUJIFILMjapan |
| In-out | 00:04-00:11 — ขวด Astalift Jelly สีแดง / packshot |
| เวลา | ยืนยันแล้วว่าทั้งคลิป 16 วิคือโฆษณา Astalift แนวนอน; ช็อตขวดอยู่ช่วงไหน ให้ห้องบนเครื่องดู |
| หมายเหตุ | ปี 2024 (ครบ 15 ปี Jelly) ไม่ใช่ปี 2007 |

| | Backup 1 (ยุคแรก 2008) |
|---|---|
| Title / Channel | 【懐かしいCM】富士フイルム　アスタリフト　ASTALIFT　松田聖子　中島みゆき　FUJIFILM　2008年 — ビバ世相 昨日今日明日 |
| URL | https://www.youtube.com/watch?v=1SHBdSWXf_o (0:31) |
| oEmbed | (ตรงกับ title ข้างบน) \|\| ビバ世相 昨日今日明日 |
| In-out | 00:22-00:29 — packshot ผลิตภัณฑ์ Astalift + โลโก้ FUJIFILM ท้ายโฆษณา |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (หลีกเลี่ยงหน้าดารา Seiko Matsuda/Miyuki Nakajima ให้นานเกินจำเป็น) |

| | Backup 2 |
|---|---|
| Title / Channel | From Capturing Beauty to Creating Beauty — Astalift Indonesia (ทางการภูมิภาค) |
| URL | https://www.youtube.com/watch?v=KshPVfexm6g (0:31) |
| oEmbed | From Capturing Beauty to Creating Beauty \|\| Astalift Indonesia |
| In-out | 00:00-00:07 — เปิดเรื่องจาก "ฟิล์มถ่ายภาพ" สู่ "ความงาม" (ตรงธีมคลิปมาก) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

เพิ่มเติม: `k_ESuztjfS8` アスタリフト CM 中島みゆき「偶然の出会い」編 — mediaex21 (0:31, ~2009); `kQyAgUTTUOs` いいなCM 富士フイルム アスタリフト 松田聖子 中島みゆき — 117cmVol1

---

## A14 — Shigetaka Komori / การเปลี่ยนแปลงของ Fujifilm (บท 10 ~9:32-9:56)

Query: `古森重隆 富士フイルム` / `Shigetaka Komori Fujifilm interview`
ไม่พบสัมภาษณ์ภาษาอังกฤษทางการของ Komori บน YouTube ที่ verify ได้

| | Primary |
|---|---|
| Title / Channel | 富士フイルム 古森会長退任 写真フィルムから事業転換（2021年3月31日） — **テレ東BIZ ダイジェスト** (TV Tokyo ทางการ) |
| URL | https://www.youtube.com/watch?v=6sE1Oe_9Tv0 (0:54) |
| oEmbed | 富士フイルム 古森会長退任 写真フィルムから事業転換（2021年3月31日） \|\| テレ東BIZ ダイジェスト |
| In-out | 00:05-00:12 — ภาพ Komori ในงานแถลงข่าว (ข่าวเกษียณ เนื้อข่าวคือ "เปลี่ยนจากฟิล์มสู่ธุรกิจใหม่") |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |
| หมายเหตุ | มีโลโก้ テレ東BIZ + ซูเปอร์ญี่ปุ่น ต้อง crop/บังด้วยกราฟิก |

| | Backup 1 |
|---|---|
| Title / Channel | 富士フイルム 古森会長兼ＣＥＯが退任する人事を発表 — **TBS NEWS DIG Powered by JNN** |
| URL | https://www.youtube.com/watch?v=od_758MEEQo (1:08) |
| oEmbed | 富士フイルム 古森会長兼ＣＥＯが退任する人事を発表 \|\| TBS NEWS DIG Powered by JNN |
| In-out | 00:10-00:17 — Komori ในงานแถลง |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 2 |
|---|---|
| Title / Channel | 1/2 【富士フイルムCEO】 古森重隆が語る経営・リーダー論 \| 名言・格言 — スゴイ名言ちゃんねる【国内最大級】 |
| URL | https://www.youtube.com/watch?v=wpxL-wG5yJ8 (3:19) |
| oEmbed | 1/2 【富士フイルムCEO】 古森重隆が語る経営・リーダー論　\| 名言・格言 \|\| スゴイ名言ちゃんねる【国内最大級】 |
| In-out | 00:20-00:27 — Komori ให้สัมภาษณ์ |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (re-upload ไม่ทางการ — ใช้เป็นตัวสุดท้าย) |

เพิ่มเติม (ภาพองค์กร ไม่ใช่ Komori): `ziTJTIZyfm8` Transforming the world one smile at a time \| Fujifilm Holdings Corporation \| BBC StoryWorks — BBC StoryWorks (3:57, sponsored)

---

## A15 — ระเบิดรื้อตึก Kodak Park, Rochester (2007+) (~7:51-7:55 / 11:29)

Query: `Kodak Park building implosion` / `Kodak building demolition Rochester`
(WebSearch: Building 23 และ Building 9 ระเบิดรื้อช่วง 30 มิ.ย.-1 ก.ค. 2007; Building 53 วันที่ 18 ก.ค. 2015 — WXXI/PetaPixel)

| | Primary |
|---|---|
| Title / Channel | Eastman Kodak Building 23 Demolition Implosion — Jason Hirsch |
| URL | https://www.youtube.com/watch?v=GKGz52xmtx8 (2:47) |
| oEmbed | Eastman Kodak Building 23 Demolition Implosion \|\| Jason Hirsch |
| In-out | 01:00-01:07 — ตึก Building 23 ถล่มลง (ฝุ่นพุ่ง) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (คลิปมือสมัครเล่นยาว 2:47 ช่วงระเบิดจริงอาจอยู่กลางคลิป ต้องหาจุดเสียงระเบิด) |

| | Backup 1 |
|---|---|
| Title / Channel | Kodak implosion — WIVBTV (สถานีข่าว Buffalo) |
| URL | https://www.youtube.com/watch?v=daT7id6021w (0:22, ~233K views) |
| oEmbed | Kodak implosion \|\| WIVBTV |
| In-out | 00:08-00:15 — ตึกถล่ม (น่าจะ Building 53, ก.ค. 2015) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (คลิปสั้น 22 วิ ทั้งคลิปคือการระเบิด) |

| | Backup 2 |
|---|---|
| Title / Channel | Kodak building 53 implosion. Rochester NY 7/18/15 — HackNpackShop |
| URL | https://www.youtube.com/watch?v=eLBqe81eEnI (4:22) |
| oEmbed | Kodak building 53 implosion. Rochester NY 7/18/15 \|\| HackNpackShop |
| In-out | ประมาณช่วงที่ระเบิด — ให้ห้องบนเครื่องหา (คลิปยาว 4:22 มีช่วงรอนาน) |

เพิ่มเติม: `vW05-Ml4k2g` Kodak Implosion Sparks a Revolution — jeffmail01 (2:34); `Ja7udMZo1r8` It all comes tumbling Down Kodak Building Rochester NY — cindycox57 (1:41)

---

## A16 — Willy Shih (HBS) พูดเรื่อง Kodak (optional) (บท 11 ~11:10-11:20)

Query: `Willy Shih Harvard Business School Kodak Fujifilm`

| | Primary |
|---|---|
| Title / Channel | The Kodak Moment: Why it Didn't Last (Willy Shih & Allen Webb) — Center for Digital Transformation \| CDT |
| URL | https://www.youtube.com/watch?v=s9SotpE7nes (30:56) |
| oEmbed | The Kodak Moment: Why it Didn’t Last (Willy Shih & Allen Webb) \|\| Center for Digital Transformation \| CDT |
| In-out | 03:00-03:07 — Willy Shih พูดเรื่อง Kodak (เลือกช็อตหน้าตรง) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 1 |
|---|---|
| Title / Channel | Technology-Enabled Disruption: Harvard University's Willy Shih — **Dallas Fed** |
| URL | https://www.youtube.com/watch?v=D6XRcoo9BPQ (1:00) |
| oEmbed | Technology-Enabled Disruption: Harvard University's Willy Shih \|\| Dallas Fed |
| In-out | 00:05-00:12 — Shih พูดเรื่อง disruption (หัวข้อทั่วไป ไม่ใช่ Kodak เฉพาะ) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 2 |
|---|---|
| Title / Channel | Managing Through Crisis with Professor Willy Shih (2022) — **Harvard Business School** |
| URL | https://www.youtube.com/watch?v=TwtbwKrd5_E (11:18) |
| oEmbed | Managing Through Crisis with Professor Willy Shih (2022) \|\| Harvard Business School |
| In-out | 00:30-00:37 — ช็อต Shih หน้าตรง (ใช้แค่ภาพ ไม่ใช้เสียง) |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

Fallback กราฟิก: การ์ดคำพูดอ้างอิง (quote card) ชื่อ + ตำแหน่ง Willy Shih, HBS แทนวิดีโอ

---

## A17 — ธุรกิจการแพทย์ของ Fujifilm (กล้องส่องตรวจ, X-ray) (บท 10 ~10:26-10:31)

Query: `Fujifilm healthcare corporate video endoscope` / `Fujifilm medical systems x-ray corporate`

| | Primary |
|---|---|
| Title / Channel | 企業広告 TVCM「内視鏡AI診断支援技術」篇／富士フイルム — **FUJIFILMjapan** (ทางการ) |
| URL | https://www.youtube.com/watch?v=BKzBt8bTjIE (0:31) |
| oEmbed | 企業広告 TVCM「内視鏡AI診断支援技術」篇／富士フイルム \|\| FUJIFILMjapan |
| In-out | 00:08-00:15 — ภาพกล้องส่องตรวจ (endoscope) + จอวินิจฉัย AI |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน (title ยืนยันว่าเป็นโฆษณาองค์กรเรื่องกล้องส่องตรวจ AI) |

| | Backup 1 |
|---|---|
| Title / Channel | Overview of endoscopic products by Fujifilm — **FUJIFILM EMEA** |
| URL | https://www.youtube.com/watch?v=RTsEn9NPAQ4 (4:10) |
| oEmbed | Overview of endoscopic products by Fujifilm \|\| FUJIFILM EMEA |
| In-out | 00:20-00:27 — ภาพผลิตภัณฑ์กล้องส่องตรวจ |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

| | Backup 2 |
|---|---|
| Title / Channel | FDR Go Digital Mobile X-Ray System from Fujifilm Medical Systems — **FUJIFILM Healthcare Americas Corporation** |
| URL | https://www.youtube.com/watch?v=pfkmoov1NTU (3:20) |
| oEmbed | FDR Go Digital Mobile X-Ray System from Fujifilm Medical Systems \|\| FUJIFILM Healthcare Americas Corporation |
| In-out | 00:15-00:22 — เครื่อง X-ray เคลื่อนที่ Fujifilm ในโรงพยาบาล |
| เวลา | ประมาณ — ให้ห้องบนเครื่องดูยืนยัน |

เพิ่มเติม: `sMNN2AfcLdo` REiLI - FUJIFILM Medical AI Technology — FUJIFILMglobal (1:44)

---

## สรุป

- มีแหล่งที่ verify ด้วย oEmbed แล้วครบทั้ง 17 ID (primary + backup 2 ตัวทุก ID)
- เวลาที่ "ยืนยันแล้ว": A01 backup 2 (chapter), และระดับ "ทั้งคลิปคือเนื้อหานั้น" ของ A02, A05, A13 — ที่เหลือเป็น "ประมาณ" ต้องดูบนเครื่องก่อนตัด
- จุดอ่อน: A06 (ไม่มีแหล่งทางการของ Sony, ต้องเช็กว่าเป็นฟุตเทจจริง), A07 (ไม่พบเรือเหาะ Fuji ปี 84), A14 (มีแค่ข่าวเกษียณปี 2021 ไม่มีสัมภาษณ์เชิงลึก), A12 (ต้องเช็กวันที่ข่าว)

## TSV (id, url, start, end, note)

```tsv
id	url	start	end	note
A01	https://www.youtube.com/watch?v=nU9dXqjdRNI	00:00:40	00:00:48	PRIMARY Sasson with 1975 prototype (PBS InventorSeries) APPROX
A01b1	https://www.youtube.com/watch?v=wfnpVRiiwnM	00:01:00	00:01:08	BACKUP Kodak official Sasson video APPROX
A01b2	https://www.youtube.com/watch?v=2yDLEBsThvk	00:13:16	00:13:24	BACKUP Eastman Museum lecture chapter "Conclusion and unveiling" VERIFIED-chapter
A02	https://www.youtube.com/watch?v=PeS4D8En6jw	00:00:05	00:00:12	PRIMARY 1920s George Eastman film; check watermark
A02b1	https://www.youtube.com/watch?v=1i78MPxT0oU	00:02:00	00:02:08	BACKUP Eastman documentary pt1 APPROX
A02b2	https://www.youtube.com/watch?v=88mhQWme0tk	00:00:10	00:00:17	BACKUP 1960 Eastman House newsreel APPROX
A03	https://www.youtube.com/watch?v=qmspSKv9oU8	00:00:10	00:00:17	PRIMARY 1950s Brownie Starmatic TV ad APPROX
A03b1	https://www.youtube.com/watch?v=U4qXLLb9yi0	00:00:30	00:00:37	BACKUP Oshawa Museum Brownie history APPROX
A03b2	https://www.youtube.com/watch?v=ZEYYdX5rRyA	00:00:15	00:00:22	BACKUP 1960s Brownie Starmite ad APPROX
A04	https://www.youtube.com/watch?v=DtFwLNBTjBA	00:00:20	00:00:28	PRIMARY Kodak Xmas 1976 Times of Your Life APPROX mute
A04b1	https://www.youtube.com/watch?v=H7gkl5A52wI	00:00:30	00:00:38	BACKUP Kodak film 1975 ad APPROX
A04b2	https://www.youtube.com/watch?v=vNAstsq0E2I	00:00:08	00:00:15	BACKUP Huntley 1970s Kodak film; burnt-in TC crop APPROX
A05	https://www.youtube.com/watch?v=B5IUIKLPJNA	00:00:04	00:00:11	PRIMARY Thai Kodak Express ad 2536; crop TV logo APPROX
A05b1	https://www.youtube.com/watch?v=_rczD232o5g	00:00:08	00:00:15	BACKUP Thai Kodak Express ad 2543 APPROX
A05b2	https://www.youtube.com/watch?v=CudIYZuhv_k	00:00:30	00:00:37	BACKUP minilab machine printing APPROX
A06	https://www.youtube.com/watch?v=3t7svq2kXGI	00:00:10	00:00:17	PRIMARY Morita unveils Mavica 1981; check authenticity APPROX
A06b1	https://www.youtube.com/watch?v=zepUAfea03I	00:00:05	00:00:12	BACKUP Mavica 1981 news APPROX
A06b2	https://www.youtube.com/watch?v=hkrmDKj_IV8	00:00:05	00:00:12	BACKUP Digital Mavica 1997 ad (not 1981) APPROX
A07	https://www.youtube.com/watch?v=QcWF96wSjGM	00:00:05	00:00:12	PRIMARY LA84 opening ceremony (Olympic official); crop logo APPROX
A07b1	https://www.youtube.com/watch?v=KwRntVMOZRQ	00:00:20	00:00:28	BACKUP Fujicolor HR 1984 Olympic torch ad APPROX
A07b2	https://www.youtube.com/watch?v=fub_s58gmWg	00:00:20	00:00:28	BACKUP Fuji Film 1984 ad APPROX
A08	https://www.youtube.com/watch?v=aErkioNmz68	00:00:10	00:00:17	PRIMARY EasyShare camera + printer dock 2005 APPROX
A08b1	https://www.youtube.com/watch?v=ROaXDvyyum0	00:00:05	00:00:12	BACKUP EasyShare 2004 APPROX
A08b2	https://www.youtube.com/watch?v=31tWNsBQR-s	00:00:20	00:00:27	BACKUP EasyShare UK 2003 APPROX
A09	https://www.youtube.com/watch?v=MnrJzXM7a6o	00:02:25	00:02:32	PRIMARY Jobs iPhone 2007 "iPod phone internet communicator" APPROX
A09b1	https://www.youtube.com/watch?v=VQKMoT-6XSg	00:02:25	00:02:32	BACKUP full keynote mirror APPROX
A09b2	https://www.youtube.com/watch?v=2MlSJLPxGYs	00:02:25	00:02:32	BACKUP full keynote mirror Techgarage APPROX
A10	https://www.youtube.com/watch?v=FdlwRJcyYkE	00:00:03	00:00:10	PRIMARY AP Kodak Ch.11; crop AP bug APPROX
A10b1	https://www.youtube.com/watch?v=FlDOWwdAdTs	00:00:05	00:00:12	BACKUP AP Kodak Ch.11 APPROX
A10b2	https://www.youtube.com/watch?v=mHUorihuyd8	00:00:10	00:00:17	BACKUP ABC Australia APPROX
A11	https://www.youtube.com/watch?v=rcGgPoGDTOY	00:00:03	00:00:10	PRIMARY AP Facebook buys Instagram APPROX
A11b1	https://www.youtube.com/watch?v=WH6h3ImVn0U	00:00:05	00:00:12	BACKUP CNN Business APPROX
A11b2	https://www.youtube.com/watch?v=4IlnpJgYzxM	00:00:05	00:00:12	BACKUP Global News Morning Show APPROX
A12	https://www.youtube.com/watch?v=KcBnw7VtOjo	00:00:05	00:00:12	PRIMARY Bloomberg Apple+Google Kodak patents; check news date APPROX
A12b1	https://www.youtube.com/watch?v=Snt_oh0As-I	00:00:05	00:00:12	BACKUP Bloomberg Kodak patents APPROX
A12b2	https://www.youtube.com/watch?v=TK7OLP-zMgE	00:00:05	00:00:12	BACKUP WSJ Shutterfly buys Kodak Gallery APPROX
A13	https://www.youtube.com/watch?v=u0QkR4snxzA	00:00:04	00:00:11	PRIMARY Astalift official CM (FUJIFILMjapan 2024) APPROX
A13b1	https://www.youtube.com/watch?v=1SHBdSWXf_o	00:00:22	00:00:29	BACKUP Astalift CM 2008 packshot APPROX
A13b2	https://www.youtube.com/watch?v=KshPVfexm6g	00:00:00	00:00:07	BACKUP Astalift Indonesia film-to-beauty APPROX
A14	https://www.youtube.com/watch?v=6sE1Oe_9Tv0	00:00:05	00:00:12	PRIMARY TV Tokyo Komori retirement 2021; crop logo APPROX
A14b1	https://www.youtube.com/watch?v=od_758MEEQo	00:00:10	00:00:17	BACKUP TBS Komori APPROX
A14b2	https://www.youtube.com/watch?v=wpxL-wG5yJ8	00:00:20	00:00:27	BACKUP Komori interview re-upload APPROX
A15	https://www.youtube.com/watch?v=GKGz52xmtx8	00:01:00	00:01:07	PRIMARY Kodak Building 23 implosion 2007; find blast APPROX
A15b1	https://www.youtube.com/watch?v=daT7id6021w	00:00:08	00:00:15	BACKUP WIVB Kodak implosion APPROX
A15b2	https://www.youtube.com/watch?v=eLBqe81eEnI	00:02:00	00:02:07	BACKUP Building 53 implosion 2015; find blast APPROX
A16	https://www.youtube.com/watch?v=s9SotpE7nes	00:03:00	00:03:07	PRIMARY Willy Shih Kodak Moment talk APPROX
A16b1	https://www.youtube.com/watch?v=D6XRcoo9BPQ	00:00:05	00:00:12	BACKUP Dallas Fed Willy Shih APPROX
A16b2	https://www.youtube.com/watch?v=TwtbwKrd5_E	00:00:30	00:00:37	BACKUP HBS Willy Shih APPROX
A17	https://www.youtube.com/watch?v=BKzBt8bTjIE	00:00:08	00:00:15	PRIMARY Fujifilm endoscope AI corporate CM APPROX
A17b1	https://www.youtube.com/watch?v=RTsEn9NPAQ4	00:00:20	00:00:27	BACKUP Fujifilm EMEA endoscopes APPROX
A17b2	https://www.youtube.com/watch?v=pfkmoov1NTU	00:00:15	00:00:22	BACKUP Fujifilm mobile X-ray APPROX
```

## แหล่งอ้างอิงที่ใช้ยืนยันเนื้อหา (ไม่ใช่แหล่งวิดีโอ)

- Fast Company — How Steve Sasson invented the digital camera (video): https://www.fastcompany.com/1663611/how-steve-sasson-invented-the-digital-camera-video
- Macworld live update, Macworld 2007 keynote: https://www.macworld.com/article/1054764/macworld-expo/liveupdate.html
- Rochester Business Journal (Kodak Park implosions 2007): https://rbj.net/2007/07/06/q4-david-bianchi-managing-partner-bianchi-industrial-services/
- WXXI News (Building 53 implosion, 18 Jul 2015): https://www.wxxinews.org/economy/2015-07-18/watch-a-piece-of-kodak-history-imploded-at-the-eastman-business-park
- Fuji = Official Film, LA 1984 (Olympic Museum artefact record): https://olympic-museum-artefacts.zetcom.net/en/collection/item/139277
