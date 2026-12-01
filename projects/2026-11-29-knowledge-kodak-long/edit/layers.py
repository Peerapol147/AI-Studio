"""ชั้นภาพต่อช็อต (ฟุตเทจเป็นแกน) + motion v3.8 + SFX ตามจังหวะ — เรียกจาก make_shots.py

ทุกช็อตมี base = ฟุตเทจเคลื่อนไหวจริง (archive/news ยืม หรือ Pixabay video) แล้วมีชั้นบน:
  footage   = ฟุตเทจเต็มจอ (ชั้นบนมีแค่ป้าย/ซับ)
  card      = ภาพนิ่งของจริง (การ์ดขอบมน parallax) วางบนฟุตเทจที่ยังเห็นรอบๆ
  panel     = กราฟิกอธิบาย ย่อ 62% ชิดขวา บนฟุตเทจที่เห็นชัด (ม่านบาง)
  full      = กราฟิกเต็มจอ (ตัวเลข/ไทม์ไลน์/การ์ดบท/กุญแจ/split) บนฟุตเทจเบลอ+มืด
"""
import json, os, re

H = os.path.dirname(os.path.abspath(__file__))
PIX = json.load(open(os.path.join(H, "pixabay-videos.json"), encoding="utf-8"))


def _archive_rows():
    d = open(os.path.join(H, "fetch-list-archive.draft.md"), encoding="utf-8").read()
    body = re.search(r"```tsv\n(.*?)```", d, re.S).group(1).strip().splitlines()[1:]
    rows = {}
    for r in body:
        c = r.split("\t")
        hms = lambda x: sum(float(p) * 60 ** i for i, p in enumerate(reversed(x.split(":"))))
        rows[c[0]] = {"code": c[0], "url": c[1], "in": hms(c[2]), "note": c[4] if len(c) > 4 else ""}
    return rows


AR = _archive_rows()

# ภาพนิ่งทั่วไป → แทนด้วยวิดีโอจริง (footage)
STILL_TO_VIDEO = {"S20": "P01", "S21": "P04", "S22": "P05", "S24": "P20", "S26": "P06", "S27": "P06", "S29": "P07",
                  "S28": "P22", "S15": "P25", "S16": "P15", "S18": "P10", "S19": "P34", "S25": "P17", "S31": "P03",
                  "S32": "P18", "S14": "A05"}
# ภาพนิ่งของจริง (ต้องเห็นตัวจริง) → การ์ด parallax บนฟุตเทจนี้
STILL_CARD_BASE = {"S01": "P06", "S02": "P03", "S03": "P17", "S04": "A03", "S05": "A03", "S06": "A01", "S07": "A01",
                   "S08": "P13", "S09": "A06", "S10": "P18", "S11": "A08", "S12": "A09", "S13": "P23", "S17": "A14", "S30": "P23"}
# กราฟิก: ฟุตเทจข้างใต้ + โหมด
G_BASE = {"G-TIMER23": "P04", "G-CRT": "P33", "G-37Y": "A10", "G-HOOK": "A01", "G-TITLE": "P21", "G-MAP-ROC": "P22",
          "G-KODAKWORD": "A02", "G-LOOP1888": "A02", "G-SLOGAN": "P17", "G-PRICE": "A03", "G-TIMELINE": "P21",
          "G-MONEY": "P12", "G-RAZOR": "P20", "G-CCD": "P19", "G-SPEC": "A01", "G-PIXEL": "P07", "G-QUOTE-SASSON": "A01",
          "G-PATENT": "P13", "G-KEY1": "P26", "G-KEY2": "P26", "G-KEY3": "P26", "G-DRAWER": "P29", "G-REPORT": "P23",
          "G-OLYMPIC": "A07", "G-MAP-US": "P16", "G-OFOTO": "P27", "G-SHARE": "A08", "G-NOFILM": "P06", "G-SQUEEZE": "P07",
          "G-CHAPTER11": "P30", "G-DEBT": "P14", "G-SALE": "P14", "G-2012": "P11", "G-INSTA": "P27", "G-VS2012": "A10",
          "G-FILMPEAK": "P01", "G-FUJI-TL": "P15", "G-5000": "P08", "G-COLLAGEN": "P19", "G-FUJI-VS": "P11",
          "G-DEBATE": "P23", "G-ECOSYS": "P08", "G-SUMMARY": "P35", "G-DIPTYCH": "P01", "G-ENDQ": "P06"}
