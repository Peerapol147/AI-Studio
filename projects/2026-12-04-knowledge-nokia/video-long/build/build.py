#!/usr/bin/env python3
"""สร้าง video-long/index.html (HyperFrames, doc-kit v2) + renders/nokia-long-th.srt จากเวลาเสียงจริง
python3 video-long/build/build.py
- เวลาทุกช็อต/ป้าย/ซับ อ้างคำใน long/lines.json ผ่าน timing.py (words-long.json) — ไม่ตั้งเวลาเอง
- PRE = ช่วงริงโทนก่อนเสียงพากย์ (เสียงพากย์ทั้งก้อนเลื่อนไป PRE วิ ไม่ตัด/ไม่ retime ภายใน)
"""
import html, json, math, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import timing as T

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.dirname(HERE)
PROJ = os.path.dirname(VID)
PRE = 3.4            # ริงโทน 3.0 วิ + หายใจ 0.4
VO_DUR = 409.548
TAIL = 4.0           # การ์ดท้ายหลังเสียงจบ
DUR = round(PRE + VO_DUR + TAIL, 3)
META = json.load(open(os.path.join(HERE, "stills-meta.json")))
E = html.escape

def A(lid, word, nth=1, lead=0.12):
    return round(T.at(lid, word, nth) - lead, 3)

def G(lid):
    """จุดตัดก่อนบรรทัด = กลางช่องหยุดก่อนบรรทัด"""
    i = T.ORDER.index(lid); s = T.TIMES[lid][0]
    if i == 0: return s
    return round((T.TIMES[T.ORDER[i - 1]][1] + s) / 2, 3)

def S(lid): return T.TIMES[lid][0]
def EN(lid): return T.TIMES[lid][1]

# ------------------------------------------------------------------ components
JS = []          # บรรทัด JS ของ timeline
GID = [0]
def gid(p="g"):
    GID[0] += 1; return f"{p}{GID[0]}"

def ts(t): return f"{t + PRE:.3f}"   # เวลาเสียง -> เวลาไทม์ไลน์

def fade_in(sel, t, g, d=0.5, blur=True):
    if blur:
        JS.append(f'tl.fromTo("{sel}",{{opacity:0,filter:"blur(6px)"}},{{opacity:1,filter:"blur(0px)",duration:{d},ease:"power2.out",data:{{group:"{g}"}}}},{ts(t)});')
    else:
        JS.append(f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:{d},ease:"power2.out",data:{{group:"{g}"}}}},{ts(t)});')

def fade_out(sel, t, g, d=0.3):
    JS.append(f'DK.out(tl,"{sel}",{ts(t)},{d},"{g}");')

def tag(t, hold, kicker, title, pos="tl", size=52, dark=False):
    """ป้ายสารคดีมุมบน (ปี/สถานที่/ชื่อรุ่น) — opacity+เบลอ ไม่เลื่อน"""
    i = gid("tag")
    css = {"tl": "left:150px;top:118px;", "tr": "right:150px;top:118px;text-align:right;",
           "bl": "left:150px;bottom:250px;"}[pos]
    h = f'<div class="tag{" dark" if dark else ""}" id="{i}" style="{css}">' + (f'<div class="tag-k">{E(kicker)}</div>' if kicker else "") + \
        f'<div class="tag-t" style="font-size:{size}px">{E(title)}</div></div>'
    fade_in("#" + i, t, i)
    if hold: fade_out("#" + i, t + hold, i)
    return h

def lower_third(t, hold, kicker, name):
    i = gid("lt")
    h = f'<div class="shade"></div><div class="lt" id="{i}"><div class="lt-kicker">{E(kicker)}</div><div class="lt-name">{E(name)}</div><div class="lt-base"></div></div>'
    JS.append(f'DK.lowerThird(tl,"#{i}",{ts(t)},{hold},"{i}");')
    return h

def stat(t, frm, to, fmt, unit, cap, side="right", top=300, out=None, pre="", num_size=200, light=False):
    """ตัวเลขใหญ่ + หน่วย + คำอธิบาย ขึ้นพร้อมกัน (DK.countUp box)"""
    i = gid("st")
    pos = "right:150px;text-align:right;" if side == "right" else "left:150px;"
    fmtjs = {"int": 'v=>Math.round(v).toLocaleString("en-US")', "f1": "v=>v.toFixed(1)", "f2": "v=>v.toFixed(2)"}[fmt]
    shown = (f"{to:,.0f}" if fmt == "int" else f"{to:.1f}" if fmt == "f1" else f"{to:.2f}")
    h = (f'<div class="stat{" light" if light else ""}" id="{i}" style="{pos}top:{top}px">'
         f'<div class="numrow">{E(pre)}<span class="num" id="{i}n" style="font-size:{num_size}px">{shown}</span><span class="unit">{E(unit)}</span></div>'
         f'<div class="cap">{cap}</div></div>')
    JS.append(f'DK.countUp(tl,"#{i}n",{ts(t)},1.4,{frm},{to},{fmtjs},"{i}","#{i}");')
    if out: fade_out("#" + i, out, i)
    return h

def chapter_overlay(t, n, title, hold=3.0, pos="tl"):
    i = gid("ch")
    st = ' style="top:auto;bottom:250px"' if pos == "bl" else ""
    sh = ' style="top:auto;bottom:120px"' if pos == "bl" else ""
    h = (f'<div class="chshade"{sh}></div><div class="chap" id="{i}"{st}><div class="ch-k">บทที่ {n}</div><div class="ch-t">{E(title)}</div></div>')
    JS.append(f'DK.chapter(tl,"#{i}",{ts(t)},{hold});')
    return h

# ---- จอ 3310 วาดเอง (motif สายเรียกเข้า) ----
PIX_PHONE = ["..XXXX......", ".XXXXXX.....", ".XXX........", ".XX.........", ".XX.........", ".XX.........",
             ".XXX........", ".XXXXX..XX..", "..XXXXXXXXX.", "....XXXXXX.."]
PIX_ENV = ["XXXXXXXXXXXX", "XX......X.XX", "X.X....X..XX", "X..X..X...XX", "X...XX....XX", "X.........XX", "XXXXXXXXXXXX"]
PIX_PHONE = ["....XXXXXXXX....", "..XXXXXXXXXXXX..", ".XXXX......XXXX.", ".XXX........XXX.", "..X..........X..",
             ".....XX..XX.....", "....XXXXXXXX....", "...XXXXXXXXXX...", "...XXXXXXXXXX..."]

def pixsvg(rows, px, cls="", ink="#1d2a12"):
    w = len(rows[0]); hgt = len(rows)
    rects = "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y, r in enumerate(rows) for x, c in enumerate(r) if c == "X")
    return f'<svg class="{cls}" width="{w*px}" height="{hgt*px}" viewBox="0 0 {w} {hgt}" shape-rendering="crispEdges" fill="{ink}">{rects}</svg>'

def lcd(states, scale=1.0, softkey=None, extra=""):
    """states = [(id, html)] ซ้อนกันในจอ — สลับด้วย opacity
    หน้าตาเดียวกันทุกครั้ง: กรอบเครื่องเทาเข้ม จอเขียวโมโนโครม ขีดสัญญาณซ้าย/แบตขวาแบบ 3310"""
    bars_l = "".join(f'<div class="bar" style="height:{14+i*12}px"></div>' for i in range(5))
    bars_r = "".join(f'<div class="bar" style="height:{14+(4-i)*12}px"></div>' for i in range(5))
    body = "".join(f'<div class="lcd-st" id="{sid}" style="opacity:{1 if k==0 else 0}">{h}</div>' for k, (sid, h) in enumerate(states))
    sk = f'<div class="lcd-sk" id="{softkey[0]}">{E(softkey[1])}</div>' if softkey else ""
    return (f'<div class="lcd-wrap" style="transform:translate(-50%,-50%) scale({scale})"><div class="lcd-brand">NOKIA</div>'
            f'<div class="lcd-scr"><div class="lcd-bars l">{bars_l}</div><div class="lcd-bars r">{bars_r}</div>'
            f'{body}{sk}{extra}</div></div>')

def lcd_call(line1, big, icon="phone"):
    ic = pixsvg(PIX_PHONE if icon == "phone" else PIX_ENV, 16, "lcd-ic")
    return f'<div class="lcd-row">{ic}<div><div class="lcd-l1">{E(line1)}</div><div class="lcd-big">{E(big)}</div></div></div>'

