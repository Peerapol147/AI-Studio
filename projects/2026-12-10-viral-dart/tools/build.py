#!/usr/bin/env python3
"""สร้าง video/index.html (HyperFrames 1080x1920) จาก vo.txt + words.json + ตารางช็อตด้านล่าง
เวลาทุกช็อต/ซับผูกกับคำพูด (จับคู่ตัวอักษรบทกับตัวอักษรที่ scribe ถอด) ไม่ตั้งเวลาเอง
ใช้: python3 tools/build.py   (รันในโฟลเดอร์โปรเจกต์)  -> video/index.html + assets/audio/timeline.json
"""
import json, re, difflib, html, os, sys

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(f"{P}/assets/audio/words.json"))
VO = open(f"{P}/vo.txt", encoding="utf-8").read()
DUR_VO = float(W.get("audio_duration_secs") or W["words"][-1]["end"])
TAIL = 1.2  # ภาพค้างหลังพูดจบ (CTA)
DUR = round(DUR_VO + TAIL, 2)

# ---------- align script chars -> times ----------
def norm(s):
    s = re.sub(r"\[[^\]]*\]", "", s)
    return re.sub(r"[\s\.\,\!\?…'\"“”]+", "", s)

sc = []  # (char, start, end)
for w in W["words"]:
    if w.get("type") == "spacing": continue
    txt = norm(w["text"])
    if not txt: continue
    n = len(txt); st, en = w["start"], w["end"]
    for i, ch in enumerate(txt):
        sc.append((ch, st + (en - st) * i / n, st + (en - st) * (i + 1) / n))
S = "".join(c for c, _, _ in sc)
T = norm(VO)
sm = difflib.SequenceMatcher(None, T, S, autojunk=False)
tmap = [None] * len(T)
for a, b, n in sm.get_matching_blocks():
    for k in range(n): tmap[a + k] = sc[b + k][1]
# interpolate gaps
known = [i for i, v in enumerate(tmap) if v is not None]
for i in range(len(T)):
    if tmap[i] is None:
        lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
        if lo is None: tmap[i] = tmap[hi]
        elif hi is None: tmap[i] = tmap[lo]
        else: tmap[i] = tmap[lo] + (tmap[hi] - tmap[lo]) * (i - lo) / (hi - lo)
match_ratio = sum(n for *_, n in sm.get_matching_blocks()) / len(T)

_cursor = [0]
def at(phrase, from_start=False):
    """time of the first char of phrase (searched forward from previous lookup)"""
    p = norm(phrase)
    i = T.find(p, 0 if from_start else _cursor[0])
    if i < 0: sys.exit(f"cue not found: {phrase}")
    _cursor[0] = i + 1
    return round(tmap[i], 3)