CH_BASE = {"G-CH01": "A02", "G-CH02": "A04", "G-CH03": "A01", "G-CH04": "P23", "G-CH05": "A07", "G-CH06": "A08",
           "G-CH07": "A09", "G-CH08": "A10", "G-CH09": "P15", "G-CH10": "P29", "G-CH11": "P21"}
G_BASE.update(CH_BASE)
PANEL = {"G-LOOP1888", "G-MONEY", "G-RAZOR", "G-CCD", "G-SPEC", "G-PIXEL", "G-CRT", "G-QUOTE-SASSON", "G-PATENT",
         "G-DRAWER", "G-REPORT", "G-OFOTO", "G-NOFILM", "G-SQUEEZE", "G-CHAPTER11", "G-FILMPEAK", "G-FUJI-TL",
         "G-COLLAGEN", "G-DEBATE", "G-ECOSYS", "G-KODAKWORD", "G-HOOK", "G-MAP-ROC", "G-MAP-US", "G-SLOGAN", "G-TIMER23"}
COUNTERS = {"G-37Y", "G-SHARE", "G-DEBT", "G-SALE", "G-INSTA", "G-5000", "G-OLYMPIC", "G-PRICE", "G-TIMER23"}


class Alloc:
    """แจกช่วงเวลาไม่ซ้ำกันจากแหล่ง: A## วนแหล่งหลัก/สำรอง, P## วนคลิป Pixabay"""

    def __init__(self):
        self.cur = {}
        self.rr = {}

    def take(self, base, dur):
        if base.startswith("A"):
            codes = [c for c in (base, base + "b1", base + "b2") if c in AR]
            i = self.rr.get(base, 0)
            self.rr[base] = i + 1
            code = codes[i % len(codes)]
            r = AR[code]
            st = self.cur.get(code, r["in"])
            self.cur[code] = st + dur + 0.5
            return {"src": base, "code": code, "url": r["url"], "start": round(st, 2), "end": round(st + dur, 2),
                    "approx": True, "kind": "borrowed", "note": r["note"]}
        clips = PIX[base]["clips"]
        i = self.rr.get(base, 0)
        self.rr[base] = i + 1
        c = clips[i % len(clips)]
        key = f"{base}#{c['id']}"
        st = self.cur.get(key, 0.0)
        rate = 1.0
        if st + dur > c["dur"]:
            st = 0.0
        if dur > c["dur"]:
            rate = round(max(c["dur"] / dur, 0.5), 2)
        self.cur[key] = st + dur * rate
        return {"src": base, "code": f"{base}-{c['id']}", "url": c["url"], "page": c["page"], "start": round(st, 2),
                "end": round(min(st + dur * rate, c["dur"]), 2), "rate": rate, "approx": False, "kind": "pixabay",
                "note": f"Pixabay {c['id']} ({c['user']}) {PIX[base]['q']}"}


def fx_for(s, mode):
    """motion ต่อช็อต จากคลังท่า v3.8 (fx.js: rampU push, parallax, split, focus ring, shake/glitch impact, counters, zoom-through)"""
    a, t = s["asset"], s["start"]
    fast = t < 43.7 or a.startswith("G-KEY") or a in ("G-2012", "G-HOOK") or 529 <= t < 547
    if mode == "footage":
        fx = "ramp-push 100→108% (55% แรงใน 30% แรก)"
        if s["type"] == "news":
            fx = "glitch-in 0.25 วิ + focus ring ซูมพาดหัว/ตัววิ่ง 100→118%"
    elif mode == "card":
        fx = "parallax 2 ชั้น (การ์ดภาพนิ่ง +4% / ฟุตเทจหลัง ramp-push) + เงาการ์ด"
    elif mode == "panel":
        fx = "ฟุตเทจ ramp-push + แผงกราฟิกสไลด์เข้าขวา 0.35 วิ"
    else:
        fx = "ฟุตเทจเบลอ drift ช้า + กราฟิกเต็มจอ"
        if re.match(r"G-CH\d+$", a):
            fx = "whip-in + แถบฟิล์ม drift + ฟุตเทจเบลอมืด"
        if a.startswith("G-KEY"):
            fx = "impact shake (amp 18) + flash + glow"
        if a in ("G-VS2012", "G-FUJI-VS", "G-DIPTYCH"):
            fx = "split screen (ซ้าย/ขวา) + เส้นแบ่งทอง"
    if a in COUNTERS:
        fx += " + ตัวนับเลขวิ่ง (counter)"
    if s["transition_in"].startswith("zoom"):
        fx += " · เข้าด้วย zoom-through"
    if fast:
        fx += " · จังหวะเร็ว (cut accent)"
    return fx


