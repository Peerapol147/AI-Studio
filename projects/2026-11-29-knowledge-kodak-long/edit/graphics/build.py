#!/usr/bin/env python3
"""สร้างกราฟิก HyperFrames ทั้งหมดของคลิป Kodak จาก ../shots.json

ผลลัพธ์ (ในโฟลเดอร์นี้):
  g-<id>[-<variant>].html  1 ไฟล์ต่อช็อตกราฟิก (root composition แยก เรนเดอร์ทีละไฟล์ได้)
  label.html               ป้ายระบบเดียว (พื้นโปร่งใส) เรนเดอร์ด้วย --batch labels.batch.json
  subtitles.html           ซับทั้งคลิป (พื้นโปร่งใส) — หรือใช้ ../subs.srt
  manifest.json            ช็อต → ไฟล์ → ความยาว → พื้นโปร่งใสไหม
  render-all.sh            เรนเดอร์ทุกไฟล์ลง out/
ตัวเลขทุกตัวตรวจกับ ../../factcheck.md แล้ว (ดูคอมเมนต์ FACT ในแต่ละฟังก์ชัน)
รัน: python3 build.py
"""
import json, os, re, glob, html, math, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from layers import PANEL
import onscreen_rewrite as OS

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = json.load(open(os.path.join(HERE, "..", "shots.json"), encoding="utf-8"))
STILLS_DIR = os.path.join(HERE, "assets", "stills")   # symlink -> ../../stills
BG_DIR = os.path.join(HERE, "assets", "bg")
W, H = 1920, 1080

GOLD, RED, CREAM, TEAL, MUTED, INK = "#F5B700", "#E0352B", "#F4EBDD", "#1FA88F", "#8C8375", "#141110"