# ---------- shots: (id, cue, kind, params) ----------
SHOTS = [
    ("hook",     "ถ้ามีหิน",                "draco", dict(ms=66.0, rate=1.9, zoom=True)),
    ("launch",   "นาซ่าลองให้",            "video", dict(src="launch.mp4", ms=0.6, pos="50% 50%")),
    ("flight",   "โดยการเอายาน",           "draco", dict(ms=72.0, rate=2.2, zs=1.15)),
    ("small",    "แต่ยานลำนี้",              "video", dict(src="dart_anim.mp4", ms=0.0, pos="72% 50%", tag="ยาน DART หนัก 570 กก.")),
    ("target",   "ส่วนหินที่นาซ่า",           "draco", dict(ms=30.0, rate=2.5, reticle=True, tag="หินเป้า กว้าง ~160 ม.", zs=1.9)),
    ("doubt",    "แล้วยานเล็กแค่นี้",         "video", dict(src="dart_anim.mp4", ms=3.4, pos="40% 50%", q="ยานเล็กแค่นี้<br>ดันหินยักษ์ได้จริงเหรอ?")),
    ("moon",     "แถมหินก้อนนี้",            "video", dict(src="orbit_tall.mp4", ms=0.3, pos="50% 50%", zoom0=1.0, tag="หินคู่นี้ไม่มีภัยต่อโลก")),
    ("aim",      "แล้วจะชนโดน",             "draco", dict(ms=46.0, rate=3.0, reticle=True, zs=1.5, q="จะชนโดนไหม?")),
    ("approach", "ดูนี่",                   "draco", dict(ms=58.0, rate=8.0)),
    ("last",     "ภาพนี้ถ่าย",              "draco", dict(ms=91.2, rate=0.0, last=True)),
    ("lost",     "สัญญาณก็ขาด",              "lost",  dict()),
    ("control",  "ก็เพราะยานชน",            "video", dict(src="control_room.mp4", ms=0.0, pos="55% 0%", zoom0=1.0)),
    ("plume",    "แต่หินมันโดนดัน",           "video", dict(src="liciacube.mp4", ms=0.5, pos="50% 50%", q="หินโดนดันจริงไหม?<br>รู้ได้ยังไง?")),
    ("orbit",    "นักวิทยาศาสตร์",            "orbit", dict()),
    ("result",   "ปรากฏว่า",                "orbit2", dict()),
    ("hope",     "นาซ่าหวังไว้",              "hope",  dict()),
    ("earth",    "แต่ถ้าวันนึง",              "video", dict(src="earth.mp4", ms=0.2, pos="50% 50%")),
    ("cta",      "เพื่อนๆ ว่า",              "cta",   dict(q="เรารอดไหม?")),
]
LEAD = 0.08
shots = []
_cursor[0] = 0
for sid, cue, kind, prm in SHOTS:
    t = 0.0 if sid == "hook" else max(0, at(cue) - LEAD)
    shots.append(dict(id=sid, start=round(t, 3), kind=kind, **prm))
for i, s in enumerate(shots):
    s["end"] = shots[i + 1]["start"] if i + 1 < len(shots) else DUR
    s["dur"] = round(s["end"] - s["start"], 3)

