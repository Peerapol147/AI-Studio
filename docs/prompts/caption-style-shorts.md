# พรอมพ์สไตล์ซับ Shorts (ผู้ใช้สั่งเก็บไว้ใช้ 2026-12-02)

ใช้กับ **Short 9:16 เท่านั้น** (ห้ามใช้กับคลิปยาว เพราะ formula-long-v2 ห้ามภาพเด้ง/overshoot) — ห้องวางแผนใส่ใน brief ห้อง Short (ขั้นตัดต่อ editor) ตามคำต่อคำ:

```
Style: vertical social captions. 1080x1920, all content inside the middle 80% of the frame. Black #000 and white #fff with yellow #ffe600 for the one highlighted word per caption and pink #ff2e63 for emphasis stamps. Captions are 1 to 4 words, chunky with a thick outline, popping in on each beat with a 6 frame scale overshoot. The first second must work with the sound off.
```

หมายเหตุการใช้:
- ภาษาไทย: 1-4 คำ = 1-4 คำพูด (ตัดตามจังหวะพูด) ไม่ใช่ตัวอักษร; ฟอนต์ไทยหนา + ขอบหนา, สระบน/ล่างไม่ทับขอบ (กติกา v3.3)
- ขัดกับกฎ "หน้าตาต่อตอน" (look.py: สีซับห้ามซ้ำ 3 ตอนล่าสุด) → ห้องวางแผนตัดสิน: ใช้ชุดสีนี้เป็น 1 ใน look ที่หมุนได้ ไม่ใช่ทุกตอน (กันแม่แบบเดียวซ้ำ = เสี่ยง inauthentic content); ถ้าผู้ใช้สั่งให้ใช้ทุกตอน ให้แก้ look.py ผ่าน dev+ห้องตรวจ
- "first second must work with sound off" = ตรงกับกฎ v3 เฟรม 0 เข้าใจใน 1 วิแบบปิดเสียง
