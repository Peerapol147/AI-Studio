#!/usr/bin/env python3
"""ปกคลิปยาว 1280x720 แบบ A/B ตามระบบปก v3.8 (ภาพจริงตัดต่อ)
- ตัวเด่นจริง 1 ตัว/ปก ตัดพื้นด้วย rembg (u2net) + defringe (หดขอบ alpha) + light wrap + ย้อมโทนฉาก + เงาสัมผัสพื้น
- ฉากหลังจริง ทำสี split-tone + vignette + แสงรั่วมุม, พื้นเข้มเสมอ
- Mitr 700, คำเด่นในกล่องเอียง (เหลือง + ขาว), ป้ายมุม "รู้ไหม?", ลูกศรวาดมือชี้ตัวเด่น
รัน: python3 -I covers/make_covers.py  (ต้องมี pip install rembg; โมเดลโหลดอัตโนมัติครั้งแรก)
ผล: covers/cover-a.png, cover-b.png, edge-a.png, edge-b.png, compare.png, covers.json
"""
import json, os, subprocess, sys
from PIL import Image, ImageFilter, ImageEnhance, ImageOps, ImageChops

H = os.path.dirname(os.path.abspath(__file__))
ST = os.path.join(H, "..", "stills")
FONTS = os.path.join(H, "..", "graphics", "assets", "fonts")
W, HH = 1280, 720

COVERS = [
    {"id": "a", "layout": "hero", "hero": "S33", "crop": [100, 235, 955, 795], "bg": ["S26"], "grade": "teal-orange",
     "draft": "Kodak คิดกล้องดิจิทัลเองแต่กลับล้มละลายเพราะมัน",
     "lines": ["Kodak คิดได้ก่อน", "แต่ไม่กล้าใช้"], "tag": "เรื่องจริง", "badge": "รู้ไหม?",
     "hero_box": [700, 170, 560, 470], "arrow": {"from": [470, 140], "to": [790, 300]}},
    {"id": "b", "layout": "split", "hero": "S20b", "bg": ["S27", "S26"], "grade": "warm-cold",
     "draft": "ฟิล์มทำให้ Kodak รวยแล้วก็ทำให้ล้ม",
     "lines": ["รวยมาร้อยปี", "เจ๊งเพราะไม่กล้าทิ้ง"], "tag": "Kodak", "badge": "รู้ไหม?",
     "crop": [714, 30, 1110, 598], "key": True, "hero_box": [720, 110, 560, 610], "arrow": {"from": [470, 140], "to": [800, 300]}},
]


def find(sid):
    for f in sorted(os.listdir(ST)):
        if f.startswith(sid + "-") and f.lower().endswith((".jpg", ".jpeg", ".png")):
            return os.path.join(ST, f)
    return None


def cover_fit(im, w, h):
    return ImageOps.fit(im.convert("RGB"), (w, h), Image.LANCZOS)


def grade(im, kind):
    im = ImageEnhance.Contrast(im).enhance(1.18)
    im = ImageEnhance.Color(im).enhance(0.85)
    r, g, b = im.split()
    if kind in ("teal-orange", "warm-cold"):
        # เงาเขียวน้ำทะเล ไฮไลต์ส้ม
        lum = ImageOps.grayscale(im)
        sh = Image.new("RGB", im.size, (10, 48, 56))
        hi = Image.new("RGB", im.size, (255, 150, 60))
        im = Image.composite(Image.blend(im, hi, .18), Image.blend(im, sh, .35), lum)
    return ImageEnhance.Brightness(im).enhance(.62)


def vignette(im, strength=.75):
    w, h = im.size
    m = Image.radial_gradient("L").resize((w, h))
    m = ImageEnhance.Contrast(m).enhance(1.6)
    dark = Image.new("RGB", (w, h), (8, 6, 5))
    return Image.composite(dark, im, m.point(lambda v: int(v * strength)))


def keyed(im):
    """พื้นขาวสตูดิโอ: mask = ไม่ใช่ขาว แล้วเติมรูด้วย flood fill จากขอบ"""
    from PIL import ImageDraw
    g = ImageOps.grayscale(im).point(lambda v: 255 if v < 238 else 0)
    g = g.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
    f = g.copy()
    ImageDraw.floodfill(f, (0, 0), 128)
    a = f.point(lambda v: 0 if v == 128 else 255)
    res = im.convert("RGBA")
    res.putalpha(a)
    return res


def cutout(sid, crop=None, key=False):
    out = os.path.join(H, "work", f"cut-{sid}{'-c' if crop else ''}{'-k' if key else ''}.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if not os.path.exists(out):
        im = Image.open(find(sid)).convert("RGB")
        if crop:
            im = im.crop(tuple(crop))
        if key:
            res = keyed(im)
        else:
            from rembg import remove, new_session
            res = remove(im, session=new_session("u2net"))
        a = res.split()[3]
        a = a.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))  # defringe: หดขอบ 2px
        res.putalpha(a)
        res.crop(a.getbbox()).save(out)
    return Image.open(out).convert("RGBA")


