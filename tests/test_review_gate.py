"""tools/review_gate.py (dev v3.8, strict desert review 2026-11-30): topic gate before the script, final gate before the user."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def run(*a):
    return subprocess.run([sys.executable, str(ROOT / 'tools' / 'review_gate.py'), *map(str, a)], capture_output=True, text=True)


def test_topic_gate(tmp_path):
    p = tmp_path / 'proj'
    (p / 'assets' / 'footage').mkdir(parents=True)
    for n in ('a.jpg', 'b.mp4', 'c.jpg'):
        (p / 'assets' / 'footage' / n).write_bytes(n.encode())
    (p / 'assets' / 'footage' / 'a2.jpg').write_bytes(b'a.jpg')            # same picture, another name
    good = ('# research\n\n## ด่านหัวข้อ\n- ตัวเลขว้าว: ซาฮาราตอนบ่าย 38 °C คืนเดียวกันเหลือ 4 °C ✅ (research 2.1)\n'
            '- เดิมพัน: คนไทยคิดว่าทะเลทรายร้อนตลอด ไปเที่ยวแล้วหนาวตาย\n'
            '- ภาพ: assets/footage/a.jpg, assets/footage/b.mp4, assets/footage/c.jpg\n\n## แหล่ง\n')
    (p / 'research.md').write_text(good)
    r = run('topic', p)
    assert r.returncode == 0 and 'topic: OK' in r.stdout, r.stdout
    (p / 'research.md').write_text(good.replace('4 °C ✅', '4 °C ✅ (ไม่ใช่ 39 °F)'))     # a °F note in brackets is fine
    assert run('topic', p).returncode == 0
    for bad, msg in ((good.replace(' ✅', ''), 'has no ✅'),
                     (good.replace('38 °C คืนเดียวกันเหลือ 4 °C', '92 องศาฟาเรนไฮต์'), 'Thai viewers do not read'),
                     (good.replace(', assets/footage/c.jpg', ''), 'need >= 3'),
                     (good.replace('assets/footage/c.jpg', 'assets/footage/a2.jpg'), 'need >= 3'),        # duplicate counted once
                     (good.replace('assets/footage/c.jpg', 'https://example.com/x.jpg'), 'a URL is not checked'),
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

- ทรานซิชัน: 4.4 วิ zoom ตรง "โคนขน" (พาเข้าไปข้างใน), 21.3 วิ iris เปิดช่วงเพลง ตรงความหมาย

ผลตรวจ: ผ่าน
'''


def test_final_gate(tmp_path):
    p = tmp_path / 'proj'
    p.mkdir()
    mp4 = p / 'final.mp4'
    mp4.write_bytes(b'video-v2')
    sha = hashlib.sha256(b'video-v2').hexdigest()
    (p / 'review.md').write_text(REVIEW.format(sha=sha))
    (p / 'DELIVERY.md').write_text(f'ส่ง final.mp4 sha256 {sha}\n')
    r = run('final', p, mp4)
    assert r.returncode == 0 and 'final: OK' in r.stdout, r.stdout
    (p / 'review.md').write_text(REVIEW.format(sha=sha).replace('ผลตรวจ: ผ่าน', 'ผลตรวจ: แก้') + '\n## รอบ 2\nผลตรวจ: ผ่าน\n')
    assert run('final', p, mp4).returncode == 0                        # round 1 แก้ -> round 2 ผ่าน = pass
    (p / 'review.md').write_text(REVIEW.format(sha=sha))
    # the clip changed after the review (desert: reviewer saw an older render)
    mp4.write_bytes(b'video-v3')
    r = run('final', p, mp4)
    assert r.returncode == 1 and 'clip changed after the review' in r.stdout and 'DELIVERY.md names another' in r.stdout
    mp4.write_bytes(b'video-v2')
    # the director accepts a reviewer 🟡 on their own
    (p / 'HANDOFF.md').write_text('- 🟡 ทะเลสาบหมอก: ยอมรับตามเดิม\n')
    r = run('final', p, mp4)
    assert r.returncode == 1 and 'only review.md may' in r.stdout
    (p / 'HANDOFF.md').unlink()
    # review v3.8-B loopholes: a bare "ผู้ใช้"/"reviewer" on the line, "ไม่แก้ ส่งเลย", another file name
    for name, line in (('DELIVERY.md', f'sha256 {sha}\n- 🔴 ซับทับหน้า ยอมรับไว้ก่อน ผู้ใช้คงไม่ว่า\n'),
                       ('DELIVERY.md', f'sha256 {sha}\n- 🔴 ที่ reviewer ให้: ผู้กำกับยอมรับเอง\n'),
                       ('DELIVERY.md', f'sha256 {sha}\n- 🔴 ซับทับหน้า: ไม่แก้ ส่งเลย\n'),
                       ('NOTES.md', '- 🟡 ภาพขุ่น ปล่อยไว้\n')):
        (p / name).write_text(line)
        r = run('final', p, mp4)
        assert r.returncode == 1 and 'lowers a reviewer' in r.stdout, (line, r.stdout)
        (p / name).unlink() if name == 'NOTES.md' else (p / name).write_text(f'sha256 {sha}\n')
    # planning room 2026-12-01: the allowed phrases count only in review.md, not in the director's DELIVERY.md
    for line in ('- 🟡 ภาพขุ่น: ผู้ใช้อนุมัติ 2026-12-01', '- 🟡 ซับ 3.1 วิ: reviewer รอบ 2 ยอมรับ'):
        (p / 'DELIVERY.md').write_text(f'sha256 {sha}\n{line}\n')
        r = run('final', p, mp4)
        assert r.returncode == 1 and 'only review.md may' in r.stdout, (line, r.stdout)
    (p / 'DELIVERY.md').write_text(f'sha256 {sha}\n')
    (p / 'review.md').write_text(REVIEW.format(sha=sha) + '\n- 🟡 ภาพขุ่น: ผู้ใช้อนุมัติ 2026-12-01 (reviewer รอบ 2 ยอมรับ)\n')
    assert run('final', p, mp4).returncode == 0                       # the same line inside review.md is fine
    (p / 'review.md').write_text(REVIEW.format(sha=sha))
    for bad, msg in ((REVIEW.replace('3. 4.2 วิ พูด "แมว" เห็นแมวขู่ขนพอง ตรงคำ ทุกช็อตตรง', '3. ok'), 'question 3'),
                     (REVIEW.replace('5. จะดูจบ: ไม่มีช่วงอธิบายยาว ช่วงยาวสุด 2.1 วิ ที่ 9.0', '5. จะดูจบแน่นอน เพราะสนุกมากเลยครับ'), 'no time'),
                     (REVIEW.replace('| CTA ตอบได้ทันที | ใช่ | ใช่ |\n', ''), 'เทียบ palmaris'),
                     (REVIEW.replace('ผลตรวจ: ผ่าน', 'ผลตรวจ: แก้'), 'ผลตรวจ: ผ่าน'),
                     # review v3.8-B 🔴: "ผ่านไม่ได้" is not a pass, and the LAST round counts
                     (REVIEW.replace('ผลตรวจ: ผ่าน', 'ผลตรวจ: ผ่านไม่ได้ (🔴 2)'), 'last verdict'),
                     (REVIEW + '\n## รอบ 2\nผลตรวจ: ไม่ผ่าน\n', 'last verdict'),
                     (REVIEW.replace('| CTA ตอบได้ทันที | ใช่ | ใช่ |', '| CTA ตอบได้ทันที | ใช่ | ใช่ |\n| 🔴 ซับทับหน้า 3 วิ | | |'), 'not marked'),
                     (REVIEW.replace('reviewed_sha256: {sha}', ''), 'reviewed_sha256'),
                     (REVIEW.replace('- ทรานซิชัน: 4.4 วิ zoom ตรง "โคนขน" (พาเข้าไปข้างใน), 21.3 วิ iris เปิดช่วงเพลง ตรงความหมาย\n', ''), 'ทรานซิชัน'),
                     (REVIEW.replace('4.4 วิ zoom', 'zoom').replace('21.3 วิ iris', 'iris'), 'no time in the clip')):
        (p / 'review.md').write_text(bad.format(sha=sha))
        r = run('final', p, mp4)
        assert r.returncode == 1 and msg in r.stdout, (msg, r.stdout)


def test_formula_is_referenced_everywhere():
    """planning room 2026-12-01: the v3.8 formula is THE recipe; every guide that starts an episode points at it."""
    f = ROOT / 'docs' / 'formula-v3.8.md'
    text = f.read_text()
    for must in ('atempo 1.2', '16 LU', '5 dB', '110-140 BPM', 'review_gate.py topic', 'review_gate.py final', 'Gen Z',
                 'cover_check.py', 'plates.py', 'TX3LPaxmHKxFdv7VOQHJ'):
        assert must in text, must
    for g in ('CLAUDE.md', '.claude/skills/make-clip/SKILL.md', 'channels/knowledge/style.md', '.claude/agents/reviewer.md',
              'docs/pipeline.md', 'templates/brief.md.tpl'):
        assert 'formula-v3.8.md' in (ROOT / g).read_text(), g
