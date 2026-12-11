#!/usr/bin/env python3
"""สร้าง video/index.html (HyperFrames 1080x1920) จาก vo.txt + assets/audio/words.json + ตารางช็อตด้านล่าง
look: "จอมอนิเตอร์ห้องตรวจ" (คลินิก) — พื้นกรมท่าดำ, ช่องซ้าย = มิ้นต์ #5dffb0, ช่องขวา = ปะการัง #ff8a65,
ดีไซน์ใหม่: กราฟลม 2 ช่อง (ซ้าย/ขวา) แบบออสซิลโลสโคปเรืองแสง ดัดแปลงจาก registry block `oscilloscope-trace`
เวลาทุกช็อต/ซับผูกกับคำพูด (จับคู่ตัวอักษรบทกับตัวอักษรที่ scribe ถอด) ไม่ตั้งเวลาเอง
ใช้: python3 tools/build.py  -> video/index.html + assets/audio/timeline.json
"""
import json, re, difflib, html, os, sys

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(f"{P}/assets/audio/words.json"))
VO = open(f"{P}/vo.txt", encoding="utf-8").read()
DUR_VO = float(W.get("audio_duration_secs") or W["words"][-1]["end"])
TAIL = 1.3
DUR = round(DUR_VO + TAIL, 2)


def norm(s):
    s = re.sub(r"\[[^\]]*\]", "", s)
    return re.sub(r"[\s\.\,\!\?…'\"“”]+", "", s)


sc = []
for w in W["words"]:
    if w.get("type") == "spacing": continue
    txt = norm(w["text"])
    if not txt: continue
    n = len(txt); st, en = w["start"], w["end"]
    for i, ch in enumerate(txt):
        sc.append((ch, st + (en - st) * i / n))
S = "".join(c for c, _ in sc)
T = norm(VO)
sm = difflib.SequenceMatcher(None, T, S, autojunk=False)
tmap = [None] * len(T)
for a, b, n in sm.get_matching_blocks():
    for k in range(n): tmap[a + k] = sc[b + k][1]
known = [i for i, v in enumerate(tmap) if v is not None]
for i in range(len(T)):
    if tmap[i] is None:
        lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
        if lo is None: tmap[i] = tmap[hi]
        elif hi is None: tmap[i] = tmap[lo]
        else: tmap[i] = tmap[lo] + (tmap[hi] - tmap[lo]) * (i - lo) / (hi - lo)
match_ratio = sum(n for *_, n in sm.get_matching_blocks()) / len(T)

_cur = [0]


def at(phrase, from_start=False):
    p = norm(phrase)
    i = T.find(p, 0 if from_start else _cur[0])
    if i < 0: sys.exit(f"cue not found: {phrase}")
    _cur[0] = i + 1
    return round(tmap[i], 3)


