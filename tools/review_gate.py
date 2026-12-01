#!/usr/bin/env python3
"""Review gates (dev v3.8, from the strict desert review 2026-11-30, user: "คลิปโคตรกาก").

  python3 tools/review_gate.py topic <project>
      BEFORE the script is written (after research): research.md needs a section "## ด่านหัวข้อ" with
        ตัวเลขว้าว: <the main number, in Thai units (°C, บาท, กม., กก., %, ครั้ง, วินาที/นาที/ชั่วโมง/วัน/ปี, เท่า ...)> ✅
        เดิมพัน: <why a Thai viewer cares, about their own body / life / money>
        ภาพ: <file>, <file>, <file>      (>= 3 DIFFERENT real pictures of the topic, downloaded into the project)
      exit 1 when a line is missing, the number has no ✅, uses Fahrenheit / miles / pounds / feet, or < 3 pictures.
      Desert: no ✅ number of "how cold", 92 °F on screen, no desert-at-night picture anywhere -> the team went on anyway.

  python3 tools/review_gate.py final <project> <the MP4 sent to the user>
      exit 1 unless review.md (written by the reviewer):
        - has "reviewed_sha256: <sha256 of that MP4>" (the reviewer checked THIS file, not an older render; the desert
          reviewer saw @77af0ab and the team changed it 5 more times), and DELIVERY.md, if it names a sha256, names it too
        - has "## รอบคนดู Gen Z" answering the 6 questions (numbered 1-6, each with what was SEEN + a time)
        - has "## เทียบ palmaris" with a table of >= 4 rows (this clip vs "ร่างกายมีอะไหล่สำรอง")
        - has a "ทรานซิชัน: <time> <kind> <fits the meaning?>" line (user 2026-12-01: transitions where they fit, e.g. zoom)
        - ends its verdict with "ผลตรวจ: ผ่าน"
        - its LAST "ผลตรวจ:" is exactly "ผ่าน" ("ผ่านไม่ได้", or "ไม่ผ่าน" in a later round = FAIL), no 🔴 table row left
          without แก้แล้ว / ✅
      and no other *.md / *.txt of the project lowers a 🔴 / 🟡 (ยอมรับ / ไม่แก้ / ปล่อยไว้ / ส่งเลย ...) at all: that is
      written only in review.md ("reviewer รอบ N ยอมรับ", or "ผู้ใช้อนุมัติ YYYY-MM-DD" recorded by the reviewer).
"""
import hashlib, pathlib, re, sys

TOPIC_HEAD = '## ด่านหัวข้อ'
GENZ_HEAD = '## รอบคนดู Gen Z'
PALM_HEAD = '## เทียบ palmaris'
GENZ_Q = ['3 วิแรกหยุดไถไหม', 'ทุกช็อตมีอะไรน่าดูไหม', 'ภาพตรงคำไหม', 'สนุกไหม', 'จะดูจบไหม', 'จะส่งต่อไหม']
THAI_UNITS = re.compile(r'°C|องศา(?:เซลเซียส)?|บาท|กม\.|กิโลเมตร|เมตร|ซม\.|เซนติเมตร|มม\.|กก\.|กิโลกรัม|กรัม|ลิตร|มล\.|%|เปอร์เซ็นต์|'
                        r'ครั้ง|วินาที|นาที|ชั่วโมง|ชม\.|วัน|สัปดาห์|เดือน|ปี|เท่า|คน|ตัว|เส้น|ล้าน|พัน|หมื่น|แสน|กิโลแคลอรี|แคลอรี|'
                        r'ไมโครเมตร|นาโนเมตร|รอบ|ชิ้น')
NON_THAI = re.compile(r'°\s*F\b|ฟาเรนไฮต์|Fahrenheit|\bmiles?\b|ไมล์|\bpounds?\b|ปอนด์|\bfeet\b|\bft\b|ฟุต|\blbs?\b', re.I)
ACCEPT = re.compile(r'(ยอมรับ|อนุมัติ|approved?|accept|ผ่านได้|ปล่อยผ่าน|ไม่แก้|ปล่อยไว้|ส่งเลย|ข้ามไป|ไม่เป็นไร|ไว้ทีหลัง)', re.I)
# a 🔴/🟡 is lowered ONLY inside review.md (the reviewer's own later round, or the reviewer recording "ผู้ใช้อนุมัติ
# YYYY-MM-DD"). Planning room 2026-12-01: those phrases in DELIVERY.md / HANDOFF.md are written by the director, so
# they do not count there (review v3.8-B first found a bare "reviewer" / "ผู้ใช้" on the line let the director accept)
VERDICT = re.compile(r'^\s*\**ผลตรวจ\**\s*[:：]\s*\**\s*([^\s*(（|]+)', re.M)
OPEN_RED = re.compile(r'แก้แล้ว|✅|ปิดแล้ว|fixed', re.I)


