"""จับคู่ตัวอักษรบท (vo.txt) กับเวลาจาก words.json (scribe) -> at(phrase)"""
import json, re, difflib, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(f"{P}/assets/audio/words.json"))
VO = open(f"{P}/vo.txt", encoding="utf-8").read()
NUM = {"443": "สี่ร้อยสี่สิบสาม", "18": "สิบแปด", "7": "เจ็ด", "10": "สิบ", "1,000": "พัน", "100": "ร้อย", "20,000": "สองหมื่น",
       "43": "สี่สิบสาม", "40": "สี่สิบ", "2": "สอง", "3": "สาม"}
def norm(s):
    return re.sub(r"[\s\.\,\!\?…'\"“”]+", "", s)
def spoken(txt):
    t = txt.strip()
    if t in NUM: return NUM[t]
    return t
sc = []
for w in W["words"]:
    if w.get("type") == "spacing": continue
    txt = norm(spoken(w["text"]))
    if not txt: continue
    n = len(txt); st, en = w["start"], w["end"]
    for i, ch in enumerate(txt): sc.append((ch, st + (en - st) * i / n, en))
S = "".join(c for c, _, _ in sc); T = norm(VO)
sm = difflib.SequenceMatcher(None, T, S, autojunk=False)
tmap = [None] * len(T)
for a, b, n in sm.get_matching_blocks():
    for k in range(n): tmap[a + k] = sc[b + k][1]
known = [i for i, v in enumerate(tmap) if v is not None]
for i in range(len(T)):
    if tmap[i] is None:
        lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
        tmap[i] = tmap[hi] if lo is None else tmap[lo] if hi is None else tmap[lo] + (tmap[hi] - tmap[lo]) * (i - lo) / (hi - lo)
MATCH = sum(n for *_, n in sm.get_matching_blocks()) / len(T)
DUR_VO = float(W.get("audio_duration_secs") or W["words"][-1]["end"])
_cur = [0]
def at(phrase, reset=False):
    if reset: _cur[0] = 0
    p = norm(phrase); i = T.find(p, _cur[0])
    if i < 0: sys.exit(f"cue not found: {phrase}")
    _cur[0] = i + 1
    return round(tmap[i], 3)
def end_of(phrase):
    p = norm(phrase); i = T.find(p)
    return round(tmap[i + len(p) - 1] + 0.08, 3)
if __name__ == "__main__":
    print("match", round(MATCH, 3), "dur", DUR_VO)
    for line in VO.strip().splitlines():
        print(f"{at(line.split()[0]):6.2f}  {line}")
