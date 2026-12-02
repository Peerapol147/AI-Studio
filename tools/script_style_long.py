#!/usr/bin/env python3
"""วัดว่าบทคลิปยาว "ใกล้น้ำเสียงผู้ใช้" แค่ไหน (docs/formula-long-v2.md หมวด C) — **รายงาน ไม่ใช่ด่าน**
(ห้องตรวจ Y6: โปรไฟล์มาจาก Kodak เรื่องเดียว บทของผู้ใช้เองยังได้ 0.36-0.41 → ใช้ดูรายการ "far" ประกอบการเกลา
 จนกว่าจะมีตอนที่ 2 ที่ผู้ใช้อัดมาเทียบ)

python3 tools/script_style_long.py <บท.txt> [--ref <ฉบับผู้ใช้.txt>] [--json]
- profile: อัตราต่อ 1,000 ตัวอักษรของเครื่องหมายภาษาพูดที่ผู้ใช้ใช้จริง (วัดจาก Kodak ที่ผู้ใช้อัด)
- เทียบกับ USER_PROFILE (ค่าที่วัดได้) → ระยะห่าง (ยิ่งน้อยยิ่งใกล้) + รายการที่ห่างมาก
- --ref: ความเหมือนตัวอักษร 3-gram (cosine) กับฉบับผู้ใช้ของช่วงเดียวกัน
"""
import json
import math
import re
import sys
from collections import Counter

FEATURES = {
    "ครับ": r"ครับ",
    "นะครับ": r"นะครับ",
    "เนี่ย": r"เนี่ย",
    "นะห้วน": r"(?<!ช)นะ(?!ครับ)",
    "ซะงั้น/เอาซะเลย/แท้ๆ": r"ซะงั้น|เอาซะเลย|แท้ๆ",
    "กลับ": r"กลับ(?!มา|ไป|บ้าน)",
    "ก็คือ": r"ก็คือ",
    "โดย": r"โดย",
    "มัน": r"มัน(?!ฝรั่ง|สำปะหลัง|หมู)",
    "เขา": r"(?<!ภู)เขา",
    "นั่นแหละ/นี่แหละ": r"นั่นแหละ|นี่แหละ",
}
# วัดจากซับที่ตรงคำพูดผู้ใช้ Kodak ทั้งเรื่อง (9,050 ตัวอักษรไม่นับช่องว่าง) — REPORT หมวด C
USER_PROFILE = {"ครับ": 4.64, "นะครับ": 1.66, "เนี่ย": 1.55, "นะห้วน": 0.11, "ซะงั้น/เอาซะเลย/แท้ๆ": 0.55, "กลับ": 1.10,
                "ก็คือ": 1.10, "โดย": 0.77, "มัน": 2.21, "เขา": 1.55, "นั่นแหละ/นี่แหละ": 0.33}


def norm(t):
    t = re.sub(r"\([^)]*\)", "", t)
    return re.sub(r"\s+", "", t)


def profile(t):
    n = max(1, len(norm(t)))
    return {k: round(len(re.findall(p, t)) / n * 1000, 2) for k, p in FEATURES.items()}


def distance(p, q=USER_PROFILE):
    # ระยะแบบ log (อัตรา 0 กับ 1.5 ต่างกันมากกว่า 3 กับ 4.5)
    return round(sum(abs(math.log1p(p[k]) - math.log1p(q[k])) for k in q) / len(q), 3)


def ngram_cos(a, b, n=3):
    a, b = norm(a), norm(b)
    A = Counter(a[i:i + n] for i in range(len(a) - n + 1))
    B = Counter(b[i:i + n] for i in range(len(b) - n + 1))
    dot = sum(A[k] * B[k] for k in A)
    return round(dot / (math.sqrt(sum(v * v for v in A.values())) * math.sqrt(sum(v * v for v in B.values())) + 1e-9), 3)


def main():
    t = open(sys.argv[1], encoding="utf-8").read()
    p = profile(t)
    out = {"chars": len(norm(t)), "profile": p, "style_distance": distance(p),
           "far": {k: (p[k], USER_PROFILE[k]) for k in USER_PROFILE if abs(math.log1p(p[k]) - math.log1p(USER_PROFILE[k])) > 0.5}}
    if "--ref" in sys.argv:
        r = open(sys.argv[sys.argv.index("--ref") + 1], encoding="utf-8").read()
        out["ngram_cos_ref"] = ngram_cos(t, r)
        out["ref_style_distance"] = distance(p, profile(r))
    print(json.dumps(out, ensure_ascii=False, indent=None if "--json" in sys.argv else 1))


if __name__ == "__main__":
    main()
