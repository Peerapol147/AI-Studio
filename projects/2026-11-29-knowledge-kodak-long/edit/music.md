# เพลงและ SFX: ทำไม Kodak ล้มละลาย ทั้งที่คิดกล้องดิจิทัลเอง (วิดีโอ 12:56.83 = เสียง 12:46.83 + การ์ดท้าย 10 วิ)

สถานะ: ตรวจหน้าเพลง/เสียงจริงเมื่อ 2026-12-01 (ห้าม Mixkit) · ห้องบนเครื่องผู้ใช้เป็นคนดาวน์โหลด (Pixabay ต้องล็อกอินเพื่อโหลด) · จุดเปลี่ยนเพลงให้ยึดเวลาบทจริงในตารางท้ายไฟล์

## ข้อสังเกตก่อนใช้ (อ่านก่อน)

1. **ทุกแทร็กที่ตรวจได้มาจาก Pixabay** (Pixabay Content License: ใช้เชิงพาณิชย์และ monetise ได้ ไม่ต้องให้เครดิต แต่ห้ามขายหรือแจกเพลงเดี่ยวๆ)
   - Incompetech (`incompetech.filmmusic.io`), Jamendo และ freesound.org: **container นี้เข้าไม่ได้ (DNS/proxy blocked ทั้ง curl และ WebFetch)** จึงยังไม่ได้ตรวจหน้าใดเลย
   - YouTube Audio Library ต้องล็อกอิน YouTube Studio จึงตรวจจากที่นี่ไม่ได้
   - ตัวเลือกจากแหล่งเหล่านี้อยู่ในหัวข้อ "UNVERIFIED alternates" ด้านล่าง ห้ามใช้จนกว่าจะเปิดหน้าตรวจเอง
2. **AI check (Pixabay):** หน้าเพลงหรือเสียงที่เป็น AI จะมีป้าย `AI generated` อยู่เหนือคำอธิบาย และมี tag `Ai Generated` วิธีตรวจคือเปิดหน้า track ทีละหน้าแล้วหาข้อความนี้ ผมทดสอบกับแทร็ก AI ที่รู้แน่ (Pal Yahi, RahulSapkal) ก่อน ว่าวิธีนี้จับป้ายได้จริง
   - **ตัดทิ้งเพราะเป็น AI:** "Dark Ambient" (The_Mountain, `/music/suspense-dark-ambient-509934/`), "CRT TV - Low Buzzing - Static" (ArtificiallyInspired), "Retro Cash Register Ka-Ching With Coin Drawer #1" (Vadim_Makes_Sound) และ "Dramatic Piano Sting" (Chisper)
   - ทุกรายการที่เลือกไว้ด้านล่าง: ตรวจแล้ว **ไม่พบป้าย AI generated** ณ วันที่ตรวจ
3. **Content ID:** แทร็ก Pixabay ส่วนใหญ่ขึ้นป้าย "Content ID Registered" (ตามที่ระบุในตาราง) ช่อง monetised อาจโดน claim อัตโนมัติ ซึ่งไม่ใช่ strike
   - วิธีแก้: ดาวน์โหลดไฟล์ license .txt จากหน้าเพลงใน Pixabay ตอนดาวน์โหลด แล้วกด dispute ใน YouTube Studio พร้อมแปะข้อความ license
   - **เก็บไฟล์ license .txt ของทุกแทร็กไว้ใน `edit/`**
   - ถ้าอยากเลี่ยงการโดน claim ให้เลือกแทร็กที่หน้าไม่ได้ขึ้น Content ID ก่อน ได้แก่ Light And Shade: Heartfelt และ Mysterious Dark Ambient
4. Pixabay ไม่แสดง BPM บนหน้าเพลง ทุกช่อง BPM จึงเป็น "n/s" (not shown) ค่า BPM ให้วัดเองหลังดาวน์โหลด (เช่นใช้ `aubio tempo`) ส่วน 3 ต้องการราว 80-100 BPM

## Mix target (สำหรับ editor)

- เพลงอยู่ต่ำกว่าเสียงพากย์ประมาณ 16-18 LU (เช่น voice ≈ -16 LUFS integrated ให้ music bed ≈ -32 ถึง -34 LUFS)
- ducking ประมาณ -5 dB ใต้เสียงพูด (attack 50-100 ms, release 300-500 ms)
- เมื่อขึ้น section ใหม่ ให้ crossfade 1.5-3 วิ และวาง whoosh ที่รอยต่อ
- SFX ให้ peak ไม่ทับคำพูด และ true peak ทั้งคลิป ≤ -1 dBTP

---

## Section 1: Cold open (0:00-0:44 · 44 วิ)

อารมณ์: ห้องแล็บปี 1975 ลึกลับ ตึงเครียด เรียบง่าย (pulse/piano/ticking) แล้ว build ไปถึง hit ที่ ~0:35

