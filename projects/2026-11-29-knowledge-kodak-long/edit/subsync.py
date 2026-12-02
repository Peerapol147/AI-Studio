"""ซับตรงคำพูด (D7): เวลาคิวเทียบ onset คำแรก/ท้ายคำสุดท้ายจาก word timestamps

python -X utf8 subsync.py measure [srt]   → รายงาน offset (คิวขึ้น − onset คำแรก)
python -X utf8 subsync.py fix             → เขียน subs_v2.srt + graphics/subtitles_v2.html ใหม่จาก onset จริง
   ขึ้น = onset คำแรก − 0.07 วิ · ลง = ท้ายคำสุดท้าย + 0.20 วิ (ไม่ทับคิวถัดไป)
เวลาคำ: voice/transcript.json (ASR อักษรต่ออักษรบน voice_clean) → map ด้วย timemap.json (voice_v2 ยาวตรง timemap แล้ว)
จับคู่อักษรไทยของซับทั้งเรื่องกับสาย ASR ด้วย SequenceMatcher (ทนคำผิด ASR)
"""
import difflib, json, os, re, sys

import numpy as np

H = os.path.dirname(os.path.abspath(__file__))
LEAD, TAIL = 0.05, 0.20
TH = re.compile(r"[฀-๿A-Za-z0-9]")
TM = json.load(open(os.path.join(H, "timemap.json"), encoding="utf-8"))["cuts"]


def tm(t):
    s_ = 0.0
    for c in TM:
        if t >= c["t"] + c["len"]:
            s_ += c["len"]
        elif t > c["t"]:
            return c["t"] - s_
    return t - s_


def T(t):
    t = max(0.0, t)
    return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round((t - int(t)) * 1000)) % 1000:03d}"


def read_srt(p):
    out = []
    for b in re.split(r"\n\s*\n", open(p, encoding="utf-8").read().replace("\r", "").strip()):
        L = b.strip("\n").split("\n")
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", L[1])
        g = [int(v) for v in m.groups()]
        out.append({"n": L[0], "a": g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000,
                    "b": g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, "text": "\n".join(L[2:])})
    return out


