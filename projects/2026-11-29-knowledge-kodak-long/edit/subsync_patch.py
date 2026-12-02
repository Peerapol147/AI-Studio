"""รอบแก้ D7 เฉพาะคิว (ไม่ทำรอบเต็ม): ต้นคิว = ค่าที่เร็วที่สุดจากหลักฐานทุกชุด
   (ซับปัจจุบัน · ซับก่อนรอบ 5 · onset จาก whisper ของ qa บนไฟล์ส่ง − 0.05) → ไม่มีคิวช้ากว่าชุดใดเลย
   ท้ายคิว = ค่ามากสุด แล้วตัดไม่ให้ทับคิวถัดไป · ยาวขั้นต่ำ 0.6 วิ · เขียน subs_v2.srt + graphics/subtitles_v2.html
python -X utf8 subsync_patch.py <srt ก่อนรอบ 5> <qa words.json>
"""
import os, re, sys
import subsync as S

H = S.H
cur = S.read_srt(os.path.join(H, "subs_v2.srt"))
old = S.read_srt(sys.argv[1])
os.environ["SUBSYNC_MP4_WORDS"] = sys.argv[2]
al = S.align(cur)
new, moved = [], 0
for c, o, r in zip(cur, old, al):
    if abs(c["a"] - o["a"]) < 1.5:
        a, b = min(c["a"], o["a"]), max(c["b"], o["b"])
    else:  # สองชุดต่างกันมาก (จับคู่ผิดที่) → เลือกชุดที่ใกล้ onset ของ qa · ไม่มี onset → ชุดก่อนรอบ 5
        x = min((c, o), key=lambda z: abs(z["a"] - (r[0] - S.LEAD))) if r else o
        a, b = x["a"], x["b"]
    if r and abs(r[0] - S.LEAD - a) < 1.5:
        a = min(a, r[0] - S.LEAD)
    moved += a < c["a"] - 0.005
    new.append([a, max(b, a + 0.6)])
for i in range(1, len(new)):  # เรียงต้นคิวไม่ย้อน
    new[i][0] = max(new[i][0], new[i - 1][0] + 0.3)
for i in range(len(new) - 1):
    if new[i][1] > new[i + 1][0] - 0.02:
        new[i][1] = new[i + 1][0] - 0.02
open(os.path.join(H, "subs_v2.srt"), "w", encoding="utf-8").write(
    "\n\n".join(f"{c['n']}\n{S.T(a)} --> {S.T(b)}\n{c['text'].strip()}" for c, (a, b) in zip(cur, new)) + "\n")
hp = os.path.join(H, "graphics/subtitles_v2.html")
html = open(hp, encoding="utf-8").read()
it = iter(new)


def rh(m):
    a, b = next(it)
    a0 = max(0.0, a)
    return f'{m.group(1)}data-start="{a0:.2f}" data-duration="{max(0.2, b - a0):.2f}"'


html, n = re.subn(r'(<div id="c\d+" class="clip cue" )data-start="-?[\d.]+" data-duration="[\d.]+"', rh, html)
assert n == len(new), (n, len(new))
open(hp, "w", encoding="utf-8").write(html)
print("ขยับต้นคิวเร็วขึ้น", moved, "คิว จาก", len(new))
