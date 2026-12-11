#!/usr/bin/env python3
"""สร้าง video/index.html (HyperFrames 1080x1920) — สะพานมาม่า
look ใหม่: "ห้องทดลองพิมพ์เขียว" พื้นกรมท่าตาราง blueprint, เส้นบะหมี่สีเหลือง #ffcf3a, แรงเครียดไล่เหลือง->ส้ม->แดง,
ฟอนต์ Kanit 900, ซับขาวขอบดำคำเด่นเหลือง, การ์ดคำถามป้ายแดง
พระเอก = canvas ฟิสิกส์จำลอง (tools/sim.py -> video/assets/sim.json ฝังในหน้า) วาดจากเวลา timeline เท่านั้น
เวลาทุกช็อต/ซับผูกกับคำพูดผ่าน tools/align.py (จับคู่ตัวอักษรบทกับ scribe)
ใช้: python3 tools/build.py -> video/index.html + assets/audio/timeline.json
"""
import json, os, re, html
from align import at, norm, T, MATCH, DUR_VO, _cur

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAIL = 1.0
DUR = round(DUR_VO + TAIL, 2)
SIM = json.load(open(f"{P}/video/assets/sim.json"))
FPS = SIM["fps"]

def A(p):
    _cur[0] = 0
    return at(p)

# ---------------- canvas scenes (โหมดวาด) ----------------
t_bus_fail = A("พังเลย") - 0.05
BUS_START = round(t_bus_fail - SIM["scenes"]["buses"]["fail_frame"] / FPS, 3)
CAN = [  # (mode, start, end, params)
    ("hook",    0.0,            A("ที่แคนาดา") - 0.08, {}),
    ("contest", A("สะพานที่เคย") - 0.08, A("ถ้าใช้มาม่า") - 0.08, dict(t_w=A("หนักไม่ถึง"), t_load=A("แต่รับได้"), t_num=A("สี่ร้อย"))),
    ("sim",     15.60,          A("ถ้าขยาย") - 0.08, dict(scene="people", t0=15.60)),
    ("grow",    A("ถ้าขยาย") - 0.08, A("น้ำหนักจะ") - 0.08, {}),
    ("cube",    A("น้ำหนักจะ") - 0.08, A("แต่ความทน") - 0.08, {}),
    ("section", A("แต่ความทน") - 0.08, A("ต้องใช้มาม่าเกือบ") - 0.08, {}),
    ("big",     A("ต้องใช้มาม่าเกือบ") - 0.08, A("แล้วรถเก๋ง") - 0.08, dict(t_cap=A("รับได้ราว"))),
    ("sim",     A("คันละตัน") - 0.08, A("แล้วรถเมล์") - 0.08, dict(scene="cars", t0=A("คันละตัน") - 0.08, big=1)),
    ("sim",     BUS_START,      A("มาม่าเส้นหยิก") - 0.08, dict(scene="buses", t0=BUS_START, big=1, hud_end=A("ทั้งหมดนี้") - 0.05)),
    ("more",    A("ของจริงน่าจะ") - 0.08, A("เพื่อนๆ") - 0.08, {}),
    ("end",     A("เพื่อนๆ") - 0.08, DUR, {}),
]
# ---------------- DOM shots (ภาพจริง) ----------------
SHOTS = [
    dict(id="spag", kind="video", src="pixabay-20737.mp4", start=A("ที่แคนาดา") - 0.08, end=A("สะพานที่เคย") - 0.08, ms=0.5,
         label="แข่งสร้างสะพานจากเส้นพาสต้าแห้ง", sub="Okanagan College · แคนาดา", cred="วิดีโอ: padrinan / Pixabay"),
    dict(id="block", kind="photo", src="pixabay-6806423.jpg", start=A("ถ้าใช้มาม่า") - 0.08, end=15.60,
         label="สมมติ: เส้นมาม่าแข็งเท่าพาสต้า", cred="ภาพ: viarami / Pixabay"),
    dict(id="traffic", kind="video", src="pixabay-30001.mp4", start=A("แล้วรถเก๋ง") - 0.08, end=A("คันละตัน") - 0.08, ms=2.0,
         q="แล้วรถเก๋งล่ะ?", cred="วิดีโอ: Expatsiam / Pixabay"),
    dict(id="bus", kind="video", src="pixabay-3514.mp4", start=A("แล้วรถเมล์") - 0.08, end=BUS_START, ms=1.7,
         q="แล้วรถเมล์ล่ะ?", cred="วิดีโอ: josemdelaa / Pixabay"),
    dict(id="cmp", kind="compare", start=A("มาม่าเส้นหยิก") - 0.08, end=A("ของจริงน่าจะ") - 0.08,
         cred="ภาพ: ponce_photography, viarami / Pixabay"),
]
for s in SHOTS: s["start"] = round(max(0, s["start"]), 3); s["end"] = round(s["end"], 3); s["dur"] = round(s["end"] - s["start"], 3)