FONTS = "".join(
    f"@font-face{{font-family:'{fam}';src:url('assets/fonts/{fn}-{sc}-{w}-normal.woff2') format('woff2');font-weight:{w};unicode-range:{ur};}}"
    for fam, fn, ws in (("Kanit", "kanit", (800,)), ("Plex", "ibm-plex-sans-thai", (400, 600)), ("Mitr", "mitr", (500, 700)))
    for w in ws
    for sc, ur in (("thai", "U+0E01-0E5B,U+200C-200D,U+25CC"), ("latin", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"))
)

BASE_CSS = FONTS + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:transparent}}
body{{font-family:Plex,sans-serif;color:{CREAM}}}
#root{{position:relative;width:100%;height:100%;overflow:hidden}}
.full{{position:absolute;inset:0}}
.scrim{{position:absolute;inset:0;background:rgba(12,10,9,.58)}}
.scrim2{{position:absolute;inset:0;background:rgba(12,10,9,.74)}}
.pscrim{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(12,10,9,0) 25%,rgba(12,10,9,.45) 60%)}}
.pnl{{position:absolute;left:690px;top:170px;width:1190px;height:670px;border-radius:26px;overflow:hidden;background:rgba(16,13,11,.84);box-shadow:0 30px 80px rgba(0,0,0,.6);border:2px solid rgba(245,183,0,.35)}}
.pnlin{{position:absolute;left:0;top:0;width:1920px;height:1080px;transform:scale(.62);transform-origin:0 0}}
.grain{{position:absolute;inset:0;opacity:.13;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='7'/%3E%3C/filter%3E%3Crect width='240' height='240' filter='url(%23n)'/%3E%3C/svg%3E")}}
.vig{{position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(0,0,0,0) 55%,rgba(0,0,0,.65) 100%)}}
.abs{{position:absolute}}
.t-h{{font-family:Kanit;font-weight:800;letter-spacing:0;line-height:1.25;padding-top:.04em}}
.t-b{{font-family:Plex;font-weight:600;line-height:1.4}}
.t-s{{font-family:Plex;font-weight:400;line-height:1.4;color:#CFC4B2}}
.gold{{color:{GOLD}}}.red{{color:{RED}}}.teal{{color:{TEAL}}}.muted{{color:{MUTED}}}
.card{{border-radius:22px;box-shadow:0 30px 80px rgba(0,0,0,.55);overflow:hidden}}
.src{{position:absolute;right:110px;bottom:70px;font:400 26px Plex;color:#B5AA99}}
.tag{{display:inline-block;padding:10px 26px;border-radius:12px;font:600 40px Plex}}
"""


def esc(s):
    return html.escape(s, quote=True)


FALLBACK = {"S05": "S04", "S13": "S28", "S06": None}


def still(sid):
    """คืน path ภาพนิ่ง (assets/stills/...) หรือ None ถ้ายังไม่มี (ลองภาพสำรองใน FALLBACK)"""
    p = _still(sid)
    if not p and FALLBACK.get(sid):
        p = _still(FALLBACK[sid])
    return p


def _still(sid):
    hits = sorted(h for h in glob.glob(os.path.join(STILLS_DIR, f"{sid}*")) if re.match(rf"{sid}[a-z]?-", os.path.basename(h)))
    hits = [h for h in hits if h.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]
    return f"assets/stills/{os.path.basename(hits[0])}" if hits else None


def blurred_bg(sid, dark=0.45, blur=14):
    """ทำภาพพื้นหลังเบลอ+มืดด้วย Pillow ตอน build (ไม่ใช้ CSS filter กับภาพ)"""
    src = still(sid)
    if not src:
        return None
    os.makedirs(BG_DIR, exist_ok=True)
    out = os.path.join(BG_DIR, f"{sid}-b{blur}-d{int(dark*100)}.jpg")
    if not os.path.exists(out):
        from PIL import Image, ImageFilter, ImageEnhance
        im = Image.open(os.path.join(HERE, src)).convert("RGB")
        r = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1))
        l, t = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((l, t, l + W, t + H)).filter(ImageFilter.GaussianBlur(blur))
        im = ImageEnhance.Brightness(im).enhance(dark)
        im.save(out, quality=86)
    return f"assets/bg/{os.path.basename(out)}"


def img(sid, cls="", style="", alt=""):
    p = still(sid)
    if p:
        return f'<img class="{cls}" src="{p}" style="object-fit:cover;{style}" alt="{esc(alt or sid)}">'
    # ยังไม่มีภาพ: กล่องสำรอง (build เตือน)
    MISSING.add(sid)
    lab = {"S06": "กล้องต้นแบบ 1975", "S08": "สิทธิบัตร US 4,131,919"}.get(sid, sid)
    return f'<div class="{cls}" style="background:#3a322c;display:flex;align-items:center;justify-content:center;font:600 34px Plex;color:#9c9182;{style}">[{esc(lab)} · รอภาพ {esc(sid)}]</div>'


MISSING = set()


PANEL_MODE = False


def bg_layers(photo=None, dark=0.42, strong=False):
    """พื้นโปร่งใส: ฟุตเทจ (shots.json "under") วิ่งอยู่ข้างใต้ กราฟิกมีแค่ม่านมืด+grain+vignette ให้อ่านออก"""
    if PANEL_MODE:  # แผงกราฟิก: ฟุตเทจข้างใต้ต้องเห็นชัด ม่านบางแค่ฝั่งแผง
        return '<div class="pscrim"></div><div class="vig"></div>'
    b = blurred_bg(photo, dark) if photo else None
    lay = f'<img class="full" src="{b}" style="object-fit:cover;opacity:.55" alt="">' if b else ''
    return lay + f'<div class="{"scrim2" if strong else "scrim"}"></div><div class="grain"></div><div class="vig"></div>'


class TL:
    """เก็บคำสั่ง GSAP"""

    def __init__(self):
        self.s = []

    def ft(self, sel, frm, to, at):
        self.s.append(f"tl.fromTo({json.dumps(sel)},{json.dumps(frm)},{json.dumps(to)},{at:.3f});")
        return self

    def set(self, sel, to, at):
        self.s.append(f"tl.set({json.dumps(sel)},{json.dumps(to)},{at:.3f});")
        return self

    def js(self, code):
        self.s.append(code)
        return self

    def code(self):
        return "\n".join(self.s)


def IN(tl, sel, at, y=40, d=0.5, x=0, s=None):
    frm = {"opacity": 0, "y": y, "x": x}
    to = {"opacity": 1, "y": 0, "x": 0, "duration": d, "ease": "power3.out"}
    if s is not None:
        frm["scale"], to["scale"] = s, 1
    tl.ft(sel, frm, to, at)


def KBURNS(tl, sel, dur, a=1.0, b=1.08, x0=0, x1=0, y0=0, y1=0):
    tl.ft(sel, {"scale": a, "xPercent": x0, "yPercent": y0}, {"scale": b, "xPercent": x1, "yPercent": y1, "duration": dur, "ease": "none"}, 0)


def rewrite(gid, body):
    """ข้อความบนจอฉบับภาษาพูด (onscreen_rewrite.py) — ข้อความเดิมต้องเจอในไฟล์"""
    for old, new in OS.GRAPHIC.get(gid, []):
        if old in body:
            body = body.replace(old, new)
        else:
            NOTFOUND.append((gid, old))
    return body


NOTFOUND = []


def page(name, dur, body, tl, css="", alpha=False, title=""):
    bgcss = ""  # ทุกไฟล์พื้นโปร่งใส (เรนเดอร์ --format mov) วางทับฟุตเทจ
    doc = f"""<!doctype html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1920, height=1080">
<title>{esc(title or name)}</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>{BASE_CSS}{bgcss}{css}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur:.2f}" data-width="1920" data-height="1080">
<div id="stage" class="clip full" data-start="0" data-duration="{dur:.2f}" data-track-index="0">
{body}
</div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
{tl.code()}
document.querySelectorAll('.cnt').forEach(el=>{{const to=+el.dataset.to,fr=+(el.dataset.from||0),dec=+(el.dataset.dec||0),at=+(el.dataset.at||0),du=+(el.dataset.dur||1.2);
 const f=v=>v.toLocaleString('en-US',{{minimumFractionDigits:dec,maximumFractionDigits:dec}});const o={{v:fr}};el.textContent=f(fr);
 tl.fromTo(o,{{v:fr}},{{v:to,duration:du,ease:'power2.out',onUpdate:()=>{{el.textContent=f(o.v)}}}},at);}});
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
    os.makedirs(os.path.join(HERE, "g"), exist_ok=True)
    doc = doc.replace('src="assets/', 'src="../assets/').replace("url('assets/", "url('../assets/")
    open(os.path.join(HERE, "g", name), "w", encoding="utf-8").write(doc)


def filmstrip(cls="fs"):
    holes = "".join(f'<rect x="{i*64+14}" y="10" width="34" height="22" rx="5"/>' for i in range(40))
    return (f'<svg class="abs {cls}" width="2600" height="42" viewBox="0 0 2600 42"><rect width="2600" height="42" fill="#0a0807"/>'
            f'<g fill="#2d2723">{holes}</g></svg>')


KEY_SVG = """<svg viewBox="0 0 220 520" width="{w}" height="{h}"><g fill="{c}">
<circle cx="110" cy="110" r="100"/><circle cx="110" cy="110" r="52" fill="{hole}"/>
<rect x="92" y="200" width="36" height="300" rx="10"/><rect x="128" y="380" width="62" height="30" rx="6"/>
<rect x="128" y="440" width="46" height="30" rx="6"/></g></svg>"""


def key_svg(w=150, c=GOLD, hole=INK):
    return KEY_SVG.format(w=w, h=int(w * 520 / 220), c=c, hole=hole)


# ======================= กราฟิกแต่ละตัว =======================
G = {}


def reg(gid):
    def d(f):
        G[gid] = f
        return f
    return d


CHAPTERS = {  # FACT: ช่วงปีตาม research/factcheck
    "G-CH01": (1, "“แค่กดปุ่ม”", "1881 – 1900", GOLD),
    "G-CH02": (2, "เครื่องผลิตเงิน", "1900 – 1976", GOLD),
    "G-CH03": (3, "กล้องในลิ้นชัก", "1975 – 1978", GOLD),
    "G-CH04": (4, "ยังมีเวลา", "1981", GOLD),
    "G-CH05": (5, "บ้านของ Kodak", "1984", GOLD),
    "G-CH06": (6, "เบอร์ 1 ที่ไม่ทำเงิน", "1991 – 2005", GOLD),
    "G-CH07": (7, "ตีสองทาง", "2007", RED),
    "G-CH08": (8, "ล้มละลาย", "19 มกราคม 2012", RED),
    "G-CH09": (9, "อีกเจ้าที่รอด", "Fujifilm · 2000 – 2007", TEAL),
    "G-CH10": (10, "พลาดตรงไหน", "", GOLD),
    "G-CH11": (11, "บทส่งท้าย", "", GOLD),
}


def chapter(gid, dur, p):
    n, title, years, col = CHAPTERS[gid]
    body = bg_layers(strong=True) + filmstrip("fs1") + filmstrip("fs2") + f"""
<div class="abs" id="num" style="right:150px;top:250px;font:800 520px/1 Kanit;color:{col};opacity:.10">{n:02d}</div>
<div class="abs" id="lab" style="left:170px;top:400px;font:600 44px Plex;color:{col};letter-spacing:.06em">บทที่ {n}</div>
<div class="abs t-h" id="ttl" style="left:166px;top:460px;font-size:150px;color:{CREAM}">{esc(title)}</div>
<div class="abs" id="bar" style="left:170px;top:680px;width:520px;height:8px;background:{col};transform-origin:left"></div>
<div class="abs" id="yrs" style="left:170px;top:712px;font:600 52px Plex;color:#D9CDB8">{esc(years)}</div>"""
    css = ".fs1{left:0;top:58px}.fs2{left:0;bottom:58px}"
    tl = TL()
    tl.ft(".fs1", {"x": 0}, {"x": -640, "duration": dur, "ease": "none"}, 0)
    tl.ft(".fs2", {"x": -640}, {"x": 0, "duration": dur, "ease": "none"}, 0)
    tl.ft("#num", {"opacity": 0, "x": 120}, {"opacity": .10, "x": 0, "duration": .7, "ease": "power3.out"}, 0)
    tl.ft("#ttl", {"opacity": 0, "x": 180, "skewX": -12}, {"opacity": 1, "x": 0, "skewX": 0, "duration": .45, "ease": "expo.out"}, .08)
    IN(tl, "#lab", .05, y=20, d=.35)
    tl.ft("#bar", {"scaleX": 0}, {"scaleX": 1, "duration": .6, "ease": "power3.inOut"}, .25)
    IN(tl, "#yrs", .4, y=20, d=.4)
    return body, tl, css, False


for _g in CHAPTERS:
    G[_g] = (lambda g: (lambda gid, dur, p: chapter(g, dur, p)))(_g)


def keycard(n):
    def f(gid, dur, p):
        slots = "".join(
            f'<div class="abs slot" id="slot{i}" style="left:{690+i*190}px;top:740px">{key_svg(120, GOLD if i < n else "#3b332d", INK)}</div>'
            for i in range(3))
        body = bg_layers() + f"""
<div class="abs" id="glow" style="left:660px;top:120px;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle,rgba(245,183,0,.35),rgba(245,183,0,0) 70%)"></div>
<div class="abs" id="bigkey" style="left:880px;top:130px">{key_svg(160)}</div>
<div class="abs t-b" id="kt" style="left:0;width:1920px;top:560px;text-align:center;font-size:64px">กุญแจแห่งความผิดพลาด</div>
<div class="abs t-h" id="kn" style="left:0;width:1920px;top:635px;text-align:center;font-size:96px;color:{GOLD}">ครั้งที่ {n}</div>
{slots}"""
        tl = TL()
        tl.ft("#bigkey", {"rotation": -200, "scale": .3, "opacity": 0, "transformOrigin": "50% 25%"}, {"rotation": 0, "scale": 1, "opacity": 1, "duration": .7, "ease": "back.out(1.6)"}, 0)
        tl.ft("#glow", {"opacity": 0, "scale": .6}, {"opacity": 1, "scale": 1, "duration": .8, "ease": "power2.out"}, .1)
        IN(tl, "#kt", .3, d=.4)
        IN(tl, "#kn", .45, d=.4, s=1.3)
        for i in range(3):
            tl.ft(f"#slot{i}", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": .3}, .6 + i * .08)
        tl.ft(f"#slot{n-1}", {"scale": 1.6}, {"scale": 1, "duration": .5, "ease": "back.out(2)"}, .95)
        return body, tl, "", False
    return f


for _n in (1, 2, 3):
    G[f"G-KEY{_n}"] = keycard(_n)


@reg("G-TITLE")
def title(gid, dur, p):
    body = bg_layers("S06", .3) + filmstrip("fs1") + f"""
<div class="abs" id="kick" style="left:0;width:1920px;top:300px;text-align:center;font:600 46px Plex;color:{GOLD};letter-spacing:.08em">ไล่ทีละช่วง</div>
<div class="abs t-h" id="t1" style="left:0;width:1920px;top:370px;text-align:center;font-size:120px">ทำไม Kodak ล้มละลาย</div>
<div class="abs t-h" id="t2" style="left:0;width:1920px;top:520px;text-align:center;font-size:84px;color:{GOLD}">ทั้งที่คิดกล้องดิจิทัลเอง</div>
<div class="abs t-b" id="t3" style="left:0;width:1920px;top:690px;text-align:center;font-size:40px;color:#CFC4B2">+ อีกบริษัทที่โดนแบบเดียวกัน แต่รอด (ดูตอนท้าย)</div>"""
    css = ".fs1{left:0;bottom:70px}"
    tl = TL()
    tl.ft(".fs1", {"x": -640}, {"x": 0, "duration": dur, "ease": "none"}, 0)
    IN(tl, "#kick", 0, y=20, d=.3)
    tl.ft("#t1", {"opacity": 0, "scale": 1.25}, {"opacity": 1, "scale": 1, "duration": .5, "ease": "expo.out"}, .1)
    IN(tl, "#t2", .4, d=.45)
    IN(tl, "#t3", 1.2, y=20, d=.4)
    return body, tl, css, False


@reg("G-TIMER23")
def timer23(gid, dur, p):
    # FACT: บันทึกรูปเดียวลงเทป 23 วิ (Wikipedia Sasson)
    reels = "".join(f'<div class="abs reel" id="r{i}" style="left:{620+i*480}px;top:360px;width:200px;height:200px;border-radius:50%;border:16px solid #d8cdb9;background:repeating-conic-gradient(#2a2420 0 20deg,#d8cdb9 20deg 24deg)"></div>' for i in range(2))
    body = bg_layers() + f"""
<div class="abs card" id="cas" style="left:460px;top:250px;width:1000px;height:420px;background:linear-gradient(#3b332c,#26201c);border:4px solid #50463d"></div>
<div class="abs" style="left:560px;top:290px;width:800px;height:70px;border-radius:10px;background:{GOLD};opacity:.85"></div>
{reels}
<div class="abs" style="left:880px;top:420px;width:160px;height:80px;border-radius:8px;background:#120f0d"></div>
<div class="abs t-h" id="cnt" style="left:0;width:1920px;top:720px;text-align:center;font-size:170px;font-variant-numeric:tabular-nums">0</div>
<div class="abs t-b" id="unit" style="left:0;width:1920px;top:910px;text-align:center;font-size:44px;color:{GOLD}">วินาที · ต่อรูปเดียว</div>"""
    tl = TL()
    IN(tl, "#cas", 0, y=30, d=.4)
    tl.ft(".reel", {"rotation": 0}, {"rotation": 360 * dur / 1.6, "duration": dur, "ease": "none"}, 0)
    run = max(dur - 1.0, 2.0)
    tl.js(f"const c={{v:0}};tl.fromTo(c,{{v:0}},{{v:23,duration:{run:.2f},ease:'none',onUpdate:()=>{{document.getElementById('cnt').textContent=Math.floor(c.v)}}}},0.2);")
    tl.ft("#cnt", {"color": CREAM}, {"color": GOLD, "duration": .2}, run + .2)
    IN(tl, "#unit", .3, y=20, d=.4)
    return body, tl, "", False


@reg("G-CRT")
def crt(gid, dur, p):
    mode = p.get("mode", "cold")
    # ภาพจำลองความละเอียดต่ำ (ไม่ใช่ภาพแรกของ Sasson จริง)
    src = still("S25")
    pix = (f'<img id="pic" src="{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;image-rendering:pixelated;filter:grayscale(1) contrast(1.1)">'
           if src else '<div id="pic" style="position:absolute;inset:0;background:#777"></div>')
    # NOTE: grayscale บนภาพจำลองในจอ = ส่วนหนึ่งของกราฟิก (ภาพ 100x100 ทำจาก build ด้านล่าง)
    small = pixel_thumb("S25", 100)
    if small:
        pix = f'<img id="pic" src="{small}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;image-rendering:pixelated">'
    wire = ""
    if mode == "wire":
        wire = f"""<div class="abs card" id="deck" style="left:170px;top:640px;width:360px;height:160px;background:#2c2622;border:3px solid #4b4038"></div>
<div class="abs t-s" style="left:200px;top:820px;font-size:30px">เครื่องอ่านเทป</div>
<div class="abs" id="wire" style="left:530px;top:715px;width:250px;height:8px;background:{GOLD};transform-origin:left"></div>"""
    body = bg_layers() + wire + f"""
<div class="abs" id="tv" style="left:{700 if mode=='wire' else 560}px;top:170px;width:800px;height:640px;border-radius:40px;background:#2b2520;border:6px solid #4a4038;box-shadow:0 40px 90px rgba(0,0,0,.6)">
 <div id="scr" style="position:absolute;left:60px;top:60px;width:560px;height:460px;border-radius:48px/36px;overflow:hidden;background:#0d0d0d">
  <div id="rev" style="position:absolute;inset:0;overflow:hidden">{pix}</div>
  <div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.35) 0 3px,rgba(0,0,0,0) 3px 6px)"></div>
  <div style="position:absolute;inset:0;background:radial-gradient(ellipse,rgba(255,255,255,.08),rgba(0,0,0,.6) 90%)"></div>
 </div>
 <div style="position:absolute;right:50px;top:110px;width:70px;height:70px;border-radius:50%;background:#3d342d;border:4px solid #5a4e44"></div>
 <div style="position:absolute;right:50px;top:220px;width:70px;height:70px;border-radius:50%;background:#3d342d;border:4px solid #5a4e44"></div>
</div>
<div class="src">ภาพจำลอง</div>"""
    tl = TL()
    if mode == "wire":
        IN(tl, "#deck", 0, d=.4)
        tl.ft("#wire", {"scaleX": 0}, {"scaleX": 1, "duration": .6, "ease": "power2.inOut"}, .4)
    tl.ft("#tv", {"scale": 1.0}, {"scale": 1.1, "duration": dur, "ease": "none"}, 0)
    if mode == "blur":
        tl.set("#rev", {"clipPath": "inset(0% 0 0 0)"}, 0)
    else:
        t0 = .9 if mode == "wire" else .3
        tl.ft("#rev", {"clipPath": "inset(0 0 100% 0)"}, {"clipPath": "inset(0 0 0% 0)", "duration": max(dur - t0 - .8, 1.5), "ease": "steps(25)"}, t0)
    return body, tl, "", False


def pixel_thumb(sid, n):
    """ย่อภาพเป็น n×n ขาวดำ (ภาพจำลองของกล้อง 100×100 จุด)"""
    src = still(sid)
    if not src:
        MISSING.add(sid)
        return None
    os.makedirs(BG_DIR, exist_ok=True)
    out = os.path.join(BG_DIR, f"{sid}-px{n}.png")
    if not os.path.exists(out):
        from PIL import Image, ImageOps
        im = Image.open(os.path.join(HERE, src)).convert("L")
        im = ImageOps.fit(im, (n, n))
        im = im.resize((560, 560), Image.NEAREST)
        im.save(out)
    return f"assets/bg/{os.path.basename(out)}"


@reg("G-37Y")
def y37(gid, dur, p):
    to = p.get("to", "2012")
    gap = p.get("gap", "37 ปี")
    gap_html = re.sub(r"^(\d+)", lambda m: f'<span class="cnt" data-to="{m.group(1)}" data-at="0.9" data-dur="1.3">{m.group(1)}</span>', esc(gap))
    # FACT: 1975 → ยื่นล้มละลาย 19 ม.ค. 2012 = 37 ปี; 1975 → 2026 = 51 ปี ("50 กว่าปี")
    body = bg_layers() + f"""
<div class="abs t-h" id="a" style="left:230px;top:430px;font-size:150px">1975</div>
<div class="abs t-h" id="b" style="right:230px;top:430px;font-size:150px;color:{RED if to=='2012' else GOLD}">{esc(to)}</div>
<div class="abs" id="ln" style="left:690px;top:520px;width:540px;height:10px;background:{GOLD};transform-origin:left"></div>
<div class="abs" id="ar" style="left:1215px;top:500px;width:0;height:0;border-left:44px solid {GOLD};border-top:25px solid transparent;border-bottom:25px solid transparent"></div>
<div class="abs t-h" id="gap" style="left:690px;width:540px;top:350px;text-align:center;font-size:84px;color:{GOLD}">{gap_html}</div>
<div class="abs t-s" id="cap1" style="left:230px;top:620px;font-size:36px">กล้องดิจิทัลตัวแรก</div>
<div class="abs t-s" id="cap2" style="right:230px;top:620px;font-size:36px;text-align:right">{'ยื่นล้มละลาย' if to=='2012' else 'ใช้กันทุกวัน'}</div>"""
    tl = TL()
    IN(tl, "#a", 0, x=-60, y=0, d=.4)
    IN(tl, "#cap1", .2, y=20, d=.4)
    tl.ft("#ln", {"scaleX": 0}, {"scaleX": 1, "duration": 1.4, "ease": "power2.inOut"}, .4)
    tl.ft("#ar", {"opacity": 0}, {"opacity": 1, "duration": .2}, 1.7)
    IN(tl, "#gap", .9, y=20, d=.5, s=.8)
    IN(tl, "#b", 1.7, x=60, y=0, d=.4)
    IN(tl, "#cap2", 1.9, y=20, d=.4)
    return body, tl, "", False


@reg("G-HOOK")
def hook(gid, dur, p):
    body = bg_layers() + f"""
<div class="abs card" id="ph" style="left:360px;top:150px;width:1200px;height:780px">{img('S06', 'full', 'width:100%;height:100%')}</div>
<svg class="abs" id="q" style="left:1360px;top:90px" width="320" height="420" viewBox="0 0 320 420"><path id="qp" d="M70 120 C70 30 250 20 250 120 C250 190 160 190 160 270" fill="none" stroke="{GOLD}" stroke-width="34" stroke-linecap="round"/><circle cx="160" cy="360" r="24" fill="{GOLD}"/></svg>"""
    tl = TL()
    tl.ft("#ph", {"scale": 1}, {"scale": 1.1, "duration": dur, "ease": "none"}, 0)
    tl.js("const L=document.getElementById('qp').getTotalLength();")
    tl.js("tl.fromTo('#qp',{strokeDasharray:L,strokeDashoffset:L},{strokeDashoffset:0,duration:.8,ease:'power2.inOut'},0.6);")
    tl.ft("#q", {"opacity": 0}, {"opacity": 1, "duration": .1}, .6)
    return body, tl, "", False


@reg("G-MAP-ROC")
def map_roc(gid, dur, p):
    return usmap(dur, roc=True, la=False)


@reg("G-MAP-US")
def map_us(gid, dur, p):
    return usmap(dur, roc=True, la=True)


def usmap(dur, roc, la):
    # แผนที่สหรัฐแบบย่อ (รูปทรงประมาณ วาดเอง) — ไม่ใช่แผนที่ทางการ
    us = ("M120 210 L300 170 L520 160 L760 170 L980 175 L1130 150 L1250 120 L1330 150 L1300 230 L1250 290 L1230 350 L1190 420 "
          "L1120 470 L1080 560 L1120 650 L1080 680 L1020 600 L900 580 L800 610 L720 690 L640 640 L560 570 L430 560 L330 520 L210 470 L140 400 L100 300 Z")
    pins = ""
    if roc:
        pins += f'<g id="proc"><circle cx="1180" cy="235" r="16" fill="{GOLD}"/><circle class="ring" cx="1180" cy="235" r="16" fill="none" stroke="{GOLD}" stroke-width="5"/></g>'
    if la:
        pins += f'<g id="pla"><circle cx="210" cy="460" r="16" fill="{TEAL}"/><circle class="ring2" cx="210" cy="460" r="16" fill="none" stroke="{TEAL}" stroke-width="5"/></g>'
        pins += f'<path id="arc" d="M1180 235 Q700 40 210 460" fill="none" stroke="#e8dcc6" stroke-width="5" stroke-dasharray="14 12"/>'
    labels = ""
    if roc:
        labels += f'<div class="abs t-b" id="lroc" style="left:{1180*1.2+250}px;top:{235*1.2+60}px;font-size:44px">Rochester<br><span class="gold" style="font-size:32px">{"บ้านของ Kodak" if la else "นิวยอร์ก · สหรัฐอเมริกา"}</span></div>'
    if la:
        labels += f'<div class="abs t-b" id="lla" style="left:{210*1.2+120}px;top:{460*1.2+150}px;font-size:44px">Los Angeles<br><span class="teal" style="font-size:32px">โอลิมปิก 1984 · Fuji</span></div>'
    body = bg_layers() + f"""
<div class="abs" id="mapw" style="left:250px;top:120px;width:{1400*1.2}px;height:{800*1.2}px">
<svg width="100%" height="100%" viewBox="0 0 1400 800"><path d="{us}" fill="#2e2824" stroke="#6b5e52" stroke-width="4"/>{pins}</svg></div>{labels}
<div class="src">แผนที่โดยประมาณ</div>"""
    tl = TL()
    if not la:
        tl.ft("#mapw", {"scale": .85, "transformOrigin": "78% 30%"}, {"scale": 1.25, "duration": dur, "ease": "power1.inOut"}, 0)
    else:
        tl.ft("#mapw", {"scale": .95}, {"scale": 1.0, "duration": dur, "ease": "none"}, 0)
    if roc:
        tl.ft("#proc", {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0, "duration": .4, "ease": "bounce.out"}, .3)
        tl.ft(".ring", {"attr": {"r": 16}, "opacity": 1}, {"attr": {"r": 60}, "opacity": 0, "duration": 1.2}, .6)
        IN(tl, "#lroc", .5, y=20, d=.4)
    if la:
        tl.js("const A=document.getElementById('arc').getTotalLength();")
        tl.ft("#pla", {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0, "duration": .4, "ease": "bounce.out"}, 1.1)
        tl.ft(".ring2", {"attr": {"r": 16}, "opacity": 1}, {"attr": {"r": 60}, "opacity": 0, "duration": 1.2}, 1.4)
        IN(tl, "#lla", 1.3, y=20, d=.4)
    return body, tl, "", False


@reg("G-KODAKWORD")
def kodakword(gid, dur, p):
    # FACT: Eastman ตั้งชื่อเป็นคำที่ไม่มีความหมาย (Britannica/IEEE) — ฟอนต์ธรรมดา ไม่เลียนโลโก้
    letters = "".join(f'<span class="ltr" style="display:inline-block">{c}</span>' for c in "KODAK")
    body = bg_layers("S02", .35) + f"""
<div class="abs t-h" id="word" style="left:0;width:1920px;top:330px;text-align:center;font-size:260px;letter-spacing:.12em">{letters}</div>
<div class="abs t-b" id="sub" style="left:0;width:1920px;top:660px;text-align:center;font-size:56px;color:{GOLD}">คำที่คิดขึ้นเอง · ไม่มีความหมาย</div>
<div class="abs t-s" id="yr" style="left:0;width:1920px;top:760px;text-align:center;font-size:38px">1888</div>"""
    tl = TL()
    tl.js("tl.fromTo('.ltr',{y:-500,opacity:0},{y:0,opacity:1,duration:.5,ease:'bounce.out',stagger:.12},0);")
    IN(tl, "#sub", 1.1, d=.4)
    IN(tl, "#yr", 1.3, y=20, d=.4)
    return body, tl, "", False


@reg("G-LOOP1888")
def loop1888(gid, dur, p):
    # FACT: ส่งกล้องทั้งตัวกลับ บริษัทล้าง อัด ใส่ฟิล์มใหม่ ส่งคืน (Wikipedia Kodak)
    steps = [("ซื้อกล้อง", "พร้อมฟิล์ม", 0.0), ("ถ่ายจนหมดม้วน", "กดชัตเตอร์", 0.4), ("ส่งกล้องกลับ", "ทั้งตัว", 0.6), ("บริษัทล้าง·อัดรูป", "ใส่ฟิล์มม้วนใหม่", 2.9), ("ส่งกล้องคืน", "พร้อมรูป", 5.8)]
    cx, cy, R = 960, 560, 330
    nodes, js = "", TL()
    for i, (a, b, at) in enumerate(steps):
        ang = -math.pi / 2 + i * 2 * math.pi / len(steps)
        x, y = cx + R * math.cos(ang), cy + R * math.sin(ang)
        nodes += f'<div class="abs node" id="n{i}" style="left:{x-170:.0f}px;top:{y-62:.0f}px;width:340px;height:124px;border-radius:20px;background:#2d2621;border:3px solid {GOLD};text-align:center;padding-top:14px"><div class="t-b" style="font-size:38px">{a}</div><div class="t-s" style="font-size:28px">{b}</div></div>'
        IN(js, f"#n{i}", at, y=30, d=.4, s=.8)
    body = bg_layers() + f"""
<svg class="abs" style="left:0;top:0" width="1920" height="1080"><circle id="ring" cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#5a4c40" stroke-width="6" stroke-dasharray="18 14"/></svg>
<div class="abs t-h" id="mid" style="left:{cx-200}px;top:{cy-50}px;width:400px;text-align:center;font-size:64px;color:{GOLD}">1888</div>{nodes}"""
    js.ft("#ring", {"rotation": 0, "transformOrigin": "50% 50%"}, {"rotation": 90, "duration": dur, "ease": "none"}, 0)
    IN(js, "#mid", 0, d=.3)
    return body, js, "", False


@reg("G-SLOGAN")
def slogan(gid, dur, p):
    body = bg_layers("S03", .3) + f"""
<div class="abs" style="left:240px;top:250px;font:800 260px/1 Kanit;color:{GOLD};opacity:.5">“</div>
<div class="abs t-h" id="q1" style="left:0;width:1920px;top:360px;text-align:center;font-size:110px">คุณแค่กดปุ่ม</div>
<div class="abs t-h" id="q2" style="left:0;width:1920px;top:500px;text-align:center;font-size:110px;color:{GOLD}">ที่เหลือเราจัดการเอง</div>
<div class="abs t-s" id="en" style="left:0;width:1920px;top:690px;text-align:center;font-size:40px;font-style:italic">“You press the button, we do the rest.”</div>
<div class="src">สโลแกน Kodak ยุคแรก (ราวปี 1888-1889)</div>"""
    tl = TL()
    IN(tl, "#q1", 0, d=.4)
    IN(tl, "#q2", .5, d=.4)
    IN(tl, "#en", 1.0, y=20, d=.4)
    return body, tl, "", False


@reg("G-PRICE")
def price(gid, dur, p):
    # FACT: Brownie ก.พ. 1900 ราคา $1, ฟิล์ม 15 เซนต์ (Wikipedia Brownie; fi.edu)
    body = bg_layers("S05", .5) + f"""
<div class="abs card" id="ad" style="left:250px;top:120px;width:720px;height:840px">{img('S05', 'full', 'width:100%;height:100%')}</div>
<div class="abs" id="tag1" style="left:1080px;top:230px;transform-origin:50% 0">
 <div style="width:520px;height:240px;border-radius:26px;background:{GOLD};color:{INK};text-align:center;padding-top:22px;box-shadow:0 20px 50px rgba(0,0,0,.5)">
 <div style="font:600 40px Plex">กล้อง Brownie</div><div style="font:800 120px/1.05 Kanit">$1</div></div></div>
<div class="abs" id="tag2" style="left:1150px;top:560px;transform-origin:50% 0">
 <div style="width:440px;height:220px;border-radius:26px;background:{CREAM};color:{INK};text-align:center;padding-top:20px;box-shadow:0 20px 50px rgba(0,0,0,.5)">
 <div style="font:600 38px Plex">ฟิล์มม้วนละ</div><div style="font:800 104px/1.05 Kanit">15¢</div></div></div>
<div class="src">ปี 1900</div>"""
    tl = TL()
    tl.ft("#ad", {"scale": 1}, {"scale": 1.05, "duration": dur, "ease": "none"}, 0)
    tl.ft("#tag1", {"rotation": -25, "opacity": 0}, {"rotation": 0, "opacity": 1, "duration": .9, "ease": "elastic.out(1,.4)"}, .2)
    tl.ft("#tag2", {"rotation": 25, "opacity": 0}, {"rotation": 0, "opacity": 1, "duration": .9, "ease": "elastic.out(1,.4)"}, 1.4)
    return body, tl, "", False


TIMELINE_PTS = [(1881, "ก่อตั้ง"), (1888, "กล้อง Kodak"), (1900, "Brownie"), (1975, "กล้องดิจิทัลต้นแบบ"), (1981, "รายงานดิจิทัล"),
                (1984, "โอลิมปิก LA"), (1991, "DCS-100"), (2000, "ยุคดิจิทัล"), (2004, "เบอร์ 1 กล้องดิจิทัล"), (2007, "iPhone"), (2012, "ยื่นล้มละลาย")]


@reg("G-TIMELINE")
def timeline(gid, dur, p):
    focus = [int(x) for x in str(p.get("focus", "1900")).split(",")]
    x0, step = 240, 430  # ระยะเท่ากันต่อเหตุการณ์ (ไม่ใช่สเกลเวลา) กล้องเลื่อนตาม
    span = step * (len(TIMELINE_PTS) - 1)
    idx = {y: i for i, (y, _) in enumerate(TIMELINE_PTS)}
    def X(y):
        return x0 + idx[y] * step
    pts = ""
    for y, t in TIMELINE_PTS:
        hot = y in focus
        col = RED if (hot and y == 2012) else (GOLD if hot else "#8a7d6e")
        pts += (f'<div class="abs pt{" hot" if hot else ""}" style="left:{X(y)-12:.0f}px;top:528px;width:24px;height:24px;border-radius:50%;background:{col}"></div>'
                f'<div class="abs" style="left:{X(y)-160:.0f}px;width:320px;top:{430 if hot else 455}px;text-align:center;font:800 {64 if hot else 40}px Kanit;color:{col}">{y}</div>'
                f'<div class="abs" style="left:{X(y)-160:.0f}px;width:320px;top:580px;text-align:center;font:600 {34 if hot else 26}px Plex;color:{CREAM if hot else "#9c9182"}">{t}</div>')
    body = bg_layers() + f"""
<div class="abs" id="track" style="left:0;top:0;width:{x0*2+span}px;height:1080px">
<div class="abs" style="left:{x0}px;top:537px;width:{span}px;height:6px;background:#4d4239"></div>{pts}</div>"""
    tl = TL()
    a = max(0, X(focus[0]) - 700)
    b = max(0, X(focus[-1]) - (1220 if len(focus) > 1 else 700))
    if len(focus) == 1:
        a, b = max(0, X(focus[0]) - 1300), max(0, X(focus[0]) - 900)
    tl.ft("#track", {"x": -a}, {"x": -b, "duration": dur, "ease": "power2.inOut"}, 0)
    tl.ft(".hot", {"scale": 0}, {"scale": 1.4, "duration": .5, "ease": "back.out(3)", "stagger": .6}, .3)
    return body, tl, "", False


@reg("G-MONEY")
def money(gid, dur, p):
    st = int(p.get("step", 1))
    # FACT: กล้องกำไรน้อย กำไรจากฟิล์ม น้ำยา กระดาษ (Wikipedia Kodak razor-and-blades)
    items = [("ฟิล์ม", 640), ("น้ำยาล้างรูป", 960), ("กระดาษอัดรูป", 1280)]
    body = bg_layers()
    body += f"""<div class="abs card" id="cam" style="left:140px;top:300px;width:360px;height:300px;background:#2d2621;border:3px solid #5b4d41;text-align:center;padding-top:24px">
{img('S04', '', 'width:300px;height:170px;border-radius:12px')}<div class="t-b" style="font-size:44px">กล้อง</div></div>
<div class="abs t-b" id="camp" style="left:140px;top:620px;width:360px;text-align:center;font-size:36px;color:#b8ab97">กำไรน้อย</div>"""
    if st >= 2:
        for i, (n, x) in enumerate(items):
            body += f'<div class="abs card it" id="it{i}" style="left:{x-140}px;top:300px;width:280px;height:200px;background:#3a2f22;border:3px solid {GOLD};text-align:center;padding-top:60px"><div class="t-b" style="font-size:40px">{n}</div></div>'
            body += f'<div class="abs arr" id="ar{i}" style="left:{x-4}px;top:510px;width:8px;height:170px;background:{GOLD};transform-origin:top"></div>'
        body += f'<div class="abs card" id="k" style="left:560px;top:690px;width:800px;height:170px;background:{GOLD};color:{INK};text-align:center;padding-top:28px"><div style="font:800 84px Kanit">Kodak</div></div>'
        body += f'<div class="abs t-b" id="ks" style="left:560px;top:880px;width:800px;text-align:center;font-size:36px;color:{GOLD}">ขายเองทั้งหมด</div>'
    if st >= 3:
        body += f'<svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="loop" d="M1360 780 C1760 780 1760 250 1440 250" fill="none" stroke="{GOLD}" stroke-width="6" stroke-dasharray="16 12"/></svg>'
        for i in range(6):
            body += f'<div class="abs coin" id="c{i}" style="left:0;top:0;width:54px;height:54px;border-radius:50%;background:{GOLD};border:4px solid #ffdf6e;color:{INK};font:800 30px/46px Kanit;text-align:center">$</div>'
    if st >= 4:
        body += f'<svg class="abs" id="crack" style="left:560px;top:690px" width="800" height="170"><path d="M380 0 L350 50 L420 80 L370 130 L400 170" fill="none" stroke="{INK}" stroke-width="10"/></svg>'
        body += f'<div class="abs t-h" id="qm" style="left:1500px;top:640px;font-size:220px;color:{RED}">?</div>'
    tl = TL()
    now = 0.0 if st == 1 else -9  # ของจากขั้นก่อน = ขึ้นทันที
    if st == 1:
        IN(tl, "#cam", 0, d=.4)
        IN(tl, "#camp", 1.6, y=20, d=.4)
    if st == 2:
        for i in range(3):
            IN(tl, f"#it{i}", .2 + i * .9, d=.4)
            tl.ft(f"#ar{i}", {"scaleY": 0}, {"scaleY": 1, "duration": .4}, 3.4 + i * .15)
        IN(tl, "#k", 3.8, d=.4, s=.8)
        IN(tl, "#ks", 4.3, y=20, d=.4)
    if st >= 3:
        tl.js("const P=document.getElementById('loop');const LL=P.getTotalLength();")
        tl.js(f"document.querySelectorAll('.coin').forEach((c,i)=>{{const o={{t:0}};tl.fromTo(o,{{t:0}},{{t:1,duration:1.6,ease:'none',repeat:{max(int(dur/1.6),1)},onUpdate:()=>{{const q=P.getPointAtLength(LL*((o.t+i/6)%1));c.style.transform='translate('+(q.x-27)+'px,'+(q.y-27)+'px)';}}}},0);}});")
    if st == 3:
        tl.ft("#k", {"scale": 1}, {"scale": 1.06, "duration": .3, "yoyo": True, "repeat": 3}, .5)
    if st == 4:
        tl.ft("#crack", {"opacity": 0}, {"opacity": 1, "duration": .15}, .6)
        tl.ft("#k", {"x": -6}, {"x": 6, "duration": .06, "repeat": 9, "yoyo": True}, .6)
        IN(tl, "#qm", 1.2, d=.4, s=1.6)
    return body, tl, "", False


@reg("G-RAZOR")
def razor(gid, dur, p):
    st = int(p.get("step", 1))
    # FACT: Wikipedia Kodak เรียกโมเดลนี้ว่า razor and blades
    handle = f'<svg viewBox="0 0 300 520" width="300" height="520"><rect x="40" y="0" width="220" height="70" rx="14" fill="#cfc4b2"/><rect x="128" y="70" width="44" height="430" rx="22" fill="{"#8a7d6e" if st>=4 else GOLD}"/></svg>'
    blade = '<svg viewBox="0 0 240 90" width="240" height="90"><rect x="0" y="0" width="240" height="90" rx="8" fill="#d9dde0"/><rect x="40" y="35" width="160" height="20" rx="10" fill="#141110"/></svg>'
    film = f'<svg viewBox="0 0 240 90" width="240" height="90"><rect width="240" height="90" rx="10" fill="{GOLD}"/><g fill="#141110">' + "".join(f'<rect x="{12+i*28}" y="8" width="14" height="12" rx="2"/><rect x="{12+i*28}" y="70" width="14" height="12" rx="2"/>' for i in range(8)) + '</g></svg>'
    item = film if st >= 2 else blade
    body = bg_layers()
    body += f'<div class="abs" id="hd" style="left:380px;top:230px">{handle}</div>'
    body += f'<div class="abs t-b" id="hl" style="left:300px;top:790px;width:460px;text-align:center;font-size:40px">{"กล้อง = ด้าม" if st>=2 else "ด้าม: แทบแจกฟรี"}</div>'
    if st <= 2:
        for i in range(5):
            body += f'<div class="abs bl" id="b{i}" style="left:{1000+(i%2)*60}px;top:{180+i*120}px">{item}</div>'
        body += f'<div class="abs t-b" id="bll" style="left:1000px;top:820px;width:600px;font-size:40px;color:{GOLD}">{"ฟิล์ม = ใบมีด · กำไรสูง" if st==2 else "ใบมีด: ซื้อตลอดชีวิต"}</div>'
    if st == 4:
        for i in range(10):
            body += f'<div class="abs cp" id="cp{i}" style="left:{900+(i%5)*190}px;top:{150+(i//5)*420}px;transform:scale(.5);transform-origin:top left;opacity:.0"><svg viewBox="0 0 300 520" width="300" height="520"><rect x="40" y="0" width="220" height="70" rx="14" fill="#6d645a"/><rect x="128" y="70" width="44" height="430" rx="22" fill="#6d645a"/></svg></div>'
        body += f'<div class="abs t-b" id="cpl" style="left:900px;top:930px;width:900px;font-size:40px;color:#b8ab97">คู่แข่งอีกเป็นสิบเจ้า</div>'
    tl = TL()
    if st == 1:
        IN(tl, "#hd", 0, d=.5)
        IN(tl, "#hl", .4, y=20, d=.4)
        tl.js("tl.fromTo('.bl',{x:600,opacity:0},{x:0,opacity:1,duration:.5,ease:'power3.out',stagger:.45},1.0);")
        IN(tl, "#bll", 2.6, y=20, d=.4)
    if st == 2:
        tl.js("tl.fromTo('.bl',{rotationX:90},{rotationX:0,duration:.5,stagger:.12},0.2);")
        IN(tl, "#bll", .8, y=20, d=.4)
        tl.ft("#hl", {"color": CREAM}, {"color": GOLD, "duration": .3}, 1.2)
    if st == 3:
        IN(tl, "#hd", 0, d=.01)
        tl.js("")
        body_bl = "".join(f'<div class="abs bl" id="b{i}" style="left:{1000+(i%2)*60}px;top:{180+i*120}px">{film}</div>' for i in range(5))
        body += body_bl
        tl.js("tl.fromTo('.bl',{opacity:1,y:0,filter:'blur(0px)'},{opacity:0,y:-80,filter:'blur(10px)',duration:.9,stagger:.25},0.6);")
        body += f'<div class="abs t-b" id="gone" style="left:1000px;top:520px;width:700px;font-size:64px;color:{RED};opacity:0">ใบมีดหายไป</div>'
        IN(tl, "#gone", 2.6, d=.4)
    if st == 4:
        tl.js("tl.fromTo('.cp',{opacity:0,scale:.2},{opacity:1,scale:.5,duration:.35,ease:'back.out(2)',stagger:.12},0.4);")
        IN(tl, "#cpl", 1.8, y=20, d=.4)
    return body, tl, "", False


@reg("G-CCD")
def ccd(gid, dur, p):
    cells = "".join(f'<div class="cell" style="width:40px;height:40px;background:#2b3b4a;border:1px solid #455a6c"></div>' for _ in range(64))
    rays = "".join(f'<div class="abs ray" style="left:120px;top:{330+i*70}px;width:420px;height:6px;background:linear-gradient(90deg,rgba(245,183,0,0),{GOLD})"></div>' for i in range(5))
    body = bg_layers() + rays + f"""
<div class="abs t-b" style="left:150px;top:250px;font-size:40px;color:{GOLD}">แสง</div>
<div class="abs" id="chip" style="left:640px;top:320px;width:360px;height:360px;display:grid;grid-template-columns:repeat(8,1fr);gap:2px;padding:12px;background:#151c22;border:6px solid #8a9aa8;border-radius:14px">{cells}</div>
<div class="abs t-b" style="left:640px;top:710px;width:360px;text-align:center;font-size:40px">ชิปรับแสง</div>
<svg class="abs" style="left:1060px;top:390px" width="700" height="220"><path id="wave" d="M0 110 L60 110 L80 30 L110 190 L140 50 L170 170 L200 80 L230 140 L260 110 L320 110 L340 20 L370 200 L400 60 L430 160 L460 110 L700 110" fill="none" stroke="#7fd3ff" stroke-width="7"/></svg>
<div class="abs t-b" style="left:1300px;top:640px;font-size:40px;color:#7fd3ff">สัญญาณไฟฟ้า</div>"""
    tl = TL()
    tl.js("tl.fromTo('.ray',{scaleX:0,transformOrigin:'left'},{scaleX:1,duration:.5,stagger:.08},0.1);")
    tl.js("tl.fromTo('.cell',{backgroundColor:'#2b3b4a'},{backgroundColor:'#f5b700',duration:.25,stagger:{each:.02,from:'random'}},0.6);")
    tl.js("const WL=document.getElementById('wave').getTotalLength();tl.fromTo('#wave',{strokeDasharray:WL,strokeDashoffset:WL},{strokeDashoffset:0,duration:1.4,ease:'none'},1.8);")
    return body, tl, "", False


@reg("G-SPEC")
def spec(gid, dur, p):
    # FACT: ~3.6 กก. (8 ปอนด์) ขนาดพอๆ เครื่องปิ้งขนมปัง (Wikipedia Sasson; BBC 2025)
    body = bg_layers() + f"""
<div class="abs card" id="cam" style="left:200px;top:180px;width:760px;height:560px">{img('S06', 'full', 'width:100%;height:100%')}</div>
<div class="abs card" id="toa" style="left:1060px;top:300px;width:620px;height:440px">{img('S23', 'full', 'width:100%;height:100%')}</div>
<div class="abs t-b" style="left:200px;top:760px;width:760px;text-align:center;font-size:40px" id="l1">กล้องต้นแบบ 1975</div>
<div class="abs t-b" style="left:1060px;top:760px;width:620px;text-align:center;font-size:40px;color:#b8ab97" id="l2">เครื่องปิ้งขนมปัง</div>
<div class="abs" id="kg" style="left:760px;top:830px;width:400px;height:150px;border-radius:24px;background:{GOLD};color:{INK};text-align:center;font:800 96px/150px Kanit">3.6 กก.</div>"""
    tl = TL()
    tl.ft("#cam", {"x": -300, "opacity": 0}, {"x": 0, "opacity": 1, "duration": .5, "ease": "power3.out"}, 0)
    tl.ft("#toa", {"x": 300, "opacity": 0}, {"x": 0, "opacity": 1, "duration": .5, "ease": "power3.out"}, 2.6)
    IN(tl, "#l1", .3, y=20, d=.3)
    IN(tl, "#l2", 2.9, y=20, d=.3)
    IN(tl, "#kg", .9, d=.4, s=1.4)
    return body, tl, "", False


@reg("G-PIXEL")
def pixel(gid, dur, p):
    st = int(p.get("step", 1))
    # FACT: 100×100 = 0.01 ล้านพิกเซล = 10,000 พิกเซล ขาวดำ
    thumb = pixel_thumb("S25", 100)
    full = still("S25")
    pic = f'<img id="pic" src="{thumb}" style="width:100%;height:100%;image-rendering:pixelated">' if thumb else '<div id="pic" style="width:100%;height:100%;background:#777"></div>'
    body = bg_layers()
    if st == 1:
        body += f"""<div class="abs" id="box" style="left:300px;top:200px;width:640px;height:640px;border:4px solid {GOLD}">{pic}
<div class="full" style="background-image:linear-gradient(rgba(20,17,16,.6) 2px,transparent 2px),linear-gradient(90deg,rgba(20,17,16,.6) 2px,transparent 2px);background-size:64px 64px"></div></div>
<div class="abs t-h" id="dim" style="left:1050px;top:300px;font-size:120px">100 × 100</div>
<div class="abs t-h" id="eq" style="left:1050px;top:460px;font-size:96px;color:{GOLD}">= 10,000 พิกเซล</div>
<div class="abs t-b" id="bw" style="left:1050px;top:610px;font-size:52px;color:#b8ab97">ขาวดำ</div>"""
    elif st == 2:
        body += f"""<div class="abs" id="phone" style="left:610px;top:40px;width:700px;height:1000px;border-radius:70px;border:14px solid #3a332d;background:#0e0c0b;overflow:hidden">
 {('<img src="'+full+'" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.9">') if full else ''}
 <div id="tiny" style="position:absolute;left:30px;top:40px;width:56px;height:56px;border:3px solid {GOLD}">{pic}</div></div>
<div class="abs t-b" id="l1" style="left:120px;top:440px;width:440px;font-size:44px;text-align:right;color:{GOLD}">รูปจากกล้องปี 1975</div>
<div class="abs t-b" id="l2" style="left:1360px;top:440px;width:440px;font-size:44px">จอมือถือ<br>ทุกวันนี้</div>"""
    else:
        body += f"""<div class="abs card" id="box" style="left:460px;top:120px;width:1000px;height:840px">{pic}
{('<img id="sharp" src="'+full+'" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">') if full else ''}</div>"""
    tl = TL()
    if st == 1:
        tl.ft("#box", {"clipPath": "inset(0 0 100% 0)"}, {"clipPath": "inset(0 0 0% 0)", "duration": 1.6, "ease": "steps(10)"}, 0)
        IN(tl, "#dim", .3, d=.4)
        IN(tl, "#eq", 3.6, d=.4)
        IN(tl, "#bw", 4.4, y=20, d=.4)
    elif st == 2:
        tl.ft("#tiny", {"scale": 9, "x": 230, "y": 360, "transformOrigin": "0 0"}, {"scale": 1, "x": 0, "y": 0, "duration": 1.6, "ease": "power3.inOut"}, 0)
        IN(tl, "#l1", 1.4, d=.4)
        IN(tl, "#l2", 1.8, d=.4)
    else:
        tl.ft("#sharp", {"opacity": 0}, {"opacity": 1, "duration": 2.2, "ease": "steps(6)"}, .6)
        tl.ft("#box", {"scale": 1}, {"scale": 1.06, "duration": dur, "ease": "none"}, 0)
    return body, tl, "", False


@reg("G-QUOTE-SASSON")
def quote_sasson(gid, dur, p):
    # FACT: คำเล่าของ Sasson ภายหลัง (NYT 2015, BI/AOL 2015) ไม่ใช่บันทึกการประชุม — factcheck ข้อ 5
    body = bg_layers("S07", .28) + f"""
<div class="abs" style="left:260px;top:260px;font:800 240px/1 Kanit;color:{GOLD};opacity:.5">“</div>
<div class="abs t-h" id="q1" style="left:0;width:1920px;top:380px;text-align:center;font-size:104px">ขายได้ก็จริง</div>
<div class="abs t-h" id="q2" style="left:0;width:1920px;top:520px;text-align:center;font-size:104px;color:{RED}">แต่ไม่ควรขาย</div>
<div class="abs t-b" id="who" style="left:0;width:1920px;top:700px;text-align:center;font-size:40px;color:#CFC4B2">ท่าทีผู้บริหาร · ตามคำเล่าของ Steve Sasson</div>"""
    tl = TL()
    IN(tl, "#q1", 0, d=.4)
    IN(tl, "#q2", 1.6, d=.4, s=1.2)
    IN(tl, "#who", .4, y=20, d=.4)
    return body, tl, "", False


@reg("G-PATENT")
def patent(gid, dur, p):
    # FACT: US Patent 4,131,919 "Electronic still camera" ออก 26 ธ.ค. 1978
    body = bg_layers() + f"""
<div class="abs card" id="doc" style="left:560px;top:90px;width:800px;height:900px;background:#efe6d2">{img('S08', 'full', 'width:100%;height:100%;object-fit:contain;mix-blend-mode:multiply')}</div>
<div class="abs t-b" id="no" style="left:120px;top:200px;width:420px;font-size:44px">US Patent<br><span class="gold" style="font-size:60px">4,131,919</span><br><span class="t-s" style="font-size:32px">“Electronic still camera”<br>26 ธ.ค. 1978</span></div>
<div class="abs" id="stamp" style="left:1180px;top:640px;padding:18px 34px;border:10px solid {RED};border-radius:18px;color:{RED};font:800 76px Kanit;transform:rotate(-12deg)">ไม่ได้วางขาย</div>"""
    tl = TL()
    tl.ft("#doc", {"scale": 1, "y": 40, "opacity": 0}, {"scale": 1.06, "y": 0, "opacity": 1, "duration": dur, "ease": "power1.out"}, 0)
    IN(tl, "#no", .4, x=-40, y=0, d=.4)
    tl.ft("#stamp", {"scale": 2.6, "opacity": 0, "rotation": -12}, {"scale": 1, "opacity": 1, "rotation": -12, "duration": .25, "ease": "power4.in"}, 3.4)
    return body, tl, "", False


@reg("G-DRAWER")
def drawer(gid, dur, p):
    end = p.get("mode") == "end"
    body = bg_layers() + f"""
<div class="abs" id="desk" style="left:360px;top:420px;width:1200px;height:560px;background:linear-gradient(#5a3f2c,#3a281b);border-radius:14px;box-shadow:0 40px 90px rgba(0,0,0,.6)"></div>
<div class="abs" id="slot" style="left:560px;top:520px;width:800px;height:300px;background:#1b130d;border-radius:8px"></div>
<div class="abs" id="drw" style="left:560px;top:520px;width:800px;height:300px;background:linear-gradient(#6d4c35,#4c3424);border-radius:8px;border:4px solid #7d5a40">
 <div style="position:absolute;left:340px;top:130px;width:120px;height:26px;border-radius:13px;background:#c7a170"></div></div>
<div class="abs" id="key" style="left:890px;top:60px">{key_svg(140)}</div>
<div class="abs" id="dark" style="left:0;top:0;width:1920px;height:1080px;background:#000;opacity:0"></div>"""
    tl = TL()
    if not end:
        tl.ft("#drw", {"y": 0, "scaleY": 1}, {"y": 0, "duration": .1}, 0)
        tl.ft("#drw", {"x": 0, "y": 0}, {"y": 240, "duration": .01}, 0)
        tl.ft("#key", {"y": 0, "rotation": -15}, {"y": 0, "rotation": 15, "duration": 1.2, "ease": "sine.inOut", "yoyo": True, "repeat": 2}, 0)
        tl.ft("#key", {"y": 0, "scale": 1}, {"y": 520, "scale": .55, "rotation": 90, "duration": .9, "ease": "power2.in"}, max(dur - 3.2, 2.5))
        tl.ft("#drw", {"y": 240}, {"y": 0, "duration": .35, "ease": "power4.in"}, max(dur - 2.0, 3.6))
        tl.ft("#desk", {"x": 0}, {"x": 5, "duration": .05, "yoyo": True, "repeat": 3}, max(dur - 1.65, 3.95))
    else:
        tl.set("#key", {"opacity": 0}, 0)
        tl.ft("#dark", {"opacity": 0}, {"opacity": .85, "duration": dur, "ease": "power1.in"}, 0)
    return body, tl, "", False


@reg("G-REPORT")
def report(gid, dur, p):
    st = int(p.get("step", 1))
    # FACT: รายงาน Barabba 1981: ดิจิทัลแทนฟิล์มได้ แต่ช่วงแรกจำกัด (Mui/Forbes 2012; HBS D3)
    body = bg_layers()
    body += f"""<div class="abs card" id="fold" style="left:310px;top:110px;width:1300px;height:860px;background:#e9dfc8;color:{INK}">
<div style="position:absolute;left:60px;top:40px;font:600 34px Plex;color:#7c6d5a">รายงานลับภายใน · 1981</div>
<div style="position:absolute;left:60px;top:90px;font:800 64px Kanit">ฝ่ายวิจัยตลาด: อนาคตของดิจิทัล</div>
<div style="position:absolute;left:60px;top:190px;width:1180px;height:4px;background:#b9ab92"></div>"""
    if st >= 2:
        body += f"""<div id="bad" style="position:absolute;left:60px;top:240px;width:560px;height:420px;border-radius:20px;background:#f6d9d5;border:5px solid {RED};padding:30px">
<div style="font:800 56px Kanit;color:{RED}">ข่าวร้าย</div><div style="font:600 40px/1.35 Plex;margin-top:16px">สักวันดิจิทัล<br>จะแทนฟิล์มได้จริง</div></div>
<div id="good" style="position:absolute;left:680px;top:240px;width:560px;height:420px;border-radius:20px;background:#dff0ea;border:5px solid {TEAL};padding:30px">
<div style="font:800 56px Kanit;color:{TEAL}">ข่าวดี</div><div style="font:600 40px/1.35 Plex;margin-top:16px">ช่วงแรกคนยังใช้น้อย<br>ยังไม่ใช่ภัยใกล้ตัว</div></div>"""
    if st >= 4:
        body += f'<div id="stamp" style="position:absolute;left:380px;top:690px;padding:10px 40px;border:10px solid {RED};border-radius:16px;color:{RED};font:800 84px Kanit;transform:rotate(-6deg)">“ยังมีเวลา”</div>'
    body += "</div>"
    if st >= 4:
        body += f'<svg class="abs" id="hg" style="left:1650px;top:560px" width="160" height="240" viewBox="0 0 160 240"><path d="M20 10 H140 M20 230 H140 M30 10 C30 90 130 110 130 120 C130 130 30 150 30 230 M130 10 C130 90 30 110 30 120 C30 130 130 150 130 230" fill="none" stroke="{GOLD}" stroke-width="10"/><path d="M60 200 L100 200 L80 160 Z" fill="{GOLD}"/></svg>'
    tl = TL()
    if st == 1:
        tl.ft("#fold", {"rotationX": 70, "opacity": 0, "transformOrigin": "50% 100%"}, {"rotationX": 0, "opacity": 1, "duration": .7, "ease": "power3.out"}, 0)
        tl.ft("#fold", {"scale": 1}, {"scale": 1.05, "duration": dur, "ease": "none"}, 0)
    if st == 2:
        IN(tl, "#bad", 3.2, d=.4, s=.9)
        IN(tl, "#good", 7.2, d=.4, s=.9)
    if st == 3:
        tl.ft("#fold", {"scale": 1, "x": 0}, {"scale": 1.35, "x": -380, "y": 30, "duration": 1.2, "ease": "power3.inOut"}, 0)
        tl.ft("#bad", {"opacity": 1}, {"opacity": .35, "duration": .6}, .3)
    if st == 4:
        tl.ft("#stamp", {"scale": 2.6, "opacity": 0, "rotation": -6}, {"scale": 1, "opacity": 1, "rotation": -6, "duration": .25, "ease": "power4.in"}, .5)
        tl.ft("#hg", {"rotation": 0}, {"rotation": 180, "duration": .6, "ease": "power2.inOut"}, 1.3)
    return body, tl, "", False


@reg("G-OLYMPIC")
def olympic(gid, dur, p):
    st = int(p.get("step", 1))
    # FACT (factcheck ข้อ 3; Wikipedia 1984 Summer Olympics): ขั้นต่ำ $4M, Kodak เสนอครึ่งหนึ่ง, Fuji ~$7M ใน 72 ชม.
    scale = 95  # px ต่อ 1 ล้าน$
    base = 860
    def bar(i, x, val, col, lab, num):
        h = val * scale
        return (f'<div class="abs bar" id="bar{i}" style="left:{x}px;top:{base-h}px;width:240px;height:{h}px;background:{col};border-radius:12px 12px 0 0;transform-origin:bottom"></div>'
                f'<div class="abs t-h" id="num{i}" style="left:{x-60}px;width:360px;top:{base-h-90}px;text-align:center;font-size:56px;color:{col}">{num}</div>'
                f'<div class="abs t-b" style="left:{x-60}px;width:360px;top:{base+20}px;text-align:center;font-size:38px">{lab}</div>')
    body = bg_layers()
    body += f'<div class="abs" style="left:300px;top:{base}px;width:1320px;height:5px;background:#6b5e52"></div>'
    body += f'<div class="abs" id="req" style="left:300px;top:{base-4*scale}px;width:1320px;height:0;border-top:5px dashed #e8dcc6"></div>'
    body += bar(0, 420, 4, "#8a7d6e", "ผู้จัดขอ", '~<span class="cnt" data-to="4" data-from="0" data-dec="0" data-at="0.7" data-dur="0.6">4</span> ล้าน$')
    body += bar(1, 820, 2, GOLD, "Kodak ยอมจ่าย", "แค่ครึ่ง")
    if st >= 2:
        body += bar(2, 1220, 7, TEAL, "Fuji จ่าย", '~<span class="cnt" data-to="7" data-from="0" data-dec="0" data-at="3.5" data-dur="0.8">7</span> ล้าน$')
        body += f'<div class="abs" id="clock" style="left:1500px;top:110px;width:280px;height:280px;border-radius:50%;border:10px solid {TEAL};background:#14201e"><div id="hand" style="position:absolute;left:125px;top:20px;width:10px;height:120px;background:{CREAM};transform-origin:50% 100%;border-radius:5px"></div></div><div class="abs t-h" style="left:1460px;top:400px;width:360px;text-align:center;font-size:52px;color:{TEAL}">72 ชม.</div>'
    body += '<div class="src">ตัวเลขโดยประมาณ · Wikipedia “1984 Summer Olympics”, Sports Business Daily</div>'
    tl = TL()
    if st == 1:
        tl.js("tl.fromTo('#bar0,#bar1',{scaleY:0},{scaleY:1,duration:.7,ease:'power3.out',stagger:1.2},0.2);")
        tl.js("tl.fromTo('#num0,#num1',{opacity:0},{opacity:1,duration:.3,stagger:1.2},0.7);")
    else:
        tl.ft("#hand", {"rotation": 0}, {"rotation": 720, "duration": 2.2, "ease": "power1.inOut"}, 0)
        tl.ft("#bar2", {"scaleY": 0}, {"scaleY": 1, "duration": .9, "ease": "back.out(1.4)"}, 2.8)
        tl.ft("#num2", {"opacity": 0}, {"opacity": 1, "duration": .3}, 3.5)
    return body, tl, "", False


@reg("G-OFOTO")
def ofoto(gid, dur, p):
    # FACT: ซื้อ Ofoto มิ.ย. 2001 ต่อมาเปลี่ยนชื่อเป็น Kodak Gallery (Wikipedia Kodak) — ตัวหนังสือเท่านั้น ไม่ใช้โลโก้
    body = bg_layers() + f"""
<div class="abs card" id="win" style="left:310px;top:170px;width:1300px;height:760px;background:#f1ece3;color:{INK}">
 <div style="height:70px;background:#d5cdbf;display:flex;align-items:center;padding-left:30px;gap:14px"><span style="width:22px;height:22px;border-radius:50%;background:#e0352b"></span><span style="width:22px;height:22px;border-radius:50%;background:#f5b700"></span><span style="width:22px;height:22px;border-radius:50%;background:#1fa88f"></span>
 <div id="url" style="margin-left:40px;width:800px;height:44px;border-radius:22px;background:#fff;font:600 28px/44px Plex;padding-left:24px;color:#555">เว็บฝากรูปออนไลน์</div></div>
 <div id="n1" style="position:absolute;left:0;width:1300px;top:250px;text-align:center;font:800 130px Kanit">Ofoto</div>
 <div id="n2" style="position:absolute;left:0;width:1300px;top:250px;text-align:center;font:800 130px Kanit;color:#b8860b">Kodak Gallery</div>
 <div id="yr" style="position:absolute;left:0;width:1300px;top:460px;text-align:center;font:600 44px Plex;color:#6b5e52">ซื้อปี 2001 → เปลี่ยนชื่อภายหลัง</div>
 <div style="position:absolute;left:150px;top:560px;display:flex;gap:30px">""" + "".join(f'<div style="width:220px;height:150px;border-radius:12px;background:#c9bfae"></div>' for _ in range(4)) + """</div>
</div>
<div class="src">หน้าเว็บจำลอง</div>"""
    tl = TL()
    IN(tl, "#win", 0, d=.5)
    tl.ft("#n2", {"rotationX": -90, "opacity": 0}, {"rotationX": 0, "opacity": 1, "duration": .5}, 2.6)
    tl.ft("#n1", {"rotationX": 0, "opacity": 1}, {"rotationX": 90, "opacity": 0, "duration": .5}, 2.4)
    IN(tl, "#yr", .6, y=20, d=.4)
    return body, tl, "", False


@reg("G-SHARE")
def share(gid, dur, p):
    yr = p.get("year", "2004")
    # FACT: IDC — 2004 Kodak 21.9% vs Sony 19.4%; 2005 Kodak 24.9% (NBC, Reviewed, Japan Times)
    scale = 20  # px ต่อ 1%
    base = 860
    k = 24.9 if yr in ("2005", "fade") else 21.9
    body = bg_layers()
    body += f'<div class="abs t-b" style="left:300px;top:110px;font-size:46px">ส่วนแบ่งยอดขายกล้องดิจิทัลในอเมริกา</div>'
    body += f'<div class="abs t-h" id="year" style="left:1300px;top:230px;font-size:130px;color:{GOLD}">{2005 if yr in ("2005","fade") else 2004}</div>'
    body += f'<div class="abs" style="left:300px;top:{base}px;width:1320px;height:5px;background:#6b5e52"></div>'
    body += (f'<div class="abs" id="kb" style="left:560px;top:{base-k*scale}px;width:300px;height:{k*scale}px;background:{GOLD};border-radius:12px 12px 0 0;transform-origin:bottom"></div>'
             f'<div class="abs t-h" id="kn" style="left:510px;width:400px;top:{base-k*scale-110}px;text-align:center;font-size:84px;color:{GOLD}"><span class="cnt" data-to="{k}" data-from="{21.9 if yr=='2005' else 0}" data-dec="1" data-at="{0.6 if yr=='2005' else (1.8 if yr=='2004' else 0)}" data-dur="{1.0 if yr!='fade' else 0.01}">{k}</span>%</div>'
             f'<div class="abs t-b" style="left:510px;width:400px;top:{base+20}px;text-align:center;font-size:44px">Kodak <span class="gold">เบอร์ 1</span></div>')
    if yr == "2004":
        body += (f'<div class="abs" id="sb" style="left:1060px;top:{base-19.4*scale}px;width:300px;height:{19.4*scale}px;background:#8a7d6e;border-radius:12px 12px 0 0;transform-origin:bottom"></div>'
                 f'<div class="abs t-h" id="sn" style="left:1010px;width:400px;top:{base-19.4*scale-110}px;text-align:center;font-size:84px;color:#b8ab97"><span class="cnt" data-to="19.4" data-dec="1" data-at="0.9" data-dur="0.8">19.4</span>%</div>'
                 f'<div class="abs t-b" style="left:1010px;width:400px;top:{base+20}px;text-align:center;font-size:44px">Sony</div>')
    if yr == "fade":
        body += f'<div class="abs t-h" id="nm" style="left:1000px;top:420px;width:700px;font-size:68px;color:{RED}">แต่กำไร<br>ไม่เหมือนฟิล์ม</div>'
    body += '<div class="src">ที่มา: IDC (ผ่าน NBC News, Japan Times)</div>'
    tl = TL()
    if yr == "2004":
        tl.ft("#sb", {"scaleY": 0}, {"scaleY": 1, "duration": .8, "ease": "power3.out"}, .3)
        tl.ft("#sn", {"opacity": 0}, {"opacity": 1, "duration": .3}, .9)
        tl.ft("#kb", {"scaleY": 0}, {"scaleY": 1, "duration": 1.0, "ease": "power3.out"}, 1.0)
        tl.ft("#kn", {"opacity": 0}, {"opacity": 1, "duration": .3}, 1.8)
        tl.ft("#kn", {"scale": 1.3}, {"scale": 1, "duration": .4}, 6.4)
    elif yr == "2005":
        tl.ft("#kb", {"scaleY": 21.9 / 24.9}, {"scaleY": 1, "duration": 1.0, "ease": "power3.out"}, .6)
        tl.ft("#kn", {"opacity": 0, "y": 66}, {"opacity": 1, "y": 0, "duration": 1.0, "ease": "power3.out"}, .6)
        IN(tl, "#year", 0, d=.3)
    else:
        tl.ft("#kb", {"backgroundColor": GOLD}, {"backgroundColor": "#5d544b", "duration": 1.2}, .2)
        tl.ft("#kn", {"color": GOLD}, {"color": "#7c7266", "duration": 1.2}, .2)
        IN(tl, "#nm", .9, d=.4)
    return body, tl, "", False


@reg("G-NOFILM")
def nofilm(gid, dur, p):
    items = [("S20", "ซื้อฟิล์ม", 560), ("S26", "ไปร้านล้างรูป", 1360)]
    body = bg_layers()
    for i, (e, t, x) in enumerate(items):
        body += (f'<div class="abs card" id="i{i}" style="left:{x-220}px;top:260px;width:440px;height:440px;background:#2d2621;text-align:center;padding-top:30px">{img(e, '', 'width:380px;height:300px;border-radius:14px')}<div class="t-b" style="font-size:48px;margin-top:20px">{t}</div></div>'
                 f'<div class="abs x" id="x{i}" style="left:{x-260}px;top:470px;width:520px;height:26px;background:{RED};border-radius:13px;transform:rotate(-35deg);transform-origin:center"></div>')
    body += f'<div class="abs t-h" style="left:0;width:1920px;top:790px;text-align:center;font-size:64px;color:{RED}" id="no">ไม่ต้องแล้ว</div>'
    tl = TL()
    IN(tl, "#i0", 0, d=.4)
    IN(tl, "#i1", .2, d=.4)
    tl.ft("#x0", {"scaleX": 0}, {"scaleX": 1, "duration": .25, "ease": "power4.in"}, .9)
    tl.ft("#x1", {"scaleX": 0}, {"scaleX": 1, "duration": .25, "ease": "power4.in"}, 1.7)
    IN(tl, "#no", 2.1, y=20, d=.3)
    return body, tl, "", False


@reg("G-SQUEEZE")
def squeeze(gid, dur, p):
    body = bg_layers() + f"""
<div class="abs card" id="kod" style="left:760px;top:330px;width:400px;height:400px;background:{GOLD};color:{INK};text-align:center;padding-top:140px;font:800 90px Kanit">Kodak</div>
<div class="abs card" id="film" style="left:150px;top:300px;width:460px;height:460px;background:#2d2621;border:4px solid #6b5e52;text-align:center;padding-top:30px">{img('S20', '', 'width:400px;height:320px;border-radius:14px')}<div class="t-b" style="font-size:44px;margin-top:20px">ธุรกิจฟิล์ม</div></div>
<div class="abs card" id="dig" style="left:1310px;top:300px;width:460px;height:460px;background:#2d2621;border:4px solid #6b5e52;text-align:center;padding-top:30px">{img('S11', '', 'width:400px;height:320px;border-radius:14px')}<div class="t-b" style="font-size:44px;margin-top:20px">กล้องดิจิทัล</div></div>
<div class="abs card" id="ph" style="left:1830px;top:330px;width:300px;height:400px">{img('S29', 'full', 'width:100%;height:100%')}</div>
<div class="abs" id="a1" style="left:620px;top:510px;width:130px;height:40px;background:{RED};clip-path:polygon(0 0,75% 0,75% -50%,100% 50%,75% 150%,75% 100%,0 100%)"></div>
<div class="abs" id="a2" style="left:1170px;top:510px;width:130px;height:40px;background:{RED};transform:scaleX(-1)"></div>
<div class="abs t-h" id="two" style="left:0;width:1920px;top:820px;text-align:center;font-size:72px;color:{RED}">โดนตีสองทาง</div>"""
    tl = TL()
    IN(tl, "#kod", 0, d=.4, s=.8)
    IN(tl, "#film", .2, x=-60, y=0, d=.4)
    tl.ft("#film", {"scale": 1}, {"scale": .75, "duration": 2.0, "ease": "power2.in"}, .7)
    IN(tl, "#dig", 3.3, x=60, y=0, d=.4)
    tl.ft("#ph", {"x": 0}, {"x": -560, "duration": 1.2, "ease": "power3.in"}, 4.2)
    tl.ft("#dig", {"scale": 1, "opacity": 1}, {"scale": .3, "opacity": 0, "duration": .5}, 5.3)
    tl.ft("#a1", {"scaleX": 0, "transformOrigin": "left"}, {"scaleX": 1, "duration": .3}, 6.0)
    tl.ft("#a2", {"opacity": 0}, {"opacity": 1, "duration": .3}, 6.2)
    IN(tl, "#two", 6.6, d=.4)
    tl.ft("#kod", {"x": -8}, {"x": 8, "duration": .05, "repeat": 9, "yoyo": True}, 6.4)
    return body, tl, "", False


@reg("G-CHAPTER11")
def chapter11(gid, dur, p):
    # FACT: Chapter 11 = ฟื้นฟูกิจการภายใต้ความคุ้มครองของศาล (ยื่น 19 ม.ค. 2012)
    body = bg_layers("S13", .3) + f"""
<div class="abs" id="sh" style="left:700px;top:180px;width:520px;height:620px;border-radius:40px 40px 260px 260px;border:16px solid {GOLD};background:rgba(245,183,0,.12)"></div>
<div class="abs t-h" style="left:700px;width:520px;top:360px;text-align:center;font-size:90px" id="c11">Chapter 11</div>
<div class="abs" id="gv" style="left:1300px;top:160px;font-size:200px;line-height:1">⚖️</div>
<div class="abs t-b" id="ex" style="left:0;width:1920px;top:840px;text-align:center;font-size:54px">ขอศาลคุ้มครองชั่วคราว <span class="gold">ระหว่างหาทางจ่ายหนี้</span></div>"""
    tl = TL()
    tl.ft("#gv", {"rotation": -40, "transformOrigin": "80% 80%"}, {"rotation": 0, "duration": .25, "ease": "power4.in"}, .3)
    tl.ft("#sh", {"scale": .5, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": .6, "ease": "back.out(1.6)"}, .55)
    IN(tl, "#c11", .7, d=.4)
    IN(tl, "#ex", 1.3, y=20, d=.4)
    return body, tl, "", False


@reg("G-DEBT")
def debt(gid, dur, p):
    # FACT: ณ 30 ก.ย. 2011 ทรัพย์สิน 5.1 พันล้าน$ หนี้ 6.75 พันล้าน$ (ABC News, FindLaw, Fiscal Times)
    sc = 80
    base = 860
    body = bg_layers() + f"""
<div class="abs t-b" style="left:300px;top:110px;font-size:46px">งบ Kodak ณ 30 ก.ย. 2011</div>
<div class="abs" style="left:300px;top:{base}px;width:1320px;height:5px;background:#6b5e52"></div>
<div class="abs" id="ab" style="left:520px;top:{base-5.1*sc}px;width:320px;height:{5.1*sc}px;background:{TEAL};border-radius:12px 12px 0 0;transform-origin:bottom"></div>
<div class="abs t-h" id="an" style="left:430px;width:500px;top:{base-5.1*sc-110}px;text-align:center;font-size:76px;color:{TEAL}"><span class="cnt" data-to="5.1" data-from="0" data-dec="1" data-at="0.9" data-dur="1.0">5.1</span> พันล้าน$</div>
<div class="abs t-b" style="left:430px;width:500px;top:{base+20}px;text-align:center;font-size:44px">ทรัพย์สิน</div>
<div class="abs" id="db" style="left:1080px;top:{base-6.75*sc}px;width:320px;height:{6.75*sc}px;background:{RED};border-radius:12px 12px 0 0;transform-origin:bottom"></div>
<div class="abs t-h" id="dn" style="left:990px;width:500px;top:{base-6.75*sc-110}px;text-align:center;font-size:76px;color:{RED}"><span class="cnt" data-to="6.75" data-from="0" data-dec="2" data-at="5.1" data-dur="1.0">6.75</span> พันล้าน$</div>
<div class="abs t-b" style="left:990px;width:500px;top:{base+20}px;text-align:center;font-size:44px">หนี้</div>
<div class="abs" id="gapl" style="left:840px;top:{base-6.75*sc}px;width:240px;height:{(6.75-5.1)*sc}px;border:5px dashed {RED};border-right:none"></div>
<div class="abs t-b" id="gapt" style="left:1440px;top:{base-6.75*sc+20}px;font-size:44px;color:{RED}">หนี้ > ทรัพย์สิน</div>
<div class="src">ที่มา: เอกสารยื่นศาล ผ่าน ABC News / FindLaw</div>"""
    tl = TL()
    tl.ft("#ab", {"scaleY": 0}, {"scaleY": 1, "duration": .8, "ease": "power3.out"}, .3)
    tl.ft("#an", {"opacity": 0}, {"opacity": 1, "duration": .3}, .9)
    tl.ft("#db", {"scaleY": 0}, {"scaleY": 1, "duration": .9, "ease": "power3.out"}, 4.4)
    tl.ft("#dn", {"opacity": 0}, {"opacity": 1, "duration": .3}, 5.1)
    tl.ft("#gapl", {"opacity": 0}, {"opacity": 1, "duration": .3}, 6.6)
    IN(tl, "#gapt", 6.7, y=20, d=.4)
    return body, tl, "", False


@reg("G-SALE")
def sale(gid, dur, p):
    st = int(p.get("step", 1))
    # FACT: Kodak Gallery → Shutterfly $23.8M (มี.ค. 2012); สิทธิบัตร ~1,100 ฉบับ ~$525M (ธ.ค. 2012);
    #       ผู้ได้สิทธิ์ใช้รวม Apple, Google, Facebook, Amazon, Microsoft, Samsung (Wikipedia Kodak)
    body = bg_layers()
    tl = TL()
    if st in (1, 2):
        body += f"""<div class="abs card" id="w" style="left:260px;top:220px;width:900px;height:560px;background:#f1ece3;color:{INK};text-align:center;padding-top:190px;font:800 100px Kanit">Kodak Gallery</div>
<div class="abs t-b" id="to" style="left:1200px;top:430px;font-size:56px">→ Shutterfly</div>
<div class="abs" id="st" style="left:420px;top:520px;padding:10px 40px;border:10px solid {RED};border-radius:16px;color:{RED};font:800 84px Kanit;transform:rotate(-8deg)">ขายแล้ว</div>"""
        if st == 2:
            body += f'<div class="abs" id="pt" style="left:1200px;top:560px;width:520px;height:220px;border-radius:26px;background:{GOLD};color:{INK};text-align:center;padding-top:30px;transform-origin:50% 0"><div style="font:600 36px Plex">ราคาแค่ราว</div><div style="font:800 100px/1.1 Kanit"><span class="cnt" data-to="24" data-from="0" data-dec="0" data-at="0.4" data-dur="0.9">24</span> ล้าน$</div></div>'
        if st == 1:
            IN(tl, "#w", 0, d=.4)
            IN(tl, "#to", .9, x=-40, y=0, d=.4)
            tl.ft("#st", {"scale": 2.6, "opacity": 0, "rotation": -8}, {"scale": 1, "opacity": 1, "rotation": -8, "duration": .25, "ease": "power4.in"}, 3.2)
        else:
            tl.ft("#pt", {"rotation": 20, "opacity": 0}, {"rotation": 0, "opacity": 1, "duration": .9, "ease": "elastic.out(1,.4)"}, .2)
    elif st == 3:
        pages = "".join(f'<div class="abs pg" style="left:{300+i*14}px;top:{640-i*26}px;width:560px;height:180px;border-radius:10px;background:#efe6d2;border:2px solid #b9ab92"></div>' for i in range(14))
        body += pages + f"""<div class="abs t-h" id="cnt" style="left:1180px;top:260px;font-size:84px">สิทธิบัตร<br><span class="gold">พันกว่าฉบับ</span></div>
<div class="abs" id="pt" style="left:1180px;top:600px;width:600px;height:220px;border-radius:26px;background:{GOLD};color:{INK};text-align:center;padding-top:30px"><div style="font:600 36px Plex">ได้เงินมาแค่ราว</div><div style="font:800 100px/1.1 Kanit"><span class="cnt" data-to="525" data-from="0" data-dec="0" data-at="3.7" data-dur="1.0">525</span> ล้าน$</div></div>"""
        tl.js("tl.fromTo('.pg',{y:-600,opacity:0},{y:0,opacity:1,duration:.3,stagger:.08,ease:'power2.in'},0.1);")
        IN(tl, "#cnt", .6, d=.4)
        IN(tl, "#pt", 3.6, d=.4, s=.8)
    else:
        names = ["Apple", "Google", "Facebook", "Amazon", "Microsoft", "Samsung"]
        rows = "".join(f'<div class="abs t-b nm" id="nm{i}" style="left:{560+(i%2)*460}px;top:{250+(i//2)*170}px;width:420px;height:130px;border-radius:18px;background:{"#3a2f22" if i<2 else "#26201c"};border:4px solid {GOLD if i<2 else "#4b4038"};text-align:center;font-size:{64 if i<2 else 48}px;line-height:122px;color:{CREAM if i<2 else "#8c8375"}">{n}</div>' for i, n in enumerate(names))
        body += f'<div class="abs t-b" style="left:560px;top:150px;font-size:44px;color:#cfc4b2">บางส่วนของบริษัทที่ได้สิทธิ์ใช้สิทธิบัตร</div>' + rows
        body += '<div class="src">ที่มา: Wikipedia “Kodak” (ข่าวการขายสิทธิบัตร ธ.ค. 2012)</div>'
        tl.js("tl.fromTo('.nm',{opacity:0,y:30},{opacity:1,y:0,duration:.3,stagger:.12},0.2);")
        tl.ft("#nm0,#nm1", {"scale": 1}, {"scale": 1.12, "duration": .35, "yoyo": True, "repeat": 1}, 2.0)
    return body, tl, "", False


@reg("G-2012")
def y2012(gid, dur, p):
    body = bg_layers() + f"""
<div class="abs t-h" id="yr" style="left:0;width:1920px;top:300px;text-align:center;font-size:360px;color:{CREAM}">2012</div>
<div class="abs t-b" id="l" style="left:260px;top:780px;width:600px;text-align:center;font-size:48px;color:{RED}">Kodak ล้ม</div>
<div class="abs t-b" id="r" style="left:1060px;top:780px;width:600px;text-align:center;font-size:48px;color:{GOLD}">อีกฝั่ง...?</div>
<div class="abs" id="sp" style="left:956px;top:280px;width:8px;height:620px;background:{GOLD}"></div>"""
    tl = TL()
    tl.ft("#yr", {"scale": 1.6, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": .35, "ease": "expo.out"}, 0)
    tl.ft("#sp", {"scaleY": 0}, {"scaleY": 1, "duration": .5}, 2.4)
    IN(tl, "#l", 2.9, y=20, d=.4)
    IN(tl, "#r", 3.4, y=20, d=.4)
    return body, tl, "", False


def people(n, cols, size, col, cls="pp"):
    return "".join(f'<div class="{cls}" style="width:{size}px;height:{int(size*1.3)}px;display:inline-block;margin:6px"><svg viewBox="0 0 40 52" width="{size}" height="{int(size*1.3)}"><circle cx="20" cy="11" r="10" fill="{col}"/><path d="M2 52 C2 30 38 30 38 52 Z" fill="{col}"/></svg></div>' for _ in range(n))


@reg("G-INSTA")
def insta(gid, dur, p):
    # FACT: Facebook ซื้อ Instagram ~$1B เม.ย. 2012; พนักงาน 13 คน (BI 9 เม.ย. 2012; Wikipedia Instagram) — ไม่ใช้โลโก้
    body = bg_layers() + f"""
<div class="abs t-h" id="pr" style="left:0;width:1920px;top:170px;text-align:center;font-size:130px;color:{GOLD}">~<span class="cnt" data-to="1000" data-from="0" data-dec="0" data-at="0.1" data-dur="1.0">1000</span> ล้าน$</div>
<div class="abs t-b" id="who" style="left:0;width:1920px;top:340px;text-align:center;font-size:46px">แอปแชร์รูป · ปี 2012</div>
<div class="abs" id="ppl" style="left:360px;top:470px;width:1200px;text-align:center">{people(13, 13, 76, CREAM)}</div>
<div class="abs t-h" id="n13" style="left:0;width:1920px;top:640px;text-align:center;font-size:110px">พนักงาน <span class="cnt" data-to="13" data-from="0" data-dec="0" data-at="4.2" data-dur="0.8">13</span> คน</div>"""
    tl = TL()
    tl.ft("#pr", {"scale": 1.4, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": .4, "ease": "expo.out"}, 0)
    IN(tl, "#who", .3, y=20, d=.4)
    tl.js("tl.fromTo('.pp',{opacity:0,y:40},{opacity:1,y:0,duration:.25,stagger:.12},2.6);")
    IN(tl, "#n13", 4.2, d=.4)
    return body, tl, "", False


@reg("G-VS2012")
def vs2012(gid, dur, p):
    st = int(p.get("step", 1))
    body = bg_layers() + f"""
<div class="abs" id="L" style="left:0;top:0;width:960px;height:1080px;overflow:hidden">{img('S13', 'full', 'width:100%;height:100%')}<div class="full" style="background:rgba(20,17,16,.62)"></div>
 <div class="abs t-h" style="left:0;width:960px;top:380px;text-align:center;font-size:96px">Kodak</div>
 <div class="abs t-b" style="left:0;width:960px;top:520px;text-align:center;font-size:52px;color:{RED}">ยื่นล้มละลาย</div>
 <div class="abs t-s" style="left:0;width:960px;top:600px;text-align:center;font-size:36px">บริษัทที่ทำให้คนทั้งโลกได้ถ่ายรูป</div></div>
<div class="abs" id="R" style="left:960px;top:0;width:960px;height:1080px;background:#1d1915">
 <div class="abs" style="left:110px;top:250px;width:740px;text-align:center">{people(13, 7, 70, GOLD, 'pr')}</div>
 <div class="abs t-h" style="left:0;width:960px;top:560px;text-align:center;font-size:96px;color:{GOLD}">~1,000 ล้าน$</div>
 <div class="abs t-b" style="left:0;width:960px;top:700px;text-align:center;font-size:46px">แอปของคน 13 คน</div></div>
<div class="abs" style="left:954px;top:0;width:12px;height:1080px;background:{GOLD}"></div>
<div class="abs t-h" style="left:0;width:1920px;top:90px;text-align:center;font-size:64px">ปีเดียวกัน · 2012</div>"""
    tl = TL()
    if st == 1:
        tl.ft("#R", {"opacity": 1}, {"opacity": .25, "duration": .01}, 0)
        tl.ft("#L", {"scale": 1}, {"scale": 1.04, "duration": dur, "ease": "none"}, 0)
    else:
        tl.ft("#R", {"opacity": .25}, {"opacity": 1, "duration": .5}, .1)
        tl.ft("#L", {"opacity": 1}, {"opacity": .45, "duration": .5}, .1)
        tl.js("tl.fromTo('.pr',{scale:0},{scale:1,duration:.25,stagger:.06,ease:'back.out(3)'},0.4);")
    return body, tl, "", False


@reg("G-FILMPEAK")
def filmpeak(gid, dur, p):
    # FACT: ตลาดฟิล์มถ่ายรูปพีกราวปี 2000 แล้วดิ่ง (AP/research 12.1) — รูปทรงแนวโน้มเท่านั้น ไม่มีตัวเลข
    body = bg_layers() + f"""
<svg class="abs" style="left:200px;top:160px" width="1520" height="720" viewBox="0 0 1520 720">
<line x1="0" y1="660" x2="1520" y2="660" stroke="#6b5e52" stroke-width="5"/>
<path id="cv" d="M0 600 C300 560 500 380 700 120 C760 60 800 60 840 110 C980 300 1100 560 1520 640" fill="none" stroke="{GOLD}" stroke-width="10"/>
<circle id="pk" cx="770" cy="75" r="20" fill="{RED}"/></svg>
<div class="abs t-h" id="py" style="left:890px;top:120px;font-size:72px;color:{RED}">2000</div>
<div class="abs t-b" style="left:200px;top:880px;font-size:40px">ตลาดฟิล์มถ่ายรูป</div>
<div class="src">ภาพแสดงแนวโน้มเท่านั้น ไม่ใช่สเกลจริง</div>"""
    tl = TL()
    tl.js("const CL=document.getElementById('cv').getTotalLength();tl.fromTo('#cv',{strokeDasharray:CL,strokeDashoffset:CL},{strokeDashoffset:0,duration:3.2,ease:'power1.inOut'},0.2);")
    tl.ft("#pk", {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "duration": .3, "ease": "back.out(3)"}, 1.6)
    IN(tl, "#py", 1.7, y=20, d=.3)
    return body, tl, "", False


@reg("G-FUJI-TL")
def fujitl(gid, dur, p):
    st = int(p.get("step", 1))
    # FACT: 2000 Komori ขึ้นเป็นประธาน; 2004 แผน VISION75; ม.ค. 2006 ประกาศลดคน ~5,000; ก.ย. 2007 Astalift
    pts = [(2000, "Komori คุมบริษัท"), (2004, "แผนปรับบริษัทครั้งใหญ่"), (2006, "ลดคนฝ่ายฟิล์ม ~5,000"), (2007, "Astalift")]
    show = 2 if st == 1 else 4
    body = bg_layers() + f'<div class="abs" style="left:200px;top:537px;width:1520px;height:6px;background:#3f5f58"></div>'
    for i, (y, t) in enumerate(pts[:show]):
        x = 260 + i * 470
        body += (f'<div class="abs fp" id="f{i}" style="left:{x-130}px;top:420px;width:260px;text-align:center">'
                 f'<div class="t-h" style="font-size:64px;color:{TEAL}">{y}</div>'
                 f'<div style="margin:22px auto 0;width:30px;height:30px;border-radius:50%;background:{TEAL}"></div>'
                 f'<div class="t-b" style="font-size:34px;margin-top:40px">{t}</div></div>')
    body += f'<div class="abs t-b" style="left:200px;top:180px;font-size:48px;color:{TEAL}">Fujifilm</div>'
    tl = TL()
    if st == 1:
        IN(tl, "#f0", .1, d=.4)
        IN(tl, "#f1", 3.4, d=.4)
    else:
        IN(tl, "#f2", .2, d=.4)
        IN(tl, "#f3", .9, d=.4, s=1.2)
    return body, tl, "", False


@reg("G-5000")
def g5000(gid, dur, p):
    # FACT: ประกาศ ม.ค. 2006 ลดคนราว 5,000 (Japan Times 1 ก.พ. 2006) — 1 ไอคอน = 50 คน → 100 ไอคอน
    body = bg_layers() + f"""
<div class="abs" id="grid" style="left:260px;top:120px;width:1400px;text-align:center">{people(100, 20, 52, CREAM)}</div>
<div class="abs t-h" id="n" style="left:0;width:1920px;top:820px;text-align:center;font-size:96px;color:{TEAL}">~<span class="cnt" data-to="5000" data-from="0" data-dec="0" data-at="1.2" data-dur="1.2">5000</span> คน</div>
<div class="abs t-s" style="left:0;width:1920px;top:940px;text-align:center;font-size:32px">ฝ่ายฟิล์ม Fujifilm · ประกาศปี 2006 · 1 ไอคอน ≈ 50 คน</div>"""
    tl = TL()
    tl.js("tl.fromTo('.pp',{opacity:0},{opacity:1,duration:.2,stagger:.01},0.1);")
    tl.js("tl.fromTo('.pp',{opacity:1},{opacity:.12,duration:.3,stagger:{each:.02,from:'end'}},2.2);")
    IN(tl, "#n", 1.2, d=.4)
    return body, tl, "", False


@reg("G-COLLAGEN")
def collagen(gid, dur, p):
    st = int(p.get("step", 1))
    # FACT: คอลลาเจนเป็นส่วนผสมหลักของฟิล์ม; งานวิจัยกันภาพซีด/ออกซิเดชัน → ใช้กับผิว (Fujifilm Astalift page; nippon.com)
    layers = [("#d9c9a8", "ชั้นป้องกัน"), ("#c79a5a", "คอลลาเจน (เจลาติน)"), ("#8b5e3c", "สารไวแสง"), ("#3a2a22", "ฐานฟิล์ม")]
    stack = "".join(f'<div class="ly" style="height:110px;background:{c};border-bottom:3px solid #1a1411"></div>' for c, _ in layers)
    labs = "".join(f'<div class="abs t-b lb" id="lb{i}" style="left:1020px;top:{262+i*113}px;font-size:40px;color:{GOLD if i==1 else CREAM}">← {t}</div>' for i, (_, t) in enumerate(layers))
    body = bg_layers() + f'<div class="abs card" id="st" style="left:300px;top:240px;width:680px;border-radius:16px">{stack}</div>'
    if st >= 2:
        body += labs + f'<div class="abs t-b" id="fd" style="left:300px;top:760px;width:1400px;font-size:44px;color:{TEAL}">+ ความรู้เรื่องกันภาพซีดจาง (ออกซิเดชัน)</div>'
    if st >= 3:
        body = bg_layers() + f"""<div class="abs card" style="left:180px;top:260px;width:520px;border-radius:16px">{stack}</div>
<div class="abs t-b" style="left:180px;top:740px;width:520px;text-align:center;font-size:44px">ฟิล์ม</div>
<div class="abs card" id="skin" style="left:1220px;top:260px;width:520px;height:450px;background:linear-gradient(#f0c9a8 0 30%,#e0a787 30% 65%,#c98a6c 65%);"></div>
<div class="abs t-b" style="left:1220px;top:740px;width:520px;text-align:center;font-size:44px">ผิวคน</div>
<div class="abs" id="arw" style="left:740px;top:460px;width:440px;height:16px;background:{TEAL};transform-origin:left"></div>
<div class="abs t-b" id="same" style="left:700px;top:330px;width:520px;text-align:center;font-size:40px;color:{TEAL}">คอลลาเจนเหมือนกัน</div>
<div class="abs t-b" id="same2" style="left:700px;top:520px;width:520px;text-align:center;font-size:36px;color:#cfc4b2">ซีด/แก่ลงจากเรื่องคล้ายๆ กัน</div>
<div class="src">ตามที่ Fujifilm อธิบายเอง</div>"""
    tl = TL()
    if st == 1:
        tl.ft("#st", {"scale": .4, "opacity": .2}, {"scale": 1, "opacity": 1, "duration": dur, "ease": "power2.out"}, 0)
    elif st == 2:
        tl.js("tl.fromTo('.lb',{opacity:0,x:-30},{opacity:1,x:0,duration:.3,stagger:.15},0.2);")
        tl.ft("#lb1", {"scale": 1}, {"scale": 1.15, "duration": .3, "yoyo": True, "repeat": 1}, 1.0)
        IN(tl, "#fd", 2.9, y=20, d=.4)
    else:
        tl.ft("#arw", {"scaleX": 0}, {"scaleX": 1, "duration": .8, "ease": "power2.inOut"}, .3)
        IN(tl, "#same", .9, y=20, d=.4)
        IN(tl, "#skin", .6, x=40, y=0, d=.4)
        IN(tl, "#same2", 2.2, y=20, d=.4)
    return body, tl, "", False


@reg("G-FUJI-VS")
def fujivs(gid, dur, p):
    st = int(p.get("step", 1))
    icons = [("🏥", "การแพทย์"), ("🧴", "เครื่องสำอาง"), ("🔬", "วัสดุ/เคมี"), ("🖨️", "เอกสาร/พิมพ์")]
    ic = "".join(f'<div class="abs fi" id="fi{i}" style="left:{1080+(i%2)*330}px;top:{330+(i//2)*250}px;width:300px;height:220px;border-radius:20px;background:#12302b;border:3px solid {TEAL};text-align:center;padding-top:26px"><div style="font-size:90px;line-height:1">{e}</div><div class="t-b" style="font-size:34px;margin-top:10px">{t}</div></div>' for i, (e, t) in enumerate(icons))
    body = bg_layers() + f"""
<div class="abs t-h" id="storm" style="left:0;width:1920px;top:90px;text-align:center;font-size:70px;color:#cfc4b2">ดิจิทัล + มือถือ</div>
<div class="abs card" id="K" style="left:240px;top:330px;width:560px;height:480px;background:#3a2f22;border:4px solid {GOLD};text-align:center;padding-top:150px"><div class="t-h" style="font-size:96px">Kodak</div><div class="t-b" id="kst" style="font-size:48px;color:{RED}">{'ล้มละลาย' if st>=2 else ''}</div></div>
<div class="abs t-h" id="F" style="left:1080px;top:240px;width:630px;text-align:center;font-size:72px;color:{TEAL}">Fujifilm{' รอด' if st>=3 else ''}</div>
{ic if st>=3 else f'<div class="abs card" style="left:1120px;top:330px;width:560px;height:480px;background:#12302b;border:4px solid {TEAL}"></div>'}
<div class="abs t-b" style="left:0;width:1920px;top:900px;text-align:center;font-size:44px;color:#cfc4b2">บริษัทฟิล์มสองเจ้า · พายุลูกเดียวกัน</div>"""
    tl = TL()
    if st == 1:
        tl.ft("#storm", {"y": -200, "opacity": 0}, {"y": 0, "opacity": 1, "duration": .6, "ease": "power3.out"}, 0)
        tl.ft("#storm", {"x": -20}, {"x": 20, "duration": 1.0, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, .6)
    if st == 2:
        tl.ft("#K", {"rotation": 0, "y": 0, "filter": "grayscale(0)"}, {"rotation": -9, "y": 80, "filter": "grayscale(1)", "duration": .8, "ease": "power2.in"}, .3)
        IN(tl, "#kst", .9, y=20, d=.3)
    if st == 3:
        tl.set("#K", {"rotation": -9, "y": 80, "opacity": .5}, 0)
        tl.js("tl.fromTo('.fi',{scale:0},{scale:1,duration:.35,ease:'back.out(2.5)',stagger:.35},0.4);")
    return body, tl, "", False


@reg("G-DEBATE")
def debate(gid, dur, p):
    st = int(p.get("step", 1))
    body = bg_layers() + f"""
<div class="abs card" id="A" style="left:180px;top:220px;width:720px;height:600px;background:#3a2f22;border:4px solid {GOLD};padding:50px">
 <div class="t-b" style="font-size:38px;color:{GOLD}">ฝั่งแรก</div><div class="t-h" style="font-size:84px;margin-top:20px">กับดักของ<br>ผู้ชนะ</div>
 <div class="t-s" style="font-size:34px;margin-top:30px">ฟิล์มทำเงินดีเกินไป<br>จนไม่มีใครกล้าทิ้ง</div></div>
<div class="abs card" id="B" style="left:1020px;top:220px;width:720px;height:600px;background:#12302b;border:4px solid {TEAL};padding:50px">
 <div class="t-b" style="font-size:38px;color:{TEAL}">อีกฝั่ง · Willy Shih (HBS)</div><div class="t-h" style="font-size:84px;margin-top:20px">เห็นแล้ว<br>ลงทุนจริง</div>
 <div class="t-s" style="font-size:34px;margin-top:30px">แต่ทั้งระบบที่ผูกกับฟิล์ม<br>ใหญ่เกินจะหมุนทัน</div></div>
<div class="abs t-h" id="vs" style="left:880px;top:450px;width:160px;text-align:center;font-size:72px;color:#cfc4b2">vs</div>"""
    tl = TL()
    if st == 1:
        IN(tl, "#A", 0, x=-80, y=0, d=.45)
        IN(tl, "#B", .25, x=80, y=0, d=.45)
        IN(tl, "#vs", .6, d=.3, s=1.6)
    elif st == 2:
        tl.ft("#A", {"scale": 1}, {"scale": 1.1, "duration": .6, "ease": "power2.out"}, 0)
        tl.ft("#B", {"opacity": 1}, {"opacity": .3, "duration": .5}, 0)
    else:
        tl.ft("#B", {"scale": 1}, {"scale": 1.1, "duration": .6, "ease": "power2.out"}, 0)
        tl.ft("#A", {"opacity": 1}, {"opacity": .3, "duration": .5}, 0)
    return body, tl, "", False


@reg("G-ECOSYS")
def ecosys(gid, dur, p):
    # FACT: Shih/SMR 2016 — ร้านค้าปลีกพึ่งกำไรจากล้างอัด, โรงงานเคมี
    nodes = [("โรงงานเคมี", 420, 260, 0.6), ("ร้านล้างรูป", 1500, 260, 1.6), ("ร้านค้าที่พึ่งยอดอัดรูป", 960, 860, 2.8)]
    body = bg_layers() + f'<div class="abs card" id="c" style="left:760px;top:420px;width:400px;height:240px;background:{GOLD};color:{INK};text-align:center;padding-top:70px;font:800 70px Kanit">ฟิล์ม</div>'
    svg = '<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
    for i, (t, x, y, at) in enumerate(nodes):
        svg += f'<line class="ln" id="l{i}" x1="960" y1="540" x2="{x}" y2="{y}" stroke="{GOLD}" stroke-width="6"/>'
        body += f'<div class="abs card nd" id="n{i}" style="left:{x-240}px;top:{y-70}px;width:480px;height:140px;background:#2d2621;border:3px solid {GOLD};text-align:center;font:600 40px/134px Plex">{t}</div>'
    body = body.replace('<div class="abs card" id="c"', svg + '</svg><div class="abs card" id="c"', 1)
    tl = TL()
    IN(tl, "#c", 0, d=.4, s=.8)
    for i, (_, _, _, at) in enumerate(nodes):
        tl.ft(f"#l{i}", {"opacity": 0}, {"opacity": 1, "duration": .3}, at)
        IN(tl, f"#n{i}", at + .1, d=.35, s=.8)
    return body, tl, "", False


@reg("G-SUMMARY")
def summary(gid, dur, p):
    st = int(p.get("step", 1))
    lines = [("รู้ว่าดิจิทัลมาแน่", CREAM), ("แต่ฟิล์มทำเงินมหาศาล · ตัดใจไม่ลง", GOLD), ("กว่าจะยอมเปลี่ยน ก็สายไปแล้ว", RED)]
    body = bg_layers() + f'<div class="abs t-b" style="left:300px;top:170px;font-size:44px;color:#cfc4b2">สรุปสั้นๆ</div>'
    for i, (t, c) in enumerate(lines[:st]):
        body += f'<div class="abs t-h sl" id="s{i}" style="left:300px;top:{290+i*190}px;font-size:84px;color:{c}"><span style="color:#6b5e52">{i+1}.</span> {t}</div>'
    tl = TL()
    for i in range(st - 1):
        tl.set(f"#s{i}", {"opacity": .45}, 0)
    IN(tl, f"#s{st-1}", .1, x=-60, y=0, d=.45)
    return body, tl, "", False


@reg("G-DIPTYCH")
def diptych(gid, dur, p):
    body = bg_layers() + f"""
<div class="abs card" id="L" style="left:140px;top:170px;width:800px;height:620px">{img('S06', 'full', 'width:100%;height:100%')}</div>
<div class="abs card" id="R" style="left:980px;top:170px;width:800px;height:620px">{img('S20', 'full', 'width:100%;height:100%')}</div>
<div class="abs t-b" style="left:140px;top:820px;width:800px;text-align:center;font-size:52px;color:{GOLD}" id="lt">อนาคตในมือ</div>
<div class="abs t-b" style="left:980px;top:820px;width:800px;text-align:center;font-size:52px" id="rt">เงินในมือ</div>"""
    tl = TL()
    IN(tl, "#L", 0, x=-80, y=0, d=.45)
    IN(tl, "#lt", .3, y=20, d=.3)
    IN(tl, "#R", 2.4, x=80, y=0, d=.45)
    IN(tl, "#rt", 2.7, y=20, d=.3)
    tl.ft("#L", {"opacity": 1}, {"opacity": .4, "duration": .6}, 3.6)
    return body, tl, "", False


@reg("G-ENDQ")
def endq(gid, dur, p):
    # CTA ที่ผู้ใช้พูดไม่มีคำถาม → การ์ดคำถามชวนเมนต์บนจอ (ตาม script-record.md บท 13)
    body = bg_layers("S27", .3) + f"""
<div class="abs t-b" id="k" style="left:200px;top:150px;font-size:44px;color:{GOLD}">เมนต์บอกกันหน่อย</div>
<div class="abs t-h" id="q1" style="left:200px;top:220px;width:1000px;font-size:80px">บ้านใครยังมีอัลบั้มรูป<br>จากร้านล้างฟิล์มอยู่บ้าง?</div>
<div class="abs t-b" id="q2" style="left:200px;top:470px;width:1000px;font-size:52px;color:#cfc4b2">หรืออยากให้เล่าแบรนด์ไหนต่อ</div>
<div class="abs" id="es1" style="left:1270px;top:170px;width:520px;height:292px;border-radius:16px;border:4px dashed rgba(244,235,221,.35)"></div>
<div class="abs" id="es2" style="left:1270px;top:520px;width:520px;height:292px;border-radius:16px;border:4px dashed rgba(244,235,221,.35)"></div>
<div class="abs t-s" style="left:1270px;top:830px;width:520px;text-align:center;font-size:26px">พื้นที่ end screen (วิดีโอแนะนำ)</div>"""
    tl = TL()
    IN(tl, "#k", 0, y=20, d=.3)
    IN(tl, "#q1", .2, d=.45)
    IN(tl, "#q2", .7, y=20, d=.4)
    tl.ft("#es1,#es2", {"opacity": 0}, {"opacity": 1, "duration": .6}, 1.2)
    return body, tl, "", False


# ======================= ป้าย + ซับ =======================
TONES = {"year": GOLD, "place": CREAM, "name": CREAM, "warn": RED, "fuji": TEAL}


def build_label():
    """ป้ายระบบเดียว: กล่องเข้ม + แถบสีซ้าย, IBM Plex Sans Thai 600, มุมล่างซ้ายเหนือซับ (พื้นโปร่งใส → --format mov)"""
    vars_ = [{"id": "text", "type": "string", "label": "ข้อความ", "default": "ธันวาคม 1975"},
             {"id": "tone", "type": "enum", "label": "โทน", "default": "year", "options": [{"value": k, "label": k} for k in TONES]},
             {"id": "dur", "type": "number", "label": "ยาว (วิ)", "default": 3}]
    doc = f"""<!doctype html>
<html lang="th" data-composition-variables='{json.dumps(vars_, ensure_ascii=False)}'>
<head><meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080"><title>label</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>{BASE_CSS}
#lab{{position:absolute;left:192px;bottom:230px;display:flex;align-items:stretch;border-radius:10px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.45)}}
#bar{{width:12px;background:var(--tone,{GOLD})}}
#txt{{padding:12px 30px 14px 24px;background:rgba(20,17,16,.86);font:600 46px/1.45 Plex;color:{CREAM}}}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="3" data-width="1920" data-height="1080">
<div id="lab" class="clip" data-start="0" data-duration="3" data-track-index="0"><div id="bar"></div><div id="txt" data-var-text="text">ธันวาคม 1975</div></div>
</div>
<script>
const V=(window.__hyperframes&&window.__hyperframes.getVariables)?window.__hyperframes.getVariables():{{}};
const TONES={json.dumps(TONES)};
if(V.text) document.getElementById('txt').textContent=V.text;
document.getElementById('bar').style.background=TONES[V.tone||'year']||'{GOLD}';
const D=Number(V.dur||3);
const tl=gsap.timeline({{paused:true}});
tl.fromTo('#lab',{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.35,ease:'power3.out'}},0);
tl.fromTo('#lab',{{opacity:1}},{{opacity:0,duration:.3}},Math.max(D-.35,.5));
window.__timelines["main"]=tl;
</script></body></html>"""
    open(os.path.join(HERE, "label.html"), "w", encoding="utf-8").write(doc)
    labels = json.load(open(os.path.join(HERE, "labels.json"), encoding="utf-8"))
    rows = []
    for i, l in enumerate(labels):
        d = round(l["end"] - l["start"], 2)
        rows.append({"text": l["text"], "tone": l["tone"], "dur": d, "_out": f"out/label-{i+1:02d}.webm", "_at": l["start"], "_shot": l["shot"]})
    json.dump(rows, open(os.path.join(HERE, "labels.batch.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return rows


def build_subs():
    """ซับนิ่ง ไม่เด้ง: IBM Plex Sans Thai 600 50px ขาว + เงานุ่ม ล่างกลาง (พื้นโปร่งใส ทั้งคลิป)"""
    cues = SHOTS["subtitles"]
    end = SHOTS["video_end"]
    items = "\n".join(
        f'<div id="c{i}" class="clip cue" data-start="{c["start"]:.2f}" data-duration="{c["end"]-c["start"]:.2f}" data-track-index="0"><span>{esc(c["text"])}</span></div>'
        for i, c in enumerate(cues))
    doc = f"""<!doctype html>
<html lang="th"><head><meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080"><title>subtitles</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>{BASE_CSS}
.cue{{position:absolute;left:192px;right:192px;bottom:96px;text-align:center}}
.cue span{{display:inline-block;padding:10px 26px 14px;font:600 50px/1.5 Plex;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.9),0 0 22px rgba(0,0,0,.7)}}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{end:.2f}" data-width="1920" data-height="1080" data-track-kind="captions">
{items}
</div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;</script></body></html>"""
    open(os.path.join(HERE, "subtitles.html"), "w", encoding="utf-8").write(doc)


def params(notes):
    m = re.search(r"variables:\s*([^;]+(?:;\s*\w+=[^;]+)*)", notes or "")
    out = {}
    if m:
        for kv in re.split(r"[;,]\s*(?=\w+=)", m.group(1)):
            if "=" in kv:
                k, v = kv.split("=", 1)
                v = re.sub(r"\s*\(.*$", "", v.strip())
                out[k.strip()] = v if k.strip() in ("gap", "to") else v.split(" ")[0]
    return out


def main():
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    for f in glob.glob(os.path.join(HERE, "g-*.html")) + glob.glob(os.path.join(HERE, "g", "g-*.html")):
        os.remove(f)
    manifest, files = [], {}
    for s in SHOTS["shots"]:
        gid = s["asset"]
        if not gid.startswith("G-"):
            continue
        p = params(s["notes"])
        if gid == "G-TIMELINE" and "focus" in p:
            p["focus"] = re.sub(r"[^0-9,]", "", (s["notes"].split("focus=")[1].split(";")[0]))
        var = "-".join(f"{k}{v}" for k, v in sorted(p.items()))
        var = re.sub(r"[^0-9a-zA-Z_-]", "", var.replace("ปี", "y"))
        name = f"g-{gid[2:].lower()}{('-' + var) if var else ''}.html"
        if name not in files:
            files[name] = (gid, p, s["dur"])
        else:
            files[name] = (gid, p, max(files[name][2], s["dur"]))
        manifest.append({"shot": s["id"], "start": s["start"], "end": s["end"], "file": name, "graphic": gid, "params": p})
    for name, (gid, p, dur) in files.items():
        if gid not in G:
            raise SystemExit(f"ไม่มีฟังก์ชันกราฟิก {gid}")
        global PANEL_MODE
        PANEL_MODE = gid in PANEL
        body, tl, css, alpha = G[gid](gid, dur, p)
        if PANEL_MODE:
            cut = body.index('<div class="vig"></div>') + len('<div class="vig"></div>')
            body = body[:cut] + '<div class="pnl" id="pnl"><div class="pnlin">' + body[cut:] + '</div></div>'
            tl.s.insert(0, 'tl.fromTo("#pnl",{x:160,opacity:0},{x:0,opacity:1,duration:.35,ease:"power3.out"},0);')
        PANEL_MODE = False
        body = rewrite(gid, body)
        page(name, round(dur + 0.04, 2), body, tl, css, alpha, title=gid)
    rows = build_label()
    build_subs()
    json.dump({"graphics": manifest, "files": {n: {"graphic": g, "dur": d, "alpha": True} for n, (g, _, d) in files.items()},
               "labels": "labels.batch.json (render: --format mov --batch)", "subtitles": "subtitles.html (alpha, ทั้งคลิป) หรือ ../subs.srt"},
              open(os.path.join(HERE, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, "render-all.sh"), "w") as f:
        f.write("#!/usr/bin/env bash\n# เรนเดอร์กราฟิกทั้งหมดลง out/ (รันในโฟลเดอร์นี้: bash render-all.sh)\nset -e\ncd \"$(dirname \"$0\")\"\nmkdir -p out\n")
        for n in sorted(files):
            f.write(f"npx --yes hyperframes@0.10.4 render -c g/{n} --format webm -q delivery -o out/{n[:-5]}.webm\n")
        f.write("# ป้าย (พื้นโปร่งใส ProRes 4444): 1 ไฟล์ต่อแถวใน labels.batch.json\n")
        f.write("npx --yes hyperframes@0.10.4 render -c label.html --format webm -q delivery --batch labels.batch.json -o out/label.webm\n")
        f.write("# ซับทั้งคลิป (พื้นโปร่งใส) — หรือเบิร์น ../subs.srt ด้วย ffmpeg แทน\n# npx --yes hyperframes@0.10.4 render -c subtitles.html --format mov -o out/subtitles.mov\n")
    os.chmod(os.path.join(HERE, "render-all.sh"), 0o755)
    print(f"{len(files)} graphic files, {len(manifest)} graphic shots, {len(rows)} labels")
    nf = sorted(set(NOTFOUND))
    if nf:
        print("NOTE rewrite not applied (step without that text):", len(nf))
    if MISSING:
        print("WARN missing stills:", ", ".join(sorted(MISSING)))


if __name__ == "__main__":
    main()
