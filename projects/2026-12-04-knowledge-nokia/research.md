# research: Nokia — ครองตลาดมือถือโลก แล้วขายแผนกมือถือทิ้ง
วันที่ทำ: 2026-12-04 · ผู้ทำ: researcher · สำหรับ: คลิปยาว 10-14 นาที + Short 2 ตัว (ช่อง knowledge)

## 0. อ่านก่อน: สถานะการเข้าถึงแหล่ง (สำคัญมาก)
ในรอบนี้ WebFetch เปิดได้เฉพาะ **en.wikipedia.org** ส่วนโดเมนอื่นเปิดไม่ได้ทั้งหมด (getaddrinfo ENOTFOUND = อยู่นอก allowlist ของเซสชัน หรือถูกบล็อก) ตามกฎ "ล้มเร็ว" เลิกแต่ละโดเมนหลังพังครั้งเดียว:
news.microsoft.com, www.nokia.com, techcrunch.com, m.gsmarena.com, www.engadget.com, www.pressebox.com, www.computerworld.com, www.theregister.co.uk, www.sec.gov (ENOTFOUND); www.bbc.com, www.theguardian.com, web.archive.org (ถูกบล็อก).
Reuters/FT/Bloomberg/NYT/WSJ/Gartner/IDC ไม่ได้ลองเปิดโดยตรง (โดเมนอื่นพังหมดแล้ว) ส่วน INSEAD/Aalto ไม่ได้ลองเปิดเช่นกัน

ผลคือ **ไม่มีข้อเท็จจริงข้อไหนผ่านเกณฑ์ ✅** (กฎ reality-check: Wikipedia = ระดับ 6 ใช้หาต้นทางเท่านั้น; ตัวเลขต้องมีต้นฉบับระดับ 1-4 หรือข่าวระดับ 5 สองแหล่งที่เปิดอ่านจริง) ป้ายที่ใช้:

| ป้ายแหล่ง | ความหมาย |
|---|---|
| **[WP-เปิดแล้ว]** | เปิดหน้า Wikipedia อ่านจริงในรอบนี้ (จดเลขอ้างอิงของ WP ไว้) แต่ **ยังไม่ได้ตามไปเปิดต้นฉบับของอ้างอิง** |
| **[ผลค้น-ไม่ได้เปิด]** | มาจากสรุปผลค้นหา (WebSearch) มีลิงก์ แต่ **ไม่ได้เปิดหน้านั้นอ่านเอง** |
| ⚠️ **เปิดต้นฉบับไม่ได้** | ตัวเลข/คำพูดหลัก ต้องให้ผู้กำกับเปิดเองด้วย `tools/get.sh` ก่อนขึ้นจอ/ในบท; ห้ามพูดเหมือนยืนยันแล้ว |

กฎสำหรับบท/กราฟิก: ตัวเลขบนจอต้อง ✅ เท่านั้น → ทุกตัวเลขในไฟล์นี้ต้องถูกตรวจต้นฉบับก่อนขึ้นจอ (รายการลิงก์ต้นฉบับที่ต้องเปิดอยู่ท้ายไฟล์)

---

## 1. ต้นกำเนิด
- **F01** Nokia ก่อตั้ง 12 พ.ค. 1865 เป็นโรงเยื่อกระดาษ; Fredrik Idestam ตั้งโรงเยื่อไม้บดที่แก่งน้ำ Tammerkoski ใกล้เมือง Tampere (infobox ระบุผู้ร่วมก่อตั้ง Idestam, Leo Mechelin, Eduard Polón; วันที่ในหน้า Nokia ไม่มีอ้างอิงเฉพาะ, หน้า History of Nokia อ้าง [1]). ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Nokia , https://en.wikipedia.org/wiki/History_of_Nokia  — ไม่พบแหล่งแรกที่เปิดอ่านได้
  - หมายเหตุ: คำถามเรื่อง "Nokia town" ชื่อบริษัทมาจากแม่น้ำ/เมือง Nokia: ในหน้าที่อ่านไม่ได้ยืนยัน → **ไม่พบ** (อย่าพูดจนกว่าจะตรวจ)
- **F02** ปี 1967 Nokia, Kaapelitehdas (Finnish Cable Works) และ Finnish Rubber Works ควบรวมเป็น Nokia Corporation มีธุรกิจ ป่าไม้ สายเคเบิล ยาง และอิเล็กทรอนิกส์ ⚠️ [WP-เปิดแล้ว] Nokia [32]; Nokian Tyres [4] (ระบุ Suomen Kumitehdas Oy, Kaapelitehdas, Nokia Aktiebolag)
- **F03** รองเท้าบูตยาง: จากหน้า Wikipedia ที่เปิดได้ **ไม่พบ** ข้อความยืนยันเรื่องรองเท้าบูตยางของ Nokia (ยังไม่ได้เปิดหน้าอื่น) → ถือว่า "ยังไม่ยืนยัน" ห้ามพูดเป็นข้อเท็จจริงจนกว่าจะหาแหล่งได้ (ส่วนยางที่ยืนยันได้ในระดับ WP คือบริษัท Finnish Rubber Works รวมเข้า Nokia ใน F02)
- **F04** ธุรกิจยางรถ: แผนกยางรถแยกออกปี 1988 (Nokia Tyres Ltd, ร่วมทุนกับ SP Tyres UK/Dunlop ของ Sumitomo Rubber) ตอน Nokia หันมาเน้นสื่อสารเคลื่อนที่; ปี 1995 เข้าตลาดหลักทรัพย์เฮลซิงกิและเปลี่ยนชื่อเป็น Nokian; ปี 2003 Nokia ขายหุ้นราว 2 ล้านหุ้นให้ Bridgestone Europe 73.2 ล้านดอลลาร์สหรัฐ ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Nokian_Tyres (ref [2],[4],[10])  → ใช้เป็นจุดหักมุม "ยังมีบริษัท Nokian Tyres" ได้เมื่อตรวจต้นฉบับ
- **F05** Jorma Ollila เป็น CEO ม.ค. 1992 (แทน Simo Vuorilehto) ดูแลถึง 2006 และทำให้โทรคมนาคมเป็นธุรกิจหลักเดียว ⚠️ [WP-เปิดแล้ว] Nokia (ไม่มีอ้างอิงตรงประโยค), History of Nokia [37]
- **F06** First GSM call: 1 ก.ค. 1991 ที่เฮลซิงกิ นายกรัฐมนตรี Harri Holkeri โทรผ่านเครือข่าย GSM 900 MHz ที่สร้างโดย Nokia และดำเนินงานโดย Radiolinja โดยใช้โทรศัพท์ GSM ต้นแบบของ Nokia (คำตอบข้อสงสัย: ใช่ ใช้อุปกรณ์ Nokia); เครือข่าย GSM แรกส่งมอบให้ Radiolinja ปี 1989; มือถือ GSM เชิงพาณิชย์เครื่องแรก Nokia 1011 วางขายปี 1992 ⚠️ [WP-เปิดแล้ว] Nokia (ไม่มี ref), History of Nokia [26][27]

## 2. ยุครุ่ง
- **F07** Nokia เป็นผู้ผลิตมือถือใหญ่สุดของโลกตั้งแต่ 1998 ถึง 2012 (History of Nokia [40]) และข่าว Gartner Q1 2012 ระบุ Samsung แซงขึ้นที่ 1 แทน Nokia ซึ่งครองที่ 1 มาตั้งแต่ 1998 ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/History_of_Nokia ; [ผลค้น-ไม่ได้เปิด] https://ibtimes.com/samsung-takes-mobile-crown-nokia-world-mobile-sales-dipped-2012-1082344 , https://www.engadget.com/2012-05-16-gartner-global-mobile-phone-sales-samsung.html
  - ข้อควรระวัง: ข่าว Gartner บอกแซงในไตรมาส Q1 2012 (20.7% vs 19.8% ตามผลค้น) ส่วนปีเต็ม 2012 Samsung 22% vs Nokia 19.1% → เลือกพูด "ปี 2012" หรือ "ไตรมาสแรก 2012" ให้ตรงกับแหล่งที่เปิดตรวจแล้ว