# ---------- shots: (id, cue, kind, params) ----------
SHOTS = [
    ("hook",   "เพื่อนๆ",              "photo", dict(src="nostril.jpg", pos="50% 30%", zoom=True, org="51% 44%", base=1.7, cred="ภาพ: ramjain / Pixabay")),
    ("nost",   "มีข้างนึงโล่ง",          "video", dict(src="face_up.mp4", ms=1.8, pos="50% 50%", hooklr=True, vscale=1.45, vorg="50% 0%", cred="วิดีโอ: Pixabay")),
    ("air",    "จมูกคนส่วนใหญ่",        "video", dict(src="face_up.mp4", ms=4.2, pos="50% 50%", lr=True, cred="วิดีโอ: Pixabay")),
    ("q1",     "แล้วทำไมข้าง",          "photo", dict(src="lake.jpg", pos="64% 30%", org="68% 40%", base=1.25, q="ทำไมข้างนึง<br>ถึงโล่งกว่า?", qn=1, cred="ภาพ: anuppanthi / Pixabay")),
    ("anat",   "เหมือนฟองน้ำ",          "anat",  dict()),
    ("swell",  "พอเลือดไหล",            "nose",  dict(mode="swell")),
    ("stuffy", "ลมก็ผ่านยาก",           "video", dict(src="cold.mp4", ms=0.4, pos="50% 50%", cred="วิดีโอ: Pixabay")),
    ("q2",     "แล้วมันสลับกัน",          "video", dict(src="face_up.mp4", ms=5.4, pos="50% 50%", q="มันสลับกัน<br>จริงเหรอ?", qn=2, cred="วิดีโอ: Pixabay")),
    ("cycle",  "จริงครับ",              "scope", dict(mode="cycle")),
    ("back",   "ข้างที่แน่นก็",           "video", dict(src="face_up.mp4", ms=1.4, pos="50% 50%", lr=True, lrswap=True, cred="วิดีโอ: Pixabay")),
    ("q3",     "แต่ทำไมต้องสลับ",        "video", dict(src="face_up.mp4", ms=0.3, pos="50% 50%", flip=True, q="ทำไม<br>ต้องสลับ?", qn=3, cred="วิดีโอ: Pixabay")),
    ("rest",   "เดาว่า",                "nose",  dict(mode="alt")),
    ("one",    "ไม่ต้องรับลม",           "photo", dict(src="nostril.jpg", pos="50% 30%", org="51% 40%", base=2.2, cred="ภาพ: ramjain / Pixabay")),
    ("q4",     "แล้วทำไมปกติ",          "video", dict(src="phone.mp4", ms=0.5, pos="50% 50%", q="ทำไมปกติ<br>ไม่ค่อยรู้ตัว?", qn=4, cred="วิดีโอ: Pixabay")),
    ("sum",    "ก็เพราะข้าง",            "scope", dict(mode="sum")),
    ("breathe","เราเลยหายใจ",           "video", dict(src="face_up.mp4", ms=3.0, pos="50% 50%", flip=True, cred="วิดีโอ: Pixabay")),
    ("cold",   "ก็คือตอนเป็นหวัด",       "video", dict(src="cold.mp4", ms=1.2, pos="55% 50%", cred="วิดีโอ: Pixabay")),
    ("study",  "ชิ้นนึงพบว่า",            "scope", dict(mode="cold")),
    ("cold2",  "จะตันกว่าปกติ",          "video", dict(src="cold.mp4", ms=3.6, pos="55% 50%", cred="วิดีโอ: Pixabay")),
    ("ask",    "แล้วตอนนี้",             "video", dict(src="face_up.mp4", ms=4.6, pos="50% 50%", cred="วิดีโอ: Pixabay")),
    ("cta",    "ข้างซ้าย",               "photo", dict(src="nostril.jpg", pos="50% 30%", org="51% 44%", base=1.5, vote=True, cred="ภาพ: ramjain / Pixabay")),
]
LEAD = 0.08
shots = []
_cur[0] = 0
for sid, cue, kind, prm in SHOTS:
    t = 0.0 if sid == "hook" else max(0, at(cue) - LEAD)
    shots.append(dict(id=sid, cue=cue, start=round(t, 3), kind=kind, **prm))
for i, s in enumerate(shots):
    s["end"] = shots[i + 1]["start"] if i + 1 < len(shots) else DUR
    s["dur"] = round(s["end"] - s["start"], 3)