def section(text, head):
    m = re.search(rf'^{re.escape(head)}[^\n]*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    return m.group(1) if m else None


def topic(project):
    errs = []
    rf = project / 'research.md'
    body = section(rf.read_text(), TOPIC_HEAD) if rf.exists() else None
    if body is None:
        return [f'{rf} has no "{TOPIC_HEAD}" section (ตัวเลขว้าว ✅ / เดิมพัน / ภาพ >= 3) -> fill it before writing the script']
    line = lambda k: next((l.split(':', 1)[1].strip() for l in body.splitlines() if l.strip().lstrip('-* ').startswith(k)), None)
    num = line('ตัวเลขว้าว')
    if not num:
        errs.append('no "ตัวเลขว้าว:" line (the main number of the topic, from research.md)')
    else:
        if '✅' not in num:
            errs.append(f'ตัวเลขว้าว {num!r} has no ✅ (a ⚠️/unconfirmed number cannot carry the clip: change the angle)')
        if not re.search(r'\d', num):
            errs.append(f'ตัวเลขว้าว {num!r} has no number')
        bare = re.sub(r'\([^)]*\)', '', num)       # "(ไม่ใช่ 122 °F)" next to the Thai number is a note, not the unit
        if NON_THAI.search(bare):
            errs.append(f'ตัวเลขว้าว {num!r} uses a unit Thai viewers do not read (°F / miles / pounds / feet): convert it '
                        '(desert: "92 องศาฟาเรนไฮต์")')
        elif not THAI_UNITS.search(num):
            errs.append(f'ตัวเลขว้าว {num!r}: write it in a Thai unit (°C, บาท, กม., กก., %, ครั้ง, วินาที, เท่า ...)')
    stake = line('เดิมพัน')
    if not stake or len(stake) < 8:
        errs.append('no "เดิมพัน:" line (why a Thai viewer cares: their body / life / money)')
    pics = line('ภาพ')
    items = [x.strip().strip('`') for x in re.split(r'[,\s]+', pics or '') if x.strip().strip('`')]
    # real files only, counted once by content (review v3.8-B: "a.jpg a.jpg a.jpg" and any 3 URLs passed)
    ok, seen = [], set()
    for x in items:
        f = project / x
        if x.startswith('http') or not f.is_file():
            continue
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        if h not in seen:
            seen.add(h); ok.append(x)
    urls = [x for x in items if x.startswith('http')]
    if urls:
        errs.append(f'ภาพ: download the picture(s) into the project (assets/footage/), a URL is not checked: {", ".join(urls)}')
    missing = [x for x in items if not x.startswith('http') and not (project / x).is_file()]
    if missing:
        errs.append(f'ภาพ: not found in the project: {", ".join(missing)}')
    if len(ok) < 3:
        errs.append(f'ภาพ: {len(ok)} real picture(s) of the topic, need >= 3 before the script (desert: no picture of a '
                    'desert at night was ever found); the same file twice counts once')
    return errs


def final(project, mp4):
    errs = []
    if not mp4.exists():
        return [f'{mp4} not found']
    sha = hashlib.sha256(mp4.read_bytes()).hexdigest()
    rv = project / 'review.md'
    text = rv.read_text() if rv.exists() else ''
    if not text:
        return [f'{rv} missing: the reviewer checks the final MP4 before it goes to the user']
    got = re.findall(r'reviewed_sha256:\s*`?([0-9a-f]{64})', text)
    if not got:
        errs.append('review.md has no "reviewed_sha256: <sha256>" line (the reviewer names the exact file reviewed)')
    elif got[-1] != sha:
        errs.append(f'review.md reviewed {got[-1][:12]}..., but {mp4.name} is {sha[:12]}...: the clip changed after the review '
                    '-> send THIS file to the reviewer again')
    dl = project / 'DELIVERY.md'
    if dl.exists():
        named = re.findall(r'\b([0-9a-f]{64})\b', dl.read_text())
        if named and sha not in named:
            errs.append(f'DELIVERY.md names another sha256 than {mp4.name} ({sha[:12]}...)')
    g = section(text, GENZ_HEAD)
    if g is None:
        errs.append(f'review.md has no "{GENZ_HEAD}" section (6 questions, answered by watching: {", ".join(GENZ_Q)})')
    else:
        for i, q in enumerate(GENZ_Q, 1):
            m = re.search(rf'^\s*{i}[.)]\s*(.+)$', g, re.M)
            ans = m.group(1) if m else ''
            if not m or len(re.sub(r'\s', '', ans)) < 15:
                errs.append(f'{GENZ_HEAD}: question {i} ({q}) not answered (write what you saw)')
            elif not re.search(r'\d+(?:\.\d+)?\s*(?:วิ|s\b)|\d+:\d', ans):
                errs.append(f'{GENZ_HEAD}: answer {i} ({q}) has no time in the clip (answer from watching, e.g. "0.0-3.0 วิ ...")')
    p = section(text, PALM_HEAD)
    rows = [l for l in (p or '').splitlines() if l.strip().startswith('|') and not re.match(r'^\s*\|[\s:|-]+\|\s*$', l)]
    if p is None or len(rows) < 5:                 # header + >= 4 rows
        errs.append(f'review.md needs "{PALM_HEAD}" with a table of >= 4 rows (shot length, explain %, viewer-about-themself, '
                    'CTA answerable now, frame 0)')
    # user 2026-12-01 "ใส่ transition ในบางจังหวะที่เหมาะสม เช่น ซูม": the reviewer says whether transitions land on meaning
    tr = [l for l in text.splitlines() if re.match(r'^\s*[-*]?\s*ทรานซิชัน\s*[:：]', l)]
    if not tr:
        errs.append('review.md has no "ทรานซิชัน: <time> <kind> <fits the words? why>" line (zoom = closer/inside, whip = '
                    'another place/time, flash = the reveal; explain is not hard cuts only)')
    elif not any(re.search(r'\d+(?:\.\d+)?\s*(?:วิ|s\b)', l) for l in tr):
        errs.append('review.md "ทรานซิชัน:" line has no time in the clip')
    verdicts = VERDICT.findall(text)
    if not verdicts:
        errs.append('review.md has no "ผลตรวจ: ผ่าน" (the reviewer has not passed this clip)')
    elif verdicts[-1] != 'ผ่าน':          # the LAST round counts, and "ผ่านไม่ได้" is not "ผ่าน" (review v3.8-B 🔴)
        errs.append(f'review.md last verdict is "ผลตรวจ: {verdicts[-1]}", not "ผลตรวจ: ผ่าน"')
    # a 🔴 still open in the reviewer's own table cannot ship under a pass
    open_red = [l.strip() for l in text.splitlines() if l.strip().startswith('|') and '🔴' in l and not OPEN_RED.search(l)]
    if open_red:
        errs.append(f'review.md has {len(open_red)} 🔴 row(s) not marked แก้แล้ว/✅: {open_red[0][:80]}')
    for f in sorted(project.glob('*.md')) + sorted(project.glob('*.txt')):
        if f.name.startswith('review'):
            continue
        for n, l in enumerate(f.read_text(errors='ignore').splitlines(), 1):
            if ('🔴' in l or '🟡' in l) and ACCEPT.search(l):
                errs.append(f'{f.name}:{n} lowers a reviewer 🔴/🟡 ({l.strip()[:80]}): only review.md may (the reviewer\'s '
                            'next round, or the reviewer recording "ผู้ใช้อนุมัติ YYYY-MM-DD"); the director fixes it or sends it back')
    return errs


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    if len(a) < 2 or a[0] not in ('topic', 'final') or (a[0] == 'final' and len(a) != 3):
        print(__doc__)
        return 2
    project = pathlib.Path(a[1])
    errs = topic(project) if a[0] == 'topic' else final(project, pathlib.Path(a[2]))
    for e in errs:
        print('ERROR', e)
    print(f'{a[0]}: FAIL' if errs else f'{a[0]}: OK')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