- **F08 ส่วนแบ่งตลาดมือถือทั้งหมดรายปี (Gartner, หน่วย = ยอดขายถึงผู้ใช้ปลายทาง "sales to end users" เป็นจำนวนเครื่อง ไม่ใช่รายได้)** ⚠️ ทุกแถวเปิดต้นฉบับ Gartner ไม่ได้ ได้จากรายงานข่าวที่คัดตาราง Gartner มา:

| ปี | Nokia ส่วนแบ่ง | ยอดขาย Nokia (ล้านเครื่อง) | แหล่ง (ไม่ได้เปิด) |
|---|---|---|---|
| 2005 | **ไม่พบ** | ไม่พบ | ต้องหา Gartner "Dataquest 2005" |
| 2006 | 34.8% | 344.9 | ผลค้น: ตารางที่ trich มาจาก Gartner 4Q07 (ดู 2007) |
| 2007 | 37.8% (Q4 2007 ≈ 40%; WP ว่า Q4 2007 = 40.4%) | 435.5 | https://www.pressebox.com/pressrelease/gartner-uk-ltd/Gartner-Says-Worldwide-Mobile-Phone-Sales-Increased-16-Per-Cent-in-2007/boxid/156427 (ผลค้น), https://www.adweek.com/?p=320892 |
| 2008 | 38.6% (WP ว่านี่คือจุดพีกรายปี [87]) | 472.3 | [WP-เปิดแล้ว] Nokia [87]; ผลค้นตาราง Gartner |
| 2009 | 36.4% | 440.9 | https://news.softpedia.com/news/Nokia-Remains-Market-Phone-Leader-Gartner-Says-135793.shtml , https://m.gsmarena.com/2009_world_handset_sales_ranked_iphone_os_eats_winmo-news-1469.php (ผลค้น) |
| 2010 | 28.9% | 461.3 | https://www.computerworld.com/article/2512940/android-smartphone-sales-leap-to-second-place-in-2010--gartner-says.html (ผลค้น) |
| 2011 | 23.8% (Samsung 17.7%, Apple 5.0%) | 422.5 | https://www.telecomlead.com/smart-phone/top-10-handset-makers-in-the-world-based-on-market-share-in-2011-6845 (ผลค้น) |
| 2012 | 19.1% (Samsung 22%) | **ไม่พบ** | https://ibtimes.com/samsung-takes-mobile-crown-nokia-world-mobile-sales-dipped-2012-1082344 (ผลค้น); Q4 2012 Nokia 18% ต่ำสุดเท่าที่เคยมี (ผลค้น) |
| 2013 | **ไม่พบ** (ขายแผนกมือถือแล้ว) | ไม่พบ | ต้องหา Gartner 2013 |

  - ความไม่สอดคล้อง: ผลค้น 2010 บอก "7.5% drop" แต่จริงๆ 36.4→28.9 คือลด **7.5 จุดเปอร์เซ็นต์** ไม่ใช่ 7.5% → ในบทพูด "ลดลง 7.5 จุด" หรือ "จาก 36% เหลือ 29%"
  - Gartner รายไตรมาสที่ผลค้นพบ: Q3 2007 = 110.2 ล้านเครื่อง 38.1%; Q2 2007 มี 36.9% (อีกแหล่งว่า 35.1% น่าจะผิด); Q4 2011 Nokia 23.4% vs Samsung 19.4% (Engadget, ผลค้น)
  - **ค่าที่ปลอดภัยสำหรับกราฟ**: ใช้ 2006-2012 ตามตารางด้านบนหลังตรวจ Gartner; ปี 2005 และ 2013 ยังไม่มี → กราฟอย่าทำช่องที่ไม่มีข้อมูล
- **F09 ส่วนแบ่ง smartphone (แยกนิยามให้ชัด)** ⚠️
  - (ก) ส่วนแบ่งของ **Nokia ในตลาด smartphone (ตามผู้ผลิต)**: 2007 = 50.9% → 2008 = 40.8% [WP-เปิดแล้ว] History of Nokia [96]; Q4 2007 = 51% [WP-เปิดแล้ว] Nokia [79]. ปี 2009-2012 **ไม่พบ** แบบรายปีที่เปิดอ่านได้
  - (ข) ส่วนแบ่งของ **ระบบปฏิบัติการ Symbian** (ไม่ใช่เท่ากับ Nokia): ปลาย 2007 = 62.5% (Symbian), Windows Mobile 11.9%, BlackBerry 10.9%; ปลาย 2008 = 52.4%; 2009 = 46.1%; 2010 = ~32% (Android 30%, มีแท็ก citation needed ใน WP) [WP-เปิดแล้ว] History of Nokia [96][103]. Wikipedia หน้า Symbian ให้ 2006 = 67% [26] หรือ 73% [88] (ขัดกันเอง) และ Q2 2011 = 22.1% [89] → ถ้าจะใช้ ให้ใช้ช่วง 2007-2009 ที่มีเลขจากแหล่งเดียวกัน
  - ปี Gartner: Apple เป็นผู้ขาย smartphone อันดับ 1 ของปี 2011 (19%) [ผลค้น-ไม่ได้เปิด] https://www.phonearena.com/news/Apple-is-the-largest-smartphone-vendor-to-end-users-for-2011-says-Gartner_id26911 ; Samsung ที่ 1 ใน Q3 2011 (ผลค้น)
