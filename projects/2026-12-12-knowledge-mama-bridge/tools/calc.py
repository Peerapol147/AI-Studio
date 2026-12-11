#!/usr/bin/env python3
"""การคำนวณทั้งหมดของคลิปสะพานมาม่า (รันซ้ำได้ ให้ reviewer ตรวจ) — python3 tools/calc.py"""
# ข้อมูลจาก research.md
BRIDGE_KG = 0.982        # สะพานพาสต้าสถิติ Okanagan 2009 (Wikipedia: Spaghetti bridge)
LOAD_KG   = 443.58       # น้ำหนักที่รับได้
PACK_KG   = 0.055        # มาม่าซอง 55 ก. (น้ำหนักสุทธิทั้งซอง รวมเครื่องปรุง -> ใช้แล้วได้จำนวนห่อขั้นต่ำ)
PERSON_KG = 58.786       # น้ำหนักเฉลี่ยผู้ใหญ่ไทย (Wikipedia: Human body weight, ตาราง)
CAR_KG    = 990          # Toyota Vios รุ่นแรก 940-990 กก. (Wikipedia) ใช้ค่าสูง
BUS_KG    = 18000        # รถเมล์ 2 เพลา คนเต็มคัน ~18 ตัน (NHVR GVM limit; Citaro 12 ม. 18,475 กก. ตาม Wikipedia)

print("== ขั้น 1: สะพานจำลองขนาดเดิม")
ratio = LOAD_KG / BRIDGE_KG
print(f"รับได้ {ratio:.1f} เท่าของน้ำหนักตัวเอง")
packs1 = BRIDGE_KG / PACK_KG
print(f"มาม่า {BRIDGE_KG} กก. / {PACK_KG} = {packs1:.2f} ห่อ  -> 'ราวๆ 18 ห่อ'")
people1 = LOAD_KG / PERSON_KG
print(f"รับคน {LOAD_KG}/{PERSON_KG} = {people1:.2f} คน -> 'รับคนได้ 7 คน' (คนที่ 8 = {8*PERSON_KG:.1f} กก. > {LOAD_KG} -> พัง)")

print("== ขั้น 2: ขยายทุกด้าน k = 10 เท่า (square-cube law)")
k = 10
mass10 = BRIDGE_KG * k**3            # ปริมาตร/มวล ~ k^3
cap10 = LOAD_KG * k**2               # แรงที่รับได้ ~ พื้นที่หน้าตัด k^2 (ทั้งแรงดึงและการโก่งเดาะ EI/L^2 ~ k^4/k^2)
packs10 = mass10 / PACK_KG
net10 = cap10 - mass10               # หักน้ำหนักตัวเองแบบเผื่อ (เหมือนเป็นน้ำหนักกดกลางสะพานทั้งก้อน)
print(f"น้ำหนักสะพาน {mass10:.0f} กก. = {packs10:,.0f} ห่อ -> 'เกือบสองหมื่นห่อ' / 'หนึ่งหมื่นแปดพันห่อ'")
print(f"รับได้ {cap10:,.0f} กก.; หักน้ำหนักตัวเอง เหลือ {net10:,.0f} กก. (~{net10/1000:.0f} ตัน)")
print(f"คน {net10/PERSON_KG:,.0f} คน | รถเก๋ง {net10/CAR_KG:.1f} คัน -> 'สี่สิบกว่าคัน' | รถเมล์ {net10/BUS_KG:.2f} คัน -> '2 คัน คันที่ 3 พัง' (3 คัน = {3*BUS_KG:,} > {net10:,.0f})")

print("== ขั้น 3: ใหญ่แค่ไหนถึงพังเพราะน้ำหนักตัวเอง (ประมาณแบบเผื่อ)")
kself = LOAD_KG / BRIDGE_KG
print(f"{LOAD_KG}*k^2 = {BRIDGE_KG}*k^3 -> k = {kself:.0f} เท่า (นับน้ำหนักตัวเองเป็นแรงกดกลางสะพาน = เผื่อมาก; ของจริงน่าจะได้มากกว่านี้) -> พูดได้แค่ 'หลายร้อยเท่า'")
