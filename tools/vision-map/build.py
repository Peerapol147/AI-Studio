#!/usr/bin/env python3
"""Vision Map: build an episode's HyperFrames project from its map.json.

ใช้:  python3 tools/vision-map/build.py <project_dir> [--audio assets/audio/mix.wav]
อ่าน:  <project>/map.json, <project>/vo.txt (บทพากย์ 1 บรรทัด = 1 ประโยค), <project>/assets/audio/words.json (ElevenLabs scribe)
เขียน: <project>/video/ (index.html + assets/: engine.js, data.js, geo.js, icons.js, textures, fonts, gsap, เสียง)
       <project>/video/timeline.txt (เวลาที่แปลงจากคำพูดแล้ว ไว้ตรวจ)

เวลาใน map.json เขียนได้ 2 แบบ: ตัวเลขวินาที หรือ "คำในบท" (เวลาเริ่มพูดคำนั้น)
  "ฮาร์ดดิสก์"        = ครั้งแรกที่พูดคำนี้
  "ฮาร์ดดิสก์#2"      = ครั้งที่ 2
  "ฮาร์ดดิสก์^"       = ตอนพูดคำนี้จบ
  "ฮาร์ดดิสก์+0.3"    = บวก/ลบวินาที (ใช้ร่วมกับ #/^ ได้: "ข้อสาม#1^-0.1")
ฟิลด์ที่แปลง: t, in, out, cut, countAt, countEnd (ทุกระดับ)
"""
import json, re, os, sys, shutil, difflib, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TIME_KEYS = {"t", "in", "out", "cut", "countAt", "countEnd"}

ap = argparse.ArgumentParser()
ap.add_argument("project")
ap.add_argument("--audio", default="assets/audio/mix.wav")
a = ap.parse_args()
P = os.path.abspath(a.project)
M = json.load(open(f"{P}/map.json", encoding="utf-8"))
VO = open(f"{P}/vo.txt", encoding="utf-8").read()
W = json.load(open(f"{P}/assets/audio/words.json", encoding="utf-8"))


def norm(s):
    return re.sub(r"[\s\.\,\!\?…'\"“”ๆ]+", "", s)


# ---- character-level alignment script <-> scribe ----
sc = []
for w in W["words"]:
    if w.get("type") == "spacing":
        continue
    chars = w.get("characters")
    if chars:
        for c in chars:
            for ch in norm(c["text"]):
                sc.append((ch, c["start"], c["end"]))
        continue
    txt = norm(w["text"])
    n = len(txt) or 1
    for i, ch in enumerate(txt):
        sc.append((ch, w["start"] + (w["end"] - w["start"]) * i / n, w["end"]))
S = "".join(c for c, _, _ in sc)
T = norm(VO)
sm = difflib.SequenceMatcher(None, T, S, autojunk=False)
t_start = [None] * len(T)
t_end = [None] * len(T)
for i0, j0, n in sm.get_matching_blocks():
    for k in range(n):
        t_start[i0 + k] = sc[j0 + k][1]
        t_end[i0 + k] = sc[j0 + k][2]
for arr in (t_start, t_end):
    known = [i for i, v in enumerate(arr) if v is not None]
    for i in range(len(arr)):
        if arr[i] is None:
            lo = max([k for k in known if k < i], default=None)
            hi = min([k for k in known if k > i], default=None)
            arr[i] = arr[hi] if lo is None else arr[lo] if hi is None else arr[lo] + (arr[hi] - arr[lo]) * (i - lo) / (hi - lo)
MATCH = sum(n for *_, n in sm.get_matching_blocks()) / max(1, len(T))
DUR_VO = float(W.get("audio_duration_secs") or sc[-1][2])

CUE = re.compile(r"^(.*?)(?:#(\d+))?(\^)?([+-]\d*\.?\d+)?$")


def resolve(v, where=""):
    if isinstance(v, (int, float)) or v is None:
        return v
    m = CUE.match(v.strip())
    phrase, nth, end, off = m.group(1), int(m.group(2) or 1), m.group(3), float(m.group(4) or 0)
    p = norm(phrase)
    i = -1
    for _ in range(nth):
        i = T.find(p, i + 1)
        if i < 0:
            sys.exit(f"cue not found: {v!r} ({where})")
    t = t_end[i + len(p) - 1] if end else t_start[i]
    return round(t + off, 3)


def walk(o, where="map"):
    if isinstance(o, dict):
        return {k: (resolve(v, f"{where}.{k}") if k in TIME_KEYS and not isinstance(v, (dict, list)) else walk(v, f"{where}.{k}")) for k, v in o.items()}
    if isinstance(o, list):
        return [walk(x, f"{where}[{i}]") for i, x in enumerate(o)]
    return o


data = walk(M)
DUR = float(M.get("duration") or round(DUR_VO + float(M.get("tail", 1.0)), 2))
data["duration"] = DUR
data["camera"] = sorted(data["camera"], key=lambda k: k["t"])

# ---- subtitles: one line at a time, chunks of the script split on spaces ----
maxc = int(M.get("subtitle_max_chars", 22))
repl = M.get("subtitle_replace", {})
hl = M.get("subtitle_highlight", [])
subs = []
pos = 0
SUBSRC = VO
if M.get("subtitle_file") and os.path.exists(f"{P}/{M['subtitle_file']}"):
    SUBSRC = open(f"{P}/{M['subtitle_file']}", encoding="utf-8").read()  # same words as vo.txt, extra spaces = where lines may break
