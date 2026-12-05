"""เวลาตามคำพูดจริง: แปลงตำแหน่งตัวอักษรใน display ของบรรทัด -> วินาทีบนเสียง long.mp3 (ก่อนบวก PRE)
ใช้ words-long.json (เวลาตัวอักษร) จับคู่กับ display ด้วย difflib; ช่วงตัวเลขที่สะกดต่างกันใช้การประมาณเชิงเส้นระหว่างจุดยึด"""
import json, os, difflib, bisect
P = os.path.join(os.path.dirname(__file__), "..", "..")
LINES = {l["id"]: l for l in json.load(open(os.path.join(P, "long/lines.json")))}
TIMES = {}
for r in open(os.path.join(P, "long/lines-times.tsv")).read().strip().split("\n")[1:]:
    c = r.split("\t"); TIMES[c[0]] = (float(c[1]), float(c[2]))
ORDER = list(TIMES.keys())
_W = json.load(open(os.path.join(P, "assets/audio/words-long.json")))["words"]
CH = []  # (char, start, end)
for w in _W:
    if w["type"] != "word": continue
    for c in w.get("characters") or [{"text": w["text"], "start": w["start"], "end": w["end"]}]:
        if c["text"].strip(): CH.append((c["text"], c["start"], c["end"]))
_starts = [c[1] for c in CH]

def norm(s): return s.replace(" ", "").lower()

_cache = {}
def charmap(lid):
    if lid in _cache: return _cache[lid]
    s, e = TIMES[lid]
    i0 = bisect.bisect_left(_starts, s - 0.08); i1 = bisect.bisect_right(_starts, e + 0.08)
    seg = CH[i0:i1]
    tr = "".join(c[0] for c in seg).lower()
    disp = LINES[lid]["display"]
    dn = [(i, ch.lower()) for i, ch in enumerate(disp) if ch != " "]
    a = "".join(ch for _, ch in dn)
    sm = difflib.SequenceMatcher(None, a, tr, autojunk=False)
    anchors = [(-1, s)]
    for b in sm.get_matching_blocks():
        for k in range(b.size):
            anchors.append((b.a + k, seg[b.b + k][1]))
    anchors.append((len(a), e)); anchors.sort()
    # monotone
    out = []; last = -1
    for x, t in anchors:
        if t >= last: out.append((x, t)); last = t
    _cache[lid] = (dn, out)
    return _cache[lid]

def t_at(lid, idx):
    """เวลาเริ่มของตัวอักษร display[idx] (idx นับรวมช่องว่าง)"""
    dn, an = charmap(lid)
    # index ใน a
    k = 0
    for j, (i, _) in enumerate(dn):
        if i >= idx: k = j; break
    else: k = len(dn)
    xs = [x for x, _ in an]
    p = bisect.bisect_left(xs, k)
    if p < len(xs) and xs[p] == k: return an[p][1]
    x0, t0 = an[p - 1]; x1, t1 = an[min(p, len(an) - 1)]
    return t0 + (t1 - t0) * (k - x0) / max(1, x1 - x0)

def at(lid, word, nth=1):
    """เวลาที่คำ word (ใน display) เริ่มพูด"""
    d = LINES[lid]["display"]; i = -1
    for _ in range(nth):
        i = d.find(word, i + 1)
        if i < 0: raise KeyError(f"{lid}: ไม่พบ '{word}' ใน {d}")
    return round(t_at(lid, i), 3)

def end_of(lid, word):
    d = LINES[lid]["display"]; i = d.find(word)
    if i < 0: raise KeyError(word)
    j = i + len(word)
    return round(t_at(lid, j) if j < len(d) else TIMES[lid][1], 3)