# ---------- captions: (anchor in VO, display) ----------
CAPS = [
    ("แต่ยานลำนี้", "แต่ยานลำนี้"), ("เบากว่ารถเก๋ง", "เบากว่า<b>รถเก๋ง</b>"), ("คันนึงด้วยซ้ำ", "คันนึงด้วยซ้ำ"),
    ("ส่วนหินที่นาซ่า", "ส่วนหินที่นาซ่า"), ("เลือกมาลองชนเนี่ย", "เลือกมาลองชนเนี่ย"), ("ใหญ่กว่าสนามบอล", "ใหญ่กว่า<b>สนามบอล</b>"), ("อีก", "อีก!"),
    ("แล้วยานเล็กแค่นี้", "แล้วยานเล็กแค่นี้"), ("จะไปดันหินยักษ์", "จะไปดันหินยักษ์"), ("ได้จริงเหรอ", "ได้<b>จริงเหรอ?</b>"),
    ("แถมหินก้อนนี้", "แถมหินก้อนนี้"), ("ยังไม่อยู่นิ่งๆนะ", "ยังไม่อยู่นิ่งๆ นะ"), ("มันวนรอบหิน", "มัน<b>วนรอบ</b>หิน"), ("อีกก้อนที่", "อีกก้อนที่"), ("ใหญ่ยิ่งกว่า", "<b>ใหญ่ยิ่งกว่า</b>"),
    ("เหมือนดวงจันทร์", "เหมือนดวงจันทร์"), ("วนรอบโลก", "วนรอบโลก"), ("แล้วจะชนโดนไหมเนี่ย", "แล้วจะ<b>ชนโดน</b>ไหม?"),
    ("ดูนี่", "ดูนี่"), ("ภาพจริง", "<b>ภาพจริง</b>"), ("จากกล้องบนยาน", "จากกล้องบนยาน"), ("หินใหญ่ขึ้น", "หินใหญ่ขึ้น"), ("เรื่อยๆ", "เรื่อยๆ"),
    ("ภาพนี้ถ่าย", "ภาพนี้ถ่าย"), ("ก่อนชนแค่สองวิ", "ก่อนชนแค่ <b>2 วิ</b>"), ("หลังจากนั้น", "หลังจากนั้น"), ("แป๊บเดียว", "แป๊บเดียว"),
    ("สัญญาณก็ขาด", "สัญญาณก็<b>ขาด</b>"), ("ไปเลย", "ไปเลย"), ("ก็เพราะยาน", "ก็เพราะยาน"), ("ชนเข้าไปแล้วไง", "<b>ชนเข้าไปแล้ว</b>ไง"),
    ("แต่หินมัน", "แต่หินมัน"), ("โดนดันจริงไหม", "โดนดัน<b>จริงไหม?</b>"), ("แล้วจะรู้ได้", "แล้วจะรู้ได้"), ("ยังไงล่ะ", "ยังไงล่ะ?"),
    ("นักวิทยาศาสตร์", "นักวิทยาศาสตร์"), ("ก็จับเวลาดูว่า", "ก็<b>จับเวลา</b>ดูว่า"), ("หินเล็กวนรอบ", "หินเล็กวนรอบ"), ("หินใหญ่ทีนึง", "หินใหญ่ทีนึง"), ("นานแค่ไหน", "นานแค่ไหน"),
    ("ถ้าหลังชน", "ถ้าหลังชน"), ("เวลาเปลี่ยน", "<b>เวลาเปลี่ยน</b>"), ("ก็แปลว่า", "ก็แปลว่า"), ("โดนดันจริง", "โดนดันจริง"),
    ("ปรากฏว่า", "ปรากฏว่า"), ("รอบนึงใช้เวลา", "รอบนึงใช้เวลา"), ("น้อยลงตั้ง", "น้อยลงตั้ง"), ("สามสิบสองนาที", "<b>32 นาที</b>"), ("แน่ะ", "แน่ะ!"),
    ("นาซ่าหวังไว้", "นาซ่าหวังไว้"), ("แค่ให้น้อยลง", "แค่ให้น้อยลง"), ("นาทีเดียว", "<b>นาทีเดียว</b>"),
    ("แต่มันลดไป", "แต่มันลดไป"), ("เกินครึ่งชั่วโมง", "<b>เกินครึ่งชั่วโมง</b>"),
    ("แต่ถ้าวันนึง", "แต่ถ้าวันนึง"), ("มีหินที่", "มีหินที่"), ("ใหญ่กว่านี้", "<b>ใหญ่กว่านี้</b>"), ("มากๆ", "มากๆ"), ("พุ่งมาชนโลก", "พุ่งมาชน<b>โลก</b>"), ("จริงๆ", "จริงๆ"),
    ("เพื่อนๆว่า", "เพื่อนๆ ว่า"), ("เราจะรอดไหม", "เราจะ<b>รอด</b>ไหม?"), ("พิมพ์มาเลย", "พิมพ์มาเลย"), ("รอดหรือไม่รอด", "<b>รอด</b> หรือ <b>ไม่รอด</b>"),
]
caps = []
_cursor[0] = 0
for anc, disp in CAPS:
    caps.append(dict(t=at(anc), html=disp, n=len(re.sub(r"<[^>]+>", "", disp))))
for c in caps: c["t"] = round(max(0, c["t"] - 0.04), 3)
for i, c in enumerate(caps):
    nxt = caps[i + 1]["t"] if i + 1 < len(caps) else DUR_VO + 0.6
    c["end"] = round(min(nxt, c["t"] + 2.2), 3)

# key moments
t_lost = next(s for s in shots if s["id"] == "lost")["start"]
t_result = at("สามสิบสองนาที", from_start=True)

json.dump(dict(dur=DUR, vo=DUR_VO, match=round(match_ratio, 3), shots=shots, caps=caps,
               t_lost=t_lost, t_result=t_result), open(f"{P}/assets/audio/timeline.json", "w"), ensure_ascii=False, indent=1)

# ---------- html ----------
IMPACT_CLIP_T = 93.0    # draco.mp4: final full frame appears at 91.0 = T-2 s (NASA: 2 s / 12 km) -> impact ~93.0
KMS = 22530 / 3600      # km/s

els, js = [], []
def tw(s): js.append(s)