- **F10 Nokia ต่อเศรษฐกิจฟินแลนด์**: ที่พีกปี 2000 Nokia คิดเป็น ~4% ของ GDP ฟินแลนด์, 21% ของการส่งออก, 70% ของมูลค่าตลาด Nasdaq Helsinki; ปี 2006 = 1.6% GDP, ~16% ส่งออก ⚠️ [WP-เปิดแล้ว] Nokia [29][30][214]. มูลค่าตลาดสูงสุดเป็นตัวเงิน **ไม่พบ** ในหน้าที่อ่าน
- **F11 Nokia 1100**: เปิดตัว 2003, ขาย ~250 ล้านเครื่อง ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/List_of_best-selling_mobile_phones (ref [1] "Top 10 Best Selling Nokia Phones", [4] Telegraph, [5] "Nokia hits: The best-selling Nokia phones ever"; หน้ามีแบนเนอร์ว่าความถูกต้องถูกโต้แย้ง มิ.ย. 2025) — History of Nokia ระบุปีเปิดตัว 2003 แต่ไม่มียอดขาย; Nokia 1110 (2005) ก็ถูกลงยอด 250 ล้านเช่นกัน
- **F12 Nokia 3310**: ประกาศ 1 ก.ย. 2000 วางขายไตรมาส 4 ปี 2000; ยอดขาย 126 ล้านเครื่อง **แต่ press release ที่ WP อ้างระบุว่าตัวเลขนี้คือ 3310 + 3330 รวมกัน** (3310 อย่างเดียวไม่ใช่ 126 ล้าน) ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Nokia_3310 [4][5]; List of best-selling... (ลง 126 ล้าน). **ค่าที่ปลอดภัย: "3310 กับ 3330 รวมกันราว 126 ล้านเครื่อง"**
- **F13 Snake**: ตามหน้า Snake (video game genre) "ในปี 1998 เกม Snake ถูกปล่อยบน Nokia 6110" [12] — **ขัดกับสมมติฐาน 1997 ในโจทย์**; ตัวเลขจำนวนเครื่องที่มี Snake และชื่อผู้ออกแบบ (Taneli Armanto) **ไม่ปรากฏในหน้าที่อ่าน** (Armanto ถูกกล่าวถึงเฉพาะ Snake Rewind 2015); MoMA 2012 บอกว่าอยากเก็บ Snake ของ Nokia เป็น 1 ใน 40 เกม [46]; 3310 มี Snake II ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Snake_(video_game_genre) , Nokia_3310 [15]. **ค่าที่ปลอดภัย: "ปลายยุค 90"** จนกว่าจะตรวจต้นฉบับปี 6110
- **F14 Nokia tune**: เป็นท่อน (ห้อง 13-16) ของ *Gran Vals* ที่ Francisco Tárrega แต่งปี 1902 [1]; 1992 ใช้ในโฆษณา Nokia 1011 (บันทึกเสียงปี 1989 โดย Lubomír Brabec) [3][4]; 1993 Anssi Vanjoki กับ Lauri Kivinen เลือกท่อนนี้ [6][7]; 1994 ปรากฏเป็นริงโทนใน Nokia 2110; รายงานปี 2009 ประมาณ 1.8 พันล้านครั้งต่อวัน ≈ 20,000 ครั้งต่อวินาที (อ้างจาก TED talk ของ Julian Treasure) [20] — คิดเอง 1.8e9 ÷ 86,400 = 20,833/วินาที สอดคล้อง ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Nokia_tune ; เป็นตัวเลขประมาณการแหล่งเดียว ใช้ "มีการประเมินว่า…"
- **F15 Nokia 9000 Communicator**: ประกาศที่ CeBIT 1996 วางขาย 15 ส.ค. 1996; GSM ส่ง/รับอีเมลและแฟกซ์ 9.6 kbit/s มีจอ 640x200 และคีย์บอร์ดเต็ม; Jorma Ollila: "We were five years ahead." [10] (คำพูดอ้างจาก WP; ต้นฉบับยังไม่ได้เปิด) ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Nokia_9000_Communicator
- **F16 Nokia N95**: เปิดตัว 26 ก.ย. 2006 (นิวยอร์ก), เริ่มขาย มี.ค. 2007 (8 มี.ค. ในยุโรป/เอเชีย/ตะวันออกกลาง), ราคา ~€550; ขายราว 7 ล้านเครื่องถึงสิ้นปี 2007, ≥10 ล้านเครื่องถึง Q1 2008 (WP ระบุยอดอ้างอิงขัดกัน: ชื่ออ้างอิง [9] เขียน 15 ล้าน) ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Nokia_N95 [3][5][12][30][31]
- **F17 ยอดขาย Nokia รายรุ่นอื่น (บริบท)**: 3210 (1999) 160 ล้าน (disputed), 1200 (2007) 150 ล้าน, 105 series (2013) 200 ล้าน ⚠️ [WP-เปิดแล้ว] List_of_best-selling_mobile_phones — หน้านี้ตั้งธง disputed ใช้ได้เฉพาะ "ราว"

## 3. iPhone และ Android
- **F18** iPhone ประกาศ 9 ม.ค. 2007 (Steve Jobs keynote, Macworld, ซานฟรานซิสโก) วางขายในสหรัฐ 29 มิ.ย. 2007 ราคา $499 (4GB) / $599 (8GB) พร้อมสัญญา 2 ปี ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/IPhone_(1st_generation) [11] — ต้นฉบับ Apple press release เปิดไม่ได้
- **F19** Android เครื่องแรก HTC Dream (T-Mobile G1) วางขายสหรัฐ **20 ต.ค. 2008** (WP; โจทย์ถามว่า 22 ต.ค. → WP ให้ 20 ต.ค.) ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/HTC_Dream [6][7] (CNET, Gizmodo) — ประโยค "เครื่องแรกที่ขาย Android" ใน WP ไม่มีอ้างอิง
- **F20 ปฏิกิริยาผู้บริหาร Nokia ต่อ iPhone**: **ไม่พบ** คำพูดผู้บริหาร Nokia ช่วงนั้นที่เปิดอ่านและยืนยันได้ → ห้ามใส่คำพูดสมมติ. (ข้อหนึ่งที่ยืนยันบางส่วนจาก F15: Ollila พูดถึง Communicator ปี 1996 ไม่เกี่ยวกับ iPhone)
- **F21 Nokia มีทัชสกรีนก่อน iPhone**: Nokia 7710 ประกาศ 2 พ.ย. 2004 เป็น "อุปกรณ์ Nokia เครื่องแรกที่มีทัชสกรีน" จอ 3.5 นิ้ว 640x320 (อ้างจากหน้า WP [1] press release Nokia 2004, [2] Tekniikka & Talous 2012 ภาษาฟินแลนด์, [3] GSMArena) — **WP ไม่ได้ยืนยันว่ามีต้นแบบสมาร์ตโฟนทัชสกรีนก่อน iPhone มากกว่านี้** ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Nokia_7710 ; ต้องระวังคำว่า "เครื่องแรกของโลก" ห้ามใช้ (ยืนยันแค่ "เครื่องแรกของ Nokia")

## 4. Symbian, MeeGo และ "มีการวิเคราะห์ว่า…"
- **F22** Symbian: ส่วนแบ่ง OS ดู F09(ข); Nokia 808 PureView (2012) เป็นสมาร์ตโฟน Symbian ตัวสุดท้ายของ Nokia; Nokia หยุดรับซอฟต์แวร์ Symbian ใหม่ ม.ค. 2014 ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Symbian [24][23][41]
- **F23** MeeGo/N9: Nokia N9 ประกาศ 21 มิ.ย. 2011 (สิงคโปร์) ขายปลายเดือน ก.ย. 2011 เป็นเครื่อง Nokia เครื่องเดียวที่ใช้ MeeGo (Harmattan); ไม่วางขายในตลาดใหญ่หลายแห่ง (สหรัฐ อังกฤษ เยอรมนี ฝรั่งเศส อิตาลี สเปน); Nokia ไม่เปิดเผยยอดขาย; ราคา ~€480 (16GB) ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Nokia_N9 [12][29][56]. มีคำวิจารณ์ว่าการทิ้ง MeeGo มีส่วนต่อการตกต่ำ แต่ WP ติดแท็ก "ต้องการแหล่งที่ดีกว่า" → ใช้เป็นมุมถกเถียงเท่านั้น
- **F24 การวิเคราะห์เชิงวิชาการ (ยังไม่ได้เปิดต้นฉบับ)** ⚠️: **มีการวิเคราะห์ว่า** (Vuori & Huy, 2016, Administrative Science Quarterly 61(1): 9-51, DOI 10.1177/0001839215606951; สัมภาษณ์ผู้บริหารระดับสูงและกลาง Nokia ช่วง 2005-2010) ความกลัวร่วมกันในองค์กรทำให้ข้อมูลไหลไม่ดีและขัดขวางนวัตกรรม — สรุปจากสรุปของ Aalto/INSEAD ที่ได้จากผลค้นเท่านั้น ไม่ได้เปิดบทความ: [ผลค้น-ไม่ได้เปิด] https://aalto.fi/en/news/nokia-analysis-made-it-to-top-publication-in-organisational-and-managerial-research , https://knowledge.insead.edu/strategy/who-killed-nokia-nokia-did , https://mycourses.aalto.fi/pluginfile.php/898294/mod_folder/content/0/VuoriHuy.pdf . ผลค้นยังกล่าวถึง "ผู้บริหารระดับสูงกลัวจากภายนอก (เสียตลาด) ส่วนระดับกลางกลัวจากภายใน" และ INSEAD อ้าง 76 interviews — **รายละเอียดเหล่านี้ต้องตรวจจากบทความจริงก่อนเขียนบท**; อย่าสรุปเป็นสาเหตุเดียว (งานเดียว, กรณีศึกษาคุณภาพ)
- **F25** อีกชิ้นจากผลค้น (ไม่ได้เปิด): "The curse of agility: The Nokia Corporation and the loss of market dominance in mobile phones, 2003-2013" (Aalto) https://acris.aalto.fi/ws/portalfiles/portal/62557237/The_curse_of_agility_The_Nokia_Corporation_and_the_loss_of_market_dominance_in_mobile_phones_2003_2013.pdf — เนื้อหา **ไม่พบ/ไม่ได้อ่าน**