def align(cues):
    wj = "C:/Users/PC/Downloads/footage/kodak/render/a/voice_v2.words.json"
    mj = os.environ.get("SUBSYNC_MP4_WORDS")
    if mj:
        # whisper บนเสียงไฟล์ส่ง (V3: เวลาไฟล์ mp4) → เวลา v2 · ตัวอ้างอิงเดียวกับ D7 (ไม่ใช่ ASR คนละตัว)
        cj = json.load(open("C:/Users/PC/Downloads/footage/kodak/render/cold/cold.json", encoding="utf-8"))
        off = cj["frames"] / 30
        p0 = cj["voice_frame"] / 30
        s0, s1 = 727 / 30, 1004 / 30  # F(SPAN) ขอบเฟรมเดียวกับ assemble

        def m2v(t):
            if t >= off:
                v = t - off
                return v if v < s0 else v + (s1 - s0)
            if p0 <= t < p0 + (s1 - s0):
                return t - p0 + s0
            return None
        ch = []
        for x in json.load(open(mj, encoding="utf-8")):
            a_, b_ = m2v(x["s"]), m2v(x["e"])
            if a_ is None or b_ is None or b_ < a_:
                continue
            cs = [y for y in x["w"].lower() if TH.match(y)]
            for k, y in enumerate(cs):
                ch.append((y, a_ + (b_ - a_) * k / max(1, len(cs)), b_))
    elif os.path.exists(wj) and os.path.getmtime(wj) > os.path.getmtime("C:/Users/PC/Downloads/footage/kodak/render/a/voice_v2.wav"):
        # faster-whisper large-v3 บน voice_v2 ตัวที่ใช้จริง (เวลา v2 ตรง ไม่ต้อง map) · อักษรในคำ: เวลาแบ่งตามตำแหน่ง
        ch = []
        for x in json.load(open(wj, encoding="utf-8")):
            cs = [y for y in x["w"].lower() if TH.match(y)]
            for k, y in enumerate(cs):
                ch.append((y, x["s"] + (x["e"] - x["s"]) * k / max(1, len(cs)), x["e"]))
    else:
        tr = json.load(open(os.path.join(H, "../voice/transcript.json"), encoding="utf-8"))["clean_transcript"]
        ch = [(y, tm(x["s"]), tm(x["e"])) for seg in tr for x in seg.get("words", []) for y in x["w"].lower() if TH.match(y)]
    trs = "".join(c[0] for c in ch)
    cs, owner = [], []
    for i, c in enumerate(cues):
        for x in c["text"].lower():
            if TH.match(x):
                cs.append(x)
                owner.append(i)
    sm = difflib.SequenceMatcher(None, "".join(cs), trs, autojunk=False)
    hit = {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            hit[a + k] = b + k
    res = []
    for i, c in enumerate(cues):
        idx = [k for k, o in enumerate(owner) if o == i and k in hit]
        tot = sum(1 for o in owner if o == i)
        if not idx or len(idx) < 0.5 * tot:
            res.append(None)
            continue
        first, last = idx[0], idx[-1]
        # อักษรต้นคิวที่จับไม่ได้ → ถอยเวลาเท่าจำนวนอักษร × ~0.06 วิ
        k0 = [k for k, o in enumerate(owner) if o == i][0]
        on = ch[hit[first]][1] - 0.06 * (first - k0)
        off = ch[hit[last]][2]
        res.append((on, off, len(idx) / tot))
    return res


def measure(srt):
    cues = read_srt(srt)
    al = align(cues)
    d = [(c["a"] - (r[0] - LEAD), c, r) for c, r in zip(cues, al) if r]  # 0 = ขึ้นตรงเป้า (onset − 0.07)
    off = np.array([x[0] for x in d])
    late = [(round(c["a"], 2), round(o, 2), c["text"][:20]) for o, c, r in d if o > 0.20]
    print(f"คิว {len(cues)} จับคู่ได้ {len(d)} · มัธยฐาน |offset| {np.median(np.abs(off)):.3f} · ช้า>0.20 {len(late)} · เร็ว<-0.30 {int((off < -0.3).sum())}")
    for q in (0, 120, 300, 480, 660):
        s_ = [o for o, c, r in d if q <= c["a"] < q + 120]
        if s_:
            print(f"  {q // 60}-{(q + 120) // 60} นาที มัธยฐาน {np.median(s_):+.2f}")
    return off, late, len(cues) - len(d)


def fix():
    src = os.path.join(H, "subs_v2.srt")
    cues = read_srt(src)
    al = align(cues)
    new = []
    sh = float(np.median([(r[0] - LEAD) - c["a"] for c, r in zip(cues, al) if r]))
    for i, (c, r) in enumerate(zip(cues, al)):
        if r:
            a, b = r[0] - LEAD, r[1] + TAIL
        else:  # จับคู่ไม่ได้: เลื่อนเท่ามัธยฐานของคิวที่จับได้
            a, b = c["a"] + sh, c["b"] + sh
        new.append([a, max(b, a + 0.6)])
    for i in range(len(new) - 1):  # ไม่ทับคิวถัดไป
        if new[i][1] > new[i + 1][0] - 0.02:
            new[i][1] = new[i + 1][0] - 0.02
    open(src, "w", encoding="utf-8").write("\n\n".join(f"{c['n']}\n{T(a)} --> {T(b)}\n{c['text'].strip()}" for c, (a, b) in zip(cues, new)) + "\n")
    # subtitles_v2.html: คิวเรียงตาม c<n> ตรงกับลำดับ srt
    hp = os.path.join(H, "graphics/subtitles_v2.html")
    html = open(hp, encoding="utf-8").read()
    it = iter(new)

    def rh(m):
        a, b = next(it)
        return f'{m.group(1)}data-start="{max(0.0, a):.2f}" data-duration="{max(0.2, b - a):.2f}"'
    html, n = re.subn(r'(<div id="c\d+" class="clip cue" )data-start="-?[\d.]+" data-duration="[\d.]+"', rh, html)
    assert n == len(new), (n, len(new))
    open(hp, "w", encoding="utf-8").write(html)
    print("แก้", len(new), "คิว · จับคู่ไม่ได้ (คงเดิม)", sum(1 for r in al if not r))


if __name__ == "__main__":
    if sys.argv[1] == "measure":
        measure(sys.argv[2] if len(sys.argv) > 2 else os.path.join(H, "subs_v2.srt"))
    else:
        fix()