# ---------- captions (หลังประโยค hook; บรรทัดคำถามใช้การ์ดคำถามแทน) ----------
CAPS = [
    "จมูกคนส่วนใหญ่", "สลับกันโล่ง", "ทีละข้าง", "<b>ทั้งวัน</b>เลย",
    "ในจมูกเรามี", "เนื้อเยื่อนุ่มๆ", "เหมือน<b>ฟองน้ำ</b>",
    "พอเลือดไหล", "เข้าไปเยอะ", "มันก็<b>พองขึ้น</b>", "ลมก็<b>ผ่านยาก</b>",
    "จริงครับ", "อีก<b>ไม่กี่ชั่วโมง</b>", "ข้างที่แน่น", "ก็มักจะ", "กลับมา<b>โล่งแทน</b>",
    "ยังไม่มีใคร", "รู้แน่", "แต่", "นักวิทยาศาสตร์", "เดาว่า", "ให้แต่ละข้าง", "ได้<b>ผลัดกันพัก</b>", "ไม่ต้องรับลม", "อยู่ข้างเดียวตลอด",
    "ก็เพราะ", "ข้างนึงแน่น", "อีกข้างก็โล่งแทน", "เราเลยหายใจได้", "<b>เกือบเหมือนเดิม</b>", "ยกเว้น<b>ตอนเดียว</b>",
    "ก็คือตอน<b>เป็นหวัด</b>", "เคยไหม", "ที่จมูกตัน", "อยู่<b>ข้างเดียว</b>",
    "มีงานวิจัยเล็กๆ", "ชิ้นนึงพบว่า", "ตอนเป็นหวัด", "ข้างที่ตันอยู่", "จะตันกว่าปกติ", "<b>เยอะ</b>", "เราเลยรู้สึก", "ได้<b>ชัด</b>",
    "แล้วตอนนี้", "ของเพื่อนๆ", "ข้างไหน<b>โล่งกว่า</b>", "พิมพ์มาคำเดียว",
]
caps = []
_cur[0] = len(norm(VO.splitlines()[0]))  # เริ่มหลังประโยค hook
for disp in CAPS:
    plain = re.sub(r"<[^>]+>", "", disp)
    vis = len(re.sub(r"[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]", "", plain))  # นับตัวที่กินที่ (ไม่นับสระบน/ล่าง วรรณยุกต์)
    assert vis <= 14, f"caption >14: {plain} ({vis})"
    caps.append(dict(t=round(max(0, at(plain) - 0.04), 3), html=disp, n=len(plain)))
for i, c in enumerate(caps):
    nxt = caps[i + 1]["t"] if i + 1 < len(caps) else DUR_VO + 0.4
    c["end"] = round(min(nxt, c["t"] + 2.0), 3)
# ไม่ให้ซับทับการ์ดคำถาม: ซับที่ตกในช่วงการ์ดคำถามตัดออก
QWIN = []
for s in shots:
    if s.get("q"):
        q_end = None
        QWIN.append((s["start"], s["start"] + min(s["dur"], 1.9)))
caps = [c for c in caps if not any(a - 0.05 <= c["t"] < b - 0.05 for a, b in QWIN)]
for c in caps:  # ซับก่อนการ์ดคำถาม ต้องหายก่อนการ์ดขึ้น
    for a, b in QWIN:
        if c["t"] < a: c["end"] = round(min(c["end"], a), 3)

T_HOOK_END = next(s for s in shots if s["id"] == "air")["start"]
T_SWELL = at("มันก็พองขึ้น", from_start=True)
T_HARD = at("ลมก็ผ่านยาก", from_start=True)
T_EXCEPT = at("ยกเว้นตอนเดียว", from_start=True)
T_LEFT = at("ข้างซ้าย", from_start=True)
T_RIGHT = at("หรือข้างขวา", from_start=True)
T_NOTSICK = at("ส่วนใหญ่ไม่ได้ป่วย", from_start=True)

json.dump(dict(dur=DUR, vo=DUR_VO, match=round(match_ratio, 3), shots=shots, caps=caps,
               t_swell=T_SWELL, t_except=T_EXCEPT, t_left=T_LEFT, t_right=T_RIGHT),
          open(f"{P}/assets/audio/timeline.json", "w"), ensure_ascii=False, indent=1)