# ---------------- captions (ทุกคำพูด ยกเว้นประโยคแรกที่อยู่บนจอแล้ว) ----------------
CAPS = [  # (ข้อความที่ค้นในบท, ข้อความบนจอ)
    ("ลองเดาในใจ", "ลอง<b>เดา</b>ในใจก่อนนะ"),
    ("ที่แคนาดา", "ที่<b>แคนาดา</b>มีแข่ง"), ("สร้างสะพานจาก", "สร้างสะพานจาก"), ("เส้นพาสต้าแห้ง", "<b>เส้นพาสต้าแห้ง</b>"),
    ("สะพานที่เคยชนะ", "สะพานที่เคยชนะ"), ("หนักไม่ถึงกิโล", "หนัก<b>ไม่ถึงกิโล</b>"), ("แต่รับได้ตั้ง", "แต่รับได้ตั้ง"), ("สี่ร้อย", "<b>443</b> กิโล"),
    ("ถ้าใช้มาม่า", "ถ้าใช้มาม่า"), ("หนักเท่ากัน", "หนักเท่ากัน"), ("ก็แค่ประมาณ", "ก็แค่ประมาณ"), ("สิบแปดห่อ", "<b>18 ห่อ</b>"),
    ("รับคนได้ถึง", "รับคนได้ถึง"), ("เจ็ดคน", "<b>7 คน</b>"),
    ("แต่นี่แค่", "แต่นี่แค่"), ("สะพานจำลอง", "สะพาน<b>จำลอง</b>ตัวเล็กๆ"), ("ถ้าขยาย", "ถ้าขยายให้"), ("ใหญ่ขึ้นสิบเท่า", "ใหญ่ขึ้น <b>10 เท่า</b>ล่ะ?"),
    ("น้ำหนักจะ", "น้ำหนักจะเพิ่ม"), ("เป็นพันเท่า", "เป็น <b>1,000 เท่า</b>"), ("แต่ความทน", "แต่ความทน"), ("เพิ่มแค่ร้อย", "เพิ่มแค่ <b>100 เท่า</b>"),
    ("ต้องใช้มาม่าเกือบ", "ต้องใช้มาม่า"), ("เกือบสองหมื่น", "เกือบ <b>2 หมื่นห่อ</b>"), ("รับได้ราว", "รับได้ราว"), ("สี่สิบสามตัน", "<b>43 ตัน</b>"),
    ("แล้วรถเก๋ง", "แล้วรถเก๋งล่ะ?"), ("คันละตัน", "คันละตันนึง"), ("ขึ้นได้สี่สิบ", "ขึ้นได้ <b>40 กว่าคัน</b>"),
    ("แล้วรถเมล์", "แล้วรถเมล์"), ("คนเต็มคัน", "คนเต็มคันล่ะ?"), ("คันละราว", "คันละราว <b>18 ตัน</b>"), ("ขึ้นได้แค่", "ขึ้นได้แค่ <b>2 คัน</b>"),
    ("คันที่สาม", "คันที่ 3 ขึ้นไป"), ("พังเลย", "<b>พังเลย!</b>"),
    ("ทั้งหมดนี้", "ทั้งหมดนี้<b>คำนวณ</b>เอานะ"), ("ไม่ได้ทดลอง", "ไม่ได้ทดลองจริง"),
    ("มาม่าเส้นหยิก", "มาม่าเส้น<b>หยิก</b>"), ("แล้วก็ทอด", "แล้วก็<b>ทอด</b>มา"),
    ("ของจริงน่าจะ", "ของจริงน่าจะ"), ("ต้องใช้มากกว่า", "ต้องใช้<b>มากกว่านี้</b>อีก"),
    ("เพื่อนๆ", "เพื่อนๆ เดาไว้"), ("กี่ห่อ", "<b>กี่ห่อ?</b>"), ("พิมพ์มาเลย", "พิมพ์มาเลย"),
]
caps = []
_cur[0] = len(norm("ถ้าเอามาม่ามาต่อเป็นสะพานต้องใช้กี่ห่อถึงจะรับคนได้"))
for key, disp in CAPS:
    plain = re.sub(r"<[^>]+>", "", disp)
    vis = len(re.sub(r"[ัิ-ฺ็-๎\s]", "", plain))
    assert vis <= 16, f"caption too long: {plain} ({vis})"
    caps.append(dict(t=round(max(0, at(key) - 0.05), 3), html=disp))
