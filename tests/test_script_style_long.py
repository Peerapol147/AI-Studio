"""tools/script_style_long.py: ร่างแบบเขียน ห่างโปรไฟล์ผู้ใช้; ฉบับที่ผู้ใช้พูดจริง ใกล้"""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
import script_style_long as S  # noqa: E402

DRAFT = """ปี 1978 Kodak ได้สิทธิบัตรกล้องดิจิทัลตัวนี้ แต่ไม่ได้เอาออกขาย
นี่คือพลาดครั้งแรก
Kodak ถือกุญแจของอนาคตไว้ในมือ แต่เลือกเก็บไว้ในลิ้นชักก่อน
แต่อย่าเพิ่งคิดว่า Kodak มองไม่เห็นอนาคตนะ"""
USER = """ปี 1978 Kodak ได้สิทธิบัตรกล้องดิจิทัลตัวนี้
แต่เขาก็ไม่ได้เอาออกมาขายกันนะครับ
และนี่คือกุญแจแห่งความผิดพลาดครั้งแรก
Kodak ที่ถือกุญแจของอนาคตไว้ในมือ แต่ว่ากลับเก็บกุญแจเอาไว้ในลิ้นชักตัวเองซะงั้น
แต่ช้าก่อนนะครับ อย่าเพิ่งคิดว่า Kodak มองไม่เห็นอนาคต"""


def test_user_closer_than_draft():
    assert S.distance(S.profile(USER)) < S.distance(S.profile(DRAFT))


def test_profile_counts_polite_vs_bare_na():
    p = S.profile("ไปกันนะครับ ไปนะ")
    assert p["นะครับ"] > 0 and p["นะห้วน"] > 0


def test_ngram_identity():
    assert S.ngram_cos(USER, USER) > 0.999