| | Title | Artist | Source URL | Licence | AI-check | Duration | BPM | Content ID |
|---|---|---|---|---|---|---|---|---|
| **Primary** | Documentary Suspense | leberch | https://pixabay.com/music/pulses-documentary-suspense-375268/ | Pixabay Content License | ไม่มีป้าย AI | 2:00 | n/s | Registered |
| Backup | Ticking | AlexGrohl | https://pixabay.com/music/main-title-ticking-552507/ | Pixabay Content License | ไม่มีป้าย AI | 1:22 | n/s | Registered |

แท็กบนหน้าเพลง:
- Documentary Suspense: Pulses, Ambient, Mystery, Crime Scene, mood Mysterious/Restless/Dark
- Ticking: Main Title, Build Up Scenes, Suspense, tag "Ticking Clock" และ "Ticking Pulse"

Notes:
- ไม่ต้อง loop เพราะเพลงยาวกว่า section
- เลือกช่วง 44 วิที่ build ขึ้น แล้วตัดให้จุดพีกหรือจังหวะหนักตรงกับ 0:35 จากนั้นวาง low boom (SFX) ซ้อนที่ 0:35
- ให้เพลงเงียบหรือ tail ลงหลัง hit แล้ว whoosh เข้า section 2 ที่ 0:44
- ถ้าใช้ Ticking ให้เริ่มจากต้นเพลง (ticking ล้วนๆ) แล้ว fade out ที่ 0:36

## Section 2: Rise / golden age (0:44-3:21 · 2:37)

อารมณ์: อบอุ่น nostalgic ขี้เล่นเล็กน้อย ฟีลยุคเก่า (piano/ragtime) แต่ไม่ตลก

| | Title | Artist | Source URL | Licence | AI-check | Duration | BPM | Content ID |
|---|---|---|---|---|---|---|---|---|
| **Primary** | Vintage transport 1 Piano Only | Billy_Ziogas | https://pixabay.com/music/vintage-vintage-transport-1-piano-only-251954/ | Pixabay Content License | ไม่มีป้าย AI | 4:21 | n/s | Registered |
| Backup | Vintage Movie | leberch | https://pixabay.com/music/solo-piano-vintage-movie-252205/ | Pixabay Content License | ไม่มีป้าย AI | 1:56 | n/s | Registered |
| (alt) | Ragtime Piano | leberch | https://pixabay.com/music/solo-piano-ragtime-piano-254390/ | Pixabay Content License | ไม่มีป้าย AI | 1:19 | n/s | Registered |

แท็กบนหน้าเพลง:
- Vintage transport 1 Piano Only: "lively instrumental ragtime solo piano", Laid Back/Bright/Quirky, Elegant, Medium
- Vintage Movie: instrumental, Solo Piano/Vintage, Bright/Glamorous/Quirky/Uplifting
- Ragtime Piano: หน้าเพลงเขียนว่า "playful ... perfect for comedy sketches" จึงเสี่ยงฟังตลกเกินไป ใช้เป็นทางเลือกสุดท้าย

Notes:
- Primary ยาวพอสำหรับ section 2:37 ไม่ต้อง loop
- เพลงมีแท็ก Comedy/Bloopers จึงต้องคุมให้เบา (bed ต่ำกว่าปกติ 1-2 dB) และตัดช่วงที่ขี้เล่นที่สุดออก
- Backup Vintage Movie ยาว 1:56 จึง**ต้อง loop 1 รอบ** (ต่อที่ปลาย phrase) หรือต่อด้วย Ragtime Piano
- ช่วง "money machine" ราว 2:40-3:21 ปล่อยเพลงขึ้นเล็กน้อยได้ แล้ว fade ก่อน 3:21

## Section 3: The three mistakes (3:22-6:07 · 2:45)

อารมณ์: เริ่มจากสงสัย แล้วกลายเป็น ominous แบบสืบสวน มี pulse สม่ำเสมอ ~80-100 BPM

| | Title | Artist | Source URL | Licence | AI-check | Duration | BPM | Content ID |
|---|---|---|---|---|---|---|---|---|
| **Primary** | Investigation - Investigation Music | leberch | https://pixabay.com/music/crime-scene-investigation-investigation-music-606086/ | Pixabay Content License | ไม่มีป้าย AI | 4:06 | n/s (movement tag "Medium") | Registered |
| Backup | Detective Investigation \| Detective \| Spy \| Investigation | Music-for-Videos | https://pixabay.com/music/crime-scene-detective-investigation-detective-spy-investigation-187719/ | Pixabay Content License | ไม่มีป้าย AI | 3:22 | n/s (Medium/Sneaking) | Registered |
| (alt) | Investigation | leberch | https://pixabay.com/music/crime-scene-investigation-604094/ | Pixabay Content License | ไม่มีป้าย AI | 4:24 | n/s | Registered |