for i, s in enumerate(shots):
    sid, st, d = s["id"], s["start"], s["dur"]
    z = 10 + i
    if s["kind"] == "draco":
        rate = s["rate"]
        if rate == 0:
            # held final frame: still image
            els.append(f'<div id="{sid}" class="clip shot draco" data-start="{st}" data-duration="{d}" data-track-index="1" style="z-index:{z}">'
                       f'<img id="{sid}-img" class="dracoimg" src="assets/draco_last.jpg" alt=""></div>')
            tw(f'tl.fromTo("#{sid}-img",{{scale:1.0}},{{scale:1.06,duration:{d},ease:"none"}},{st});')
        else:
            els.append(f'<video id="{sid}-v" class="clip dracoimg" src="assets/draco.mp4" data-start="{st}" data-duration="{d}" data-media-start="{s["ms"]}" data-playback-rate="{rate}" data-track-index="2" muted playsinline style="z-index:{z}"></video>')
            if s.get("zs"):
                tw(f'tl.fromTo("#{sid}-v",{{scale:{s["zs"]}}},{{scale:{s["zs"]*1.12:.2f},duration:{d},ease:"none"}},{st});')
            if s.get("zoom"):
                tw(f'tl.fromTo("#{sid}-v",{{scale:1.0}},{{scale:1.22,duration:{d},ease:"power1.in"}},{st});')
        # HUD readouts tick from media time
        ms, r = s["ms"], (rate or 0)
        if s.get("last"): tw(f'hudFix("{sid}","12","2");')
        if s.get("reticle"):
            els.append(f'<div id="{sid}-ret" class="clip reticle" data-start="{st}" data-duration="{d}" data-track-index="3" style="z-index:{z+40}"><i></i><i></i><i></i><i></i></div>')
            tw(f'tl.fromTo("#{sid}-ret",{{scale:1.8,opacity:0,rotation:45}},{{scale:1,opacity:1,rotation:0,duration:0.45,ease:"back.out(2)"}},{st});')
            tw(f'tl.to("#{sid}-ret",{{scale:0.92,duration:0.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{st+0.5});')
    elif s["kind"] == "video":
        els.append(f'<video id="{sid}-v" class="clip fullv" src="assets/{s["src"]}" data-start="{st}" data-duration="{d}" data-media-start="{s["ms"]}" data-track-index="2" muted playsinline style="object-position:{s["pos"]};z-index:{z}{';object-fit:contain;transform-origin:50% 50%' if s.get('fit') else ''}"></video>')
        z0 = s.get("zoom0", 1.0)
        if s.get("fit"):
            tw(f'tl.fromTo("#{sid}-v",{{scale:{z0},transformOrigin:"50% 50%"}},{{scale:{z0*1.12:.2f},duration:{d},ease:"none"}},{st});')
        else:
            tw(f'tl.fromTo("#{sid}-v",{{x:-18,scale:{z0},transformOrigin:"50% 0%"}},{{x:18,scale:{z0},duration:{d},ease:"none"}},{st});')
    elif s["kind"] == "lost":
        els.append(f'<div id="{sid}" class="clip shot lost" data-start="{st}" data-duration="{d}" data-track-index="1" style="z-index:{z}">'
                   f'<div class="noise" id="{sid}-noise"></div><div class="lostbox" id="{sid}-box">● สัญญาณขาด</div></div>')
        tw(f'tl.fromTo("#{sid}-box",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.18,ease:"power4.out"}},{st+0.12});')
        tw(f'tl.fromTo("#{sid}-noise",{{backgroundPosition:"0px 0px"}},{{backgroundPosition:"0px 900px",duration:{d},ease:"steps(40)"}},{st});')
        tw(f'tl.to("#{sid}-box",{{opacity:0.35,duration:0.25,yoyo:true,repeat:{max(1,int(d/0.5))},ease:"steps(1)"}},{st+0.4});')
    elif s["kind"] in ("orbit", "orbit2"):
        res = s["kind"] == "orbit2"
        els.append(f'<div id="{sid}" class="clip shot orbit" data-start="{st}" data-duration="{d}" data-track-index="1" style="z-index:{z}">'
                   f'<svg viewBox="-540 -600 1080 1200" class="osvg"><defs><radialGradient id="g{sid}" cx="35%" cy="35%"><stop offset="0" stop-color="#cfcfcf"/><stop offset="1" stop-color="#3a3a3a"/></radialGradient></defs>'
                   f'<ellipse cx="0" cy="0" rx="380" ry="150" class="orb-old" id="{sid}-old"/>'
                   + (f'<ellipse cx="0" cy="0" rx="352" ry="139" class="orb-new" id="{sid}-new"/>' if res else '') +
                   f'<circle cx="0" cy="0" r="120" fill="url(#g{sid})"/><text x="0" y="-175" class="olab">ดิดิมอส 780 ม.</text>'
                   f'<g id="{sid}-moon"><circle cx="{352 if res else 380}" cy="0" r="30" fill="#bdbdbd"/></g></svg>'
                   f'<div class="clock" id="{sid}-clock"><span class="ck-l">{"จับเวลา 1 รอบ" if not res else "1 รอบใช้เวลา"}</span><span class="ck-v" id="{sid}-ckv">{"11 ชม. 55 นาที" if not res else "11 ชม. 55 นาที"}</span></div>'
                   + (f'<div class="delta" id="{sid}-delta">−32 นาที</div>' if res else f'<div class="goal" id="{sid}-goal">หลังชน เวลาเปลี่ยน = โดนดันจริง</div>') +
                   '</div>')
        rx, ry = (352, 139) if res else (380, 150)
        tw(f'orbitMoon("#{sid}-moon",{st},{d},{rx},{ry});')
        tw(f'tl.fromTo("#{sid} .osvg",{{scale:0.9}},{{scale:1.15,duration:{d},ease:"none"}},{st});')
        if not res:
            tw(f'lapClock("#{sid}-ckv",{st+0.3},{max(1.0,d-0.8)});')
            s_lbl = "จับเวลา 1 รอบ"
        tw(f'tl.fromTo("#{sid}-clock",{{scale:1}},{{scale:1.06,duration:0.5,yoyo:true,repeat:{max(1,int(d/1.0)-1)},ease:"sine.inOut"}},{st});')
        if res:
            tw(f'tl.set("#{sid}-ckv",{{textContent:"11 ชม. 23 นาที"}},{t_result});')
            tw(f'tl.fromTo("#{sid}-delta",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2.4)"}},{t_result});')
            tw(f'tl.fromTo("#{sid}-ckv",{{color:"#ffffff"}},{{color:"#ffd400",duration:0.2}},{t_result});')
            tw(f'tl.fromTo("#{sid}-new",{{opacity:0}},{{opacity:1,duration:0.3}},{t_result});')
            tw(f'tl.to("#{sid}-old",{{opacity:0.25,duration:0.3}},{t_result});')
            tw(f'tl.fromTo("#flash",{{opacity:0.9}},{{opacity:0,duration:0.35,ease:"power2.out",immediateRender:false}},{t_result});')
        else:
            tw(f'tl.fromTo("#{sid}-goal",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{at("เวลาเปลี่ยน", from_start=True)});')
    elif s["kind"] == "hope":
        t_h1 = at("นาทีเดียว", from_start=True); t_h2 = at("เกินครึ่งชั่วโมง", from_start=True)
        els.append(f'<div id="{sid}" class="clip shot orbit" data-start="{st}" data-duration="{d}" data-track-index="1" style="z-index:{z}">'
                   '<div class="hp-t">เวลาที่ 1 รอบสั้นลง</div>'
                   f'<div class="hp-row" id="{sid}-r1"><div class="hp-l">นาซ่าหวัง</div><div class="hp-bar a" id="{sid}-b1"></div><div class="hp-v">~1 นาที (73 วิ)</div></div>'
                   f'<div class="hp-row" id="{sid}-r2"><div class="hp-l">ได้จริง</div><div class="hp-bar b" id="{sid}-b2"></div><div class="hp-v y">32 นาที</div></div>'
                   f'<img class="hp-img" id="{sid}-img" src="assets/hubble_tail.jpg" alt=""><div class="hp-cap">ภาพฮับเบิลหลังชน: เศษหินลากหางยาว</div></div>')
        tw(f'tl.fromTo("#{sid}-r1",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.3,ease:"power3.out"}},{st+0.05});')
        tw(f'tl.fromTo("#{sid}-b1",{{width:0}},{{width:30,duration:0.4,ease:"power2.out"}},{t_h1});')
        tw(f'tl.fromTo("#{sid}-r2",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.3,ease:"power3.out"}},{t_h2-0.6});')
        tw(f'tl.fromTo("#{sid}-b2",{{width:0}},{{width:780,duration:0.9,ease:"power3.out"}},{t_h2-0.3});')
        tw(f'tl.fromTo("#{sid}-img",{{scale:1.0,opacity:0.0}},{{scale:1.12,opacity:0.9,duration:{d},ease:"none"}},{st});')
    elif s["kind"] == "cta":
        els.append(f'<div id="{sid}" class="clip shot draco" data-start="{st}" data-duration="{d}" data-track-index="1" style="z-index:{z}">'
                   f'<img id="{sid}-img" class="dracoimg dim" src="assets/draco_full.jpg" alt="">'
                   f'<img id="{sid}-img2" class="dracoimg dim" src="assets/draco_last.jpg" alt="" style="opacity:0">'
                   f'<div class="vote"><div class="vbtn yes" id="{sid}-y">รอด</div><div class="vbtn no" id="{sid}-n">ไม่รอด</div></div></div>')
        tw(f'tl.fromTo("#{sid}-img",{{scale:1.0}},{{scale:1.15,duration:{d},ease:"none"}},{st});')
        tw(f'tl.set("#{sid}-img2",{{opacity:1}},{st+d/2:.2f});')
        tw(f'tl.fromTo("#{sid}-img2",{{scale:1.0}},{{scale:1.1,duration:{d/2:.2f},ease:"none",immediateRender:false}},{st+d/2:.2f});')
        tw(f'tl.fromTo("#{sid}-y",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.35,ease:"back.out(2)"}},{at("รอดหรือไม่รอด", from_start=True)});')
        tw(f'tl.fromTo("#{sid}-n",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.35,ease:"back.out(2)"}},{at("รอดหรือไม่รอด", from_start=True)+0.25});')
    if s.get("tag"):
        els.append(f'<div id="{sid}-tag" class="clip tag" data-start="{st}" data-duration="{d}" data-track-index="4" style="z-index:90">{html.escape(s["tag"])}</div>')
        tw(f'tl.fromTo("#{sid}-tag",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:0.3,ease:"power3.out"}},{st+0.1});')
    if s.get("q"):
        qd = round(min(d, 2.8), 3)
        els.append(f'<div id="{sid}-q" class="clip qcard" data-start="{st}" data-duration="{qd}" data-track-index="5" style="z-index:97"><span>{s["q"]}</span></div>')
        tw(f'tl.fromTo("#{sid}-q span",{{scale:0.6,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:-2,duration:0.3,ease:"back.out(2.2)"}},{st+0.05});')
        tw(f'tl.to("#{sid}-q span",{{scale:1.06,duration:0.5,yoyo:true,repeat:1,ease:"sine.inOut"}},{st+0.6});')