def compose_bg(c):
    bgs = [find(s) for s in c["bg"]]
    if c["layout"] == "split" and len(bgs) == 2 and all(bgs):
        top = grade(cover_fit(Image.open(bgs[0]), W, HH), "teal-orange")
        top = ImageEnhance.Color(top).enhance(1.3)
        bot = ImageOps.grayscale(cover_fit(Image.open(bgs[1]), W, HH)).convert("RGB")
        bot = Image.blend(ImageEnhance.Brightness(bot).enhance(.5), Image.new("RGB", (W, HH), (20, 40, 52)), .35)
        m = Image.new("L", (W, HH), 0)
        for y in range(HH):  # รอยต่อเฉียงนุ่ม
            for x in range(0, W, 4):
                v = 255 if y > HH * .5 + (x - W / 2) * .18 + 0 else 0
                m.paste(v, (x, y, x + 4, y + 1))
        m = m.filter(ImageFilter.GaussianBlur(18))
        bg = Image.composite(bot, top, m)
    else:
        src = bgs[0] or find("S27")
        bg = grade(cover_fit(Image.open(src), W, HH), c["grade"])
        bg = bg.filter(ImageFilter.GaussianBlur(2))
    # แสงรั่วมุมขวาบน
    leak = Image.radial_gradient("L").resize((900, 900)).point(lambda v: 255 - v)
    glow = Image.new("RGB", (W, HH), (255, 140, 40))
    lm = Image.new("L", (W, HH), 0)
    lm.paste(leak.point(lambda v: int(v * .35)), (W - 520, -480))
    bg = Image.composite(glow, bg, lm)
    return vignette(bg)


def place_hero(bg, c):
    hero = cutout(c["hero"], c.get("crop"), c.get("key", False))
    x, y, w, h = c["hero_box"]
    hero.thumbnail((w, h), Image.LANCZOS)
    px, py = x + (w - hero.width) // 2, y + (h - hero.height)
    a = hero.split()[3]
    # เงาสัมผัสพื้น
    sh = Image.new("L", bg.size, 0)
    ell = Image.new("L", (int(hero.width * .9), 60), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(ell).ellipse((0, 0, ell.width - 1, 59), fill=170)
    sh.paste(ell, (px + int(hero.width * .05), py + hero.height - 34))
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    bg = Image.composite(Image.new("RGB", bg.size, (0, 0, 0)), bg, sh)
    # ย้อมโทนฉากลงตัวเด่น + light wrap
    tone = bg.crop((px, py, px + hero.width, py + hero.height)).filter(ImageFilter.GaussianBlur(30))
    rgb = Image.blend(hero.convert("RGB"), tone, .12)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.1)
    edge = ImageChops.subtract(a, a.filter(ImageFilter.MinFilter(9))).filter(ImageFilter.GaussianBlur(4))
    wrap = Image.blend(rgb, tone.point(lambda v: min(255, int(v * 1.6))), .55)
    rgb = Image.composite(wrap, rgb, edge.point(lambda v: int(v * .6)))
    bg.paste(rgb, (px, py), a)
    # edge sheet: ขยายขอบ 2 เท่าให้ตรวจ
    ex = bg.crop((px - 20, py - 20, px + hero.width + 20, py + hero.height + 20))
    ex = ex.resize((ex.width * 2, ex.height * 2), Image.NEAREST)
    return bg, ex, (px, py, hero.width, hero.height)