Notes:
- เพลงยาวกว่า section ไม่ต้อง loop
- ความผิดพลาดแต่ละข้อ (1975 / 1981 / 1984) วาง SFX key-lock ตรงหัวข้อ และ duck เพลงลงอีก -2 dB ประมาณ 1 วิ เพื่อให้ "กุญแจ" ชัด
- วัด BPM หลังดาวน์โหลด ถ้าเกิน 100 ให้ใช้ alt
- Backup เป็น electronic beats ซึ่ง "สืบสวน" ชัดกว่า แต่ฟังทันสมัยกว่า

## Section 4: False dawn → squeeze (6:08-7:54 · 1:46) ใช้ 2 แทร็ก

อารมณ์: ช่วงแรก (เบอร์ 1 กล้องดิจิทัล 2004-05) hopeful upbeat แล้วกลายเป็นไม่สบายใจตอน iPhone 2007

| | Title | Artist | Source URL | Licence | AI-check | Duration | BPM | Content ID |
|---|---|---|---|---|---|---|---|---|
| **Primary A** (6:08-~7:00) | Innovation | AtlasAudio | https://pixabay.com/music/corporate-innovation-522427/ | Pixabay Content License | ไม่มีป้าย AI | 2:32 | n/s | Registered |
| **Primary B** (~7:00-7:54) | Tension | Sub_Clair | https://pixabay.com/music/suspense-tension-628635/ | Pixabay Content License | ไม่มีป้าย AI | 3:45 | n/s (Slow) | Registered |
| Backup A | Corporate Inspirational | AtlasAudio | https://pixabay.com/music/orchestral-corporate-inspirational-635582/ | Pixabay Content License | ไม่มีป้าย AI | 2:08 | n/s | Registered |
| Backup B | Tension Suspense | Sub_Clair | https://pixabay.com/music/suspense-tension-suspense-634857/ | Pixabay Content License | ไม่มีป้าย AI | 3:20 | n/s | Registered |

แท็กบนหน้าเพลง:
- Innovation (AtlasAudio): Corporate/Upbeat/Instrumental, Hopeful/Uplifting
- Tension (Sub_Clair): "instrumental cinematic track", Dark/Mysterious, Floating, Slow
- Tension Suspense: "driving beats and ominous synth pulses" จึงหนักกว่า Tension

Notes:
- ไม่ต้อง loop
- จุดเปลี่ยนให้ตรงกับประโยคแรกที่พูดถึง iPhone 2007 ใน voice_clean (ประมาณ 7:00 ให้ editor หาจุดจริง)
- ทำ filter sweep หรือ low-pass บน Innovation ประมาณ 2 วิ แล้ว crossfade เข้า Tension จะได้ความรู้สึก "ความหวังถูกบีบ"

## Section 5: Collapse (7:54-9:20 · 1:26)

อารมณ์: มืด หนัก ช้า low drones

| | Title | Artist | Source URL | Licence | AI-check | Duration | BPM | Content ID |
|---|---|---|---|---|---|---|---|---|
| **Primary** | Mysterious Dark Ambient | everything_is_dead (composer: Andrei Marchanka) | https://pixabay.com/music/mystery-mysterious-dark-ambient-640630/ | Pixabay Content License | ไม่มีป้าย AI | 4:36 | n/s (drone) | หน้าเพลงไม่ได้ระบุ |
| Backup | Drone Ambient | AtlasAudio | https://pixabay.com/music/ambient-drone-ambient-518685/ | Pixabay Content License | ไม่มีป้าย AI | 4:00 | n/s (drone) | Registered |
| ~~Rejected~~ | ~~Dark Ambient~~ | ~~The_Mountain~~ | https://pixabay.com/music/suspense-dark-ambient-509934/ | – | **มีป้าย "AI generated"** | 4:08 | – | – |

Notes:
- Primary มีคำอธิบายบนหน้าว่า "deep drones and haunting textures"
- ไม่ต้อง loop
- ที่ 7:54 ให้ตัดเพลงขาด แล้วตามด้วย gavel + low boom จากนั้นค่อย fade drone ขึ้น
- ช่วง Instagram $1B / พนักงาน 13 คน ปล่อย drone ไว้นิ่งๆ ไม่ต้องเพิ่มเพลง

## Section 6: Fujifilm survives (9:21-10:44 · 1:23)

อารมณ์: กำลังสร้างใหม่ มีความหวัง สร้างสรรค์

| | Title | Artist | Source URL | Licence | AI-check | Duration | BPM | Content ID |
|---|---|---|---|---|---|---|---|---|
| **Primary** | Innovation | The_Mountain | https://pixabay.com/music/corporate-innovation-171613/ | Pixabay Content License | ไม่มีป้าย AI | 2:18 | n/s | Registered |
| Backup | Light Corporate | AtlasAudio | https://pixabay.com/music/corporate-light-corporate-613528/ | Pixabay Content License | ไม่มีป้าย AI | 2:58 | n/s | Registered |