## 5. Stephen Elop
- **F26** Nokia ประกาศ 10 ก.ย. 2010 ตั้ง Stephen Elop (มาจาก Microsoft) เป็น CEO แทน Olli-Pekka Kallasvuo เป็น CEO คนแรกที่ไม่ใช่ชาวฟินแลนด์; เริ่มงาน 21 ก.ย. 2010 ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Stephen_Elop [42][44]; Nokia (infobox) [93]
- **F27 Burning platform memo**: เขียนภายในต้นปี 2011 รั่วผ่าน Engadget เมื่อ **8 ก.พ. 2011** (WSJ ลงเต็ม 9 ก.พ. 2011 ตามผลค้น); Nokia ไม่ยืนยันความถูกต้องตอนแรก แต่สื่อหลายแห่งอ้างแหล่งภายในว่าจริง; Elop ภายหลังเรียกมันว่า "a very powerful statement of the reality of the situation without a lot of marketing polish on it" [60]
  - ประโยคที่ WP อ้างได้ (ตรงตัว, ผ่านหน้า WP): "The battle of devices has now become a war of ecosystems" [58][59]; "Our competitors aren't taking our market share with devices; they are taking our market share with an entire ecosystem." [58]
  - ประโยคจากผลค้น (ไม่ได้เปิด): "We fell behind, we missed big trends, and we lost time." ผลค้นบอกว่ามุกเรื่องแท่นขุดเจาะน้ำมันในทะเลเหนือที่ไฟไหม้ (บทความผลค้นเชื่อมกับ Piper Alpha ปี 1988 — เป็นการตีความของบทความนั้น ไม่ใช่คำของ Elop) **ข้อความเต็มของย่านแท่นขุดเจาะ ยังไม่ได้เปิดอ่านเอง** — ห้ามถอดคำพูดเรื่องแท่นขุดเจาะเอง ต้องให้ผู้กำกับเปิดต้นฉบับ
  - ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Stephen_Elop [56][58][59][60]; [ผลค้น-ไม่ได้เปิด] https://www.engadget.com/2011/02/08/nokia-ceo-stephen-elop-rallies-troops-in-brutally-honest-burnin/ , https://web.archive.org/web/20110211203320/http://blogs.wsj.com/tech-europe/2011/02/09/full-text-nokia-ceo-stephen-elops-burning-platform-memo/
- **F28 ข้อตกลง Microsoft 11 ก.พ. 2011**: Nokia ประกาศ "strategic partnership" ใช้ Windows Phone เป็นแพลตฟอร์มสมาร์ตโฟนหลัก Symbian ทยอยเลิก ⚠️ [WP-เปิดแล้ว] Stephen_Elop [60], Windows_Phone [27], Nokia_N9 [11]
- **F29 ราคาหุ้นวันประกาศ**: ผลค้น: Bloomberg รายงานหุ้นลง 14% (ลดแรงสุดตั้งแต่ 16 ก.ค. 2009), ปิดวันศุกร์ลง 14.2%, ในช่วงท้ายการซื้อขายที่เฮลซิงกิราคา €7.00; วันจันทร์ลดต่ออีก 5.56% ⚠️ [ผลค้น-ไม่ได้เปิด] https://www.bloomberg.com/news/2011-02-11/nokia-joins-forces-with-microsoft-to-challenge-dominance-of-apple-google.html , https://thedailyrecord.com/2011/02/11/nokia-microsoft-in-pact-to-rival-apple-google/ . (AP ตอนแรกรายงาน -8% ที่ €7.46 ระหว่างวัน → ตัวเลขต่างกันตามเวลา; ค่าที่ปลอดภัย: "ราว 14% ในวันนั้น") ส่วนหน้า Nokia (WP) **ไม่มี** ตัวเลขวันนั้น
- **F30 หุ้นช่วง Elop**: WP ว่ามูลค่าหุ้น Nokia ลด 62% ตลอดช่วง Elop (2010-2014) [55] และ 85% ณ มิ.ย. 2013 นับจากเขารับตำแหน่ง [99] — **สองตัวเลขนี้ไม่สอดคล้องกันเอง** และเป็น WP เท่านั้น → ห้ามขึ้นจอ
- **F31** Lumia 800: Elop เปิดตัวที่ Nokia World 26 ต.ค. 2011 วางขายยุโรป พ.ย. 2011; 26 ม.ค. 2012 Nokia ว่าขาย Lumia รวม "well over 1 million" ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Nokia_Lumia_800 [8][9][40]
- **F32 ส่วนแบ่ง Windows Phone**: Gartner (ตาม WP) Q2 2011 1.6%, Q4 2011 1.9%, Q4 2012 3%, Q3 2013 3.6% (สูงสุดรายไตรมาสที่หน้าให้), ปี 2013 3.2% [144]; IDC ว่ายอดพีก 3.4% ปี 2013 แล้ว Q2 2014 = 2.5%; ปี 2016 ต่ำกว่า 1%; Lumia ของ Nokia เป็นเครื่อง Windows Phone ส่วนใหญ่ปี 2013 ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Windows_Phone [129]-[145],[12]
- **F33 คำพูด "We didn't do anything wrong, but somehow, we lost" (Elop แถลงขายปี 2013)**: **ยืนยันไม่ได้ → ห้ามใช้ในบท/ซับ/ปก.** ค้นแล้ว 1 รอบ (ผลค้นไม่เจอข้อความนี้ในแหล่งใดเลย) และหน้า WP ที่เปิด (Stephen_Elop, Nokia, History of Nokia) ไม่มีประโยคนี้ ไม่มีต้นฉบับวิดีโอ/ทรานสคริปต์. จัดเป็น ❌ "ยังไม่มีหลักฐาน" จนกว่าจะพบต้นฉบับ (เพื่อกันเข้าใจผิด: ประโยคที่ยืนยันบางส่วนคือจาก memo 2011 "we fell behind, we missed big trends, and we lost time" — ยังต้องเปิดต้นฉบับ)

## 6. ขายให้ Microsoft
- **F34 ประกาศ 3 ก.ย. 2013**: Microsoft จะซื้อธุรกิจ Devices & Services ของ Nokia ราคา **€3.79 พันล้าน** + license สิทธิบัตร (10 ปี) **€1.65 พันล้าน** = **€5.44 พันล้านเงินสด**; ธุรกิจที่โอนมีรายได้ ~€14.9 พันล้าน (เกือบ 50% ของยอดขายสุทธิ Nokia ปี 2012); Nokia คงพอร์ตสิทธิบัตร; Microsoft ได้แบรนด์ Lumia และ Asha ส่วน Nokia ยังเป็นเจ้าของแบรนด์ Nokia; Elop ลงจาก CEO ไปเป็น EVP Devices & Services ⚠️ [ผลค้น-ไม่ได้เปิด] https://news.microsoft.com/2013/09/03/microsoft-to-acquire-nokias-devices-services-business-license-nokias-patents-and-mapping-services/ (เปิดไม่ได้: ENOTFOUND); History of Nokia [WP-เปิดแล้ว] ยืนยัน €3.79bn และ €1.65bn สำหรับ license 10 ปี [145]-[148] และ Stephen_Elop [WP-เปิดแล้ว] "€5.4 พันล้าน" [100][101]
  - ในหน้า WP บางหน้าระบุ "2 ก.ย." (Windows_Phone [38]) vs 3 ก.ย. → **ค่าปลอดภัย: ประกาศ 3 ก.ย. 2013 เวลาฟินแลนด์** (ถ้าจะพูดสหรัฐ "2 ก.ย." ต้องตรวจเวลา); ข้อขัดกันอีกเรื่อง: ในหน้า History of Nokia ระบุปิดดีล 25 เม.ย. 2014