for i, c in enumerate(caps):
    nxt = caps[i + 1]["t"] if i + 1 < len(caps) else DUR_VO + 0.3
    c["end"] = round(min(nxt, c["t"] + 2.2), 3)
    assert c["end"] - c["t"] >= 0.25, c

# ---------------- labels/คำถามบนจอ (ทับ canvas) ----------------
LABELS = [  # (id, start, end, html, cls)
    ("lb_guess", A("ลองเดา") - 0.05, A("ที่แคนาดา") - 0.08, "เดาก่อน! <span>? ห่อ</span>", "pill"),
    ("lb_win", A("สะพานที่เคย"), A("ถ้าใช้มาม่า") - 0.08, "สะพานเส้นพาสต้าที่ชนะ (2009)", "tag"),
    ("lb_ppl", 15.60, A("แต่นี่แค่") - 0.08, "คนไทยเฉลี่ย ~59 กก./คน", "tag"),
    ("lb_model", A("แต่นี่แค่"), A("ถ้าขยาย") - 0.08, "แค่สะพาน<b>จำลอง</b>", "tag"),
    ("lb_big", A("ต้องใช้มาม่าเกือบ"), A("แล้วรถเก๋ง") - 0.08, "สะพานใหญ่ขึ้น 10 เท่า", "tag"),
    ("lb_car", A("คันละตัน"), A("แล้วรถเมล์") - 0.08, "รถเก๋ง ~1 ตัน/คัน", "tag"),
    ("lb_bus", BUS_START, A("ทั้งหมดนี้") - 0.08, "รถเมล์คนเต็มคัน ~18 ตัน/คัน", "tag"),
    ("lb_calc", A("ทั้งหมดนี้") - 0.05, A("มาม่าเส้นหยิก") - 0.08, "ค่าประมาณจากการคำนวณ<br><small>ไม่ได้ทดลองจริง</small>", "stamp"),
]
SIMTAG = [(c[1], c[2]) for c in CAN if c[0] in ("sim", "hook", "big", "grow", "end", "more")]

TL = dict(dur=DUR, dur_vo=DUR_VO, can=CAN, shots=SHOTS, caps=caps, bus_start=BUS_START, t_bus_fail=t_bus_fail)
json.dump(TL, open(f"{P}/assets/audio/timeline.json", "w"), ensure_ascii=False, indent=1)

# ---------------- HTML ----------------
css = open(f"{P}/tools/style.css", encoding="utf-8").read()
js = open(f"{P}/tools/draw.js", encoding="utf-8").read()
h = []
h.append(f'''<!doctype html>
<html lang="th"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<style>{css}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<canvas id="cv" width="1080" height="1920"></canvas>
<div id="tag-sim" class="simtag">ภาพจำลอง</div>
''')
# ภาพจริงเป็นพื้นหลังใต้ canvas (canvas โปร่งในฉากเหล่านี้)
for ci, c in enumerate(CAN):
    if c[0] in ("hook", "sim", "big", "end"):
        st, du = round(c[1], 3), round(c[2] - c[1], 3)
        h.append(f'<video id="bk-{ci}" class="clip bkfull" src="assets/pixabay-44661.mp4" data-start="{st}" data-duration="{du}" data-media-start="{[0.5, 3.0, 6.0, 1.5][ci % 4]}" data-track-index="0" muted playsinline style="z-index:0"></video>')
for c in CAN:
    if c[0] in ("contest", "grow", "section"):
        st, du = round(c[1], 3), round(c[2] - c[1], 3)
        if c[0] == "grow":
            h.append(f'<video id="bk-{c[0]}" class="clip bkfull" src="assets/pixabay-44661.mp4" data-start="{st}" data-duration="{du}" data-media-start="1.0" data-track-index="0" muted playsinline style="z-index:0"></video>')
        elif c[0] == "section":
            h.append(f'<video id="bk-{c[0]}" class="clip bkfull" src="assets/pixabay-20737.mp4" data-start="{st}" data-duration="{du}" data-media-start="4.0" data-track-index="0" muted playsinline style="z-index:0"></video>')
        else:
            h.append(f'<div id="bk-{c[0]}" class="clip bkfull" data-start="{st}" data-duration="{du}" data-track-index="0" style="z-index:0"><img id="bk-img" src="assets/pixabay-1463918.jpg" alt=""></div>')