Notes:
- Primary บนหน้าเขียนว่า "Innovation ambient tech music" (ตีพิมพ์ 2023) ไม่ต้อง loop
- **ห้ามใช้ Innovation ของ AtlasAudio ซ้ำกับ Section 4** เพราะเพลงจะฟังเหมือนกัน
- เริ่มจาก intro เบาๆ แล้วให้ build ขึ้นช่วงท้าย section ราว 10:20-10:44

## Section 7: Analysis + reflective ending (10:45-12:47 · 2:02)

อารมณ์: ทบทวน ขมปนหวาน piano/ambient กลับไปที่ห้องแล็บ 1975 "สายเกินไป" แล้วจบด้วย CTA

| | Title | Artist | Source URL | Licence | AI-check | Duration | BPM | Content ID |
|---|---|---|---|---|---|---|---|---|
| **Primary** | Light And Shade: Heartfelt (Bittersweet Music) | AlesiaDavina | https://pixabay.com/music/drama-scene-light-and-shade-heartfelt-bittersweet-music-231779/ | Pixabay Content License | ไม่มีป้าย AI | 5:21 | n/s (Slow) | หน้าเพลงไม่ได้ระบุ |
| Backup | Sad Piano | leberch | https://pixabay.com/music/solo-piano-sad-piano-627383/ | Pixabay Content License | ไม่มีป้าย AI | 3:10 | n/s | Registered |

Notes:
- Primary เป็น instrumental "gentle piano and strings" แท็ก Sentimental/Nostalgia
- ไม่ต้อง loop เลือกช่วงที่เปียโนเดี่ยวสำหรับ 10:45-11:40 แล้วให้ strings เข้าช่วง callback "ห้องแล็บ 1975 / สายเกินไป"
- ช่วง CTA ราว 12:20-12:47 ยกเพลงขึ้น +2 dB แล้ว fade out ยาว 4-5 วิ ให้จบพร้อมภาพ
- **อย่าใช้ "Sad" ของ Sub_Clair** (`/music/beautiful-plays-sad-640356/`): หน้าติดแท็ก Solo Piano แต่คำอธิบายบอกว่ามี "synth pads, a deep bassline, and a steady electronic beat" ซึ่งไม่ตรง mood

---

## SFX

ทุกรายการ: Pixabay Content License ไม่ต้องให้เครดิต ตรวจแล้วไม่มีป้าย AI และไม่มีป้าย Content ID บนหน้า

รายการที่เป็น freesound_community คือเสียงที่ย้ายมาจาก Freesound (ผู้บันทึกเดิมอยู่ในวงเล็บ) Pixabay ระบุ license เป็น Pixabay Content License ส่วนหน้า freesound.org ต้นทางตรวจไม่ได้เพราะเข้าไม่ถึง

timestamp ด้านล่างเป็น**ค่าประมาณจากโครง section** editor ต้องจับให้ตรงคำใน voice_clean