- **F35 มูลค่าเป็นดอลลาร์**: WSJ พาดหัว "Microsoft in $7.17 Billion Deal for Nokia Cellphone Business" (ลิงก์ผ่าน WP Nokia หน้า 2) ⚠️ ไม่ได้เปิด https://www.wsj.com/articles/SB10001424127887324432404579051931273019224 ; TechCrunch พาดหัว "$7.2B" (ผลค้น) → ใช้ "ราว 7.2 พันล้านดอลลาร์" ได้เมื่อตรวจ
- **F36 ปิดดีล**: 25 เม.ย. 2014; Nokia แจ้งว่ามูลค่ารวมจะสูงขึ้นเล็กน้อยกว่า €5.44bn หลังปรับ (ผลค้น) ⚠️ [ผลค้น-ไม่ได้เปิด] https://www.nokia.com/newsroom/nokia-completes-sale-of-substantially-all-of-its-devices--services-business-to-microsoft/ ; [WP-เปิดแล้ว] History of Nokia [145]-[148]; หน่วยกลายเป็น Microsoft Mobile
- **F37 พนักงานที่ย้ายไป (~32,000?)**: **ไม่พบ** ในหน้าที่เปิดได้ (WP Microsoft_Mobile ไม่ให้จำนวน) → ต้องเปิด press release ต้นฉบับ
- **F38 Elop หลังขาย**: กลับ Microsoft ปี 2014 เป็น EVP Microsoft Devices Group [119]; ถูกเลิกจ้าง 17 มิ.ย. 2015 ตอนปรับลดแผนก [123] ⚠️ [WP-เปิดแล้ว] Stephen_Elop. มีรายงาน $6 ล้านโบนัสแรกเข้า + เงินเดือน $1.4 ล้าน (เปิดเผย 11 มี.ค. 2011) [96] [WP-เปิดแล้ว] Nokia
- **F39 ซื้อหุ้น Siemens คืน**: ก.ค. 2013 Nokia ซื้อหุ้น Siemens ในกิจการร่วมทุน Nokia Siemens Networks มูลค่า $2.2 พันล้าน (≈ €1.7B; ผลค้นบอก $2.21B) กลายเป็น Nokia Solutions and Networks แล้วเปลี่ยนชื่อเป็น Nokia Networks ⚠️ [WP-เปิดแล้ว] Nokia [143][144]; [ผลค้น-ไม่ได้เปิด] PCWorld https://www.pcworld.com/article/2046126/nokia-buys-out-renames-nokia-siemens-networks.html

## 7. ผลหลังขาย
- **F40 2014 ปลดพนักงาน**: Microsoft ก.ค. 2014 แจ้งตัดงานกว่า 18,000 ตำแหน่ง (ทั้งบริษัท ส่วนใหญ่เกี่ยวกับรวม Nokia) ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/Microsoft_Mobile [64]; ในหน้า History of Nokia ระบุว่า ก.ค. 2014 Microsoft ปลดอดีตพนักงาน Nokia 12,500 คน [160] → **ทั้งสองต่างตัวเลข/ขอบเขต ใช้ "ราว 12,500 คนจากอดีตพนักงาน Nokia ภายใน 18,000 ตำแหน่งทั้งบริษัท" ได้เมื่อตรวจ**
- **F41 Microsoft 8 ก.ค. 2015**: ตัดขาดทุน (impairment) **~$7.6 พันล้าน** ที่เกี่ยวกับธุรกิจ Nokia Devices & Services + restructuring ~$750-850 ล้าน + ลดตำแหน่ง **สูงสุด 7,800** ส่วนใหญ่ในธุรกิจโทรศัพท์ (Nadella: เลิกกลยุทธ์ที่จะโตเป็นธุรกิจโทรศัพท์เดี่ยว). ไม่กระทบกระแสเงินสด (ตามผลค้น). WP Microsoft_Mobile ระบุ $7.6B ใน [120][121] แต่คำนำของหน้าเดียวกันเขียน $7.8B → ตัวเลขใน WP ขัดกัน; ⚠️ ต้นฉบับ: https://news.microsoft.com/2015/07/08/microsoft-announces-restructuring-of-phone-hardware-business/ (เปิดไม่ได้), https://fortune.com/2015/07/08/microsoft-layoffs/ , https://techcrunch.com/2015/07/08/microsoft-writes-down-7-6b-of-its-nokia-acquisition-announces-7800-layoffs , https://www.csmonitor.com//Business/2015/0708/Microsoft-to-cut-7-800-jobs-in-restructuring-move (ผลค้น ทั้งหมดไม่ได้เปิด; CSM ว่าจ่าย $7.3B → ตัดขาดทุนมากกว่าราคาซื้อ)
- **F42 พ.ค. 2016**: Microsoft ขายธุรกิจฟีเจอร์โฟน + สิทธิแบรนด์ Nokia บนมือถือ/แท็บเล็ต (ทั่วโลกยกเว้นญี่ปุ่น) ให้ HMD Global และ FIH Mobile (บริษัทลูก Foxconn) รวม $350 ล้าน ประกาศ 18 พ.ค. 2016; สิทธิใช้แบรนด์ Nokia บนมือถือจากข้อตกลงปี 2014 = 10 ปี; ก.ย. 2025 Nokia ต่อสัญญาไลเซนส์กับ HMD อีก 2-3 ปีเกิน 2026 ⚠️ [WP-เปิดแล้ว] https://en.wikipedia.org/wiki/HMD_Global [21][22][25][58][15]; Microsoft_Mobile [134]. (ปีและเงื่อนไขในโจทย์ตรงกับ WP)
  - ปี 2016 Microsoft ตัดงานอีกสูงสุด 1,850 ตำแหน่ง (1,350 ในฟินแลนด์) และตัดขาดทุน $900 ล้าน [130][131] ⚠️ [WP-เปิดแล้ว] Microsoft_Mobile
- **F43 3310 รีเมค**: HMD เปิดตัวที่ MWC บาร์เซโลนา ก.พ. 2017 วางขาย 26 ก.พ. 2017 ราคา €49 จอสี 2.4 นิ้ว กล้อง 2MP; ในอังกฤษดีมานด์สูงถึง 7 เท่าที่ HMD คาด ⚠️ [WP-เปิดแล้ว] Nokia_3310 [23]-[25], HMD_Global [135]