def html(c, bgpath):
    f = lambda n: os.path.join(FONTS, n)
    fx, fy = c["arrow"]["from"]
    tx, ty = c["arrow"]["to"]
    mx, my = (fx + tx) / 2, min(fy, ty) - 90
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Mitr;src:url('file://{f("mitr-thai-700-normal.woff2")}');font-weight:700;unicode-range:U+0E01-0E5B,U+200C-200D,U+25CC}}
@font-face{{font-family:Mitr;src:url('file://{f("mitr-latin-700-normal.woff2")}');font-weight:700;unicode-range:U+0000-00FF,U+2000-206F}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1280px;height:720px;overflow:hidden;font-family:Mitr;font-weight:700}}
.bg{{position:absolute;inset:0;width:1280px;height:720px}}
.box{{position:absolute;left:52px;padding:6px 26px 14px;line-height:1.3;transform:rotate(-4deg);box-shadow:0 12px 30px rgba(0,0,0,.55)}}
#l1{{top:250px;background:#F5B700;color:#141110;font-size:84px;white-space:nowrap}}
#l2{{top:395px;left:70px;background:#fff;color:#141110;font-size:72px;transform:rotate(-2deg);white-space:nowrap}}
#badge{{position:absolute;left:46px;top:46px;background:#E0352B;color:#fff;font-size:44px;padding:4px 24px 10px;border-radius:14px;transform:rotate(-6deg)}}
#tag{{position:absolute;left:60px;top:590px;color:#F4EBDD;font-size:46px;padding:2px 20px 8px;border:5px solid #F5B700;border-radius:12px;background:rgba(20,17,16,.55)}}
</style></head><body>
<img class="bg" src="file://{bgpath}">
<div id="badge">{c["badge"]}</div>
<div class="box" id="l1">{c["lines"][0]}</div><div class="box" id="l2">{c["lines"][1]}</div>
<div id="tag">{c["tag"]}</div>
<svg style="position:absolute;left:0;top:0" width="1280" height="720"><defs><marker id="h" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#F5B700"/></marker></defs>
<path d="M{fx} {fy} Q{mx} {my} {tx} {ty}" fill="none" stroke="#F5B700" stroke-width="13" stroke-linecap="round" marker-end="url(#h)" style="filter:drop-shadow(0 4px 6px rgba(0,0,0,.6))"/></svg>
</body></html>"""


# ข้อความต้องไม่ชนตัวเด่น/ลูกศร/ขอบ: ย่อฟอนต์จนพอดีคอลัมน์ซ้าย (≤ ขอบตัวเด่น - 20px) แล้วตรวจ
CHECKJS = """const CHECK=(hero)=>{const hx=hero[0]-20;const R=id=>document.getElementById(id).getBoundingClientRect();
for(const id of ['l1','l2']){const el=document.getElementById(id);let f=parseFloat(getComputedStyle(el).fontSize);while(R(id).right>hx&&f>40){f-=2;el.style.fontSize=f+'px';}}
const boxes=['l1','l2','badge','tag'].map(id=>[id,R(id)]);const err=[];
const H={left:hero[0],top:hero[1],right:hero[0]+hero[2],bottom:hero[1]+hero[3]};
const hit=(a,b)=>a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top;
for(const [id,r] of boxes){if(hit(r,H))err.push(id+' ชนตัวเด่น');if(r.right>1280||r.left<0||r.bottom>720||r.top<0)err.push(id+' ล้นขอบ');}
const P=document.querySelector('svg path');const L=P.getTotalLength();for(let i=0;i<=60;i++){const q=P.getPointAtLength(L*i/60);for(const [id,r] of boxes){if(q.x>r.left-6&&q.x<r.right+6&&q.y>r.top-6&&q.y<r.bottom+6){err.push('ลูกศรทับ '+id);break;}}}
return {fontsize:[R('l1').right,R('l2').right],errors:[...new Set(err)]};};"""


def main():
    meta = []
    shots = []
    for c in COVERS:
        if not find(c["hero"]):
            print("SKIP", c["id"], "missing hero", c["hero"]); continue
        bg = compose_bg(c)
        bg, ex, box = place_hero(bg, c)
        bp = os.path.join(H, "work", f"bg-{c['id']}.png")
        bg.save(bp)
        ex.save(os.path.join(H, f"edge-{c['id']}.png"))
        hp = os.path.join(H, "work", f"cover-{c['id']}.html")
        open(hp, "w", encoding="utf-8").write(html(c, bp))
        shots.append((hp, os.path.join(H, f"cover-{c['id']}.png")))
        meta.append({**c, "hero_px": box, "file": f"cover-{c['id']}.png", "edge_checked": False})
    js = CHECKJS + "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});" + \
         "".join(f"await p.goto('file://{a}');await p.waitForTimeout(400);console.log('{os.path.basename(o)}',JSON.stringify(await p.evaluate(CHECK,{json.dumps(m['hero_px'])})));await p.screenshot({{path:'{o}'}});" for (a, o), m in zip(shots, meta)) + "await b.close();})();"
    subprocess.run(["node", "-e", js], check=True)
    ims = [Image.open(o) for _, o in shots]
    if ims:
        cmp_ = Image.new("RGB", (1280, 360 * len(ims) + 200), (255, 255, 255))
        for i, im in enumerate(ims):
            cmp_.paste(im.resize((640, 360)), (0, i * 360))
            cmp_.paste(im.resize((200, 112)), (700, i * 360 + 20))  # ย่อ 200px ต้องยังอ่านออก
        cmp_.save(os.path.join(H, "compare.png"))
    json.dump(meta, open(os.path.join(H, "covers.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("covers:", [m["file"] for m in meta])


if __name__ == "__main__":
    main()