# ---------- html ----------
els, js = [], []
tw = js.append
for i, s in enumerate(shots):
    sid, st, d = s["id"], s["start"], s["dur"]
    z = 10 + i
    if s["kind"] == "photo":
        els.append(f'<div id="{sid}" class="clip shot" data-start="{st}" data-duration="{d}" data-track-index="1" style="z-index:{z}">'
                   f'<img id="{sid}-img" class="full" src="assets/{s["src"]}" style="object-position:{s["pos"]}" alt=""></div>')
        org = s.get("org", "50% 50%"); base = s.get("base", 1.08)
        if s.get("zoom"):
            tw(f'tl.fromTo("#{sid}-img",{{scale:{base},transformOrigin:"{org}"}},{{scale:{base * 1.3:.2f},duration:{d},ease:"power1.in"}},{st});')
        else:
            tw(f'tl.fromTo("#{sid}-img",{{x:-30,scale:{base},transformOrigin:"{org}"}},{{x:30,scale:{base},duration:{d},ease:"none"}},{st});')
    elif s["kind"] == "video":
        els.append(f'<video id="{sid}-v" class="clip full" src="assets/{s["src"]}" data-start="{st}" data-duration="{d}" data-media-start="{s["ms"]}" data-track-index="2" muted playsinline style="object-position:{s["pos"]};z-index:{z}"></video>')
        vs = s.get("vscale", 1.06); vo = s.get("vorg", "50% 50%"); sx = -vs if s.get("flip") else vs
        tw(f'tl.fromTo("#{sid}-v",{{x:-24,scaleX:{sx},scaleY:{vs},transformOrigin:"{vo}"}},{{x:24,scaleX:{sx},scaleY:{vs},duration:{d},ease:"none"}},{st});')
    elif s["kind"] == "scope":
        els.append(f'<div id="{sid}" class="clip shot scope" data-start="{st}" data-duration="{d}" data-track-index="1" style="z-index:{z}">'
                   f'<div class="sc-head"><span class="dot"></span>ลมเข้าจมูก · ภาพอธิบาย</div>'
                   f'<canvas id="{sid}-cv" width="1000" height="1000" class="sc-cv"></canvas>' +
                   (f'<div class="sc-leg"><span class="lg l">● ซ้าย</span><span class="lg r">● ขวา</span>'
                   + ('<span class="lg s">● รวม 2 ข้าง</span>' if s["mode"] == "sum" else '') + '</div>' if s["mode"] not in ("intro", "blank") else '') +
                   f'<div class="sc-x" id="{sid}-x"></div>'
                   + (f'<div class="sc-note" id="{sid}-note">{"1 รอบ ≈ 1.5-4 ชม. (แต่ละคนต่างกัน)" if s["mode"] == "cycle" else "รวมแล้ว ≈ เท่าเดิม" if s["mode"] == "sum" else "งานวิจัยเล็กๆ (ปี 1996)" if s["mode"] == "cold" else ""}</div>' if s["mode"] in ("cycle", "sum", "cold") else '')
                   + '</div>')
        tw(f'scope("{sid}","{s["mode"]}",{st},{d});')
        if s["mode"] in ("cycle", "sum", "cold"):
            tw(f'tl.fromTo("#{sid}-note",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{st + 0.6});')
        if s["mode"] == "sum":
            tw(f'tl.fromTo("#{sid}",{{filter:"brightness(1)"}},{{filter:"brightness(1.8)",duration:0.12,yoyo:true,repeat:1,immediateRender:false}},{T_EXCEPT});')
    elif s["kind"] == "anat":
        els.append(f'<div id="{sid}" class="clip shot anat" data-start="{st}" data-duration="{d}" data-track-index="1" style="z-index:{z}">'
                   f'<div class="an-card" id="{sid}-card"><img src="assets/anatomy.png" alt="">'
                   f'<svg viewBox="0 0 642 665" class="an-hi"><ellipse id="{sid}-e1" cx="395" cy="335" rx="150" ry="34"/><ellipse id="{sid}-e2" cx="385" cy="422" rx="165" ry="38"/></svg></div>'
                   f'<div class="an-lab" id="{sid}-lab">เนื้อเยื่อเหมือนฟองน้ำ<br><small>(เทอร์บิเนต)</small></div>'
                   f'<div class="credit">ภาพ: Gänger &amp; Schindowski 2018, CC BY 4.0</div></div>')
        tw(f'tl.fromTo("#{sid}-card",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},{st});')
        tw(f'tl.fromTo("#{sid}-card",{{x:-10}},{{x:10,duration:{d},ease:"none"}},{st});')
        tw(f'tl.fromTo("#{sid} .an-hi ellipse",{{opacity:0}},{{opacity:1,duration:0.3,stagger:0.25}},{st + 0.5});')
        tw(f'tl.to("#{sid} .an-hi ellipse",{{opacity:0.45,duration:0.45,yoyo:true,repeat:{max(1, int(d / 0.9))},ease:"sine.inOut"}},{st + 1.1});')
        if s.get("nolab"): tw(f'tl.set("#{sid}-lab",{{opacity:0}},{st});')
        else: tw(f'tl.fromTo("#{sid}-lab",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"}},{at("เหมือนฟองน้ำ", from_start=True)});')
    elif s["kind"] == "nose":
        els.append(f'<div id="{sid}" class="clip shot nose" data-start="{st}" data-duration="{d}" data-track-index="1" style="z-index:{z}">'
                   f'<div class="sc-head"><span class="dot"></span>หน้าตัดจมูก มองจากด้านหน้า · ภาพอธิบาย</div>'
                   f'<svg viewBox="0 0 1000 1000" class="nsvg">'
                   '<path class="wall" d="M500 120 L500 860"/>'
                   '<path class="wall" d="M180 160 C120 380 120 640 200 860 M820 160 C880 380 880 640 800 860"/>'
                   f'<g id="{sid}-aL" class="air l"><path d="M340 900 L340 180"/><path d="M380 900 L380 180"/></g>'
                   f'<g id="{sid}-aR" class="air r"><path d="M620 900 L620 180"/><path d="M660 900 L660 180"/></g>'
                   f'<g id="{sid}-tL" class="turb l"><ellipse cx="215" cy="330" rx="60" ry="50"/><ellipse cx="225" cy="520" rx="80" ry="70"/><ellipse cx="230" cy="720" rx="85" ry="60"/></g>'
                   f'<g id="{sid}-tR" class="turb r"><ellipse cx="785" cy="330" rx="60" ry="50"/><ellipse cx="775" cy="520" rx="80" ry="70"/><ellipse cx="770" cy="720" rx="85" ry="60"/></g>'
                   '<text x="300" y="960" class="nl l">ซ้าย</text><text x="700" y="960" class="nl r">ขวา</text>'
                   '</svg>'
                   f'<div class="ntag" id="{sid}-tag"></div></div>')
        tw(f'nose("{sid}","{s["mode"]}",{st},{d});')
    if s.get("hooklr"):
        t_q = at("มีข้างนึงโล่ง", from_start=True)
        els.append(f'<div id="{sid}-lr" class="clip lr hk" data-start="{st}" data-duration="{d}" data-track-index="4" style="z-index:90">'
                   f'<div class="chip l">ซ้าย <b>?</b></div><div class="chip r">ขวา <b>?</b></div></div>')
        tw(f'tl.fromTo("#{sid}-lr .chip",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.3,stagger:0.18,ease:"back.out(2.4)"}},{t_q});')
        tw(f'tl.set("#{sid}-lr .chip",{{opacity:0}},0);')
    if s.get("lr"):
        els.append(f'<div id="{sid}-lr" class="clip lr" data-start="{st}" data-duration="{d}" data-track-index="4" style="z-index:90">'
                   f'<div class="chip l" id="{sid}-cl">ซ้าย <b>{"แน่น" if s.get("lrswap") else "โล่ง"}</b></div><div class="chip r" id="{sid}-cr">ขวา <b>{"โล่ง" if s.get("lrswap") else "แน่น"}</b></div></div>')
        h = round(d / 2, 2)
        tw(f'tl.fromTo("#{sid}-lr .chip",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.25,stagger:0.12,ease:"power3.out"}},{st + 0.1});')
        A, B = ("โล่ง", "แน่น") if s.get("lrswap") else ("แน่น", "โล่ง")
        tw(f'tl.set("#{sid}-cl",{{innerHTML:"ซ้าย <b>{A}</b>"}},{st + h}); tl.set("#{sid}-cr",{{innerHTML:"ขวา <b>{B}</b>"}},{st + h});')
        tw(f'tl.fromTo("#{sid}-lr .chip",{{scale:1.15}},{{scale:1,duration:0.3,ease:"back.out(2)",immediateRender:false}},{st + h});')
    if s.get("q"):
        qd = round(min(d, 1.9), 3)
        els.append(f'<div id="{sid}-q" class="clip qcard" data-start="{st}" data-duration="{qd}" data-track-index="5" style="z-index:97">'
                   f'<div class="qn">คำถามที่ {s["qn"]}/4</div><span>{s["q"]}</span></div>')
        tw(f'tl.fromTo("#{sid}-q span",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.2)"}},{st + 0.05});')
        tw(f'tl.fromTo("#{sid}-q .qn",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.25,ease:"power3.out"}},{st + 0.05});')
        tw(f'tl.to("#{sid}-q span",{{scale:1.05,duration:0.45,yoyo:true,repeat:1,ease:"sine.inOut"}},{st + 0.8});')
    if s.get("vote"):
        els.append(f'<div id="{sid}-vote" class="clip vote" data-start="{st}" data-duration="{d}" data-track-index="5" style="z-index:97">'
                   f'<div class="vq">ตอนนี้ข้างไหนโล่งกว่า?</div><div class="vrow"><div class="vbtn l" id="{sid}-vl">ข้างซ้าย</div><div class="vbtn r" id="{sid}-vr">ข้างขวา</div></div>'
                   f'<div class="vs">พิมพ์มาคำเดียว</div></div>')
        tw(f'tl.fromTo("#{sid}-vote .vq",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{st + 0.1});')
        tw(f'tl.fromTo("#{sid}-vote .vs",{{opacity:0}},{{opacity:1,duration:0.3}},{at("พิมพ์มาคำเดียว", from_start=True)});')
        tw(f'tl.fromTo("#{sid}-vl",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.35,ease:"back.out(2)"}},{T_LEFT});')
        tw(f'tl.fromTo("#{sid}-vr",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.35,ease:"back.out(2)"}},{T_RIGHT});')
        tw(f'tl.to("#{sid}-vrow .vbtn",{{scale:1.06,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{T_RIGHT + 0.5});')