SFX_LIB = {"click": ["mouse-click-A", "mouse-click-B"], "swoosh": ["swoosh-A", "swoosh-B"], "shutter": ["shutter"],
           "tick": ["counter-tick"], "type": ["typewriter-burst"], "boom": ["low-boom"], "reel": ["film-reel-1s"]}
PRIO = {"boom": 6, "type": 5, "swoosh": 4, "reel": 4, "shutter": 3, "tick": 2, "click": 1}


def plan_sfx(shots, cues):
    ev = []
    for s in shots:
        t = s["start"]
        a = s["asset"]
        if a.startswith("G-KEY") or a in ("G-2012",) or (a == "G-HOOK"):
            ev.append((t + .05, "boom", s["id"], "หักมุม"))
        elif re.match(r"G-CH\d+$", a):
            n = int(a[4:])
            ev.append((t + .05, "reel" if n <= 6 else "swoosh", s["id"], "การ์ดบท"))
        elif s["transition_in"].startswith("whip"):
            ev.append((t + .02, "swoosh", s["id"], "whip"))
        if s["type"] == "news":
            ev.append((t + .3, "type", s["id"], "พาดหัวข่าว"))
        if s["layer"] == "card":
            ev.append((t + .15, "shutter", s["id"], "ภาพถ่ายขึ้น"))
        if a in COUNTERS:
            ev.append((t + .4, "tick", s["id"], "ตัวเลขวิ่ง"))
        for l in s["labels"]:
            ev.append((l["start"] + .05, "click", s["id"], "ป้ายเด้ง"))
    ev.sort()
    dense = lambda t: t < 44 or 525 <= t < 547 or any(abs(t - k["start"]) < 3 for k in shots if k["asset"].startswith("G-KEY"))
    # คำสำคัญ (ตัวเลข/ชื่อ) ห้ามทับ: ถ้าเวลาตกกลางซับที่มีตัวเลข เลื่อนไปช่วงหายใจก่อนหน้า (ไม่เกิน 0.4 วิ) ไม่งั้นทิ้งเสียงพริบ
    numcue = [(c["start"], c["end"]) for c in cues if re.search(r"\d", c["text"])]
    kept = []
    for t, kind, sid, why in sorted(ev, key=lambda e: (-PRIO[e[1]], e[0])):
        gap = 1.5 if dense(t) else 4.5
        if any(abs(t - k[0]) < gap for k in kept):
            continue
        if kind in ("click", "tick") and any(a + .15 < t < b - .15 for a, b in numcue):
            continue
        kept.append([t, kind, sid, why])
    kept.sort()
    last = None
    out = []
    for t, kind, sid, why in kept:
        var = SFX_LIB[kind]
        name = var[0]
        if last and last.startswith(var[0].rsplit("-", 1)[0]) and len(var) > 1:
            name = var[1] if last == var[0] else var[0]
        last = name
        out.append({"t": round(t, 2), "sfx": name, "shot": sid, "why": why, "gain_db": -14 if kind in ("click", "tick") else (-10 if kind == "boom" else -12)})
    return out


def apply(shots, cues):
    al = Alloc()
    for s in shots:
        a, typ = s["asset"], s["type"]
        if typ in ("archive", "news"):
            mode, base = "footage", a
        elif typ == "photo":
            if a in STILL_TO_VIDEO:
                mode, base = "footage", STILL_TO_VIDEO[a]
                s["replaced_still"] = a
            else:
                mode, base = "card", STILL_CARD_BASE.get(a, "P06")
        else:
            base = G_BASE.get(a, "P21")
            mode = "panel" if a in PANEL else "full"
        s["layer"] = mode
        s["base"] = al.take(base, s["dur"])
        s["fx"] = fx_for(s, mode)
        s.pop("under", None)
    sfx = plan_sfx(shots, cues)
    for s in shots:
        s["sfx"] = [e for e in sfx if e["shot"] == s["id"]]
    tot = shots[-1]["end"]
    by = {m: round(sum(s["dur"] for s in shots if s["layer"] == m), 2) for m in ("footage", "card", "panel", "full")}
    pct = {m: round(100 * v / tot, 1) for m, v in by.items()}
    stats = {"seconds": by, "percent": pct, "footage_visible_pct": round(pct["footage"] + pct["card"] + pct["panel"], 1),
             "footage_fullscreen_pct": pct["footage"], "moving_base_pct": 100.0, "sfx_count": len(sfx)}
    return stats, sfx