# HUD frame for draco shots (one per draco shot)
for s in shots:
    if s["kind"] == "draco" and s["id"] not in ("cta",):
        els.append(f'<div id="{s["id"]}-hud" class="clip hud{" notop" if s["id"] in ("hook","flight") else ""}{"" if s.get("last") else " nonum"}" data-start="{s["start"]}" data-duration="{s["dur"]}" data-track-index="6" style="z-index:96">'
                   '<div class="hud-top"><span class="rec">●</span> DART · กล้อง DRACO <span class="live">ภาพจริง</span></div>'
                   f'<div class="hud-bot"><div><small>ห่าง</small><b class="hud-dist">--</b><small>กม.</small></div><div><small>ก่อนชน</small><b class="hud-tm">--</b><small>วิ</small></div></div>'
                   '<svg class="br tl" viewBox="0 0 80 80"><path d="M2 78V2h76"/></svg><svg class="br tr" viewBox="0 0 80 80"><path d="M2 2h76v76"/></svg>'
                   '<svg class="br bl" viewBox="0 0 80 80"><path d="M2 2v76h76"/></svg><svg class="br brr" viewBox="0 0 80 80"><path d="M78 2v76H2"/></svg></div>')

# frame-0 title
hook = shots[0]
t0end = next(s for s in shots if s["id"] == "small")["start"]
els.append(f'<div id="title0" class="clip title0" data-start="0" data-duration="{t0end}" data-track-index="7" style="z-index:98">'
           '<div class="t0a">ถ้ามีหินยักษ์พุ่งมาชนโลก</div><div class="t0b">เราจะรอดไหม</div>'
           '<div class="t0c" id="t0c">นาซ่าลองให้แล้ว<br>โดยการเอายานพุ่งชนมันเลย</div></div>')