# credit strip on photo/video shots
for s_ in shots:
    if s_.get("cred"):
        els.append(f'<div id="{s_["id"]}-cred" class="clip credit" data-start="{s_["start"]}" data-duration="{s_["dur"]}" data-track-index="6" style="z-index:95">{s_["cred"]}</div>')

# frame-0 title (= ชื่อคลิป) + "ไม่ได้ป่วย" badge
els.append(f'<div id="title0" class="clip title0" data-start="0" data-duration="{T_HOOK_END}" data-track-index="7" style="z-index:98">'
           '<div class="t0a">ลองปิดจมูกทีละข้างดู</div><div class="t0b">ข้างนึง<em>โล่งกว่า</em>ใช่มั้ย?</div>'
           '<div class="t0c" id="t0c">ส่วนใหญ่ไม่ได้ป่วยนะ</div></div>')
tw(f'tl.fromTo("#t0c",{{opacity:0.0,scale:1.3}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(2)",immediateRender:false}},{T_NOTSICK});')
tw('tl.set("#t0c",{opacity:0},0);')
T_NOST = next(s for s in shots if s["id"] == "nost")["start"]
tw(f'tl.to("#title0",{{scale:0.72,y:-70,transformOrigin:"50% 0%",duration:0.25,ease:"power2.out"}},{T_NOST});')
tw(f'tl.to("#title0",{{opacity:0,y:-40,duration:0.2,ease:"power2.in"}},{round(T_HOOK_END - 0.2, 3)});')

for i, c in enumerate(caps):
    els.append(f'<div id="cap{i}" class="clip cap" data-start="{c["t"]}" data-duration="{round(c["end"] - c["t"], 3)}" data-track-index="8" style="z-index:99"><span>{c["html"]}</span></div>')
    tw(f'tl.fromTo("#cap{i} span",{{y:24,opacity:0}},{{y:0,opacity:1,duration:0.14,ease:"power3.out"}},{c["t"]});')

CSS = open(f"{P}/tools/style.css").read()
JS_LIB = open(f"{P}/tools/scope.js").read()
HTML = f"""<!doctype html>
<html lang="th">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{chr(10).join(els)}
<div id="scan"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
const T_SWELL = {T_SWELL}, T_HARD = {T_HARD};
{JS_LIB}
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
os.makedirs(f"{P}/video", exist_ok=True)
open(f"{P}/video/index.html", "w").write(HTML)
print(f"dur {DUR}s vo {DUR_VO}s align {match_ratio:.3f} caps {len(caps)}")
for s in shots: print(f'{s["id"]:6} {s["start"]:6.2f} +{s["dur"]:.2f} {s["kind"]} {s.get("mode", "")}')