## 8. Nokia วันนี้
- **F44 Alcatel-Lucent**: ยืนยันเจรจา 14 เม.ย. 2015; ตกลงซื้อ 15 เม.ย. 2015 มูลค่า **€15.6 พันล้าน** (ราว $16.6B ตาม The Verge) แบบหุ้นล้วน; ปิดดีล 14 ม.ค. 2016 สมบูรณ์ 3 พ.ย. 2016; ผู้ถือหุ้น Nokia 66.5% / Alcatel-Lucent 33.5% (ไม่มีอ้างอิงตรง); Bell Labs มาอยู่ใต้ Nokia ⚠️ [WP-เปิดแล้ว] Nokia [159][160][167]; [ผลค้น-ไม่ได้เปิด] https://www.theverge.com/2015/4/15/8418709/nokia-alcatel-lucent-merge
- **F45 Infinera**: Nokia ตกลงซื้อ ม.ย.-มิ.ย. 2024 มูลค่า $2.3 พันล้าน (หน้า Nokia ระบุ "June 2024 acquired" แต่หน้าอีกส่วนว่า "agreed to buy" และไม่ยืนยันปิดดีล); ผลค้นว่า ณ 30 ม.ค. 2025 ยังไม่ปิด คาด Q1 2025 → **วันปิดดีลจริง ยังไม่พบ** ⚠️ [WP-เปิดแล้ว] Nokia [203]; ผลค้น: https://www.nokia.com/newsroom/nokia-corporation-financial-report-for-q4-and-full-year-2024/
- **F46 ตัวเลขล่าสุด**: ปี 2024 ยอดขายสุทธิ **€19,220 ล้าน** (ปี 2023 = €21,138 ล้าน, ลด 9%) กำไรดำเนินงาน comparable €2.6bn / reported €2.0bn; พนักงานเฉลี่ยปี 2024 ราว 78,400 (ค่าเฉลี่ย ไม่ใช่สิ้นปี) ⚠️ [ผลค้น-ไม่ได้เปิด] https://www.nokia.com/about-us/news/releases/2025/01/30/nokia-corporation-financial-report-for-q4-and-full-year-2024/ (เปิดไม่ได้). ส่วน infobox ปี 2025 บนหน้า WP Nokia: รายได้ €19.889bn, กำไรดำเนินงาน €2.000bn, กำไรสุทธิ €651m, พนักงาน 78,005 — **ที่มาไม่ชัด (อ้างอิงเป็น AR2024/AR2018)** ⚠️ ห้ามใช้ปี 2025 จนกว่าตรวจรายงาน; ปี 2020: ~92,000 คน รายได้ ~€23bn [WP-เปิดแล้ว] Nokia [8][5]
- **F47** ตัวอย่างงานเครือข่าย: ดีล 5G แรกกับ NTT DoCoMo ม.ค. 2018; สัญญา 5G Taiwan Mobile ~$450M มิ.ย. 2020; ปี 2014 ตั้ง Nokia Technologies (ออกแบบ/ licence); HMD Global ถือหุ้น Nokia ~10.10% (ตามบทความ NokiaMob) — ใช้เท่าที่ตรวจต้นฉบับแล้วเท่านั้น ⚠️ [WP-เปิดแล้ว] Nokia (ลิงก์ที่ WP อ้าง: Reuters https://www.reuters.com/article/us-nokia-5g-ntt-docomo/nokia-signs-its-first-official-5g-equipment-deal-with-ntt-docomo-idUSKBN1F80QM ; https://edition.cnn.com/2020/03/02/tech/nokia-ceo-pekka-lundmark/index.html — ไม่ได้เปิด)

## 9. ไทย
- **F48** ส่วนแบ่งตลาดมือถือ Nokia ในไทยช่วงรุ่ง: **ไม่พบ** ตัวเลข % ที่ตรวจได้. ผลค้น: ปี 2007 Nokia ไทยคาดขายราว 9 ล้านเครื่อง และ H1 2007 ยอดขาย/ส่วนแบ่งโตสูงสุดตลอดกาล 20% (ไม่ได้เปิด) https://scandasia.com/3630-nokia-strong-sales-in-thai-market/ → ใช้ได้เพียงเป็นทิศทาง ห้ามใช้เป็นตัวเลขในจอ
- **F49** Nokia 3310 ในความทรงจำคนไทย: **ไม่พบ** แหล่งข่าวไทยที่เปิดอ่านจริง (ผลค้นเจอ Siamphone ข่าวรีเมค 3310 ปี 2017: https://www.siamphone.com/contents/news-30063.html — ไม่ได้เปิด) → ในบทใช้ประสบการณ์ร่วมแบบทั่วไป ห้ามอ้างตัวเลข

## 10. จุดหักมุมที่น่าทึ่ง (ทุกข้อ ⚠️ ต้องตรวจต้นฉบับก่อนใช้)
1. **จากเยื่อกระดาษสู่มือถือ**: 1865 โรงเยื่อกระดาษ → 1967 ควบรวมยาง/เคเบิล/อิเล็กทรอนิกส์ → 1992 Ollila เลือกโทรคมนาคมอย่างเดียว (F01, F02, F05)
2. **Nokia เคยเป็นโอเปอเรเตอร์ฝั่งอุปกรณ์ของสายแรก GSM**: สายโทร GSM แรก 1 ก.ค. 1991 ใช้เครือข่ายและต้นแบบโทรศัพท์ Nokia (F06)
3. **ผู้ผลิตมือถืออันดับ 1 นาน 14 ปี (1998-2012)** (F07) และพีกรายปี 38.6% (2008) / Q4 2007 ราว 40% (F08)
4. **Nokia ราว 4% ของ GDP ฟินแลนด์และ 21% ของส่งออก ที่พีกปี 2000** (F10)
5. **ริงโทน Nokia มาจากเพลงกีตาร์ปี 1902** และมีการประเมินว่าดังราว 1.8 พันล้านครั้งต่อวัน (F14)
6. **Communicator 1996 "เร็วไปห้าปี"** (คำพูด Ollila ผ่าน WP, F15) และ **7710 ปี 2004 ทัชสกรีน** เครื่องแรกของ Nokia (F21)
7. **ยังมีบริษัท Nokian Tyres** แยกตัวจาก Nokia ปี 1988 (F04)
8. **ตัดขาดทุน $7.6B ของ Microsoft มากกว่าราคาซื้อ (~$7.2-7.3B)** (F41, F35) — การเปรียบเทียบนี้มาจากผลค้น CSM ไม่ได้เปิดอ่าน

---

## ตาราง "ตัวเลขว้าวหน่วยไทย"
**อัตราแลกเปลี่ยนเป็นค่าประมาณของผู้ทำ ไม่ได้จากแหล่งทางการที่เปิดอ่าน → ⚠️ ผู้กำกับต้องตรวจอัตราเฉลี่ยของ ธปท. ณ วันนั้นก่อนใช้**; ปัดเป็นเลขกลม พูดว่า "ราว"

| รายการ | ตัวเลขต้นทาง | อัตราที่ใช้ (สมมติ) | ผลเป็นบาท | สถานะ |
|---|---|---|---|---|
| ราคาขาย Microsoft–Nokia ก.ย. 2013 | $7.17B (WSJ พาดหัว) / €5.44B | ~32 บาท/ดอลลาร์ (ก.ย. 2013) | 7.17 × 32 = 229.4 พันล้านบาท ≈ **2.3 แสนล้านบาท** | ⚠️ อัตราสมมติ |
| ตัดขาดทุน Microsoft ก.ค. 2015 | $7.6B | ~34 บาท/ดอลลาร์ (ก.ค. 2015) | 7.6 × 34 = 258.4 พันล้านบาท ≈ **2.6 แสนล้านบาท** | ⚠️ อัตราสมมติ |
| ซื้อ Alcatel-Lucent เม.ย. 2015 | ~$16.6B (Verge, €15.6B) | ~33 บาท/ดอลลาร์ | 16.6 × 33 = 547.8 พันล้านบาท ≈ **5.5 แสนล้านบาท** | ⚠️ อัตราสมมติ |
| ซื้อ Infinera 2024 | $2.3B | ~36 บาท/ดอลลาร์ | 2.3 × 36 = 82.8 พันล้านบาท ≈ **8.3 หมื่นล้านบาท** | ⚠️ อัตราสมมติ, ปิดดีลไม่ยืนยัน |
| ยอดขาย 3310+3330 | 126 ล้านเครื่อง | — | เท่ากับ 126,000,000 เครื่อง (ไม่แปลงบาท; ถ้าจะเทียบประชากรไทย ต้องหาตัวเลขประชากรจากแหล่ง) | ⚠️ |
| ริงโทน Nokia | 1.8 พันล้านครั้ง/วัน | 1.8×10⁹ ÷ 86,400 | ≈ 20,833 ครั้ง/วินาที (WP เขียน ~20,000) | ⚠️ ประมาณการปี 2009 |
| ส่วนแบ่งตลาดลดครึ่ง | 38.6% (2008) → 19.1% (2012) | 19.1 ÷ 38.6 | ≈ 49.5% (เหลือราวครึ่ง) / ลด 19.5 จุด | ⚠️ Gartner ผ่านข่าว |
| เวลานับจาก iPhone | วางขาย 29 มิ.ย. 2007 → ประกาศขาย 3 ก.ย. 2013 | นับปี-เดือน | 6 ปี 2 เดือน (ประกาศ iPhone 9 ม.ค. 2007 → ประกาศขาย = 6 ปี 8 เดือน) | ✅ คำนวณจากวันที่ใน F18/F34 (วันที่ยังต้องตรวจ) |
| อายุ Nokia | 1865 → 2026 | 2026−1865 | 161 ปี (ปี 2025 = 160 ปี) | ⚠️ ปีก่อตั้งจาก WP |

---

## รายการ "อย่าพูด"
1. คำพูด "We didn't do anything wrong, but somehow, we lost" ของ Elop — ❌ ไม่พบต้นฉบับ (F33)
2. "Nokia ขาย 126 ล้านเครื่อง **เฉพาะ 3310**" — ❌ แหล่งที่ WP อ้างรวม 3310+3330 (F12)
3. "Snake มากับ 6110 ปี 1997" — ❌ WP ว่า 1998; ยังไม่ยืนยัน (F13)
4. จำนวนเครื่องที่มี Snake (เช่น "350 ล้าน") และชื่อผู้สร้าง — ไม่พบในหน้าที่เปิด
5. "Nokia คิดเป็นกี่ % ของ GDP" ต้องระบุปีพีก 2000 = ~4% (WP) ไม่ใช่ปัจจุบัน; ห้ามพูด "ครึ่งหนึ่งของประเทศ"
6. "ส่วนแบ่งตลาด 50-60%" ของ Nokia — ไม่ใช่: 51% (Q4 2007) คือส่วนแบ่ง **smartphone** และ 62.5% คือ Symbian **OS** ในตลาด smartphone — ห้ามปนกับส่วนแบ่งมือถือทั้งหมด ~38-40%
7. ปฏิกิริยาผู้บริหาร Nokia ต่อ iPhone ปี 2007 — ไม่พบคำพูดที่ยืนยัน (F20)
8. รองเท้าบูตยางของ Nokia — ยังไม่ยืนยัน (F03)
9. "Nokia คิดต้นแบบสมาร์ตโฟนทัชสกรีนก่อน iPhone" — ยืนยันได้แค่ 7710 (2004) เครื่องทัชสกรีนเครื่องแรกของ Nokia (F21)
10. หุ้นลง 62% / 85% ช่วง Elop — WP สองตัวเลขขัดกัน (F30)
11. "Nokia ล้มละลาย/ตาย" — ผิด Nokia ยังเป็นผู้ผลิตอุปกรณ์เครือข่ายขนาดใหญ่ (F46)
12. พนักงาน ~32,000 ที่ย้ายไป Microsoft — ไม่พบ (F37)
13. ตัดขาดทุน $7.8B — WP หน้าเดียวกันเขียน $7.8B ในคำนำ และ $7.6B ในเนื้อหา; ผลค้นเอกสาร Microsoft ว่า $7.6B → ใช้ $7.6B หลังตรวจต้นฉบับ
14. รายได้/พนักงานปี 2025 ของ Nokia — ที่มาไม่ชัด (F46)
15. ส่วนแบ่ง Nokia ในไทยเป็นเปอร์เซ็นต์ (F48)
16. สาเหตุเดียวของการล่ม เช่น "เพราะ Elop" หรือ "เพราะ Windows Phone" — ต้องใช้รูปแบบ "มีการวิเคราะห์ว่า… (ใคร, แหล่ง)" เท่านั้น (F24)

---

## รายการลิงก์
### เปิดอ่านจริงในรอบนี้ (Wikipedia ทั้งหมด = ระดับ 6 ใช้หาต้นทางเท่านั้น)
- https://en.wikipedia.org/wiki/Nokia
- https://en.wikipedia.org/wiki/History_of_Nokia
- https://en.wikipedia.org/wiki/Stephen_Elop
- https://en.wikipedia.org/wiki/List_of_best-selling_mobile_phones
- https://en.wikipedia.org/wiki/Nokia_3310
- https://en.wikipedia.org/wiki/Snake_(video_game_genre)
- https://en.wikipedia.org/wiki/Nokia_tune
- https://en.wikipedia.org/wiki/Symbian
- https://en.wikipedia.org/wiki/Nokia_N9
- https://en.wikipedia.org/wiki/Nokia_Lumia_800
- https://en.wikipedia.org/wiki/HMD_Global
- https://en.wikipedia.org/wiki/IPhone_(1st_generation)
- https://en.wikipedia.org/wiki/HTC_Dream
- https://en.wikipedia.org/wiki/Windows_Phone
- https://en.wikipedia.org/wiki/Microsoft_Mobile
- https://en.wikipedia.org/wiki/Nokia_9000_Communicator
- https://en.wikipedia.org/wiki/Nokia_N95
- https://en.wikipedia.org/wiki/Nokian_Tyres
- https://en.wikipedia.org/wiki/Nokia_7710
(หน้า Mobile_phone_industry_in_Finland ตอบ 404)

### ต้นฉบับที่ต้องให้ผู้กำกับเปิดเอง (`tools/get.sh`) ก่อนใช้ตัวเลข/คำพูด — ไม่ได้เปิดในรอบนี้
- Microsoft 2013 press release: https://news.microsoft.com/2013/09/03/microsoft-to-acquire-nokias-devices-services-business-license-nokias-patents-and-mapping-services/
- Nokia ปิดดีล 2014: https://www.nokia.com/newsroom/nokia-completes-sale-of-substantially-all-of-its-devices--services-business-to-microsoft/
- Microsoft 2015 restructuring: https://news.microsoft.com/2015/07/08/microsoft-announces-restructuring-of-phone-hardware-business/
- Nokia/Microsoft partnership 2011: https://news.microsoft.com/source/2011/02/10/nokia-and-microsoft-announce-plans-for-a-broad-strategic-partnership-to-build-a-new-global-mobile-ecosystem/
- Burning platform memo: https://www.engadget.com/2011/02/08/nokia-ceo-stephen-elop-rallies-troops-in-brutally-honest-burnin/ ; https://web.archive.org/web/20110211203320/http://blogs.wsj.com/tech-europe/2011/02/09/full-text-nokia-ceo-stephen-elops-burning-platform-memo/ ; https://www.computerworld.com/article/1535313/burning-memo-from-nokia-s-ceo-sets-stage-for-os-shake-up.html
- ราคาหุ้น 11 ก.พ. 2011: https://www.bloomberg.com/news/2011-02-11/nokia-joins-forces-with-microsoft-to-challenge-dominance-of-apple-google.html
- Gartner 2007: https://www.pressebox.com/pressrelease/gartner-uk-ltd/Gartner-Says-Worldwide-Mobile-Phone-Sales-Increased-16-Per-Cent-in-2007/boxid/156427 ; https://www.adweek.com/?p=320892
- Gartner 2009-2012: https://news.softpedia.com/news/Nokia-Remains-Market-Phone-Leader-Gartner-Says-135793.shtml ; https://www.computerworld.com/article/2512940/android-smartphone-sales-leap-to-second-place-in-2010--gartner-says.html ; https://www.telecomlead.com/smart-phone/top-10-handset-makers-in-the-world-based-on-market-share-in-2011-6845 ; https://ibtimes.com/samsung-takes-mobile-crown-nokia-world-mobile-sales-dipped-2012-1082344 ; https://www.engadget.com/2012-05-16-gartner-global-mobile-phone-sales-samsung.html (ควรหา gartner.com/newsroom ต้นฉบับ)
- Vuori & Huy 2016: https://aalto.fi/en/news/nokia-analysis-made-it-to-top-publication-in-organisational-and-managerial-research ; https://knowledge.insead.edu/strategy/who-killed-nokia-nokia-did ; https://mycourses.aalto.fi/pluginfile.php/898294/mod_folder/content/0/VuoriHuy.pdf ; DOI 10.1177/0001839215606951
- Nokia ผลปี 2024: https://www.nokia.com/about-us/news/releases/2025/01/30/nokia-corporation-financial-report-for-q4-and-full-year-2024/ ; https://nokia.com/system/files/2025-01/nokia_results_2024_q4.pdf ; https://www.sec.gov/ix?doc=/Archives/edgar/data/924613/000092461325000008/nok-20241231.htm
- WSJ $7.17B: https://www.wsj.com/articles/SB10001424127887324432404579051931273019224
- Alcatel-Lucent: https://www.theverge.com/2015/4/15/8418709/nokia-alcatel-lucent-merge
- PCWorld NSN: https://www.pcworld.com/article/2046126/nokia-buys-out-renames-nokia-siemens-networks.html
- ไทย: https://scandasia.com/3630-nokia-strong-sales-in-thai-market/ ; https://www.siamphone.com/contents/news-30063.html
- อื่นๆ (ผลค้น): Fortune https://fortune.com/2015/07/08/microsoft-layoffs/ ; TechCrunch https://techcrunch.com/2015/07/08/microsoft-writes-down-7-6b-of-its-nokia-acquisition-announces-7800-layoffs ; CSM https://www.csmonitor.com//Business/2015/0708/Microsoft-to-cut-7-800-jobs-in-restructuring-move

---

## ประเด็นน่าสนใจสำหรับ hook (3-5 ข้อ) — ใช้หลังตรวจต้นฉบับ
1. บริษัทเยื่อกระดาษอายุ 160 ปี ที่เคยทำให้โทรศัพท์ของโลกเกือบ 4 ใน 10 เครื่องเป็นของตัวเอง แล้วขายแผนกมือถือใน 6 ปีหลัง iPhone (F01, F08, F34)
2. ตัดขาดทุน $7.6B ของ Microsoft มากกว่าราคาที่จ่ายซื้อ (~$7.2-7.3B) ใน 15 เดือน (F41, F35)
3. ริงโทนที่ดังราว 20,000 ครั้งต่อวินาที มาจากเพลงกีตาร์ปี 1902 (F14)
4. Nokia ที่พีก = ~4% GDP ฟินแลนด์ 21% ส่งออก (F10)
5. หุ้นร่วงราว 14% ในวันเดียวที่ประกาศเลือก Windows Phone (F29)

## ภาพที่ควรใช้ (คำค้นอังกฤษสำหรับ footage)
- vintage Nokia 3310 phone close up / feature phone keypad
- Nokia 1100 mobile phone / old mobile phones collection
- snake game on old mobile phone screen
- pulp mill Finland historic / Tampere rapids Tammerkoski
- Finland Helsinki skyline / Espoo Nokia headquarters building
- first iPhone 2007 hands / early smartphone touchscreen
- stock market chart falling red / stock ticker decline
- boardroom handshake business deal / signing contract
- cell tower 5G antenna / telecom base station technician
- oil platform at sea fire (ใช้ภาพ stock ทั่วไปเท่านั้น ห้ามอ้างเป็นภาพเหตุการณ์จริงของ memo)
- ข้อควรระวัง: ภาพ Nokia/Microsoft จริง/โลโก้ ใช้ได้ตามข้อยกเว้นคลิปธุรกิจใน brief; ห้ามใช้เพลงติดลิขสิทธิ์ (Nokia tune ต้องใช้เวอร์ชันที่ได้รับอนุญาต หรือไม่ใช้)

---

## ภาคผนวกผู้กำกับ (ตรวจเพิ่ม 2026-12-04 จาก wikitext ของ en.wikipedia.org ที่ดึงจริงด้วย curl — ระดับ WP เหมือนข้างบน)
สถานะเครือข่ายของห้องนี้: proxy เปิดได้เฉพาะ en.wikipedia.org และ commons.wikimedia.org; news.microsoft.com, nokia.com, bbc, guardian, reuters, web.archive.org, sec.gov, gartner.com, wikiquote ถูกปฏิเสธ ("no rule or network setting allows this host") → ห้องวางแผนตรวจต้นฉบับ 6 จุดในหมายเหตุ script.md ก่อนให้ผู้ใช้อัด
- **A-1** ปี 1868 Idestam สร้างโรงงานแห่งที่สองใกล้เมือง Nokia ห่าง Tampere ~15 กม. ริมแม่น้ำ Nokianvirta เพราะพลังน้ำดีกว่า; ต้นปี 1900 Finnish Rubber Works ตั้งโรงงานใกล้ Nokia และใช้ชื่อเมืองเป็นแบรนด์ — https://en.wikipedia.org/wiki/History_of_Nokia (ref Idestam: kansallisbiografia.fi; ref Nokian Footwear)
- **A-2** (แก้ F03) บริษัทหลังควบรวม 1967 ผลิต "paper items, car and bicycle tires, rubber boots, communications cables, televisions and other consumer electronics, personal computers…" → **รองเท้าบูตยาง ยืนยันระดับ WP**; Finnish Rubber Works ผลิตรองเท้ายาง (galoshes) ตั้งแต่ 1898; ธุรกิจกระดาษขายปี 1989, Nokian Footwear แยก 1990, Nokian Tyres แยก 1988 — https://en.wikipedia.org/wiki/History_of_Nokia , https://en.wikipedia.org/wiki/Nokia
- **A-3** "As of 2018, Nokia is the world's third-largest network equipment manufacturer" (ref Reuters uk-telecoms-networks-ericsson-idUKKCN1L80WV) — https://en.wikipedia.org/wiki/Nokia
- **A-4** "Analysts believe that Ballmer pushed for the buyout because of fears that Nokia was close to adopting Android and abandoning their alliance with Microsoft" (ref betanews 2013-09-05 "Why Microsoft really bought Nokia") — https://en.wikipedia.org/wiki/Nokia
- **A-5** (เสริม F41) $7.6B write-down + up to 7,800 jobs: WP Microsoft_Mobile อ้าง The Verge 2015-07-08 และ Bloomberg; คำนำหน้าเดียวกันเขียน $7.8B → ใช้ 7.6 พันล้าน
- **A-6** (เสริม F16) N95 มี GPS ในตัว (เครื่องแรกของ Nokia ที่มี GPS) และ Wi-Fi b/g — https://en.wikipedia.org/wiki/Nokia_N95
- **A-7** (เสริม F23) N9 "received widespread critical acclaim, with some describing it as Nokia's finest device to date"; ไม่กี่วันหลังเปิดตัว Elop ประกาศว่าจะไม่กลับไปที่ MeeGo แม้ N9 จะขายดี — https://en.wikipedia.org/wiki/Nokia_N9
- **A-8** (เสริม F27) WP: memo "likened Nokia's situation in the smartphone market to a person standing on a burning oil platform"; Guardian 9 ก.พ. 2011 พาดหัว "Nokia's chief executive to staff: 'we are standing on a burning platform'" — https://en.wikipedia.org/wiki/Stephen_Elop
- **A-9** Microsoft ไม่ได้สิทธิ์ใน Nokia tune (ใช้เป็นริงโทนเริ่มต้นได้) — https://en.wikipedia.org/wiki/History_of_Nokia → ริงโทนเป็นของ Nokia; ในคลิปใช้ทำนอง Gran Vals (Tárrega 1902 สาธารณสมบัติ) ที่เล่นใหม่เอง
- **F24 ยังเป็นจุดเสี่ยงสุด**: ข้อค้นพบ Vuori & Huy (บนกลัวข้างนอก/กลางกลัวข้างใน/ข้อมูลไม่ไหลขึ้น) มาจากผลค้นเท่านั้น ไม่มีใน WP → ถ้าห้องวางแผนเปิดต้นฉบับไม่ได้ ให้ตัดบท 5 ย่อหน้า 3-5 เหลือ "มีงานวิจัยที่สัมภาษณ์คนใน Nokia ชี้ว่าความกลัวในองค์กรมีส่วน (Vuori & Huy, ASQ 2016)"
- **A-10** Ollila (CEO 1992) ทำให้ Nokia เป็นบริษัท "telecom-oriented" และทยอยปล่อยธุรกิจอื่น (เช่น ธุรกิจไฟฟ้า); กำไรจากการดำเนินงาน ติดลบปี 1991 → ~$1B ปี 1995 → เกือบ $4B ปี 1999 (ref Fortune 2000-05-01 "Nokia's Secret Code") — https://en.wikipedia.org/wiki/Nokia · หมายเหตุลำดับเวลา: ยางรถแยก 1988, กระดาษขาย 1989, รองเท้ายางแยก 1990 = ก่อน Ollila (สมัย Vuorilehto)
