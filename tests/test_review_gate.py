"""tools/review_gate.py (dev v3.8, strict desert review 2026-11-30): topic gate before the script, final gate before the user."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def run(*a):
    return subprocess.run([sys.executable, str(ROOT / 'tools' / 'review_gate.py'), *map(str, a)], capture_output=True, text=True)


def test_topic_gate(tmp_path):
    p = tmp_path / 'proj'
    (p / 'assets' / 'footage').mkdir(parents=True)
    for n in ('a.jpg', 'b.mp4'):
        (p / 'assets' / 'footage' / n).write_bytes(b'x')
    good = ('# research\n\n## ด่านหัวข้อ\n- ตัวเลขว้าว: ซาฮาราตอนบ่าย 38 °C คืนเดียวกันเหลือ 4 °C ✅ (research 2.1)\n'
            '- เดิมพัน: คนไทยคิดว่าทะเลทรายร้อนตลอด ไปเที่ยวแล้วหนาวตาย\n'
            '- ภาพ: assets/footage/a.jpg, assets/footage/b.mp4, https://images.nasa.gov/x\n\n## แหล่ง\n')
    (p / 'research.md').write_text(good)
    r = run('topic', p)
    assert r.returncode == 0 and 'topic: OK' in r.stdout, r.stdout
    for bad, msg in ((good.replace(' ✅', ''), 'has no ✅'),
                     (good.replace('38 °C คืนเดียวกันเหลือ 4 °C', '92 องศาฟาเรนไฮต์'), 'Thai viewers do not read'),
                     (good.replace(', https://images.nasa.gov/x', ''), 'need >= 3'),
                     (good.replace('b.mp4', 'zzz.mp4'), 'not found'),
                     (good.replace('- เดิมพัน: คนไทยคิดว่าทะเลทรายร้อนตลอด ไปเที่ยวแล้วหนาวตาย\n', ''), 'เดิมพัน'),
                     ('# research\n', 'no "## ด่านหัวข้อ"')):
        (p / 'research.md').write_text(bad)
        r = run('topic', p)
        assert r.returncode == 1 and msg in r.stdout, (msg, r.stdout)


REVIEW = '''# review
reviewed_sha256: {sha}

## รอบคนดู Gen Z
1. 0.0-1.0 วิ แขนขนลุกซูมเข้าโคนขน + คำถามตัวใหญ่ หยุดไถ
2. ทุกช็อตมีของขยับ 1.3 วิ เฉลี่ย ไม่มีแผนภาพค้าง (สูงสุด 2.1 วิ ที่ 9.0)
3. 4.2 วิ พูด "แมว" เห็นแมวขู่ขนพอง ตรงคำ ทุกช็อตตรง
4. สนุก: ซับเด้ง สติกเกอร์ ตัวเลขวิ่งที่ 12.0 วิ จังหวะเพลงเร็ว
5. จะดูจบ: ไม่มีช่วงอธิบายยาว ช่วงยาวสุด 2.1 วิ ที่ 9.0
6. ส่งต่อ: ข้อหนูงอกขนใหม่ 18.5 วิ น่าส่งให้เพื่อน

## เทียบ palmaris
| | palmaris | คลิปนี้ |
|---|---|---|
| ช็อตเฉลี่ย | 1.35 วิ | 1.4 วิ |
| อธิบาย % | 15% | 18% |
| เกี่ยวกับคนดู | ร่างกายตัวเอง | ร่างกายตัวเอง |
| CTA ตอบได้ทันที | ใช่ | ใช่ |

ผลตรวจ: ผ่าน
'''


def test_final_gate(tmp_path):
    p = tmp_path / 'proj'
    p.mkdir()
    mp4 = p / 'final.mp4'
    mp4.write_bytes(b'video-v2')
    sha = hashlib.sha256(b'video-v2').hexdigest()
    (p / 'review.md').write_text(REVIEW.format(sha=sha))
    (p / 'DELIVERY.md').write_text(f'ส่ง final.mp4 sha256 {sha}\n- 🟡 ซับ 3.1 วิ reviewer ยอมรับในรอบ 2\n')
    r = run('final', p, mp4)
    assert r.returncode == 0 and 'final: OK' in r.stdout, r.stdout
    # the clip changed after the review (desert: reviewer saw an older render)
    mp4.write_bytes(b'video-v3')
    r = run('final', p, mp4)
    assert r.returncode == 1 and 'clip changed after the review' in r.stdout and 'DELIVERY.md names another' in r.stdout
    mp4.write_bytes(b'video-v2')
    # the director accepts a reviewer 🟡 on their own
    (p / 'HANDOFF.md').write_text('- 🟡 ทะเลสาบหมอก: ยอมรับตามเดิม\n')
    r = run('final', p, mp4)
    assert r.returncode == 1 and 'only the reviewer' in r.stdout
    (p / 'HANDOFF.md').unlink()
    for bad, msg in ((REVIEW.replace('3. 4.2 วิ พูด "แมว" เห็นแมวขู่ขนพอง ตรงคำ ทุกช็อตตรง', '3. ok'), 'question 3'),
                     (REVIEW.replace('5. จะดูจบ: ไม่มีช่วงอธิบายยาว ช่วงยาวสุด 2.1 วิ ที่ 9.0', '5. จะดูจบแน่นอน เพราะสนุกมากเลยครับ'), 'no time'),
                     (REVIEW.replace('| CTA ตอบได้ทันที | ใช่ | ใช่ |\n', ''), 'เทียบ palmaris'),
                     (REVIEW.replace('ผลตรวจ: ผ่าน', 'ผลตรวจ: แก้'), 'ผลตรวจ: ผ่าน'),
                     (REVIEW.replace('reviewed_sha256: {sha}', ''), 'reviewed_sha256')):
        (p / 'review.md').write_text(bad.format(sha=sha))
        r = run('final', p, mp4)
        assert r.returncode == 1 and msg in r.stdout, (msg, r.stdout)