def blink(sel, t0, t1, g, period=0.6):
    t = t0
    while t + period <= t1:
        JS.append(f'tl.to("{sel}",{{opacity:0.15,duration:{period/2:.2f},ease:"sine.inOut",data:{{group:"{g}"}}}},{ts(t)}).to("{sel}",{{opacity:1,duration:{period/2:.2f},ease:"sine.inOut",data:{{group:"{g}"}}}},{ts(t+period/2)});')
        t += period

def swap(sel_out, sel_in, t, g, d=0.25):
    JS.append(f'tl.to("{sel_out}",{{opacity:0,duration:{d},ease:"power2.in",data:{{group:"{g}"}}}},{ts(t)}).to("{sel_in}",{{opacity:1,duration:{d},ease:"power2.out",data:{{group:"{g}"}}}},{ts(t+d)});')

# ------------------------------------------------------------------ charts (ตัวเลขจาก research.md เท่านั้น)
SHARE = [(2006, 34.8), (2007, 37.8), (2008, 38.6), (2009, 36.4), (2010, 28.9), (2011, 23.8), (2012, 19.1)]  # F08
CX0, CX1, CY0, CY1 = 340, 1400, 820, 300   # พื้นที่กราฟ (y: 0% ที่ CY0, 45% ที่ CY1)
def cx(y): return CX0 + (y - 2006) / 6 * (CX1 - CX0)
def cy(v): return CY0 - v / 45 * (CY0 - CY1)

def share_chart(stage, t0, marks):
    """กราฟเส้นต่อเนื่องเส้นเดียว 2006-2012 เผยทีละช่วงตามบท: stage 1 = 2006-07, 2 = ถึง 2008, 3 = ถึง 2012
    marks = {ชื่อ: เวลา} ใช้กำหนดจังหวะเผย"""
    i = gid("sc")
    seg = {1: (0, 1), 2: (1, 2), 3: (2, 6)}
    a, b = seg[stage]
    pts_old = SHARE[: a + 1]; pts_new = SHARE[a: b + 1]
    def pth(ps): return "M" + " L".join(f"{cx(y):.1f},{cy(v):.1f}" for y, v in ps)
    def plen(ps): return sum(math.hypot(cx(ps[k+1][0]) - cx(ps[k][0]), cy(ps[k+1][1]) - cy(ps[k][1])) for k in range(len(ps) - 1))
    grid = "".join(f'<line x1="{CX0-20}" x2="{CX1+40}" y1="{cy(v):.1f}" y2="{cy(v):.1f}" class="gl"/><text x="{CX0-60}" y="{cy(v)+10:.1f}" class="ax" text-anchor="end">{v}%</text>' for v in (0, 10, 20, 30, 40))
    yrs = "".join(f'<text x="{cx(y):.1f}" y="{CY0+56}" class="ax" text-anchor="middle">{y}</text>' for y, _ in SHARE)
    old = f'<path d="{pth(pts_old)}" class="ln"/>' if len(pts_old) > 1 else ""
    L = plen(pts_new)
    new = f'<path id="{i}p" d="{pth(pts_new)}" class="ln" style="stroke-dasharray:{L:.1f};stroke-dashoffset:{L:.1f}"/>'
    dots = ""; lab_js = []
    for k, (y, v) in enumerate(SHARE[: b + 1]):
        did = f"{i}d{k}"
        lab = f"{v}%"
        dy = 50 if y == 2012 else -26
        dots += f'<g id="{did}"><circle cx="{cx(y):.1f}" cy="{cy(v):.1f}" r="11" class="dt"/><text x="{cx(y):.1f}" y="{cy(v)+dy:.1f}" class="vl" text-anchor="middle">{lab}</text></g>'
        if k > a or (stage == 1 and k == 0):
            lab_js.append((did, k))
    extra = ""
    svg_h = (f'<svg class="chart" width="1920" height="1080" viewBox="0 0 1920 1080">{grid}{yrs}{old}{new}{dots}{extra}</svg>')
    title = '<div class="ch-title">ส่วนแบ่งตลาดมือถือทั่วโลกของ Nokia</div><div class="ch-src">ยอดขายถึงผู้ใช้ รายปี · ที่มา: Gartner</div>'
    # จังหวะ: เส้นวาดตามคำ
    g = i
    td, tdur = marks["draw"]
    JS.append(f'tl.to("#{i}p",{{strokeDashoffset:0,duration:{tdur},ease:"power2.inOut",data:{{group:"{g}"}}}},{ts(td)});')
    # จุดเก่าแสดงตั้งแต่ต้น จุดใหม่ขึ้นตามเส้น
    n_new = len(lab_js)
    for j, (did, k) in enumerate(lab_js):
        tt = td + (tdur * (j + (0 if stage == 1 else 1)) / max(1, (n_new if stage > 1 else n_new - 1))) if n_new > 1 or stage > 1 else td
        JS.append(f'tl.fromTo("#{did}",{{opacity:0}},{{opacity:1,duration:0.35,ease:"power2.out",data:{{group:"{g}"}}}},{ts(min(tt, td + tdur))});')
    return i, title + svg_h

def bars(items, maxv, t0, gap, title, src, unit="%", note=None, w=1100, left=410, top=330, bar_h=96, colors=None):
    """แท่งแนวนอน (ไม่มีกล่อง UI) — แท่งยืด scaleX จาก 0, ตัวเลขขึ้นพร้อมแท่ง"""
    i = gid("br")
    rows = ""
    for k, (lab, v, txt) in enumerate(items):
        col = (colors[k] if colors else "var(--blue)")
        rows += (f'<div class="brow" style="top:{top + k*(bar_h+44)}px;left:{left}px">'
                 f'<div class="blab">{E(lab)}</div>'
                 f'<div class="bbar" id="{i}b{k}" style="width:{v/maxv*w:.1f}px;height:{bar_h}px;background:{col}"></div>'
                 f'<div class="bval" id="{i}v{k}" style="left:{v/maxv*w + 24:.1f}px">{E(txt)}</div></div>')
        tt = t0 + k * gap
        JS.append(f'tl.fromTo("#{i}b{k}",{{scaleX:0}},{{scaleX:1,duration:0.8,ease:"power2.inOut",data:{{group:"{i}"}}}},{ts(tt)});')
        JS.append(f'tl.fromTo("#{i}v{k}",{{opacity:0}},{{opacity:1,duration:0.35,ease:"power2.out",data:{{group:"{i}"}}}},{ts(tt+0.6)});')
    head = f'<div class="ch-title">{E(title)}</div><div class="ch-src">{E(src)}</div>'
    return i, head + rows + (note or "")

# ------------------------------------------------------------------ shots
SH = []
def shot(t, **k):
    k["t"] = round(t, 3); SH.append(k); return k

def img(t, im, fit="cover", pos="50% 50%", zoom=1.0, origin="50% 50%", dim=0.0, cam=None, ov=None, trans="cut", hold=False, bg=None, chapter=None):
    return shot(t, kind="img", im=im, fit=fit, pos=pos, zoom=zoom, origin=origin, dim=dim, cam=cam, ov=ov or [], trans=trans, hold=hold, bg=bg, chapter=chapter)

def raw(t, html_, trans="cut", ground="dark", cam=None, ov=None, hold=True, chapter=None):
    return shot(t, kind="raw", html=html_, trans=trans, ground=ground, cam=cam, ov=ov or [], hold=hold, chapter=chapter)

CHAP = {2: (G("s2-01"), "จากโรงงานกระดาษ สู่มือถือเบอร์ 1"), 3: (G("s3-01"), "สายเรียกเข้าสายที่ 1: iPhone"),
        4: (G("s4-01"), 'สายที่ 2 และจดหมาย "แท่นที่ไฟไหม้"'), 5: (G("s5-01"), "ขายให้ Microsoft"),
        6: (G("s6-01"), "สายสุดท้าย: Nokia วันนี้")}
def chap_t(n): return CHAP[n][0] + 0.45   # ภาพบทใหม่เริ่มกลาง dip