z = 20
for s in SHOTS:
    z += 1
    if s["kind"] == "video":
        h.append(f'<div id="{s["id"]}-bg" class="clip shotbg" data-start="{s["start"]}" data-duration="{s["dur"]}" data-track-index="1" style="z-index:{z}"></div>')
        h.append(f'<video id="{s["id"]}-v" class="clip card" src="assets/{s["src"]}" data-start="{s["start"]}" data-duration="{s["dur"]}" data-media-start="{s["ms"]}" data-track-index="2" muted playsinline style="z-index:{z}"></video>')
        h.append(f'<div id="{s["id"]}-o" class="clip shotov" data-start="{s["start"]}" data-duration="{s["dur"]}" data-track-index="3" style="z-index:{z}">'
                 + (f'<div class="slabel" id="{s["id"]}-lab">{s["label"]}<small>{s.get("sub","")}</small></div>' if s.get("label") else "")
                 + (f'<div class="qcard" id="{s["id"]}-q"><span>{s["q"]}</span></div>' if s.get("q") else "")
                 + f'<div class="credit">{s["cred"]}</div></div>')
    elif s["kind"] == "photo":
        h.append(f'<div id="{s["id"]}" class="clip shotbg" data-start="{s["start"]}" data-duration="{s["dur"]}" data-track-index="1" style="z-index:{z}">'
                 f'<div class="pcard" id="{s["id"]}-c"><img src="assets/{s["src"]}" id="{s["id"]}-img" alt=""></div>'
                 f'<div class="slabel low" id="{s["id"]}-lab">{s["label"]}</div>'
                 f'<div class="packs" id="packs">' + "".join(f'<i id="pk{k}"></i>' for k in range(18)) + '</div>'
                 f'<div class="bignum" id="n18">≈ 18 ห่อ</div>'
                 f'<div class="credit">{s["cred"]}</div></div>')
    elif s["kind"] == "compare":
        h.append(f'<div id="{s["id"]}" class="clip shotbg" data-start="{s["start"]}" data-duration="{s["dur"]}" data-track-index="1" style="z-index:{z}">'
                 f'<div class="half l" id="cmpL"><img src="assets/pixabay-1463918.jpg" alt=""><b>พาสต้า: ตรง แข็ง</b></div>'
                 f'<div class="half r" id="cmpR"><img src="assets/pixabay-6806153.jpg" alt=""><b>มาม่า: หยิก + ทอด</b></div>'
                 f'<div class="credit">{s["cred"]}</div></div>')
for lid, a, b, txt, cls in LABELS:
    h.append(f'<div id="{lid}" class="clip lab {cls}" data-start="{round(a,3)}" data-duration="{round(b-a,3)}" data-track-index="4" style="z-index:80"><div class="in" id="{lid}-in">{txt}</div></div>')
# frame-0 title (ประโยคแรก)
t_title_end = A("ลองเดา") - 0.05
h.append(f'<div id="title0" class="clip" data-start="0" data-duration="{round(t_title_end,3)}" data-track-index="5" style="z-index:90">'
         '<div class="t0"><span class="a" id="t0a">เอา<em>มาม่า</em>มาต่อเป็นสะพาน</span><br><span class="b" id="t0b">ต้องใช้<em>กี่ห่อ</em> ถึงรับคนได้?</span></div></div>')
h.append(f'<div id="caps" data-track-kind="captions">')
for i, c in enumerate(caps):
    h.append(f'<div id="cap{i}" class="clip cap" data-start="{c["t"]}" data-duration="{round(c["end"]-c["t"],3)}" data-track-index="6" style="z-index:95"><span>{c["html"]}</span></div>')