| Cue | เวลาแนะนำ (voice_clean) | Primary | Backup | Licence / credit |
|---|---|---|---|---|
| Camera shutter (vintage mechanical) | 0:00-0:05 เปิดคลิป; ~1:30-2:00 "you press the button" | [Kodak Retinette load and shutter](https://pixabay.com/sound-effects/technology-kodak-retinette-load-and-shutter-79847/) (Juanele96, 0:03) | [Yashica Electro GSN load and shutter](https://pixabay.com/sound-effects/film-special-effects-yashica-electro-gsn-load-and-shutter-101744/) (Juanele96, 0:03) | Pixabay CL ไม่ต้องให้เครดิต |
| Film advance / winding | หลัง shutter ใน S2 (Brownie / ม้วนฟิล์ม) | [COMCam-CU_Kodak, Film, Wind Up_Nicholas Judy_TDC](https://pixabay.com/sound-effects/household-comcam-cu-kodak-film-wind-up-nicholas-judy-tdc-493298/) (designerschoice, 0:08) | Yashica load and shutter (ข้างบน ส่วนต้นคือเสียง load) | Pixabay CL |
| Film projector rolling | 0:44-0:55 เข้ายุค 1881 (bed ใต้ภาพเก่า) | [Cine Projector](https://pixabay.com/sound-effects/technology-cine-projector-54477/) (James2nd, 1:13) | [Eumig S931 Super8 Projector](https://pixabay.com/sound-effects/technology-eumig-s931-super8-projector-49153/) (StefanoPTesta, 2:48) | Pixabay CL |
| Cassette tape insert / click | 0:10-0:25 (ต้นแบบ 1975 บันทึกภาพลงเทปคาสเซ็ต); ~3:25 | [Tape Cassette Insert](https://pixabay.com/sound-effects/film-special-effects-tape-cassette-insert-172758/) (SoundReality, 0:01) | [Closing Tape Cassette](https://pixabay.com/sound-effects/film-special-effects-closing-tape-cassette-172756/) (SoundReality, 0:01) | Pixabay CL |
| CRT TV power-on hum | 0:15-0:30 (ภาพขึ้นจอทีวี) | [JapanTVTurnsOn](https://pixabay.com/sound-effects/film-special-effects-japantvturnson-106431/) (racependleton, 0:07) | [TVon](https://pixabay.com/sound-effects/film-special-effects-tvon-108126/) (Freesound deleted user, 0:02) | Pixabay CL · ~~CRT TV - Low Buzzing - Static~~ ตัดทิ้งเพราะ AI generated |
| Old cash register ka-ching | ~2:40-3:15 "money machine" | [Vintage cash register](https://pixabay.com/sound-effects/film-special-effects-vintage-cash-register-67225/) (Tompalompa, 0:18; ตัดเฉพาะ ka-ching) | [Cha Ching](https://pixabay.com/sound-effects/film-special-effects-cha-ching-7053/) (Freesound deleted user, 0:04) | Pixabay CL · ~~Retro Cash Register Ka-Ching (Vadim_Makes_Sound)~~ ตัดทิ้งเพราะ AI |
| Typewriter / news ticker | ~4:15-4:45 รายงานปี 1981 | [Typewriter Typing](https://pixabay.com/sound-effects/film-special-effects-typewriter-typing-68696/) (escritor1, 0:28) | [typewriter bell](https://pixabay.com/sound-effects/film-special-effects-typewriter-bell-100087/) (MasterNavigator, 0:05) ใช้ปิดย่อหน้า | Pixabay CL |
| "Breaking news" sting (non-branded) | ~7:00 iPhone 2007 หรือ 7:54 Chapter 11 | [Breaking News Intro Logo](https://pixabay.com/sound-effects/musical-breaking-news-intro-logo-314320/) (BreakzStudios, 0:05; หน้าไม่อ้างแบรนด์ช่องข่าว) | [dramatic sting](https://pixabay.com/sound-effects/musical-dramatic-sting-118943/) (u_903n3qx7rq, 0:02) | Pixabay CL · ~~Dramatic Piano Sting (Chisper)~~ ตัดทิ้งเพราะ AI |
| Key turn / lock click ("กุญแจแห่งความผิดพลาด") | ~3:22 (1975), ~4:15 (1981), ~5:20 (1984) | [Key Twist in lock](https://pixabay.com/sound-effects/household-key-twist-in-lock-47832/) (KieranKeegan, 0:01) | [Turning key in the door lock](https://pixabay.com/sound-effects/film-special-effects-turning-key-in-the-door-lock-304969/) (AudioPapkin, 0:06) | Pixabay CL |
| Drawer close (ต้นแบบถูกเก็บเข้าลิ้นชัก) | ~3:40 | [drawer close](https://pixabay.com/sound-effects/household-drawer-close-92180/) (rpew1, 0:06) | [086183_Dresser Drawer Closing](https://pixabay.com/sound-effects/household-086183-dresser-drawer-closing-87326/) (0:01) | Pixabay CL |
| Whoosh / whip transition | 0:44, 3:22, 6:08, 7:54, 9:21, 10:45 | [Fast Whoosh](https://pixabay.com/sound-effects/film-special-effects-fast-whoosh-118248/) (StudioKolomna, 0:01) | [Whoosh Cinematic](https://pixabay.com/sound-effects/film-special-effects-whoosh-cinematic-376875/) (DRAGON-STUDIO, 0:02) | Pixabay CL |
| Low boom / impact hit | 0:35 (hit ของ cold open); 7:54 (Chapter 11) | [Cinematic Impact Boom 05](https://pixabay.com/sound-effects/film-special-effects-cinematic-impact-boom-05-352465/) (Universfield, 0:02) | [Cinematic Low Hit](https://pixabay.com/sound-effects/film-special-effects-cinematic-low-hit-291095/) (Universfield, 0:02) | Pixabay CL |
| Page turn / newspaper rustle | ~4:15 (รายงาน 1981), ~5:20 (ข่าวโอลิมปิก 1984), ~10:45 (เปิดบทวิเคราะห์) | [Rustling a newspaper](https://pixabay.com/sound-effects/film-special-effects-rustling-a-newspaper-66647/) (isapozhnik, 0:16) | [Newspaper Foley 4](https://pixabay.com/sound-effects/film-special-effects-newspaper-foley-4-196721/) (floraphonic, 0:01) | Pixabay CL |
| Gavel / court | 7:54-8:05 Chapter 11 (19 ม.ค. 2012) | [Gavel of Justice](https://pixabay.com/sound-effects/film-special-effects-gavel-of-justice-124029/) (IntrepidMedia, 0:03) | [Gavel Hammer court](https://pixabay.com/sound-effects/film-special-effects-gavel-hammer-court-79689/) (slowscope, 0:40) | Pixabay CL |
| Camera flash pop | 0:00-0:05 และ callback ~12:00 (กลับห้องแล็บ 1975) | [Old camera flash](https://pixabay.com/sound-effects/technology-old-camera-flash-6800/) (MichelleGrobler, 0:04) | [Vintage Camera Flash Powder and Shutter](https://pixabay.com/sound-effects/technology-vintage-camera-flash-powder-and-shutter-6243/) (Werra, 0:03) | Pixabay CL |

---

## UNVERIFIED alternates (ห้ามใช้จนกว่าจะตรวจหน้าเอง)

ตรวจไม่ได้จาก container นี้ เพราะ `incompetech.filmmusic.io`, `freesound.org` และ `jamendo.com` ถูก block ส่วน YouTube Audio Library ต้องล็อกอิน

- **Incompetech / Kevin MacLeod (CC BY 4.0, ต้องให้เครดิต):**
  - "Clean Soul" (calm piano, เหมาะกับ S7): มีลิสต์เครดิตของบุคคลที่สามชี้ไปที่ https://incompetech.filmmusic.io/song/3514-clean-soul แต่ยังไม่ได้เปิดหน้าจริง
  - "Investigations" (S3) และ "Lightless Dawn" (S7): ชื่อเพลงจากความจำ ไม่ได้ตรวจเลย
- **Jamendo:** ไม่ได้ตรวจ ถ้าจะใช้ ต้องดูว่าหน้าเพลงเขียน "CC BY" (ไม่มี NC/ND)
  - ข้อควรระวัง: ปุ่มดาวน์โหลดเชิงพาณิชย์ของ Jamendo Licensing เป็นเงื่อนไขแยกต่างหาก ไม่ใช่ CC
- **YouTube Audio Library:** ไม่ได้ตรวจ ผู้ใช้เลือกเองใน YouTube Studio > Audio Library
  - กรอง Genre = Cinematic/Ambient และ Attribution = "Attribution not required"
  - จดชื่อเพลง ศิลปิน และสถานะ attribution กลับมาลงไฟล์นี้

---

## Credits for description

ถ้าใช้แค่รายการที่ตรวจแล้วข้างบน (Pixabay ทั้งหมด) **ไม่ต้องใส่เครดิตตามกฎหมาย** (Pixabay Content License ไม่บังคับ) แต่แนะนำให้ใส่เพื่อความโปร่งใสและช่วยตอน dispute Content ID:

```
Music (Pixabay Content License, pixabay.com):
"Documentary Suspense" by leberch
"Vintage transport 1 Piano Only" by Billy_Ziogas
"Investigation - Investigation Music" by leberch
"Innovation" by AtlasAudio
"Tension" by Sub_Clair
"Mysterious Dark Ambient" by everything_is_dead
"Innovation" by The_Mountain
"Light And Shade: Heartfelt (Bittersweet Music)" by AlesiaDavina
Sound effects: Pixabay (Pixabay Content License)
```

แก้รายการให้ตรงกับเพลงที่ใช้จริง (primary หรือ backup) ก่อน publish

ถ้าสุดท้ายใช้เพลง Incompetech ต้องใส่บรรทัดนี้ (แทน `<Title>`):

```
"<Title>" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
```

ถ้าใช้เสียง freesound.org แบบ CC BY ต้องใส่ `"<sound name>" by <user> (freesound.org/s/<id>/) licensed under CC BY 4.0`

ปัจจุบัน**ไม่มีรายการ SFX ที่ต้องใช้บรรทัดนี้** เพราะ SFX ทั้งหมดมาจาก Pixabay


## จุดเปลี่ยนเพลงตามเวลาจริง (จาก shots.json)

| ช่วงเพลง | เริ่ม | จบ | อ้างอิง |
|---|---|---|---|
| 1 Cold open | 0:00.00 | 0:43.68 | เพลงกระแทก (hit) ที่ 0:35.6 "บริษัทที่ถือของ…" ; ลดเหลือ pad ใต้การ์ดชื่อเรื่อง 0:40.9 |
| 2 รุ่งเรือง | 0:43.68 | 3:21.27 | การ์ดบท 1 (0:43.7) ถึงจบบท 3 |
| 3 สามความผิดพลาด | 3:21.27 | 6:07.47 | กุญแจ 1 = 4:29.2 · กุญแจ 2 = 5:22.6 · กุญแจ 3 = 6:04.1 (ลดเพลง -3 dB 0.5 วิก่อนกุญแจ แล้วกลับ) |
| 4a ฟ้าหลอก | 6:07.47 | 7:00.35 | เบอร์ 1 กล้องดิจิทัล |
| 4b บีบ | 7:00.35 | 7:54.14 | เปลี่ยนที่ "แต่ปัญหาก็คือ" 7:00.7 |
| 5 ล่ม | 7:54.14 | 9:20.44 | การ์ดบท 8 (19 ม.ค. 2012) ; hit ที่ 8:49.5 (G-2012) |
| 6 Fujifilm | 9:20.44 | 10:44.84 | การ์ดบท 9 |
| 7 สรุป/ปิด | 10:44.84 | 12:56.83 | เพลงขึ้นเต็ม (ไม่มีเสียงพูด) ใต้การ์ดคำถาม 12:46.8-12:56.8 แล้ว fade 3 วิ |

## จุดวาง SFX (เวลา voice_clean / วิดีโอ)

| เวลา | เสียง | ช็อต |
|---|---|---|
| 0:05.5 | ชัตเตอร์กล้อง (กลไกเก่า) | s001 "กดชัตเตอร์" |
| 0:06.4-0:12.4 | เทปหมุน + ติ๊กเบาๆ | s002 G-TIMER23 |
| 0:12.5 | CRT เปิด/ฮัม | s003 G-CRT |
| 0:16.1 · 7:57.4 · 8:49.5 | flash pop / ข่าวด่วน sting | ทรานซิชัน flash |
| 0:30.4 · 7:54.1 | breaking-news sting | ข่าว A10 / การ์ดบท 8 |
| 0:35.6 · 8:49.5 | low boom/impact | hook / G-2012 |
| ทุกการ์ดบท (0:43.7, 2:08.5, 3:21.3, 4:41.0, 5:26.5, 6:07.5, 7:25.0, 7:54.1, 9:20.4, 10:44.8, 11:52.1) | whoosh/whip + ฟิล์มหมุนสั้น 1 วิ | G-CH01-11 |
| 1:04.0 · 1:16.5 | ชัตเตอร์เก่า | S02 / S03 |
| 1:41.9 · 3:04.6 | เครื่องคิดเงิน ka-ching | G-PRICE / G-MONEY step3 |
| 3:55.3 | ใส่เทปคาสเซ็ต | S21 |
| 4:26.0 · 5:15.6 · 8:20.5 | ตราปั๊ม (stamp) | G-PATENT / G-REPORT step4 / G-SALE |
| 4:29.2 · 5:22.6 · 6:04.1 | กุญแจไข/คลิก | G-KEY1-3 |
| ~4:39.5 | ลิ้นชักปิด | G-DRAWER |
| 4:46.5 | กระดาษ/แฟ้มเปิด | G-REPORT step1 |
| 5:50.3 | นาฬิกาติ๊ก (2 วิ) | G-OLYMPIC 72 ชม. |
| 8:03.1 | ค้อนศาล | G-CHAPTER11 |
| 12:37.7 | ไฟดับ/ฮัมหาย | G-DRAWER end |

ระดับ: SFX ต่ำกว่าเสียงพูด ~6-10 dB ห้ามทับพยางค์สำคัญ (ตัวเลข/ชื่อ); ฟุตเทจยืมทุกช็อตตัดเสียงเดิมทิ้ง

## SFX เพิ่ม (คลิก/ติ๊ก/บูม)

ตรวจหน้า Pixabay เมื่อ 2026-12-01 ทุกรายการใช้ "Free for use under the Pixabay Content License" ไม่ต้องให้เครดิต ไม่มี Mixkit

AI-check = เปิดหน้าเสียงแล้วหาป้าย "AI generated" ทุกรายการในตารางผลคือ **none** ยกเว้นที่ขีดฆ่าไว้

| # | Cue | ตัวเลือก | Title | Uploader | Duration | Page URL | AI-check | หมายเหตุ |
|---|---|---|---|---|---|---|---|---|
| 1 | Mouse click (variant A) | A1 | Mouse Click | Universfield | 0:01 | https://pixabay.com/sound-effects/film-special-effects-mouse-click-351398/ | none | "short, crisp" |
| 1 | Mouse click (variant A) | A2 | Mouse Click | Universfield | 0:01 | https://pixabay.com/sound-effects/technology-mouse-click-117076/ | none | ตัวสำรองของ A |
| 1 | Mouse click (variant B) | B1 | Computer Mouse Click 02 | Universfield | 0:01 | https://pixabay.com/sound-effects/film-special-effects-computer-mouse-click-02-383961/ | none | สลับ A/B ทุกครั้งที่ใช้ติดกัน |
| 1 | Mouse click (variant B) | B2 | Sound Of Mouse Click 4 | SoundReality | 0:01 | https://pixabay.com/sound-effects/technology-sound-of-mouse-click-4-478760/ | none | ตัวสำรองของ B คนละผู้อัปโหลด เสียงจึงต่างชัด |
| 2 | Soft UI / counter tick (นับเลข) | 1 | UI Click Soft | SoundShelfStudio | 0:02 | https://pixabay.com/sound-effects/technology-ui-click-soft-512213/ | none | "minimal, calm digital UI click" ตัดหัวให้สั้นแล้ววางซ้ำทุกเฟรมที่เลขเปลี่ยน ลด gain และ pitch ±1-2 st สลับกันเพื่อไม่ให้ฟังเป็น machine-gun |
| 2 | Soft UI / counter tick | 2 | UI Checkbox Tick | SoundShelfStudio | 0:02 | https://pixabay.com/sound-effects/film-special-effects-ui-checkbox-tick-517465/ | none | ใช้เป็น "ติ๊ก" สุดท้ายตอนเลขหยุด |
| 2 | (alt) | 3 | Tick Sound Effect (1) | u_a4gfvwagf1 | 0:03-0:04 | https://pixabay.com/sound-effects/film-special-effects-tick-sound-effect-1-336779/ | none | "short, crisp click... countdowns" |
| 2 | ~~rejected~~ | – | ~~Soft UI Hover Tick~~ | Turning_Pages | – | https://pixabay.com/sound-effects/film-special-effects-soft-ui-hover-tick-608625/ | **"AI generated"** | ห้ามใช้ |
| 3 | Film reel / projector rolling 1-2 วิ | 1 | Old School Projector | KevinBrown (Freesound) | 0:09 | https://pixabay.com/sound-effects/technology-old-school-projector-97973/ | none | "mechanical clicks and rolling reels" ตัดช่วงกลาง 1-2 วิ ใส่ fade in/out 80 ms |
| 3 | Film reel / projector rolling | 2 | FilmProjector_S08TE.641 | kauasilbershlachparodes | 0:05 | https://pixabay.com/sound-effects/technology-filmprojector-s08te641-494032/ | none | ตัด 1-2 วิ |
| 3 | (alt, ตรวจแล้วรอบก่อน) | – | Cine Projector | James2nd (Freesound) | 1:13 | https://pixabay.com/sound-effects/technology-cine-projector-54477/ | none | ใช้ซ้ำจากตาราง SFX เดิม |
| 4 | Low cinematic boom / sub hit | 1 | Cinematic Impact Boom 05 | Universfield | 0:02 | https://pixabay.com/sound-effects/film-special-effects-cinematic-impact-boom-05-352465/ | none | **ใช้ซ้ำ** (ตรวจแล้วรอบก่อน) |
| 4 | Low cinematic boom / sub hit | 2 | Cinematic Low Hit | Universfield | 0:02 | https://pixabay.com/sound-effects/film-special-effects-cinematic-low-hit-291095/ | none | **ใช้ซ้ำ** (ตรวจแล้วรอบก่อน) |
| 5 | Whoosh (variant A) | A | Fast Whoosh | StudioKolomna | 0:01 | https://pixabay.com/sound-effects/film-special-effects-fast-whoosh-118248/ | none | **ใช้ซ้ำ** สั้นและคม สำหรับ cut เร็ว |
| 5 | Whoosh (variant B) | B | Whoosh Cinematic | DRAGON-STUDIO | 0:02 | https://pixabay.com/sound-effects/film-special-effects-whoosh-cinematic-376875/ | none | **ใช้ซ้ำ** หนากว่า สำหรับเปลี่ยน section |
| 6 | Typewriter / keyboard burst ~1 วิ | 1 | Short And Fast Keyboard Typing | Alex_Jauk | 0:01 | https://pixabay.com/sound-effects/film-special-effects-short-and-fast-keyboard-typing-180122/ | none | ความยาวพอดี 1 วิ ใช้กับพาดหัวข่าว |
| 6 | Typewriter / keyboard burst | 2 | Keyboard typing one short | NCPRIME | 0:01 | https://pixabay.com/sound-effects/film-special-effects-keyboard-typing-one-short-292592/ | none | key-click สั้นกว่า |
| 6 | (alt, ฟีลพิมพ์ดีดยุคเก่า) | – | Typewriter Typing | escritor1 (Freesound) | 0:28 | https://pixabay.com/sound-effects/film-special-effects-typewriter-typing-68696/ | none | **ใช้ซ้ำ** ตัดให้เหลือ 1 วิ เหมาะกับข่าวยุค 1981-1984 มากกว่าคีย์บอร์ดคอม |
| 7 | Camera shutter (single) | 1 | Kodak Retinette load and shutter | Juanele96 (Freesound) | 0:03 | https://pixabay.com/sound-effects/technology-kodak-retinette-load-and-shutter-79847/ | none | **ใช้ซ้ำ** ตัดเฉพาะเสียงชัตเตอร์ |
| 7 | Camera shutter (single) | 2 | Yashica Electro GSN load and shutter | Juanele96 (Freesound) | 0:03 | https://pixabay.com/sound-effects/film-special-effects-yashica-electro-gsn-load-and-shutter-101744/ | none | **ใช้ซ้ำ** |

ระดับเสียงของ beat-level SFX:
- click และ tick ให้ต่ำกว่าเสียงพูด ~12-15 dB
- whoosh และ boom ต่ำกว่าเสียงพูด ~6-10 dB ตามกฎเดิม
- boom ให้ high-pass ที่ ~30 Hz และเช็ก true peak ≤ -1 dBTP