def build_shots():
    # ===== บท 1 =====
    # 0: ริงโทนก่อนเสียงพากย์ — จอ 3310 วาดเอง "สายเรียกเข้า" กระพริบ แล้วกลายเป็น "สายที่ไม่ได้รับ 1"
    st = [("lcdA1", lcd_call("สายเรียกเข้า", "Nokia")), ("lcdA2", lcd_call("สายที่ไม่ได้รับ", "1"))]
    s = raw(-PRE, lcd(st), ground="dark", hold=True)
    blink("#lcdA1 .lcd-ic", -PRE + 0.1, -0.5, "lcd0")
    swap("#lcdA1", "#lcdA2", -0.4, "lcd0")
    img(A("s1-01", "เสียงนี้", lead=0.9), "img03.jpg", pos="50% 16%", zoom=1.18, origin="50% 10%", cam=(1.0, 1.03, 0, 0))
    # s1-02 3210 + 1,800 ล้านครั้ง/วัน
    img(G("s1-02"), "img11.jpg", fit="contain", pos="18% 50%", cam=(1.0, 1.025, 0, 0),
        ov=[stat(A("s1-02", "1,800", lead=0.3), 0, 1800, "int", "ล้านครั้ง/วัน", "เสียงริงโทน Nokia ทั่วโลก<br>(ประเมินปี 2009)", side="right", top=330, out=EN("s1-02") + 0.05, num_size=190, light=True)])
    # s1-03 10 เครื่อง ไฮไลต์ 4
    ph = "".join(f'<div class="ph" id="ph{k}">{SMART}</div>' for k in range(10))
    h = (f'<div class="ten">{ph}</div><div class="ten-cap" id="tencap"><span class="hl">4 ใน 10</span> เครื่องที่ขายได้ทั่วโลก เป็นของ Nokia</div>'
         f'<div class="ten-src" id="tensrc">ไตรมาส 4 ปี 2007 · ราว 40% · ที่มา: Gartner</div>')
    s = img(G("s1-03"), "img06.jpg", dim=0.8, cam=None, hold=True, ov=[h])
    JS.append(f'tl.fromTo(".ph",{{opacity:0}},{{opacity:1,duration:0.5,ease:"power2.out",data:{{group:"ten"}}}},{ts(A("s1-03","มือถือ"))});')
    t4 = A("s1-03", "4 เครื่อง", lead=0.05)
    for k in range(4):
        JS.append(f'tl.to("#ph{k}",{{color:"#4d8df6",duration:0.3,ease:"power2.out",data:{{group:"ten"}}}},{ts(t4 + k*0.18)});')
    fade_in("#tencap", A("s1-03", "10 เครื่อง"), "tencap", blur=False)
    fade_in("#tensrc", A("s1-03", "เป็นของ"), "tencap2", blur=False)
    # s1-04 Nokia HQ -> Microsoft
    img(G("s1-04"), "img53.jpg", cam=(1.04, 1.0, 0, 0), ov=[tag(A("s1-04", "6 ปี"), 2.6, "", "Nokia · สำนักงานใหญ่ ฟินแลนด์", size=44)])
    img(A("s1-04", "Microsoft", lead=0.25), "img64.jpg", cam=None, hold=True)
    # s1-05 Nokia วันนี้
    img(G("s1-05"), "img71.jpg", cam=(1.0, 1.04, 0, 0), ov=[tag(A("s1-05", "วันนี้"), EN("s1-05") - A("s1-05", "วันนี้"), "วันนี้", "Nokia ยังอยู่ — ทำอุปกรณ์เครือข่าย", size=48)])
    # s1-06 HQ + ชื่อเรื่อง
    tt = '<div class="bigtitle" id="bt"><div class="bt-n">NOKIA</div><div class="bt-y">1865 — 2026</div></div>'
    img(G("s1-06"), "img52.jpg", dim=0.45, cam=(1.04, 1.0, 0, 0), ov=[tt])
    fade_in("#bt", S("s1-06") + 0.1, "bt", d=0.5)
    fade_out("#bt", EN("s1-06") + 0.05, "bt")

    # ===== บท 2 =====
    t = chap_t(2)
    img(t, "img56.jpg", fit="contain", bg="#f3f1ec", trans="dip", chapter=2, cam=(1.0, 1.03, 0, 0),
        ov=[chapter_overlay(t + 0.35, 2, CHAP[2][1], 2.9), tag(A("s2-01", "Nokia"), EN("s2-01") - A("s2-01", "Nokia"), "1865 · ฟินแลนด์", "โรงงานเยื่อกระดาษ Nokia (ภาพปี 1894)", pos="bl", size=40, dark=True)])
    img(G("s2-02"), "img55.jpg", cam=(1.0, 1.035, -30, 0), ov=[tag(A("s2-02", "เมือง"), 2.4, "", "แก่ง Nokianvirta · เมือง Nokia", size=44)])
    img(A("s2-02", "ที่โรงงาน"), "img57.jpg", cam=None, hold=True)
    img(G("s2-03"), "img59.jpg", dim=0.15, cam=(1.0, 1.04, 0, 0), ov=[tag(A("s2-03", "1967", lead=0.0), 3.2, "1967", "ควบรวม: โรงงานยาง + โรงงานสายเคเบิล", size=44)])
    # ไอคอน ยางรถ / รองเท้าบูต / ทีวี ตามคำ
    icons = (f'<div class="icrow"><div class="icb" id="ic1">{ICON_TIRE}<div class="icl">ยางรถยนต์</div></div>'
             f'<div class="icb" id="ic2">{ICON_BOOT}<div class="icl">รองเท้าบูตยาง</div></div>'
             f'<div class="icb" id="ic3">{ICON_TV}<div class="icl">ทีวี</div></div></div><div class="ic-t">หลังควบรวม 1967 — ทำแทบทุกอย่าง</div>')
    raw(A("s2-03", "ตั้งแต่"), icons, ground="paper", trans="dissolve")
    fade_in("#ic1", A("s2-03", "ยางรถยนต์"), "ic1", blur=False)
    fade_in("#ic2", A("s2-03", "รองเท้า"), "ic2", blur=False)
    fade_in("#ic3", A("s2-03", "ทีวี"), "ic3", blur=False)
    img(G("s2-04"), "img58.jpg", hold=True)
    # s2-05 เส้นเวลา 1988 -> 1992 แล้ว Ollila
    tlh = ('<div class="tl-title">ปลายยุค 80 → ต้นยุค 90</div><div class="tl-wrap" id="tl25"><div class="tl-line"></div>'
           '<div class="tick" style="left:200px"><div class="dot"></div><div class="yr">1988</div><div class="what">แยกธุรกิจยางรถยนต์ออกไป</div></div>'
           '<div class="tick" style="left:1320px"><div class="dot"></div><div class="yr">1992</div><div class="what">CEO คนใหม่ หันมาเน้นการสื่อสาร</div></div>'
           '<div class="tl-marker"></div></div>')
    raw(G("s2-05"), tlh, ground="paper", trans="dissolve")
    JS.append(f'DK.timeline(tl,"#tl25",{ts(S("s2-05")+0.2)},{{draw:1.6,gap:{(A("s2-05","1992")-S("s2-05")-0.5):.2f},marker:true}});')
    img(A("s2-05", "CEO", lead=0.2), "img50.jpg", zoom=1.55, origin="22% 30%", cam=(1.0, 1.02, 0, 0),
        ov=[lower_third(A("s2-05", "CEO") + 0.2, EN("s2-05") - A("s2-05", "CEO") + 0.1, "CEO Nokia ตั้งแต่ปี 1992", "Jorma Ollila")])
    # s2-06 เบอร์ 1 โลก 1998-2012
    span = ('<div class="span light" id="sp26"><div class="sp-t">ผู้ผลิตมือถือที่ขายได้มากที่สุดในโลก</div>'
            '<div class="sp-bar"><div class="sp-fill" id="sp26f"></div></div><div class="sp-y"><span>1998</span><span>2012</span></div>'
            '<div class="sp-src">ที่มา: Gartner (ปี 2012 Samsung แซง) · ภาพ: Nokia 3210 (1999)</div></div>')
    img(G("s2-06"), "img10.jpg", fit="contain", pos="14% 50%", bg="#ffffff", hold=True, ov=[span])
    fade_in("#sp26", A("s2-06", "1998"), "sp26", blur=False)
    JS.append(f'tl.fromTo("#sp26f",{{scaleX:0}},{{scaleX:1,duration:2.4,ease:"power2.inOut",data:{{group:"sp26"}}}},{ts(A("s2-06","นั่งอยู่"))});')
    fade_out("#sp26", EN("s2-06"), "sp26")
    img(G("s2-07"), "img06.jpg", cam=(1.03, 1.0, 0, 0), ov=[tag(A("s2-07", "มือถือเครื่องแรก"), 2.6, "", "Nokia 1100", size=44)])
    img(G("s2-08"), "img02.jpg", fit="cover", pos="50% 40%", zoom=1.0, cam=None, hold=True, dim=0.0,
        ov=[f'<div class="halfdark"></div>', stat(A("s2-08", "126", lead=0.3), 0, 126, "int", "ล้านเครื่อง", "Nokia 3310 + 3330 รวมกัน<br>(3310 ออกปี 2000)", side="right", top=330, out=EN("s2-08") + 0.05)])
    # s2-09 เกมงูวาดเอง -> ภาพจริง
    snake_html = lcd([("snk", '<div class="snake" id="snake">' + "".join(f'<div class="sg" id="sg{k}"></div>' for k in range(SNAKE_MAX)) + '<div class="food" id="food"></div></div>')], scale=1.0)
    raw(G("s2-09"), snake_html, ground="dark")
    t_crash = A("s2-09", "ชนหาง", lead=0.0) + 0.35
    JS.append(f'snakeRun(tl,{ts(S("s2-09")+0.15)},{ts(t_crash)});')
    img(A("s2-09", "เกมนี้", lead=0.2), "img07.jpg", pos="50% 46%", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s2-09", "เกมนี้") + 0.3, 2.8, "Snake II", "เกมงูบน Nokia 3310", size=44)])
    # s2-10 ~4% GDP: ตาราง 100 ช่อง
    cells = "".join(f'<div class="cell{" on" if k < 4 else ""}" ></div>' for k in range(100))
    gdp = (f'<div class="grid100" id="g100">{cells}</div><div class="gdp-txt" id="gdpt"><div class="gdp-n">~4%</div>'
           f'<div class="gdp-c">ของ GDP ฟินแลนด์ทั้งประเทศ<br>มาจาก Nokia บริษัทเดียว</div><div class="gdp-s">ช่วงพีก ปี 2000</div></div>')
    raw(G("s2-10"), gdp, ground="paper", trans="dissolve")
    JS.append(f'tl.fromTo("#g100 .cell",{{opacity:0}},{{opacity:1,duration:0.6,ease:"power2.out",data:{{group:"g100"}}}},{ts(S("s2-10")+0.2)});')
    JS.append(f'tl.fromTo("#g100 .cell.on",{{backgroundColor:"#c9c3b6"}},{{backgroundColor:"#124191",duration:0.6,ease:"power2.inOut",data:{{group:"g100"}}}},{ts(A("s2-10","4%"))});')
    fade_in("#gdpt", A("s2-10", "4%") + 0.1, "gdpt", blur=False)
    img(G("s2-11"), "img19.jpg", fit="contain", pos="50% 50%", hold=True, ov=[tag(A("s2-11", "ปุ่มกด"), 1.8, "", "Nokia E71", pos="tr", size=44, dark=True)])
    img(G("s2-12"), "img16.jpg", fit="contain", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s2-12", "Communicator"), 3.0, "1996", "Nokia 9000 Communicator", size=44, dark=True)])
    img(A("s2-12", "ปี 2004"), "img27.jpg", pos="50% 45%", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s2-12", "ปี 2004") + 0.3, 2.6, "2004", "Nokia 7710 · จอสัมผัสเครื่องแรกของ Nokia", size=44)])
    img(A("s2-12", "ต้นปี 2007"), "img18.jpg", pos="50% 42%", cam=None, hold=True, ov=[tag(A("s2-12", "ต้นปี 2007") + 0.3, 2.6, "2007", "Nokia N95 · GPS + Wi-Fi", size=44)])
    # s2-13 กราฟเส้น ช่วง 1
    cid, ch = share_chart(1, S("s2-13"), {"draw": (S("s2-13") + 0.3, 1.6)})
    side = (f'<div class="side" id="sd213"><div class="side-k">ตลาดสมาร์ตโฟน ปี 2007</div><div class="side-n">50.9%</div><div class="side-c">เป็นของ Nokia</div></div>'
            f'<div class="q4" id="q4"><div class="q4-t">ไตรมาส 4 ปี 2007 ≈ 40%</div></div>')
    raw(G("s2-13"), ch + side, ground="paper", trans="dissolve")
    fade_in("#q4", A("s2-13", "40%"), "q4", blur=False)
    fade_in("#sd213", A("s2-13", "สมาร์ตโฟน"), "sd213", blur=False)
    img(G("s2-14"), "img52.jpg", cam=(1.0, 1.03, 0, -20))

    # ===== บท 3 =====
    t = chap_t(3)
    st = [("lcdB1", lcd_call("สายเรียกเข้า", "สายที่ 1"))]
    raw(t, lcd(st, scale=0.86) , ground="dark", trans="dip", chapter=3, ov=[chapter_overlay(t + 0.35, 3, CHAP[3][1], 2.9)])
    blink("#lcdB1 .lcd-ic", A("s3-01", "สายเรียกเข้า") - 0.2, EN("s3-01") + 0.3, "lcd3")
    img(G("s3-02"), "img37.jpg", cam=(1.0, 1.035, 0, 0), ov=[tag(S("s3-02") + 0.6, A("s3-02", "Steve") - S("s3-02") - 1.2, "9 ม.ค. 2007 · ซานฟรานซิสโก", "iPhone รุ่นแรก ในงาน Macworld", size=44)])
    img(A("s3-02", "Steve"), "img40.jpg", cam=(1.0, 1.03, 0, 0), ov=[lower_third(A("s3-02", "Steve") + 0.3, EN("s3-02") - A("s3-02", "Steve") - 0.1, "CEO Apple · Macworld 2007", "Steve Jobs")])
    cid, ch = share_chart(2, S("s3-03"), {"draw": (A("s3-03", "ปี 2008"), 1.0)})
    flag = '<div class="flag" id="fl"><div class="flag-t">สูงสุดของบริษัท</div></div>'
    img(G("s3-03"), "img25.jpg", fit="contain", pos="72% 50%", cam=(1.0, 1.03, 0, 0), ov=[tag(S("s3-03") + 0.3, A("s3-03", "ปี 2008") - S("s3-03") - 1.0, "", "Nokia 5800 XpressMusic", pos="tl", size=44, dark=True)])
    raw(A("s3-03", "ปี 2008", lead=0.35), ch + flag, ground="paper", trans="dissolve")
    fade_in("#fl", A("s3-03", "สูงที่สุด"), "fl", blur=False)
    i, bh = bars([("2007", 50.9, "50.9%"), ("2008", 40.8, "40.8%")], 60, A("s3-04", "51%"), A("s3-04", "41%") - A("s3-04", "51%"),
                 "ส่วนแบ่งของ Nokia ในตลาดสมาร์ตโฟน", "ที่มา: Gartner ผ่าน Wikipedia (History of Nokia)", colors=["#124191", "#b6412e"])
    raw(G("s3-04"), bh, ground="paper", trans="dissolve")
    img(G("s3-05"), "img42.jpg", cam=(1.0, 1.03, 0, 0), ov=[tag(S("s3-05") + 0.3, 3.6, "ต.ค. 2008", "HTC Dream (T-Mobile G1) · Android เครื่องแรก", size=44)])
    img(A("s3-05", "ทีนี้"), "img43.jpg", hold=True)
    img(G("s3-06"), "img22.jpg", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s3-06", "Symbian") , 2.4, "", "Nokia N8 · ระบบ Symbian", size=44)])
    i, bh = bars([("ปลาย 2007", 62.5, "62.5%"), ("ปลาย 2008", 52.4, "52.4%"), ("2009", 46.1, "46.1%")], 70, A("s3-06", "62%"), (A("s3-06", "46%") - A("s3-06", "62%")) / 2,
                 "ส่วนแบ่งของระบบ Symbian ในตลาดสมาร์ตโฟน", "ระบบปฏิบัติการ (ไม่ใช่ยอดของ Nokia) · ที่มา: Wikipedia (History of Nokia)", colors=["#124191", "#3f62a8", "#b6412e"], left=470, w=1000)
    grow = (f'<svg class="grow" id="grow" width="420" height="420" viewBox="0 0 420 420"><path id="growp" d="M30,380 C150,360 260,250 380,60" class="gr-ln" style="stroke-dasharray:520;stroke-dashoffset:520"/>'
            f'<path d="M352,62 L384,56 L376,90" class="gr-hd" id="grh"/></svg><div class="grow-t" id="growt">ตลาดสมาร์ตโฟน<br>โตขึ้นทุกปี</div>')
    raw(A("s3-06", "ซึ่งส่วนแบ่ง"), bh + grow, ground="paper", trans="dissolve")
    JS.append(f'tl.to("#growp",{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut",data:{{group:"grow"}}}},{ts(A("s3-07","ตลาดสมาร์ตโฟน"))});')
    JS.append(f'tl.fromTo("#grh",{{opacity:0}},{{opacity:1,duration:0.3,ease:"power2.out",data:{{group:"grow"}}}},{ts(A("s3-07","ตลาดสมาร์ตโฟน")+1.2)});')
    fade_in("#growt", A("s3-07", "ตลาดสมาร์ตโฟน") + 0.2, "growt", blur=False)
    img(G("s3-08"), "img54.jpg", hold=True)

    # ===== บท 4 =====
    t = chap_t(4)
    img(t, "img45.jpg", dim=0.25, zoom=1.25, origin="62% 62%", trans="dip", chapter=4, cam=(1.0, 1.035, 0, 0),
        ov=[chapter_overlay(t + 0.35, 4, CHAP[4][1], min(2.9, A("s4-01", "Stephen") - 0.1 - (t + 0.35) - 0.4), pos="bl"), lower_third(A("s4-01", "Stephen") - 0.1, EN("s4-01") - A("s4-01", "Stephen") + 0.1, "CEO คนใหม่ของ Nokia · ก.ย. 2010", "Stephen Elop")])
    st = [("lcdC1", lcd_call("ข้อความใหม่", "1", icon="env"))]
    raw(G("s4-02"), lcd(st, scale=0.92), ground="dark")
    blink("#lcdC1 .lcd-ic", S("s4-02") + 0.2, EN("s4-02"), "lcd4")
    img(G("s4-03"), "img46.jpg", pos="50% 40%", zoom=1.1, origin="50% 35%", cam=(1.0, 1.035, 0, 0))
    q = ('<div class="quote" id="q44" style="left:200px;right:200px;top:290px;width:auto"><div class="q-line" style="font-size:66px">“The battle of devices has now become</div>'
         '<div class="q-line" style="font-size:66px">a war of ecosystems.”</div>'
         '<div class="q-th">การต่อสู้ของตัวเครื่อง ตอนนี้กลายเป็นสงครามของระบบนิเวศไปแล้ว</div>'
         '<div class="q-src">— บันทึกภายในของ Stephen Elop (หลุดสู่สื่อ 8 ก.พ. 2011)</div></div>')
    raw(G("s4-04"), q, ground="dark", trans="dissolve")
    JS.append(f'DK.quote(tl,"#q44",{ts(S("s4-04")+0.3)},{EN("s4-04") - S("s4-04") + 0.1:.2f},"q44");')
    fade_in("#q44 .q-th", A("s4-04", "การต่อสู้"), "q44th", blur=False)
    img(G("s4-05"), "img38.jpg", pos="50% 48%", cam=(1.0, 1.03, 0, 0))
    img(A("s4-05", "จากแอป"), "img32.jpg", cam=(1.03, 1.0, 0, 0))
    st = [("lcdD1", lcd_call("สายเรียกเข้า", "สายที่ 2"))]
    raw(G("s4-06"), lcd(st, scale=0.92), ground="dark")
    blink("#lcdD1 .lcd-ic", S("s4-06"), EN("s4-06") + 0.2, "lcd5")
    # s4-07 จอแยก Ballmer | Elop (ภาพเดี่ยวของแต่ละคน ไม่ได้ยืนด้วยกัน)
    split = (f'<div class="splitL"><img src="assets/stills/img47.jpg" style="object-position:50% 20%"/></div>'
             f'<div class="splitR"><img src="assets/stills/img46.jpg" style="object-position:55% 30%"/></div><div class="splitline"></div>'
             f'<div class="shade"></div>'
             f'<div class="lt" id="ltb" style="left:120px"><div class="lt-kicker">CEO Microsoft</div><div class="lt-name">Steve Ballmer</div><div class="lt-base" style="width:420px"></div></div>'
             f'<div class="lt" id="lte" style="left:1080px"><div class="lt-kicker">CEO Nokia</div><div class="lt-name">Stephen Elop</div><div class="lt-base" style="width:420px"></div></div>'
             f'<div class="tag" id="sptag" style="left:50%;top:96px;transform:translateX(-50%);text-align:center"><div class="tag-t" style="font-size:44px">11 ก.พ. 2011 · Nokia จับมือ Microsoft</div></div>')
    raw(G("s4-07"), split, ground="dark", hold=True)
    tL = S("s4-07") + 0.3; hL = A("s4-07", "สมาร์ตโฟน") - tL
    JS.append(f'DK.lowerThird(tl,"#ltb",{ts(tL)},{hL:.2f},"lt47");DK.lowerThird(tl,"#lte",{ts(tL)},{hL:.2f},"lt47");')
    fade_in("#sptag", tL, "lt47", blur=False); fade_out("#sptag", tL + hL, "lt47")
    img(A("s4-07", "สมาร์ตโฟน", lead=0.1), "img33.jpg", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s4-07", "Windows"), 2.6, "", "Windows Phone บนมือถือ Nokia (Lumia)", size=44)])
    # s4-08 สายที่ 3 -> กราฟหุ้นลง (ไม่มีตัวเลข)
    down = '<svg class="lcd-down" viewBox="0 0 60 26" width="600" height="260" shape-rendering="crispEdges"><polyline id="dnl" points="2,4 14,7 22,6 32,13 40,12 50,20 58,23" fill="none" stroke="#1d2a12" stroke-width="2.4" style="stroke-dasharray:80;stroke-dashoffset:80"/></svg>'
    st = [("lcdE1", lcd_call("สายเรียกเข้า", "สายที่ 3")), ("lcdE2", '<div class="lcd-row" style="flex-direction:column;gap:6px"><div class="lcd-l1">หุ้น Nokia</div>' + down + '</div>')]
    raw(G("s4-08"), lcd(st, scale=0.92), ground="dark")
    blink("#lcdE1 .lcd-ic", S("s4-08"), A("s4-08", "หุ้น") - 0.6, "lcd6")
    swap("#lcdE1", "#lcdE2", A("s4-08", "หุ้น") - 0.4, "lcd6")
    JS.append(f'tl.to("#dnl",{{strokeDashoffset:0,duration:1.2,ease:"power2.inOut",data:{{group:"lcd6"}}}},{ts(A("s4-08","ร่วง"))});')
    img(G("s4-09"), "img23.jpeg", fit="contain", pos="50% 50%", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s4-09", "N9"), 2.6, "MeeGo", "Nokia N9 (2011)", pos="tr", size=44, dark=True)])
    img(A("s4-09", "ทั้งที่"), "img24.jpg", cam=(1.03, 1.0, 0, 0))
    img(G("s4-10"), "img29.jpg", fit="contain", pos="50% 50%", cam=(1.0, 1.03, 0, 0), ov=[tag(S("s4-10") + 0.3, 2.6, "ปลายปี 2011", "Nokia Lumia 800", pos="tr", size=44, dark=True)])
    wp = (f'<div class="ch-title">Windows Phone ในตลาดสมาร์ตโฟนโลก</div><div class="ch-src">สูงสุดราว 3% (Gartner, ไตรมาส 3 ปี 2013 = 3.6%)</div>'
          f'<div class="full100"><div class="f100-fill" id="wpf"></div></div><div class="f100-lab" id="wpl"><span class="hl2">~3%</span> คือ Windows Phone · ที่เหลือคือระบบอื่น</div>')
    raw(A("s4-10", "แต่ Windows"), wp, ground="paper", trans="dissolve")
    JS.append(f'tl.fromTo("#wpf",{{scaleX:0}},{{scaleX:1,duration:0.8,ease:"power2.inOut",data:{{group:"wp"}}}},{ts(A("s4-10","3%"))});')
    fade_in("#wpl", A("s4-10", "3%") + 0.4, "wpl", blur=False)
    cid, ch = share_chart(3, S("s4-11"), {"draw": (A("s4-11", "ลดเหลือ"), A("s4-11", "2012") - A("s4-11", "ลดเหลือ"))})
    sam = (f'<svg class="chart" width="1920" height="1080" viewBox="0 0 1920 1080"><g id="sam"><circle cx="{cx(2012):.1f}" cy="{cy(22):.1f}" r="11" class="dt2"/>'
           f'<text x="{cx(2012)+26:.1f}" y="{cy(22)+12:.1f}" class="vl2" text-anchor="start">Samsung 22%</text></g></svg>'
           f'<div class="flag2" id="fl2">ปี 2012 Samsung ขึ้นอันดับ 1</div>')
    raw(G("s4-11"), ch + sam, ground="paper", trans="dissolve")
    fade_in("#sam", A("s4-11", "Samsung"), "sam", blur=False)
    fade_in("#fl2", A("s4-11", "ปิดฉาก"), "fl2", blur=False)

    # ===== บท 5 =====
    t = chap_t(5)
    img(t, "img64.jpg", trans="dip", chapter=5, cam=(1.0, 1.035, 0, 0), ov=[chapter_overlay(t + 0.35, 5, CHAP[5][1], 2.9)])
    deal = (f'<div class="ch-title">ดีล Microsoft – Nokia (ประกาศ 3 ก.ย. 2013)</div><div class="ch-src">ที่มา: Microsoft/Nokia ผ่าน Wikipedia</div>'
            f'<div class="stack"><div class="stk a" id="stka" style="width:{3.79/5.44*1300:.0f}px"><span>ธุรกิจมือถือ €3.79B</span></div>'
            f'<div class="stk b" id="stkb" style="width:{1.65/5.44*1300:.0f}px"><span>สิทธิบัตร €1.65B</span></div></div>'
            f'<div class="stk-tot" id="stkt">รวม <b>€5.44B</b> ≈ <b>$7.2B</b></div>')
    raw(A("s5-01", "รวมสิทธิ์", lead=0.3), deal, ground="paper", trans="dissolve")
    JS.append(f'tl.fromTo("#stka",{{scaleX:0}},{{scaleX:1,duration:0.8,ease:"power2.inOut",data:{{group:"stk"}}}},{ts(A("s5-01","รวมสิทธิ์"))});')
    JS.append(f'tl.fromTo("#stkb",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"power2.inOut",data:{{group:"stk"}}}},{ts(A("s5-01","สิทธิบัตร"))});')
    fade_in("#stkt", A("s5-01", "5,440"), "stkt", blur=False)
    img(G("s5-02"), "img47.jpg", pos="50% 25%", hold=True, ov=['<div class="halfdark"></div>', tag(S("s5-02") + 0.2, EN("s5-02") - S("s5-02") - 0.1, "มีนักวิเคราะห์มองว่า…", "Microsoft กลัว Nokia หันไปใช้ Android", pos="tr", size=46)])
    img(G("s5-03"), "img44.jpg", zoom=1.15, origin="45% 45%", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s5-03", "Elop"), 2.6, "", "Stephen Elop กลับ Microsoft", size=44)])
    tl54 = ('<div class="tl-title">จาก iPhone เปิดตัว ถึง Nokia ขายแผนกมือถือ</div><div class="tl-wrap" id="tl54"><div class="tl-line"></div>'
            '<div class="tick" style="left:120px"><div class="dot"></div><div class="yr">ม.ค. 2007</div><div class="what">iPhone เปิดตัว</div></div>'
            '<div class="tick" style="left:1400px"><div class="dot"></div><div class="yr">ก.ย. 2013</div><div class="what">ประกาศขายแผนกมือถือ</div></div>'
            '<div class="tl-marker"></div></div><div class="tl-gap" id="tl54g">6 ปี 8 เดือน</div>')
    raw(G("s5-04"), tl54, ground="paper", trans="dissolve")
    JS.append(f'DK.timeline(tl,"#tl54",{ts(S("s5-04")+0.2)},{{draw:1.6,gap:{(A("s5-04","ถึงวันที่")-S("s5-04")-0.3):.2f},marker:true}});')
    fade_in("#tl54g", A("s5-04", "6 ปี"), "tl54g", blur=False)
    img(G("s5-05"), "img35.jpg", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s5-05", "ดีลปิด"), 2.6, "เม.ย. 2014", "ดีลปิด · มือถือกลายเป็น Microsoft Lumia", size=44)])
    i, bh = bars([("ตัดขาดทุน (ก.ค. 2015)", 7.6, "$7.6B"), ("ราคาที่ประกาศซื้อ (2013)", 7.2, "~$7.2B")], 9.0, A("s5-05", "ตัดขาดทุน"), A("s5-06", "สูงกว่า") - A("s5-05", "ตัดขาดทุน"),
                 "ราคาที่ประกาศซื้อ เทียบ เงินที่ Microsoft ตัดขาดทุน", "ที่มา: Microsoft ก.ค. 2015 / WSJ ผ่าน Wikipedia", colors=["#b6412e", "#6d7686"], left=640, w=900)
    # ลำดับแท่ง: ตัดขาดทุนขึ้นก่อน (ตามคำ) — สลับเวลาให้ตรงบท
    bh += '<div class="job" id="job">+ ลดคนสูงสุด <b>7,800</b> ตำแหน่ง</div>'
    raw(A("s5-05", "ตัดขาดทุน", lead=0.4), bh, ground="paper", trans="dissolve")
    fade_in("#job", A("s5-06", "ลดคน"), "job", blur=False)
    img(G("s5-07"), "img65.jpg", cam=(1.04, 1.0, 0, 0), ov=[tag(S("s5-07") + 0.3, 2.6, "", "วิทยาเขต Microsoft · เรดมอนด์", size=44)])
    img(G("s5-08"), "img66.jpg", fit="contain", pos="50% 50%", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s5-08", "HMD"), 2.4, "2016", "แบรนด์ Nokia บนมือถือ → HMD", pos="tr", size=44, dark=True)])
    img(A("s5-08", "3310"), "img67.jpg", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s5-08", "3310") + 0.3, 2.8, "2017", "Nokia 3310 รุ่นใหม่ · งาน MWC", size=44)])

    # ===== บท 6 =====
    t = chap_t(6)
    img(t, "img52.jpg", trans="dip", chapter=6, pos="50% 60%", zoom=1.15, cam=(1.0, 1.03, 0, 0), ov=[chapter_overlay(t + 0.35, 6, CHAP[6][1], 2.9)])
    img(G("s6-02"), "img56.jpg", fit="contain", bg="#f3f1ec", hold=True, ov=[tag(S("s6-02") + 0.3, 3.2, "1865", "โรงเยื่อกระดาษ — จุดเริ่มต้นของ Nokia", pos="bl", size=40, dark=True)])
    img(G("s6-03"), "img70.jpg", pos="50% 82%", cam=(1.0, 1.03, 0, 0), ov=['<div class="halfdark"></div>',
        stat(A("s6-03", "2,200", lead=0.3), 0, 2.2, "f1", "พันล้าน", "ซื้อหุ้น Siemens คืน ในธุรกิจเครือข่าย<br>ก.ค. 2013 · 2 เดือนก่อนประกาศขายแผนกมือถือ", side="right", top=300, out=EN("s6-03") + 0.05, pre="$")])
    img(G("s6-04"), "img71.jpg", cam=(1.0, 1.03, 0, 0))
    al = ('<div class="al" id="al"><div class="al-n">Alcatel-Lucent</div><div class="al-v">€15.6B · 2015</div>'
          '<div class="al-b" id="alb">+ Bell Labs ห้องแล็บในตำนานของอเมริกา</div></div>')
    raw(A("s6-04", "Alcatel", lead=0.3), al, ground="dark", trans="dissolve")
    fade_in("#al .al-n", A("s6-04", "Alcatel"), "al1")
    fade_in("#al .al-v", A("s6-04", "15,600"), "al2", blur=False)
    fade_in("#alb", A("s6-04", "Bell"), "al3", blur=False)
    img(G("s6-05"), "img68.jpg", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s6-05", "อุปกรณ์เครือข่าย"), 2.8, "", "สถานีฐานของ Nokia", size=44)])
    s65 = ('<div class="halfdark"></div><div class="cards"><div class="cd" id="cd1"><div class="cd-k">ปี 2018</div><div class="cd-n">อันดับ 3</div><div class="cd-c">ผู้ผลิตอุปกรณ์เครือข่ายของโลก</div></div>'
           '<div class="cd" id="cd2"><div class="cd-k">ยอดขายปี 2024</div><div class="cd-n">~€19.2B</div><div class="cd-c">ราว 19,200 ล้านยูโร</div></div></div>')
    img(A("s6-05", "ปี 2018"), "img69.jpg", pos="50% 62%", cam=(1.0, 1.03, 0, 0), ov=[s65])
    fade_in("#cd1", A("s6-05", "อันดับ 3"), "cd1", blur=False)
    fade_in("#cd2", A("s6-05", "2024"), "cd2", blur=False)
    st = [("lcdF1", lcd_call("สายเรียกเข้า", "สายสุดท้าย"))]
    raw(G("s6-06"), lcd(st, scale=0.92, softkey=("skF", "รับสาย")), ground="dark")
    blink("#lcdF1 .lcd-ic", S("s6-06"), A("s6-06", "เลือกรับ") - 0.3, "lcd7")
    JS.append(f'tl.to("#skF",{{backgroundColor:"#1d2a12",color:"#b6c97f",duration:0.25,ease:"power2.out",data:{{group:"lcd7"}}}},{ts(A("s6-06","รับ",2))});')
    img(G("s6-07"), "img27.jpg", pos="50% 45%", cam=(1.0, 1.03, 0, 0), ov=[tag(A("s6-07", "Nokia") + 0.2, 2.6, "2004", "จอสัมผัสของ Nokia", size=44)])
    img(A("s6-07", "มีสมาร์ตโฟน"), "img16.jpg", fit="contain", hold=True, ov=[tag(A("s6-07", "มีสมาร์ตโฟน") + 0.2, 2.2, "1996", "Communicator", size=44, dark=True)])
    s, e = S("s6-08"), EN("s6-08")
    seq = [("img37.jpg", "50% 50%"), ("img29.jpg", "50% 50%"), ("img35.jpg", "50% 50%"), ("img68.jpg", "50% 50%")]
    marks = [G("s6-08"), A("s6-08", "ทางที่เลือก"), A("s6-08", "จนสุดท้าย"), A("s6-08", "แล้วจะปล่อย")]
    for (im, p), tt in zip(seq, marks):
        img(tt, im, fit="contain" if im == "img29.jpg" else "cover", pos=p, hold=True)
    img(G("s6-09"), "img03.jpg", pos="50% 16%", cam=(1.0, 1.03, 0, 0))
    img(G("s6-10"), "img69.jpg", pos="50% 58%", cam=(1.0, 1.03, 0, -20))
    img(G("s6-11"), "img01.jpg", fit="contain", cam=(1.0, 1.03, 0, 0))
    logo = '<div class="logo-wrap"><img src="assets/stills/img61.png" class="logo"/></div>'
    raw(A("s6-11", "แต่ Nokia", lead=0.2), logo, ground="white", trans="dissolve")
    end = ('<div class="endc"><img src="assets/stills/img01.jpg" class="end-ph"/><div class="end-t"><div class="end-h">ขอบคุณที่รับชม</div>'
           '<div class="end-s">ใครชอบเรื่องแบบนี้ ฝากกดไลก์ กด Subscribe</div><div class="end-b" id="endb">SUBSCRIBE</div></div></div>')
    raw(G("s6-12"), end, ground="dark", trans="dissolve")
    fade_in("#endb", A("s6-12", "Subscribe"), "endb", blur=False)

# ---- ไอคอนเส้นวาดเอง ----
SMART = '<svg width="92" height="150" viewBox="0 0 24 38" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="2" y="1" width="20" height="36" rx="3"/><rect x="5" y="5" width="14" height="10" rx="1"/><path d="M6 20h3M11 20h3M16 20h2M6 24h3M11 24h3M16 24h2M6 28h3M11 28h3M16 28h2"/></svg>'
ICON_TIRE = '<svg width="200" height="200" viewBox="0 0 48 48" fill="none" stroke="#1a1d22" stroke-width="2.4"><circle cx="24" cy="24" r="20"/><circle cx="24" cy="24" r="10"/><circle cx="24" cy="24" r="3"/>' + "".join(f'<line x1="{24+16*math.cos(a):.1f}" y1="{24+16*math.sin(a):.1f}" x2="{24+20*math.cos(a):.1f}" y2="{24+20*math.sin(a):.1f}"/>' for a in [k*math.pi/6 for k in range(12)]) + '</svg>'
ICON_BOOT = '<svg width="200" height="200" viewBox="0 0 48 48" fill="none" stroke="#1a1d22" stroke-width="2.4" stroke-linejoin="round"><path d="M14 4h12v26c0 0 4 1 10 3s8 4 8 7v4H8v-6l2-4V8z"/><path d="M14 12h12M8 40h36"/></svg>'
ICON_TV = '<svg width="200" height="200" viewBox="0 0 48 48" fill="none" stroke="#1a1d22" stroke-width="2.4" stroke-linejoin="round"><rect x="4" y="14" width="40" height="28" rx="4"/><rect x="9" y="19" width="26" height="18" rx="3"/><path d="M17 4l7 10 7-10"/><circle cx="40" cy="22" r="1.5"/><circle cx="40" cy="29" r="1.5"/></svg>'

# ---- เกมงู: ทางเดินหัว + ความยาว (คำนวณที่นี่ ตรวจว่าชนหางจริง) ----
def snake_path():
    p = [(3, 7)]
    for dx, dy, n in [(1, 0, 12), (0, -1, 4), (-1, 0, 6), (0, 1, 6), (1, 0, 3), (0, -1, 2)]:
        for _ in range(n): x, y = p[-1]; p.append((x + dx, y + dy))
    eats = [6, 13, 19, 26]
    L = []; ln = 5
    for k in range(len(p)):
        if k in eats: ln += 5
        L.append(ln)
    last = len(p) - 1
    body = p[max(0, last - L[last] + 1): last]
    assert p[last] in body, "หัวงูต้องชนตัวเอง"
    return p, L, eats
SNAKE_P, SNAKE_L, SNAKE_EATS = snake_path()
SNAKE_MAX = max(SNAKE_L)

# ------------------------------------------------------------------ subtitles
BAD_AFTER = re.compile(r"(^|[^ก-๙])?(ปี|ราว|สายที่|อันดับ|ใน|ของ|กับ|คือ|ที่|ชื่อ|เดือน|จาก|แค่|อีก|ได้|เป็น|ประมาณ|แต่|กด|เมษายน|กรกฎาคม|กันยายน|มกราคม)$")
def best_split(toks):
    """แบ่งวลีให้ยาวใกล้กัน ≤52 ตัว ไม่ตัดหลังตัวเลข/ก่อนตัวเลข/หลังคำเชื่อม"""
    n = len(toks)
    def ln(a, b): return sum(len(w) for _, w in toks[a:b]) + (b - a - 1)
    total = ln(0, n)
    if total <= 46: return [toks]
    for k, MX in [(math.ceil(total / 44), 54), (math.ceil(total / 44) + 1, 54), (math.ceil(total / 44), 66), (math.ceil(total / 44) + 1, 66)]:
        r = _split(toks, k, MX, ln, total)
        if r: return r
    return [toks]

def _split(toks, k, MX, ln, total):
    n = len(toks); target = total / k
    def pen(i):  # ตัดระหว่าง toks[i-1] | toks[i]
        p = 0; a = toks[i - 1][1]; b = toks[i][1]
        if re.search(r"[\d%]$", a): p += 3
        if re.match(r"[\d$€~]", b): p += 3
        if re.fullmatch(r"[A-Za-z][\w-]*", a) and re.fullmatch(r"[A-Za-z][\w-]*", b): p += 3
        if BAD_AFTER.search(a): p += 2
        if b in ("แล้ว", "ครับ", "นะครับ") or re.match(r"แล้ว$", b): p += 4
        if len(b) <= 3 and b not in ("แต่", "และ"): p += 1
        if b.startswith("ก็"): p += 2
        return p * 300
    best = {(0, 0): (0, None)}
    for c in range(1, k + 1):
        for j in range(1, n + 1):
            for i in range(0, j):
                if (c - 1, i) not in best: continue
                L = ln(i, j)
                if L > MX and j - i > 1: continue
                cost = best[(c - 1, i)][0] + (L - target) ** 2 + (pen(i) if i > 0 else 0)
                if (c, j) not in best or cost < best[(c, j)][0]: best[(c, j)] = (cost, i)
    if (k, n) not in best: return None
    out = []; j = n; c = k
    while c > 0:
        i = best[(c, j)][1]; out.append(toks[i:j]); j = i; c -= 1
    return out[::-1]

def sub_chunks():
    out = []
    for lid in T.ORDER:
        d = T.LINES[lid]["display"]
        toks = []; pos = 0
        for m in re.finditer(r"\S+", d): toks.append((m.start(), m.group()))
        chunks = best_split(toks)
        s0, e0 = T.TIMES[lid]
        for k, c in enumerate(chunks):
            st = s0 if k == 0 else T.t_at(lid, c[0][0])
            out.append([lid, round(st, 3), None, " ".join(w for _, w in c)])
        for k in range(len(out) - len(chunks), len(out) - 1):
            out[k][2] = out[k + 1][1]
        out[-1][2] = e0
    # ซับค้างหลังจบบรรทัดได้ถึงบรรทัดถัดไป (ไม่เกิน 0.4 วิ)
    for k in range(len(out)):
        nxt = out[k + 1][1] if k + 1 < len(out) else out[k][2] + 0.6
        if out[k][2] - out[k][1] < 0.9: out[k][2] = min(nxt - 0.02, out[k][1] + 0.9)
        if out[k + 1:] and out[k][0] != out[k + 1][0]: out[k][2] = min(nxt - 0.02, out[k][2] + 0.35)
        elif not out[k + 1:]: out[k][2] = out[k][2] + 0.4
    return out

def srt_time(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

# ------------------------------------------------------------------ emit
def emit():
    build_shots()
    SH.sort(key=lambda s: s["t"])
    body = []; z = 1
    for k, s in enumerate(SH):
        start = s["t"] + PRE
        nxt = SH[k + 1]["t"] + PRE if k + 1 < len(SH) else DUR
        dur = (nxt - start) + (0.7 if k + 1 < len(SH) else 0)
        dur = min(dur, DUR - start)
        sid = f"s{k:02d}"
        attrs = f'id="{sid}" class="shot clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="{k%2}" data-transition="{s["trans"]}"'
        if s.get("chapter"): attrs += f' data-chapter="{s["chapter"]}"'
        if s.get("hold") or not s.get("cam"): attrs += ' data-hold="true"'
        inner = ""
        if s["kind"] == "img":
            m = META[s["im"]]
            bg = s["bg"] or (m["bg"] if s["fit"] == "contain" else "#0d0f12")
            st = f'object-fit:{s["fit"]};object-position:{s["pos"]};'
            if s["zoom"] != 1.0: st += f'transform:scale({s["zoom"]});transform-origin:{s["origin"]};'
            inner = f'<div class="cam" id="{sid}cam" style="background:{bg}"><img src="assets/stills/{s["im"]}" alt="" style="{st}"/></div>'
            if s["dim"]: inner += f'<div class="dim" style="opacity:{s["dim"]}"></div>'
        else:
            cls = {"dark": "g-dark", "paper": "g-paper", "white": "g-white"}[s["ground"]]
            inner = f'<div class="cam {cls}" id="{sid}cam">{s["html"]}</div>'
        inner += "".join(s["ov"])
        body.append(f'<div {attrs} style="z-index:{z}">{inner}</div>'); z += 1
        if s.get("cam"):
            fr, to, x, y = s["cam"]
            camdur = dur - (0.7 if k + 1 < len(SH) else 0)
            # ≤8% ต่อ 10 วิ: ช็อตสั้นลดระยะให้อยู่ใต้เพดาน
            mx = 0.075 * camdur / 10
            if abs(to - fr) > mx: to = fr + math.copysign(mx, to - fr)
            pan = math.hypot(x, y) / 1920
            if pan > mx: x, y = x * mx / pan, y * mx / pan
            JS.insert(0, f'DK.kenBurns(tl,"#{sid}cam",{start:.3f},{camdur + 0.7 if k + 1 < len(SH) else camdur:.3f},{{from:{fr},to:{to:.4f},x:{x:.1f},y:{y:.1f}}});')
        if s["trans"] == "dissolve":
            JS.append(f'DK.dissolve(tl,"#{sid}",{start:.3f},0.5);')
        if s["trans"] == "dip":
            JS.append(f'DK.dip(tl,"#black",{start - 0.5:.3f},0.5,0.1);')
    # ซับ
    subs = sub_chunks()
    subh = []
    srt = []
    for n, (lid, a, b, txt) in enumerate(subs, 1):
        subh.append(f'<div id="sub{n}" class="sub clip" data-start="{a + PRE:.3f}" data-duration="{b - a:.3f}" data-track-index="5"><span>{E(txt)}</span></div>')
        srt.append(f"{n}\n{srt_time(a + PRE)} --> {srt_time(b + PRE)}\n{txt}\n")
    sn = json.dumps({"p": SNAKE_P, "L": SNAKE_L, "eats": SNAKE_EATS})
    tpl = open(os.path.join(HERE, "template.html")).read()
    out = (tpl.replace("%%DUR%%", f"{DUR:.3f}").replace("%%SHOTS%%", "\n".join(body)).replace("%%SUBS%%", "\n".join(subh))
              .replace("%%JS%%", "\n".join(JS)).replace("%%SNAKE%%", sn))
    open(os.path.join(VID, "index.html"), "w").write(out)
    # ไฟล์ตรวจ motion แบ่งช่วง (ตัวตรวจทั้งคลิปส่งข้อมูลกลับไม่ไหว): ช็อตที่ทับช่วง + tween ที่อ้าง element ในช่วงเท่านั้น เวลาเดิม
    os.makedirs(os.path.join(VID, "lint"), exist_ok=True)
    for n, (a, b) in enumerate([(0, 112), (100, 216), (204, 320), (308, DUR)], 1):
        keep = [h for h in body if a - 1 <= float(re.search(r'data-start="([\d.]+)"', h).group(1)) <= b]
        kh = "\n".join(keep)
        ids = set(re.findall(r'id="([^"]+)"', kh)) | {"black"}
        def ok(line):
            if "snakeRun" in line: return "snake" in ids
            for sel in re.findall(r'"([#.][^"]*)"', line):
                tok = re.split(r"[ ,>]", sel)[0]
                if tok.startswith("#") and tok[1:] not in ids: return False
                if tok.startswith(".") and f'class="{tok[1:]}' not in kh and f' {tok[1:]}"' not in kh: return False
            return True
        js = "\n".join(l for l in JS if ok(l))
        part = (tpl.replace("%%DUR%%", f"{min(b, DUR):.3f}").replace("%%SHOTS%%", kh).replace("%%SUBS%%", "")
                   .replace("%%JS%%", js).replace("%%SNAKE%%", sn).replace('src="assets/', 'src="../assets/'))
        open(os.path.join(VID, "lint", f"part{n}.html"), "w").write(part)
    os.makedirs(os.path.join(PROJ, "renders"), exist_ok=True)
    open(os.path.join(PROJ, "renders", "nokia-long-th.srt"), "w").write("\n".join(srt))
    json.dump({"PRE": PRE, "DUR": DUR, "shots": [{"id": f"s{k:02d}", "t": round(s["t"] + PRE, 3), "kind": s["kind"], "im": s.get("im"), "trans": s["trans"]} for k, s in enumerate(SH)],
               "chapters": {n: round(v[0] + PRE, 2) for n, v in CHAP.items()}}, open(os.path.join(HERE, "plan.json"), "w"), ensure_ascii=False, indent=0)
    print(f"shots={len(SH)} subs={len(subs)} dur={DUR}")

if __name__ == "__main__":
    emit()