lines = [ln.strip() for ln in SUBSRC.strip().splitlines() if ln.strip()]
for li, ln in enumerate(lines):
    words = ln.split()
    chunks, cur = [], ""
    for wd in words:
        cand = (cur + " " + wd).strip()
        if cur and len(norm(cand)) > maxc:
            chunks.append(cur); cur = wd
        else:
            cur = cand
    if cur:
        chunks.append(cur)
    for ch in chunks:
        p = norm(ch)
        i = T.find(p, pos)
        if i < 0:
            sys.exit(f"subtitle chunk not found: {ch}")
        pos = i + len(p)
        txt = ch
        for k, v in repl.items():
            txt = txt.replace(k, v)
        txt = re.sub(r"([0-9%)])([\u0E00-\u0E7F])", r"\1 \2", txt)  # space between numbers and Thai
        txt = re.sub(r"([\u0E00-\u0E7F])([0-9(])", r"\1 \2", txt)
        for h in hl:
            txt = txt.replace(h, f"*{h}*")
        subs.append({"t0": round(t_start[i] - 0.05, 3), "t1": round(t_end[i + len(p) - 1] + 0.12, 3), "text": txt})
for k in range(len(subs) - 1):  # close small gaps so the line never blinks off mid-sentence
    if subs[k + 1]["t0"] - subs[k]["t1"] < 0.6:
        subs[k]["t1"] = subs[k + 1]["t0"]
    subs[k]["t1"] = min(subs[k]["t1"], subs[k + 1]["t0"])
if subs:
    subs[-1]["t1"] = min(DUR, subs[-1]["t1"] + 0.6)
data["subtitles"] = subs

# ---- write the HyperFrames project ----
V = f"{P}/video"
A = f"{V}/assets"
os.makedirs(A, exist_ok=True)
for f in ("engine.js",):
    shutil.copy(f"{HERE}/{f}", f"{A}/{f}")
shutil.copy(f"{HERE}/geo/geo.js", f"{A}/geo.js")
tex = M.get("textures", {"day": "day-4096.jpg", "night": "night-4096.jpg"})
for k, fn in tex.items():
    shutil.copy(f"{HERE}/textures/{fn}", f"{A}/{k}.jpg")
icons = {}
for fn in sorted(os.listdir(f"{HERE}/icons")):
    if fn.endswith(".svg"):
        icons[fn[:-4]] = open(f"{HERE}/icons/{fn}", encoding="utf-8").read()
open(f"{A}/icons.js", "w", encoding="utf-8").write("window.VM_ICONS=" + json.dumps(icons) + ";\n")
os.makedirs(f"{A}/fonts", exist_ok=True)
for fn in ("kanit-thai-400-normal.woff2", "kanit-thai-700-normal.woff2", "kanit-thai-900-normal.woff2",
           "kanit-latin-400-normal.woff2", "kanit-latin-700-normal.woff2", "kanit-latin-900-normal.woff2"):
    shutil.copy(f"{REPO}/assets/fonts/{fn}", f"{A}/fonts/{fn}")
shutil.copy(f"{REPO}/assets/fonts/LICENSE-kanit.txt", f"{A}/fonts/LICENSE-kanit.txt")
gsap = f"{REPO}/templates/doc-long-v2/assets/vendor/gsap.min.js"
shutil.copy(gsap, f"{A}/gsap.min.js")
audio = os.path.join(P, a.audio)
has_audio = os.path.exists(audio)
if has_audio:
    shutil.copy(audio, f"{A}/audio{os.path.splitext(audio)[1]}")
open(f"{A}/data.js", "w", encoding="utf-8").write("window.VM_DATA=" + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
html = open(f"{HERE}/index.template.html", encoding="utf-8").read()
html = html.replace("{{DUR}}", f"{DUR:.3f}").replace("{{TITLE}}", M.get("title", "vision map"))
html = html.replace("{{AUDIO}}", f'<audio id="mix" src="assets/audio{os.path.splitext(audio)[1]}" data-start="0" data-duration="{DUR:.3f}" data-track-index="9"></audio>' if has_audio else "")
open(f"{V}/index.html", "w", encoding="utf-8").write(html)
for fn in ("hyperframes.json", "package.json"):
    if not os.path.exists(f"{V}/{fn}"):
        shutil.copy(f"{HERE}/{fn}", f"{V}/{fn}")

# ---- human-readable timeline ----
out = [f"match {MATCH:.3f}  vo {DUR_VO:.2f}s  clip {DUR:.2f}s  audio {'yes' if has_audio else 'NO (silent)'}", "", "camera:"]
for k in data["camera"]:
    out.append(f"  {k['t']:6.2f}  lat {k['lat']:7.2f} lon {k['lon']:8.2f} alt {k['alt']:.2f} tilt {k.get('tilt', 0)} head {k.get('heading', 0)}  {k.get('note', '')}")
out.append("elements:")
for e in data.get("elements", []):
    out.append(f"  {e.get('in', 0) or 0:6.2f}-{(e.get('out') or DUR):6.2f}  {e['type']:7s} {e.get('id', '')} {e.get('title', e.get('label', e.get('text', '')))}")
out.append("subtitles:")
for s in subs:
    out.append(f"  {s['t0']:6.2f}-{s['t1']:6.2f}  {s['text']}")
open(f"{V}/timeline.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out[:1]))
print(f"wrote {V}/index.html  ({len(subs)} subtitle chunks, {len(data['camera'])} camera keys, {len(data.get('elements', []))} elements)")
if MATCH < 0.9:
    print(f"WARN: script/voice match only {MATCH:.2f} — check vo.txt matches the recording")