tw(f'tl.fromTo("#t0c",{{scale:1.0}},{{scale:1.08,duration:0.35,yoyo:true,repeat:1,ease:"sine.inOut"}},{at("นาซ่าลองให้", from_start=True)});')
tw(f'tl.to("#title0",{{opacity:0,y:-40,duration:0.2,ease:"power2.in"}},{round(t0end-0.2,3)});')

# captions
for i, c in enumerate(caps):
    els.append(f'<div id="cap{i}" class="clip cap" data-start="{c["t"]}" data-duration="{round(c["end"]-c["t"],3)}" data-track-index="8" style="z-index:99"><span>{c["html"]}</span></div>')
    tw(f'tl.fromTo("#cap{i} span",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.14,ease:"back.out(3)"}},{c["t"]});')

# flash on lost
tw(f'tl.fromTo("#flash",{{opacity:1}},{{opacity:0,duration:0.4,ease:"power2.out",immediateRender:false}},{t_lost});')
tw(f'tl.fromTo("#shake",{{x:-14,y:8}},{{x:0,y:0,duration:0.45,ease:"elastic.out(1,0.3)",immediateRender:false}},{t_lost});')

CSS = open(f"{P}/tools/style.css").read()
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
<div id="shake">
{chr(10).join(els)}
</div>
<div id="flash"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
const IMPACT = {IMPACT_CLIP_T}, KMS = {KMS};
function hudFix(id, km, s) {{
  const hud = document.getElementById(id + "-hud");
  hud.querySelector(".hud-dist").textContent = km; hud.querySelector(".hud-tm").textContent = s;
}}
function hudSeg(id, st, d, ms, rate) {{
  const o = {{ t: 0 }};
  tl.fromTo(o, {{ t: 0 }}, {{ t: d, duration: d, ease: "none", onUpdate: () => {{
    const mt = ms + rate * o.t, left = Math.max(0, IMPACT - mt);
    const hud = document.getElementById(id + "-hud");
    if (!hud) return;
    hud.querySelector(".hud-dist").textContent = (left * KMS).toLocaleString("en-US", {{ maximumFractionDigits: 0 }});
    hud.querySelector(".hud-tm").textContent = left.toFixed(1);
  }} }}, st);
}}
function lapClock(q, st, d) {{
  const o = {{ v: 0 }}, el = document.querySelector(q);
  tl.fromTo(o, {{ v: 0 }}, {{ v: 715, duration: d, ease: "power1.inOut", onUpdate: () => {{ const m = Math.round(o.v); el.textContent = Math.floor(m / 60) + " ชม. " + (m % 60) + " นาที"; }} }}, st);
}}
function countTo(q, a, b, st, d) {{
  const o = {{ v: a }}, el = document.querySelector(q);
  tl.fromTo(o, {{ v: a }}, {{ v: b, duration: d, ease: "power2.out", onUpdate: () => {{ el.textContent = Math.round(o.v).toLocaleString("en-US"); }} }}, st);
}}
function orbitMoon(q, st, d, rx, ry) {{
  const o = {{ a: 0 }}, el = document.querySelector(q);
  tl.fromTo(o, {{ a: 0 }}, {{ a: Math.PI * 2 * d / 3.2, duration: d, ease: "none", onUpdate: () => {{
    el.setAttribute("transform", `translate(${{rx * Math.cos(o.a) - rx}},${{ry * Math.sin(o.a)}})`);
  }} }}, st);
}}
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
os.makedirs(f"{P}/video", exist_ok=True)
open(f"{P}/video/index.html", "w").write(HTML)
print(f"dur {DUR}s vo {DUR_VO}s align {match_ratio:.3f}")
for s in shots: print(f'{s["id"]:9} {s["start"]:6.2f} +{s["dur"]:.2f} {s["kind"]}')
