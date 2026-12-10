# STATUS (editor, 2026-12-10)

ส่งแล้ว: renders/thai-proud-th.mp4 (1080x1920 30fps, 34.90 วิ, -14.0 LUFS, TP -2.5 dBTP, AAC 275k) + covers/cover-a.jpg, cover-b.jpg (cover_check --final: OK)
เฉลย "นิปุณ": ชื่อขึ้นจอ 27.20 วิ (flash 27.12) = 78%; ไม่มีคำ นิปุณ/โอลิมปิก/คณิต บนจอก่อน 27.20

## ค้าง (ต้องให้ผู้กำกับตัดสิน ไม่ได้แก้เอง)
1. look.py check --final: ERROR music_file ซ้ำตอน thai-only (ผู้กำกับสั่งใช้ Drink's Afterhouse; editor ห้ามเลือกเพลงเอง) ส่วนอื่นของ look เปลี่ยนแล้ว (sunrise-coral/kanit/pop/midstory/card/flash/fx ชุดใหม่)
2. pacing.py FAIL จากโครง shots.json: ช็อตสุดท้ายเป็น beat "cta" ไม่ใช่ "loop", ไม่มี beat twist/share (โครงจัดอันดับของห้องวางแผน; build_index ของตอนก่อนรับ cta เป็นช็อตสุดท้ายแล้ว) + WARN reveal 75% (= เป้าห้องวางแผน 75-80%)
3. contact_sheet WARN 27.25-32.75 ภาพหลักเดิม (ธงเบลอ r1bg): เหตุผล = ไม่มีภาพ CC ของนิปุณ (ห้ามใช้ภาพคนอื่น) จึงเป็นกราฟิก 4 ชุดเปลี่ยนทุกช็อต (การ์ดชื่อ / เหรียญหมุน / 4 เหรียญ 2011-2014 / คน 9 คน)
4. contact_sheet WARN ภาพขุ่น 3.75-5.00 (ต้มยำกุ้งโคลสอัป ชัดตื้นของต้นฉบับ)
5. build WARN "0 fx events": กราฟิกเฉพาะตอนทั้งหมดอยู่ใน index.html.tpl (ป้ายปี ยูเนสโก ตัวนับ ฯลฯ) ซึ่งตัวนับของ build ไม่เห็น (เหมือนตอน thai-only); ภาพนิ่ง parallax off 5 ช็อต = ห้องวางแผน "ซูมแค่ช็อตแรก"
6. ซับวลีสั้นกว่าเกณฑ์อ่าน (hyperframes check line_unread) เพราะเสียงพากย์เร็ว 1.23x: ซับตามวลีพูดจริง