h.append('</div>')
h.append(f'<audio id="vo" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-track-index="9"></audio>')
h.append('</div>')
h.append('<script>')
h.append(f'const SIM = {json.dumps(SIM, separators=(",", ":"))};')
h.append(f'const TLD = {json.dumps(dict(can=CAN, simtag=SIMTAG, dur=DUR), ensure_ascii=False, separators=(",", ":"))};')
h.append(js)
h.append('const tl = gsap.timeline({ paused: true });')
h.append(f'const drv = {{t:0}}; tl.to(drv, {{t:{DUR}, duration:{DUR}, ease:"none", onUpdate:()=>render(drv.t)}}, 0);')
# DOM tweens
for s in SHOTS:
    st = s["start"]
    if s["kind"] == "video":
        h.append(f'tl.fromTo("#{s["id"]}-v",{{scale:1.0}},{{scale:1.08,duration:{s["dur"]},ease:"none"}},{st});')
        if s.get("label"): h.append(f'tl.fromTo("#{s["id"]}-lab",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:0.25,ease:"back.out(2)"}},{st+0.05});')
        if s.get("q"): h.append(f'tl.fromTo("#{s["id"]}-q span",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.28,ease:"back.out(2.4)"}},{st+0.02});')
    elif s["kind"] == "photo":
        h.append(f'tl.fromTo("#{s["id"]}-img",{{scale:1.0}},{{scale:1.15,duration:{s["dur"]},ease:"none"}},{st});')
        h.append(f'tl.fromTo("#{s["id"]}-lab",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.25,ease:"back.out(2)"}},{st+0.15});')
        t18 = A("สิบแปดห่อ") - 0.6
        for k in range(18):
            h.append(f'tl.fromTo("#pk{k}",{{scale:0,rotation:-30}},{{scale:1,rotation:0,duration:0.18,ease:"back.out(3)"}},{round(t18 + k*0.035,3)});')
        h.append(f'tl.fromTo("#n18",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.6)"}},{round(A("สิบแปดห่อ")-0.02,3)});')
    elif s["kind"] == "compare":
        h.append(f'tl.fromTo("#cmpL",{{x:-600}},{{x:0,duration:0.35,ease:"power3.out"}},{st});')
        h.append(f'tl.fromTo("#cmpR",{{x:600}},{{x:0,duration:0.35,ease:"power3.out"}},{st+0.12});')
        h.append(f'tl.fromTo("#cmpR img",{{scale:1.0}},{{scale:1.25,duration:{s["dur"]},ease:"none"}},{st});')
        h.append(f'tl.fromTo("#cmpL img",{{scale:1.15}},{{scale:1.0,duration:{s["dur"]},ease:"none"}},{st});')
for lid, a, b, txt, cls in LABELS:
    ease = "back.out(3)" if cls == "stamp" else "back.out(2)"
    fr = "{scale:2.2,opacity:0,rotation:-8}" if cls == "stamp" else "{y:-30,opacity:0}"
    to = "{scale:1,opacity:1,rotation:-4" if cls == "stamp" else "{y:0,opacity:1"
    h.append(f'tl.fromTo("#{lid}-in",{fr},{to},duration:0.3,ease:"{ease}"}},{round(a,3)});')
h.append(f'tl.fromTo("#bk-img",{{scale:1.05}},{{scale:1.2,duration:5,ease:"none"}},{round(CAN[1][1],3)});')
h.append('tl.fromTo("#t0a",{scale:1},{scale:1.04,duration:1.6,ease:"sine.inOut",yoyo:true,repeat:1},0.2);')
h.append(f'tl.fromTo("#t0b em",{{color:"#ffcf3a"}},{{color:"#ff4d3a",duration:0.25,yoyo:true,repeat:3}},{round(A("กี่ห่อ")-0.1,3)});')
for i, c in enumerate(caps):
    h.append(f'tl.fromTo("#cap{i} span",{{y:22,opacity:0,scale:0.92}},{{y:0,opacity:1,scale:1,duration:0.14,ease:"power3.out"}},{c["t"]});')
h.append('''render(0);
window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
window.__hf.buildReady.fonts = Promise.all([document.fonts.load('900 60px Kanit'), document.fonts.load('700 40px Kanit')]).then(()=>render(drv.t));
document.addEventListener('hf-seek', e => { try { render(e.detail.time); } catch (_) {} });
window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;''')
h.append('</script></body></html>')
open(f"{P}/video/index.html", "w", encoding="utf-8").write("\n".join(h))
print("match", round(MATCH, 3), "dur", DUR, "bus_start", BUS_START, "caps", len(caps), "shots", len(SHOTS))
for c in CAN: print(f"  {c[0]:8s} {c[1]:6.2f}-{c[2]:6.2f}")
