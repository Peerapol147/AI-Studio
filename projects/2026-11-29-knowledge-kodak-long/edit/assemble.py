"""ประกอบคลิปยาว Kodak (16:9 1920x1080 30fps) จาก shots.json — ห้องตัดต่อบนเครื่องผู้ใช้

ขั้น:  python -X utf8 assemble.py plates     → plates.json (ช็อต → ไฟล์ฟุตเทจ/ช่วง/ครอป/โหมด) ให้ตรวจ
       python -X utf8 assemble.py segs [-j 3] → render/seg/sNNN.mp4 ทีละช็อต (ฟุตเทจ + การเคลื่อน + กราฟิก/การ์ด)
       python -X utf8 assemble.py join        → render/timeline.mp4 (ทรานซิชัน xfade ตามความหมาย)
       python -X utf8 assemble.py audio       → render/mix.wav (เสียงพูด + เพลง duck + sfx, -15 LUFS)
       python -X utf8 assemble.py final RC1   → C:/Users/PC/Desktop/Godak/kodak-long-RC1.mp4 (ทับซับ + ป้าย + เสียง)

ไฟล์ฟุตเทจ/เพลงอยู่นอก repo (FOOT) ห้าม commit; ภาษาเวลา = วินาทีของ voice_clean.wav
การเคลื่อน (motion v3.8 ปรับ 16:9): ramp-push (rampU ของ fx.js: 55% ใน 30% แรก ช้ากลาง เร่งเข้าคัต),
การ์ดภาพนิ่ง parallax, แผง/เต็มจอบนฟุตเทจ, impact shake+flash ที่กุญแจ, glitch-in ข่าว, ทรานซิชัน whip/zoom/flash/fade
"""
import json, math, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

H = os.path.dirname(os.path.abspath(__file__))
FOOT = "C:/Users/PC/Downloads/footage/kodak"
R = FOOT + "/render"
VOICE = "C:/Users/PC/Desktop/Godak/work/voice_clean.wav"
OUTDIR = "C:/Users/PC/Desktop/Godak"
FPS = 30
W, HH = 1920, 1080
FF = "ffmpeg"

V3 = os.environ.get("KODAK_V3") == "1"  # RC12: cold open (coldopen.py) + ตัด s006/s007 (ประโยค 37 ปี ย้ายไปเปิด)
V2 = os.environ.get("KODAK_V2") == "1" or V3  # RC10: voice_v2 (ตัด air) + shots_v2/subs_v2/labels_v2 (retime.py)
SHOTS_FILE = "shots_v2.json" if V2 else "shots.json"
D = json.load(open(os.path.join(H, SHOTS_FILE), encoding="utf-8"))
COLD = json.load(open("C:/Users/PC/Downloads/footage/kodak/render/cold/cold.json")) if V3 else None
SPAN = (24.24, 33.46)  # เวลา voice_v2 ของ s006+s007 ที่ย้ายไปเปิด
SKIP = {"s006", "s007"} if V3 else set()
INTRO = 0.0 if V3 else (1.0 if V2 else 0.0)  # RC11 ผู้ใช้: "เริ่มคลิปมาโต้งๆ ไม่มีลูกเล่น" → intro 1 วิ (มืด + แฟลชฟิล์ม + riser/ชัตเตอร์) ทุกอย่างเลื่อน +1 วิ
TMAP = json.load(open(os.path.join(H, "timemap.json"), encoding="utf-8"))["cuts"] if V2 else []


def tm(t):
    """เวลาเก่า (voice_clean) → เวลาใหม่ (voice_v2)"""
    s_ = 0.0
    for c in TMAP:
        if t >= c["t"] + c["len"]:
            s_ += c["len"]
        elif t > c["t"]:
            return c["t"] - s_
    return t - s_
SH = D["shots"]
GMAN = {g["shot"]: g["file"] for g in json.load(open(os.path.join(H, "graphics/manifest.json"), encoding="utf-8"))["graphics"]}


def F(t):  # วินาที → เฟรม
    return int(round(t * FPS))


# ---------------------------------------------------------------- plates
# ช่วงใช้ได้ต่อแหล่ง (จาก footage-manifest.md) สำหรับฟุตเทจพื้นใต้การ์ด/แผง/กราฟิก — ไม่ซ้ำช่วงของช็อตหลัก
POOLS = {
    "A01": [("A01", 15, 48), ("A01", 95, 102), ("A01", 120, 142), ("A01", 160, 172), ("lib/L05_sasson_holding", 1, 10), ("lib/L09_sasson_talk", 1, 11)],
    "A02": [("A02", 5, 9), ("A02", 11.7, 19), ("lib/L21_eastman_bw", 1, 11), ("lib/L22_museum_eastman", 1, 15)],
    "A03": [("lib/L54_brownie_cameras", 5, 90), ("lib/L46_vox_brownie_ads", 5, 75)],
    "A04": [("A04", 6, 30), ("A04", 37, 55)],
    "A05": [("lib/L49_vox_1hrlab_times_sq", 1, 15), ("lib/L50_lab_machine", 2, 48)],
    "A06": [("lib/L48_vox_digital_headlines", 2, 36)],
    "A07": [("A07", 11, 87), ("A07b1", 5, 23)],
    "A08": [("A08", 9.4, 14.5), ("A08", 19.2, 25), ("lib/L29_ad_instamatic", 1, 40), ("lib/L07_laptop_printer", 1, 10)],
    "A09": [("A09", 30, 100)],
    "A10": [("A10", 2, 17), ("A10", 23, 37), ("lib/L33_wroc_kodak_signs", 1, 37)],
    "A13": [("A13", 5, 9), ("A14", 16, 52), ("lib/L56_fujifilm_medical", 1, 23)],
    "A14": [("A14", 16, 52), ("lib/L57_fujifilm_building", 0.5, 6.5)],
    "A15": [("A15b1", 3, 16), ("lib/L19_building_implosion", 1, 12)],
}
# ช็อตหลักที่ห้อง Footage ตัดไว้แล้ว (shots/sXXX.mp4)
CUT = {l.split("\t")[0]: l.split("\t")[1] for l in open(FOOT + "/shot-cuts.tsv", encoding="utf-8") if l.strip() and not l.startswith("#")}
# ครอปตัดลายน้ำ/แถบ/ซับฝัง (x, y, w, h เป็นสัดส่วน)
CROP_SRC = {"A02": (.18, .17, .62, .62), "A07": (0, .15, .85, .85), "A08": (.12, .14, .76, .76), "A10": (.08, .08, .84, .84),
            "A10b1": (.08, .08, .84, .84), "A14": (.20, .14, .56, .56), "A15b1": (.1, 0, .8, .8), "A13": (.18, .04, .8, .8),
            "lib/L1": (.1, 0, .8, .8), "lib/L19": (.08, .08, .84, .84), "lib/L2": (0, 0, .9, .9), "lib/L44": (0, .1, .9, .9),
            "lib/L45": (0, .1, .9, .9), "lib/L46": (0, .1, .9, .9), "lib/L48": (0, .1, .9, .9), "lib/L49": (0, .1, .9, .9), "lib/L56": (.06, .18, .8, .8),
            "lib/L53": (0, 0, .75, .75), "lib/L33": (0, 0, .8, .8), "lib/L3": (0, 0, .8, .8)}
PIX_SUB = {"P26-247684": "pixabay/P26-3174"}  # 247684 = จอเขียวเปล่า 0-3.4 วิ (ห้อง Footage) → ใช้กุญแจอีกคลิป
CARD_STILL = {"S01": "S01-george-eastman.jpg", "S02": "S02-kodak-1888-ad.jpg", "S03": "S03-kodak-ad-1891-press-the-button.jpg",
              "S04": "S04-brownie-1900.jpg", "S06": "X-S06-proto.jpg",  # เฟรม A01 (PBS) 0:11 — เฟรม L03 มีลายน้ำ Kodak (qa RC7 B5)
              "S07": "S07-steve-sasson.jpg",
              "S09": "S09-sony-mavica-1981-prototype.jpg", "S10": "S10b-kodak-dcs-100.jpg", "S11": "S11-kodak-easyshare-cx7300.jpg",
              "S12": "S12-iphone-original-docked.jpg", "S13": "S13-kodak-tower.jpg", "S17": "S17-shigetaka-komori.jpg",
              "S30": "S30-hbs-baker-library.jpg"}


# ช็อตที่ฟุตเทจจาก shots.json ไม่เหมาะ (ตรวจ contact sheet) → (ไฟล์, จุดเริ่ม)
OVERRIDE = {"s011": ("lib/L22_museum_eastman", 1.0), "s133": ("pixabay/P11-199856", 6.0),  # s133: พื้นหลังเดิมขยับน้อย → ภาพนิ่ง 2.5 วิ (B7 RC12)  # P06-3451 = กล้องบนพื้นขาว การ์ดบังหมด เหลือพื้นขาวเรียบ
            "s161": ("lib/P05_scroll_photos_169445", 2.0),  # การ์ดท้าย: พื้นขาวเบลอสว่างเกิน → เลื่อนดูรูปบนมือถือ
            # P01-23083 / P01-55196 = กรอบฟิล์มเปล่า (พื้นว่าง), P01-4050 = เครื่องฉายการ์ตูนแบน → ฟุตเทจฟิล์มจริง
            "s037": ("lib/L14_film_slitting", 3.0), "s055": ("lib/L53_film_production_2020s", 5.0),
            "s118": ("lib/L23_film_coating", 1.0), "s137": ("lib/L15_film_boxes_line", 10.0),
            "s152": ("lib/L53_film_production_2020s", 30.0), "s120": ("lib/L24_film_boxes_wall", 0.5),
            "s158": ("lib/L53_film_production_2020s", 50.0),
            "s021": ("lib/L44_vox_early_ads", 3.0),  # P17-96817 = ลายเหลืองบนพื้นดำเกือบทั้งจอ
            # RC1 contact sheet: ภาพไม่ตรงเรื่อง / การ์ตูนแบน
            "s026": ("lib/L45_vox_snapshots", 27.0),  # แผ่นเสียง → รูป snapshot ครอบครัว (บท: รูปครอบครัว รูปเที่ยว)
            "s130": ("lib/L56_fujifilm_medical", 15.6, 0.7),  # กระเพาะการ์ตูนแบน → เครื่องมือแพทย์ Fujifilm
            "s145": ("lib/L50_lab_machine", 14.0),
            # QA อิสระ RC3: การ์ดสรุป 11:38-11:50 พื้นมืดนิ่ง → ฟุตเทจโรงงานสว่าง เคลื่อนไหว
            "s146": ("lib/L18_factory_modern", 2.0), "s147": ("lib/L18_factory_modern", 9.0),
            "s148": ("lib/L18_factory_modern", 16.0),
            # QA อิสระ RC3 🟡: ช่วงใบมีดโกนใช้ดอกไม้/กิ่งไม้ → ฟุตเทจโกนหนวด (คลิปเดียว 8 วิ: ต่างความเร็ว + กลับซ้ายขวา)
            "s034": ("pixabay/P20-32057", 0.0, 0.65), "s035": ("pixabay/P20-32057", 1.0, 0.9, "hflip"),
            "s093": ("pixabay/P20-32057", 0.3, 0.95), "s094": ("pixabay/P20-32057", 3.0, 0.8, "hflip"),
            "s122": ("A14", 20.0),
            "s030": ("lib/L15_film_boxes_line", 30.0)}  # qa RC4: ภาพแทบไม่ขยับ 141.5-144 (พื้นนิ่ง) → สายพานกลักฟิล์ม  # ~5,000 คน: พื้นเกือบดำ → งานแถลง Fujifilm (เบลอ)
# QA อิสระ RC3: s062 กระดาษรายงานว่าง (ขั้น 1 มีแค่หัวข้อ) → ฟุตเทจล้วน + ป้าย Vince Barabba
LAYER_OVERRIDE = {"s062": "footage", "s051": "card"}  # s051 เทปคาสเซ็ตมืด/เบลอ (RC7) → การ์ดภาพนิ่ง S21 บนฟุตเทจเดิม
GOFF = {"s065": 2.0}  # เริ่มกราฟิกเร็วขึ้น 2 วิ: กระดาษว่างก่อนเนื้อหาโผล่สั้นลง
# QA อิสระ RC3: ป้าย/ข้อความล่างของกราฟเต็มจอชนแถบซับ (y 870-1010) → ยกกราฟิกขึ้น (px) — วัดจาก alpha ของ webm
GSHIFT = {"s073": 70, "s075": 70, "s087": 70, "s088": 70, "s090": 70, "s104": 70, "s108": 70,
          "s114": 70, "s115": 70, "s131": 70, "s132": 70, "s133": 70, "s154": 70, "s158": 70,
          }
GSCALE = {}  # (กุญแจ 1-3 และ ~5,000 คน แก้ใน g/*.html แทน: ย่อทั้งกราฟิกเห็นขอบกล่อง)
EXPOSE = {"s051": "eq=brightness=0.10:gamma=1.7:contrast=1.1"}  # เทปคาสเซ็ตมืดเกิน


def letterbox(path, L):
    """หาขอบดำฝังในไฟล์ (cropdetect) → (w,h,x,y) หรือ None; แคชไว้"""
    cache = os.path.join(R, "letterbox.json")
    c = json.load(open(cache)) if os.path.exists(cache) else {}
    if path not in c:
        o = subprocess.run([FF, "-hide_banner", "-ss", str(min(2, L / 3)), "-t", "6", "-i", path, "-vf",
                            "cropdetect=limit=24:round=2:reset=0", "-f", "null", "-"], capture_output=True, text=True).stderr
        last = [l for l in o.splitlines() if "crop=" in l]
        c[path] = last[-1].split("crop=")[1].strip() if last else ""
        os.makedirs(R, exist_ok=True)
        json.dump(c, open(cache, "w"), indent=0)
    return c[path]


# การ์ดติดกันใช้ภาพเดียวกัน → ภาพอีกมุมของของจริงชิ้นเดียวกัน
CARD_STILL_SHOT = {"s083": "S10-kodak-dcs-system.jpg", "s051": "S21-cassette-tape.jpg"}


def crop_for(src):
    best = None
    for k, v in CROP_SRC.items():
        if src == k or (k.startswith("lib/") and src.startswith(k)):
            if best is None or len(k) > len(best[0]):
                best = (k, v)
    return best[1] if best else None


def probe(path):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-show_entries", "format=duration", "-of", "json", path], capture_output=True, text=True).stdout
    j = json.loads(o)
    return j["streams"][0]["width"], j["streams"][0]["height"], float(j["format"]["duration"])


def trans(s):
    t = s["transition_in"]
    if t.startswith("fade จากดำ"):
        return "fadein", 0.6
    if t.startswith("fade"):
        return "fade", 0.6
    if t.startswith("whip"):
        return "whip", 0.3
    if t.startswith("zoom"):
        return "zoom", 0.4
    if t.startswith("flash"):
        return "flash", 0.3
    return "cut", 0


def make_plates():
    cursor = {k: [0, 0.0] for k in POOLS}  # [index ช่วง, offset ภายในช่วง]
    plates = []
    for s in SH:
        b = s["base"]
        dur = s["dur"] + 0.6  # เผื่อหางให้ทรานซิชัน
        p = {"id": s["id"], "layer": LAYER_OVERRIDE.get(s["id"], s["layer"]), "type": s["type"], "dur": s["dur"], "trans": trans(s)}
        if s["id"] in OVERRIDE:
            f, a, *rt = OVERRIDE[s["id"]]
            p.update(file=f + ".mp4", src=f, start=a, rate=rt[0] if rt else 1.0)
            if "hflip" in rt:
                p["hflip"] = True
        elif s["id"] in CUT and s["layer"] == "footage":
            src = CUT[s["id"]].replace(".mp4", "")
            p.update(file=f"shots/{s['id']}.mp4", src=src, start=0.0, rate=1.0)
        elif b["kind"] == "pixabay":
            f = PIX_SUB.get(b["code"], "pixabay/" + b["code"])
            p.update(file=f + ".mp4", src=f, start=b["start"], rate=b.get("rate") or 1.0)
        else:
            pool = POOLS[b["src"]]
            i, off = cursor[b["src"]]
            for _ in range(len(pool) + 1):
                f, a, z = pool[i % len(pool)]
                if z - (a + off) >= dur:
                    break
                i, off = i + 1, 0.0
            f, a, z = pool[i % len(pool)]
            p.update(file=f + ".mp4", src=f, start=round(a + off, 2), rate=1.0)
            cursor[b["src"]] = [i, off + dur + 0.5]
        path = FOOT + "/" + p["file"]
        w, h, L = probe(path)
        p["res"] = [w, h]
        lb = letterbox(path, L)
        if lb:
            cw, ch, cx, cy = map(int, lb.split(":"))
            sym = abs(cx - (w - cw) / 2) < w * 0.02 and abs(cy - (h - ch) / 2) < h * 0.02
            one_axis = cw > w * 0.95 or ch > h * 0.95  # ขอบดำจริงอยู่แกนเดียว (letterbox/pillarbox) ไม่ใช่ฉากมืด
            if (ch < h * 0.97 or cw < w * 0.97) and sym and one_axis and ch > h * 0.4 and cw > w * 0.4:
                p["lbox"] = [cw, ch, cx, cy]
        need = p["start"] + dur * p["rate"]
        if need > L:  # ไม่พอ → ถอยจุดเริ่ม; ถ้าคลิปสั้นกว่าช็อต เฟรมท้ายค้างใน src_chain (tpad) แทนการวน
            p["start"] = max(0.0, round(L - dur * p["rate"] - 0.05, 2))
        # คลิปต้นทางที่เริ่มจากจอดำ (fade-in ของสต็อก) → เลื่อนจุดเริ่มให้พ้น
        e = subprocess.run([FF, "-hide_banner", "-ss", str(p["start"]), "-t", "3", "-i", path, "-vf",
                            "blackdetect=d=0.03:pix_th=0.10", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
        import re as _re
        bl = _re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)
        if bl and float(bl[0][0]) < 0.05:
            p["start"] = round(p["start"] + float(bl[0][1]) + 0.1, 2)
            p["skip_black"] = True
        p["crop"] = crop_for(p["src"].replace("shots/", ""))
        if s["id"] in CUT:
            p["crop"] = crop_for(CUT[s["id"]].replace(".mp4", "")) or p["crop"]
        p["boxed"] = s["layer"] == "footage" and h < 600  # ภาพข่าวความละเอียดต่ำ → การ์ดขอบมนบนตัวเองเบลอ
        if p["layer"] == "card":
            p["still"] = CARD_STILL_SHOT.get(s["id"]) or CARD_STILL[s["asset"]]
        if p["layer"] in ("panel", "full"):
            p["goff"] = GOFF.get(s["id"], 0.0)
            p["gshift"] = GSHIFT.get(s["id"], 0)
            p["graphic"] = "graphics/out/" + GMAN[s["id"]].replace(".html", ".webm")
        fx = s.get("fx", "")
        p["shake"] = "impact shake" in fx
        p["glitch"] = "glitch-in" in fx
        p["focus"] = "focus ring" in fx
        plates.append(p)
    json.dump(plates, open(os.path.join(H, "plates.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(plates), "plates →", os.path.join(H, "plates.json"))


# ---------------------------------------------------------------- segments
GRADE = "eq=saturation=0.92:contrast=1.05:gamma=0.97,colorbalance=rs=0.04:gs=0.01:bs=-0.05:rm=0.02:bm=-0.03"
FINISH = "vignette=PI/5,noise=alls=4:allf=t,format=yuv420p"


def ramp(z0, z1, n):
    """rampU ของ fx.js: ดัน 55% ใน 30% แรก (ease-out) ช้ากลาง เร่ง 15% สุดท้ายเข้าคัต"""
    u = f"min(on/{n},1)"
    return (f"{z0}+({z1}-{z0})*if(lt({u},0.3),0.55*sin({u}/0.3*PI/2),"
            f"if(lt({u},0.85),0.55+0.30*({u}-0.3)/0.55,0.85+0.15*pow(({u}-0.85)/0.15,2)))")


def zp(z, n, shake=False):
    x, y = "iw/2-iw/zoom/2", "ih/2-ih/zoom/2"
    if shake:  # impact shake amp 18px (ที่ 1080p) ค่อยๆ หายใน 0.6 วิ
        x += f"+if(lt(on,18),36*(1-on/18)*sin(on*2.3),0)"
        y += f"+if(lt(on,18),24*(1-on/18)*cos(on*3.1),0)"
    return f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s={W}x{HH}:fps={FPS}"


def src_chain(p, n, label="v"):
    """อินพุต 0 → ภาพเต็มจอ 2880x1620 ที่ตัด/ครอปแล้ว (ยังไม่เคลื่อน)"""
    c = []
    if p.get("rate", 1.0) != 1.0:
        c.append(f"setpts=(PTS-STARTPTS)/{p['rate']}")
    else:
        c.append("setpts=PTS-STARTPTS")
    c.append(f"fps={FPS}")
    c.append("tpad=stop_mode=clone:stop_duration=3")
    if p.get("hflip"):
        c.append("hflip")
    if p.get("lbox"):
        cw, ch, cx, cy = p["lbox"]
        c.append(f"crop={cw}:{ch}:{cx}:{cy}")
    if p.get("crop"):
        x, y, w, h = p["crop"]
        c.append(f"crop=iw*{w}:ih*{h}:iw*{x}:ih*{y}")
    c.append("scale=2880:1620:force_original_aspect_ratio=increase:flags=bicubic,crop=2880:1620,setsar=1")
    return ",".join(c)


def card_png(p):
    """ภาพนิ่งของจริง → การ์ดขอบมน + ขอบครีม + เงา (PNG RGBA 1920x1080) — ทำด้วย PIL"""
    from PIL import Image, ImageDraw, ImageFilter
    os.makedirs(R + "/cards", exist_ok=True)
    out = f"{R}/cards/{p['id']}.png"
    st = p["still"]
    if st.startswith("@"):
        f, t = st[1:].split("@")
        tmp = f"{R}/cards/{p['id']}-src.png"
        subprocess.run([FF, "-v", "error", "-y", "-ss", t, "-i", f"{FOOT}/{f}.mp4", "-frames:v", "1", tmp], check=True)
        im = Image.open(tmp).convert("RGB")
    else:
        im = Image.open(f"{FOOT}/stills/{st}").convert("RGB")
    maxw, maxh = 1180, 760
    k = min(maxw / im.width, maxh / im.height)
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    bw = 10
    cw, ch = im.width + 2 * bw, im.height + 2 * bw
    canvas = Image.new("RGBA", (W, HH), (0, 0, 0, 0))
    cx, cy = (W - cw) // 2, (HH - ch) // 2 - 30
    sh = Image.new("RGBA", (W, HH), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([cx + 10, cy + 26, cx + cw + 10, cy + ch + 26], 30, fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(28))
    canvas.alpha_composite(sh)
    card = Image.new("RGBA", (cw, ch), (244, 235, 221, 255))
    card.paste(im, (bw, bw))
    m = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], 26, fill=255)
    card.putalpha(m)
    canvas.alpha_composite(card, (cx, cy))
    canvas.save(out)
    return out


def box_mask():
    from PIL import Image, ImageDraw, ImageFilter
    out = f"{R}/cards/_boxmask.png"
    if os.path.exists(out):
        return out
    os.makedirs(R + "/cards", exist_ok=True)
    m = Image.new("RGBA", (W, HH), (0, 0, 0, 0))
    bw, bh = 1344, 756
    x0, y0 = (W - bw) // 2, (HH - bh) // 2 - 20
    sh = Image.new("RGBA", (W, HH), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 8, y0 + 22, x0 + bw + 8, y0 + bh + 22], 30, fill=(0, 0, 0, 170))
    sh.filter(ImageFilter.GaussianBlur(26)).save(f"{R}/cards/_boxshadow.png")
    a = Image.new("L", (W, HH), 0)
    ImageDraw.Draw(a).rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 28, fill=255)
    a.save(out)
    return out


def seg_cmd(p, nframes):
    n = nframes
    dur = n / FPS + 0.2
    src = FOOT + "/" + p["file"]
    inp = []
    inp += ["-ss", str(p["start"]), "-t", f"{dur * p.get('rate', 1.0) + 0.2:.3f}", "-i", src]
    fc = []
    base = src_chain(p, n)
    lay = p["layer"]
    if lay == "full":
        fc.append(f"[0:v]{base},{zp(f'1.04+0.05*on/{n}', n)},gblur=sigma=16,eq=brightness=-0.05,{GRADE}[bg]")
    elif p.get("boxed"):
        box_mask()
        inp += ["-i", f"{R}/cards/_boxmask.png", "-i", f"{R}/cards/_boxshadow.png"]
        fc.append(f"[0:v]{base},split[a][b]")
        fc.append(f"[a]scale={W}:{HH},gblur=sigma=22,eq=brightness=-0.18:saturation=0.7[blur]")
        fc.append(f"[b]scale=1344:756,{GRADE},pad={W}:{HH}:(ow-iw)/2:(oh-ih)/2-20,format=rgba[fg0]")
        fc.append("[1:v]format=gray,scale=1920:1080[m]")
        fc.append("[fg0][m]alphamerge[fg]")
        fc.append("[blur][2:v]overlay[bs]")
        fc.append(f"[bs][fg]overlay,scale=2880:1620,{zp(ramp(1.0, 1.10 if p['focus'] else 1.05, n), n)}[bg]")
    else:
        z1 = 1.18 if p.get("focus") else 1.08
        dof = ""
        if lay == "card":  # ฉากหลังการ์ด: ชัดตื้นเล็กน้อย (ภาพต่ำกว่า 600p เบลอมากขึ้น)
            dof = ",gblur=sigma=" + ("9" if p["res"][1] < 600 else "3")
        ex = ("," + EXPOSE[p["id"]]) if p["id"] in EXPOSE else ""
        fc.append(f"[0:v]{base},{zp(ramp(1.0, z1, n), n, p.get('shake'))}{dof}{ex},{GRADE}[bg]")
    cur = "bg"
    if lay == "card":
        png = card_png(p)
        idx = len([x for x in inp if x == "-i"])
        inp += ["-loop", "1", "-t", f"{dur:.3f}", "-i", png]
        # parallax: การ์ดขยาย 100→108% สวนกับฉากหลัง (qa RC4: 104% ยังดูนิ่ง)
        fc.append(f"[{idx}:v]format=rgba,scale=w='2112*(1+0.08*t/{dur:.2f})':h=-2:eval=frame[cd]")
        fc.append(f"[{cur}][cd]overlay=x='(W-w)/2':y='(H-h)/2':shortest=1[cv]")
        cur = "cv"
    if lay in ("panel", "full"):
        g = os.path.join(H, p["graphic"])
        idx = len([x for x in inp if x == "-i"])
        inp += ["-c:v", "libvpx-vp9"] + (["-ss", str(p["goff"])] if p.get("goff") else []) + ["-i", g]
        sh = p.get("gshift", 0)
        if p["id"] in GSCALE:  # ย่อทั้งกราฟิกชิดบน (ยกไม่ได้เพราะส่วนบนจะหลุดจอ) + ม่านเติมขอบ
            k = GSCALE[p["id"]]
            fc.append(f"[{idx}:v]format=rgba,setpts=PTS-STARTPTS,scale=iw*{k}:ih*{k},"
                      f"pad={W}:{HH}:(ow-iw)/2:0:color=0x141110@0.68[gx]")
        elif sh:  # ยกขึ้น sh px: ตัดบน แล้วต่อแถบล่างของกราฟิกเดิม (ม่าน+vignette เดิม) ไม่ให้เห็นรอยต่อ
            fc.append(f"[{idx}:v]format=rgba,setpts=PTS-STARTPTS,split[gA][gB]")
            fc.append(f"[gA]crop=iw:ih-{sh}:0:{sh}[gT]")
            fc.append(f"[gB]crop=iw:{sh}:0:ih-{sh}[gL]")
            fc.append("[gT][gL]vstack[gx]")
        else:
            fc.append(f"[{idx}:v]format=rgba,setpts=PTS-STARTPTS[gx]")
        fc.append(f"[{cur}][gx]overlay=eof_action=repeat:format=auto[gv]")
        cur = "gv"
    post = []
    if p.get("shake") and lay != "footage":
        # กุญแจ: เขย่าทั้งเฟรม + แฟลชขาว 0.15 วิ
        post.append("scale=2016:1134,crop=1920:1080:'48+if(lt(n,18),36*(1-n/18)*sin(n*2.3),0)':'27+if(lt(n,18),24*(1-n/18)*cos(n*3.1),0)'")
        post.append("eq=brightness='if(lt(t,0.15),0.35*(1-t/0.15),0)':eval=frame")
    if p.get("glitch"):
        post.append("rgbashift=rh=14:bh=-14:gv=4:enable='lt(t,0.25)',noise=alls=30:allf=t:enable='lt(t,0.25)'")
    post.append(FINISH)
    fc.append(f"[{cur}]" + ",".join(post) + "[out]")
    out = f"{R}/seg/{p['id']}.mp4"
    return [FF, "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[out]", "-frames:v", str(n),
            "-an", "-c:v", "libx264", "-crf", "13", "-preset", "veryfast", "-g", "30", out]


def seg_frames():
    """เฟรมต่อช็อต (ไม่รวมหาง) + หางที่ต้องเผื่อให้ทรานซิชันเข้าช็อตถัดไป"""
    pl = json.load(open(os.path.join(H, "plates.json"), encoding="utf-8"))
    res = []
    for i, p in enumerate(pl):
        s = SH[i]
        n = F(s["end"]) - F(s["start"])
        tail = 0
        if i + 1 < len(pl):
            k, T = pl[i + 1]["trans"]
            if k != "cut":
                tail = F(T)
        res.append((p, n, tail))
    return res


def seg_hash(p, nf):
    """แฮชของทุกอย่างที่ทำให้ seg ต่างไป: plate + จำนวนเฟรม + ไฟล์กราฟิก/ภาพนิ่ง (ขนาด+mtime) + คำสั่ง ffmpeg"""
    import hashlib
    parts = [json.dumps(p, sort_keys=True, ensure_ascii=False), str(nf)]
    for f in [os.path.join(H, p["graphic"]) if p.get("graphic") else None,
              f"{FOOT}/stills/{p['still']}" if p.get("still") and not p["still"].startswith("@") else None]:
        if f and os.path.exists(f):
            st = os.stat(f)
            parts.append(f"{f}:{st.st_size}:{int(st.st_mtime)}")
    return hashlib.sha1("|".join(parts).encode("utf-8")).hexdigest()[:16]


def seg_ok(p, nf):
    side = f"{R}/seg/{p['id']}.json"
    out = f"{R}/seg/{p['id']}.mp4"
    return os.path.exists(out) and os.path.exists(side) and json.load(open(side)).get("hash") == seg_hash(p, nf)


def render_segs(jobs=3, only=None):
    """สร้างเฉพาะ seg ที่แฮชไม่ตรง (ของเก่า/ไม่มี) — ไม่ใช้ cache เก่า (QA A4)"""
    os.makedirs(R + "/seg", exist_ok=True)
    work = [(p, n + t) for p, n, t in seg_frames() if not only or p["id"] in only]

    def run(x):
        p, nf = x
        out = f"{R}/seg/{p['id']}.mp4"
        if not only and seg_ok(p, nf):
            return p["id"], "skip"
        if p.get("graphic") and not os.path.exists(os.path.join(H, p["graphic"])):
            return p["id"], "wait-graphic"
        r = subprocess.run(seg_cmd(p, nf), capture_output=True, text=True)
        if r.returncode == 0:
            json.dump({"hash": seg_hash(p, nf), "frames": nf}, open(f"{R}/seg/{p['id']}.json", "w"))
        return p["id"], ("ok" if r.returncode == 0 else "ERR " + r.stderr[-600:])

    with ThreadPoolExecutor(jobs) as ex:
        for sid, st in ex.map(run, work):
            print(sid, st, flush=True)


# ---------------------------------------------------------------- join
XF = {"whip": "hblur", "zoom": "zoomin", "flash": "fadewhite", "fade": "fade"}


def join():
    segs = seg_frames()
    inp, fc = [], []
    for p, n, t in segs:
        inp += ["-i", f"{R}/seg/{p['id']}.mp4"]
    cur = "0:v"
    acc = segs[0][1]  # เฟรมสะสมของเส้นเวลา (ไม่รวมหาง)
    k0, T0 = segs[0][0]["trans"]
    if k0 == "fadein":
        fc.append(f"[0:v]fade=t=in:d={T0}[c0]")
        cur = "c0"
    for i in range(1, len(segs)):
        p, n, t = segs[i]
        k, T = p["trans"]
        prev_tail = segs[i - 1][2]
        if k == "cut":
            fc.append(f"[{cur}][{i}:v]concat=n=2:v=1:a=0[c{i}]")
        else:
            off = acc / FPS
            fc.append(f"[{cur}][{i}:v]xfade=transition={XF.get(k, 'fade')}:duration={prev_tail / FPS:.4f}:offset={off:.4f}[c{i}]")
        cur = f"c{i}"
        acc += n
    total = acc
    fc.append(f"[{cur}]fade=t=out:st={(total - 30) / FPS:.3f}:d=1,format=yuv420p[v]")
    script = f"{R}/join.ffscript"
    open(script, "w").write(";\n".join(fc))
    cmd = [FF, "-v", "error", "-y", *inp, "-filter_complex_script", script, "-map", "[v]", "-frames:v", str(total),
           "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", f"{R}/timeline.mp4"]
    print("join", len(segs), "segs", total, "frames")
    subprocess.run(cmd, check=True)


def join2(jobs=3):
    """ต่อแบบชิ้นส่วน: ทุกช็อต = [ทรานซิชันเข้า T เฟรม (xfade หาง A กับหัว B)] + [เนื้อช็อตที่เหลือ] → concat (copy)"""
    segs = seg_frames()
    os.makedirs(R + "/pieces", exist_ok=True)
    work = []
    for i, (p, n, t) in enumerate(segs):
        k, T = p["trans"]
        Tf = segs[i - 1][2] if (i > 0 and k not in ("cut", "fadein")) else 0
        src = f"{R}/seg/{p['id']}.mp4"
        if Tf:
            a = f"{R}/seg/{segs[i - 1][0]['id']}.mp4"
            na = segs[i - 1][1]
            fc = (f"[0:v]trim=start_frame={na}:end_frame={na + Tf},setpts=PTS-STARTPTS,settb=AVTB,fps={FPS}[a];"
                  f"[1:v]trim=end_frame={Tf},setpts=PTS-STARTPTS,settb=AVTB,fps={FPS}[b];"
                  f"[a][b]xfade=transition={XF.get(k, 'fade')}:duration={Tf / FPS:.4f}:offset=0,format=yuv420p[v]")
            work.append((f"{R}/pieces/{p['id']}-a.mp4", ["-i", a, "-i", src], fc, Tf))
        vf = f"trim=start_frame={Tf}:end_frame={n},setpts=PTS-STARTPTS"
        if k == "fadein":
            vf += f",fade=t=in:d={T}"
        work.append((f"{R}/pieces/{p['id']}-b.mp4", ["-i", src], f"[0:v]{vf},format=yuv420p[v]", n - Tf))

    def run(w):
        out, inp, fc, nf = w
        r = subprocess.run([FF, "-v", "error", "-y", *inp, "-filter_complex", fc, "-map", "[v]", "-frames:v", str(nf), "-r", str(FPS),
                            "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], capture_output=True, text=True)
        return out, r.returncode, r.stderr[-300:]

    with ThreadPoolExecutor(jobs) as ex:
        for out, rc, err in ex.map(run, work):
            if rc:
                print("ERR", out, err)
    lst = f"{R}/pieces/list.txt"
    open(lst, "w").write("".join("file '" + w[0] + "'" + chr(10) for w in work))
    subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{R}/timeline.mp4"], check=True)
    total = sum(w[3] for w in work)
    print("timeline", total, "frames =", total / FPS, "s")


def build(tag, jobs=3):
    """ไฟล์ส่ง: ทุกช็อต = ชิ้น [ทรานซิชันเข้า] + [เนื้อช็อต] ทับซับ+ป้ายในชิ้นเลย → concat (copy) + เสียง
    (RC4/RC5: timeline.mp4 ที่ concat-copy แล้ว seek ด้วย -ss ลงผิด ~30 วิ → ไม่มีการ seek ไฟล์รวมอีก)"""
    segs = seg_frames()
    stale = [p["id"] for p, n, t in segs if not seg_ok(p, n + t)]
    if stale:
        raise SystemExit(f"seg ไม่ตรงแฮช/ไม่มี (ต้อง segs ก่อน): {stale}")
    gdir = os.path.join(H, "graphics")
    labels = json.load(open(os.path.join(gdir, "labels_v2.batch.json" if V2 else "labels.batch.json"), encoding="utf-8"))
    subs = os.path.join(gdir, "out/subtitles_v2.webm" if V2 else "out/subtitles.webm")
    od = f"{R}/build-{tag}"
    os.makedirs(od, exist_ok=True)
    work, f0 = [], 0
    total = sum(n for p, n, t in segs)
    for i, (p, n, t) in enumerate(segs):
        k, T = p["trans"]
        Tf = segs[i - 1][2] if (i > 0 and k not in ("cut", "fadein")) else 0
        src = f"{R}/seg/{p['id']}.mp4"
        parts = []
        if p["id"] in SKIP:  # RC12: ย้ายไป cold open — ข้ามชิ้น แต่นับเฟรมต่อ (เวลาซับ/ป้ายของชิ้นหลังยังเป็นเวลา v2 → ใช้ชิ้นจากแคชได้)
            f0 += n
            continue
        if Tf:
            a = f"{R}/seg/{segs[i - 1][0]['id']}.mp4"
            na = segs[i - 1][1]
            parts.append(("a", ["-i", a, "-i", src],
                          f"[0:v]trim=start_frame={na}:end_frame={na + Tf},setpts=PTS-STARTPTS,settb=AVTB,fps={FPS}[x0];"
                          f"[1:v]trim=end_frame={Tf},setpts=PTS-STARTPTS,settb=AVTB,fps={FPS}[x1];"
                          f"[x0][x1]xfade=transition={XF.get(k, 'fade')}:duration={Tf / FPS:.4f}:offset=0[base]", Tf))
        vf = f"[0:v]trim=start_frame={Tf}:end_frame={n},setpts=PTS-STARTPTS"
        if k == "fadein":
            vf += f",fade=t=in:d={T}"
        parts.append(("b", ["-i", src], vf + "[base]", n - Tf))
        for tagp, inp, fc, nf in parts:
            a0 = f0 / FPS
            d = nf / FPS
            inp = list(inp)
            fcs = [fc]
            idx = inp.count("-i")
            inp += ["-c:v", "libvpx-vp9", "-ss", f"{a0:.4f}", "-i", subs]
            fcs.append(f"[{idx}:v]format=yuva420p,trim=end_frame={nf},setpts=PTS-STARTPTS[sub]")
            fcs.append("[base][sub]overlay=eof_action=pass:format=auto[v0]")
            cur = "v0"
            for j, l in enumerate(labels):
                at, ld = l["_at"], l["dur"] + 0.1
                if at + ld <= a0 or at >= a0 + d:
                    continue
                idx = inp.count("-i")
                if at >= a0:
                    inp += ["-c:v", "libvpx-vp9", "-i", os.path.join(gdir, l["_out"])]
                    pad = f",tpad=start={F(at - a0)}:color=0x00000000"
                else:
                    inp += ["-c:v", "libvpx-vp9", "-ss", f"{a0 - at:.4f}", "-i", os.path.join(gdir, l["_out"])]
                    pad = ""
                fcs.append(f"[{idx}:v]format=rgba,setpts=PTS-STARTPTS{pad},format=yuva420p[l{j}]")
                fcs.append(f"[{cur}][l{j}]overlay=eof_action=pass:format=auto[w{j}]")
                cur = f"w{j}"
            if f0 + nf >= total:
                fcs.append(f"[{cur}]fade=t=out:st={max(0, d - 1.0):.3f}:d=1[{cur}f]")
                cur += "f"
            fcs.append(f"[{cur}]format=yuv420p[v]")
            out = f"{od}/{p['id']}-{tagp}.mp4"
            work.append((out, p["id"], f0, nf, [FF, "-v", "error", "-y", *inp, "-filter_complex", ";".join(fcs), "-map", "[v]",
                                                  "-frames:v", str(nf), "-r", str(FPS), "-c:v", "libx264", "-crf", "18",
                                                  "-preset", "medium", "-profile:v", "high", "-pix_fmt", "yuv420p", out]))
            f0 += nf

    import hashlib

    def key(w):
        """คีย์ของชิ้น = คำสั่ง ffmpeg (เฟรม/ตำแหน่ง/ป้าย) + แฮช seg + mtime ซับ/ป้ายที่ใช้ → ชิ้นเดิมใช้ซ้ำได้"""
        parts = [" ".join(w[4][:-1])]
        for a in w[4]:
            if isinstance(a, str) and a.endswith((".mp4", ".webm")) and os.path.exists(a):
                side = a[:-4] + ".json"
                parts.append(open(side).read() if a.endswith(".mp4") and os.path.exists(side) else f"{a}:{int(os.path.getmtime(a))}")
        return hashlib.sha1("|".join(parts).encode("utf-8")).hexdigest()

    def run(w):
        cache = f"{R}/build-cache/{os.path.basename(w[0])}"
        k = key(w)
        if os.path.exists(cache) and os.path.exists(cache + ".key") and open(cache + ".key").read() == k:
            return w[0], 0, "cached"
        cmd = w[4][:-1] + [cache]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            open(cache + ".key", "w").write(k)
        return w[0], r.returncode, r.stderr[-300:]

    os.makedirs(f"{R}/build-cache", exist_ok=True)
    with ThreadPoolExecutor(jobs) as ex:
        res_ = list(ex.map(run, work))
    errs = [(o, e) for o, rc, e in res_ if rc]
    print("ชิ้นใช้ซ้ำ", sum(1 for o, rc, e in res_ if e == "cached"), "/", len(res_))
    work = [(f"{R}/build-cache/{os.path.basename(w[0])}",) + tuple(w[1:]) for w in work]
    if errs:
        raise SystemExit(f"ERR {errs[:3]}")
    if V3:
        span = (F(SPAN[1]) - F(SPAN[0]))
        cp = f"{R}/build-cache/cold.mp4"
        cd = f"{R}/cold"
        nm = COLD["montage_frames"]
        # ไม่ใช้ -ss กับ webm ซับ (seek VP9 alpha พลาดไปไกล → ซับประโยคหลังโผล่ในมอนทาจ) และไม่ trim ในกราฟเดียวกับ concat (ค้าง)
        # → ตัดซับช่วง SPAN เป็นไฟล์ alpha (png ใน mov) ก่อน แล้วค่อยวาง
        csub = f"{R}/build-cache/cold-subs.mov"
        subprocess.run([FF, "-v", "error", "-y", "-c:v", "libvpx-vp9", "-t", f"{SPAN[1] + 0.5:.4f}", "-i", subs, "-vf",
                        f"trim=start={F(SPAN[0]) / FPS:.4f}:end={F(SPAN[1]) / FPS:.4f},setpts=PTS-STARTPTS,format=rgba",
                        "-c:v", "png", csub], check=True, timeout=600)
        subprocess.run([FF, "-v", "error", "-y", "-i", f"{cd}/montage.mp4", "-i", f"{cd}/title.mp4", "-i", f"{cd}/rewind.mp4",
                        "-i", csub, "-filter_complex",
                        f"[3:v]format=yuva420p,setpts=(N+{COLD.get('voice_frame', COLD['pre_frames'])})/({FPS}*TB)[sb];[0:v]setpts=N/({FPS}*TB)[mv];[mv][sb]overlay=eof_action=pass:format=auto,format=yuv420p,setsar=1[m];"
                        "[1:v]setsar=1[t];[2:v]setsar=1[r];[m][t][r]concat=n=3:v=1:a=0,format=yuv420p[v]",
                        "-map", "[v]", "-frames:v", str(COLD["frames"]), "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                        "-profile:v", "high", "-pix_fmt", "yuv420p", cp], check=True, timeout=900)
        ncf = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames",
                                  "-of", "csv=p=0", cp], capture_output=True, text=True).stdout.strip() or 0)
        if ncf != COLD["frames"]:
            raise SystemExit(f"cold.mp4 {ncf} เฟรม ≠ {COLD['frames']} (ภาพจะเลื่อนจากเสียง)")
        nv = []
        for w in work:
            sf_ = w[2] if w[2] < F(SPAN[0]) else w[2] - span
            nv.append((w[0], w[1], sf_, w[3]))
        work = [(cp, "cold", -COLD["frames"], COLD["frames"])] + nv
    if INTRO:
        nI = F(INTRO)
        ip = f"{R}/build-cache/intro.mp4"
        # มืด → แฟลชแสงฟิล์มอุ่น (ยอด 0.55 วิ ตรงเสียงชัตเตอร์) → มืด แล้ว s001 เฟดเข้าเอง
        subprocess.run([FF, "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s={W}x{HH}:r={FPS}:d={INTRO}",
                        "-f", "lavfi", "-i", f"color=c=0xFFD9A0:s={W}x{HH}:r={FPS}:d={INTRO}", "-filter_complex",
                        "[0:v][1:v]blend=all_expr='A+(B-A)*max(0,1-abs(T-0.55)/0.18)*0.85',vignette=PI/3.5,noise=alls=10:allf=t,format=yuv420p[v]",
                        "-map", "[v]", "-frames:v", str(nI), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-profile:v", "high",
                        "-pix_fmt", "yuv420p", "-r", str(FPS), ip], check=True)
        work = [(ip, "intro", -nI, nI)] + work
    lst = f"{od}/list.txt"
    open(lst, "w").write("".join("file '" + w[0] + "'" + chr(10) for w in work))
    json.dump([{"file": w[0], "shot": w[1], "start_frame": w[2], "frames": w[3]} for w in work],
              open(f"{od}/list.json", "w"), indent=0)
    out = f"{OUTDIR}/kodak-long-{tag}.mp4"
    subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", f"{R}/mix.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{(VEND + INTRO) if not V3 else (COLD['frames'] / FPS + VEND - (F(SPAN[1]) - F(SPAN[0])) / FPS):.3f}", out], check=True)
    print("→", out, f0, "frames + intro", F(INTRO))


# ---------------------------------------------------------------- audio
MUS = FOOT + "/music"
VEND = D["video_end"]
# ช่วงเพลง (music.md "จุดเปลี่ยนเพลงตามเวลาจริง") : (เริ่ม, จบ, ไฟล์, จุดเริ่มในเพลง, ปรับ dB)
SECTIONS = [(0.0, 43.68, "m1dc-documentary-suspense", 0.0, 0),  # m1 ต้นทางยอดแตก 76 จุด → adeclip (FLAC)
            (43.68, 201.27, "m2-vintage-transport", 0.0, -2),
            (201.27, 367.47, "m3-investigation", 0.0, 0), (367.47, 420.35, "m4a-innovation-atlas", 0.0, 0),
            (420.35, 474.14, "m4b-tension", 0.0, 0), (474.14, 560.44, "m5-dark-ambient", 0.0, 1),
            (560.44, 644.84, "m6c-hopeful-atlas", 0.0, 0), (644.84, 776.83, "m7-light-and-shade", 0.0, 0)]
# m6-innovation-mountain แตกจากต้นทาง (flat-top 7,508 จุด, ห้อง Footage วัด 4,839 คู่) → Hopeful (AtlasAudio 590152) peak -3 dBFS flat 2
SECTIONS = [(tm(a), (VEND if b >= 776.83 else tm(b)), f, o, g) for a, b, f, o, g in SECTIONS]
BED_LUFS = -20.0  # ก่อน duck (duck มองล่วงหน้า): ช่วงไม่มีเสียงพูดเพลงอยู่ ~20 LU ใต้เสียงพูด, ใต้เสียงพูดลงอีก
# sfx ใน shots.json → ไฟล์ (สลับ A/B ไม่ให้เสียงเดิมติดกัน) + วิธีตัด: ("peak", ก่อน, หลัง) | ("head", ยาว) | ("mid", ยาว)
SFXF = {"shutter": [("x-shutter", ("peak", .05, .55)), ("x-flash", ("peak", .05, .7))],
        "swoosh-A": [("x-whoosh", ("head", 1.2))], "swoosh-B": [("y-whooshB", ("head", 1.6))],
        "counter-tick": [("y-tick", ("peak", .02, .25)), ("y-tickend", ("peak", .02, .3))],
        "mouse-click-A": [("y-clickA", ("peak", .02, .3))], "mouse-click-B": [("y-clickB", ("peak", .02, .3))],
        "low-boom": [("x-boom", ("head", 2.0)), ("y-lowhit", ("head", 2.3))],
        "typewriter-burst": [("y-keys", ("head", 1.0))], "film-reel-1s": [("y-reel", ("mid", 1.2))]}


def loud(path, ss=None, t=None):
    a = [FF, "-hide_banner", "-nostats"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(t)] if t else []) + \
        ["-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"]
    o = subprocess.run(a, capture_output=True, text=True).stderr
    i = [l for l in o.splitlines() if l.strip().startswith("I:")][-1]
    return float(i.split()[1])


def peak_time(path):
    import wave, struct
    tmp = f"{R}/a/_pk.wav"
    subprocess.run([FF, "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", "8000", tmp], check=True)
    w = wave.open(tmp)
    n = w.getnframes()
    x = struct.unpack(f"<{n}h", w.readframes(n))
    k = max(range(n), key=lambda i: abs(x[i]))
    return k / 8000.0


def sfx_clip(name, how, out):
    src = f"{MUS}/{name}.mp3"
    L = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                             capture_output=True, text=True).stdout)
    if how[0] == "peak":
        pk = peak_time(src)
        a, z = max(0, pk - how[1]), min(L, pk + how[2])
    elif how[0] == "head":
        a, z = 0, min(L, how[1])
    else:
        a = max(0, L / 2 - how[1] / 2)
        z = a + how[1]
    d = z - a
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", src, "-ac", "2", "-ar", "48000",
                    "-af", f"afade=t=in:d=0.005,afade=t=out:st={max(0, d - 0.08):.3f}:d=0.08", out], check=True)
    # ระดับ: วัดค่าพีกแล้วตั้งให้พีก -1 dBFS (เสียงสั้นวัด LUFS ไม่เสถียร) — gain_db ของคิวคิดจากตรงนี้ + offset
    o = subprocess.run([FF, "-hide_banner", "-i", out, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    mx = float([l for l in o.splitlines() if "max_volume" in l][0].split("max_volume:")[1].split()[0])
    return -1.0 - mx


def voice_smooth():
    """สำเนา voice_clean → voice_smooth.wav: เฟด 8 ms ที่ขอบช่วงเงียบสนิท (ค่าศูนย์จากรอยตัดเดิม) กันเสียงแทรก/คลิก (ไม่แก้ต้นฉบับ)"""
    import numpy as np, soundfile as sf
    out = f"{R}/a/voice_smooth.wav"
    x, sr = sf.read(VOICE, dtype="float32", always_2d=True)
    z = (np.abs(x).max(1) < 1e-6)
    f = int(0.008 * sr)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, f))
    i, n, edges = 0, len(z), 0
    while i < n:
        if z[i]:
            j = i
            while j < n and z[j]:
                j += 1
            if j - i >= int(0.005 * sr):
                a = max(0, i - f)
                x[a:i] *= ramp[::-1][-(i - a):, None] if i - a else 1
                b = min(n, j + f)
                x[j:b] *= ramp[:b - j, None]
                edges += 1
            i = j
        else:
            i += 1
    sf.write(out, x, sr, subtype="PCM_24")
    print("voice_smooth: เฟดขอบช่วงเงียบสนิท", edges, "จุด")
    return out


def audio(dips=None):
    """dips = [(เริ่ม, จบ)] ช่วงที่เพลงยังใกล้เสียงพูด <13 dB หลัง duck → ลดเพลงอีก 6 dB เฉพาะช่วง (รอบ 2 อัตโนมัติ)"""
    os.makedirs(R + "/a", exist_ok=True)
    vsrc = f"{R}/a/voice_v2.wav" if V2 else voice_smooth()
    vl = loud(vsrc)
    print(f"voice {vl:.1f} LUFS")
    inp = ["-i", vsrc]
    fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={-16 - vl:.2f}dB,apad=whole_dur={VEND}[vo]",
          "[vo]asplit=3[voice][sc][voS]"]
    mus = []
    for i, (a, z, f, off, adj) in enumerate(SECTIONS):
        src = f"{MUS}/{f}.flac" if os.path.exists(f"{MUS}/{f}.flac") else f"{MUS}/{f}.mp3"
        xa = 1.0 if i > 0 else 0.0  # ครอสเฟด 2 วิ คร่อมจุดเปลี่ยน
        xz = 1.0 if i < len(SECTIONS) - 1 else 0.0
        st, du = a - xa, (z - a) + xa + xz
        ml = loud(src, off, min(du, 120))
        g = BED_LUFS - ml + adj
        idx = inp.count("-i")
        inp += ["-ss", f"{off:.2f}", "-t", f"{du + 0.5:.2f}", "-i", src]
        fin = 2.0 if i > 0 else 1.5
        fout = 2.0 if i < len(SECTIONS) - 1 else 3.5
        ch = f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{du:.3f},volume={g:.2f}dB," \
             f"afade=t=in:d={fin},afade=t=out:st={du - fout:.3f}:d={fout}"
        if f.startswith("m7"):  # การ์ดท้ายไม่มีเสียงพูด: ยกเพลง +4 dB 10 วิสุดท้าย
            ch += f",volume='if(gte(t,{D['voice_end'] - st:.2f}),1.58,1)':eval=frame"
        if f.startswith("m5"):  # ล่ม: เพลงขาดแล้ว drone ค่อยขึ้น (fade in ยาว)
            ch = ch.replace(f"afade=t=in:d={fin}", "afade=t=in:d=4")
        ch += f",adelay={int(st * 1000)}|{int(st * 1000)}[m{i}]"
        fc.append(ch)
        mus.append(f"[m{i}]")
        print(f"music {f} {st:.1f}-{st + du:.1f} src {ml:.1f} LUFS gain {g:+.1f}")
    dip = ""
    if dips:
        cond = "+".join(f"between(t,{a:.2f},{b:.2f})" for a, b in dips)
        dip = f",volume='if({cond},0.5,1)':eval=frame"
    fc.append(f"{''.join(mus)}amix=inputs={len(mus)}:normalize=0{dip},apad=whole_dur={VEND}[bed]")
    # duck มองล่วงหน้า 0.2 วิ (sidechain = เสียงพูดที่เลื่อนมาก่อน) + ปล่อยช้า 650 ms ไม่ให้เพลงโผล่ระหว่างเว้นหายใจ
    # ผู้ใช้ 2026-12-02: "เราพูด bgm หาย ควรไปควบคู่กัน" + ช่วงหยุดพูดเงียบเป็นแอร์ → duck เบา (~3-5 dB) นุ่ม ไม่ปั๊ม
    fc.append("[sc]atrim=start=0.15,asetpts=PTS-STARTPTS,apad=whole_dur=%s[scl]" % VEND)
    fc.append("[bed][scl]sidechaincompress=threshold=0.04:ratio=3:attack=60:release=350:knee=4:makeup=1[duck]")
    # sfx: ถ้าตรงกับช่วงที่พูด (±0.3 วิ) ลดอีก 5 dB ไม่ให้ทับคำ
    import numpy as np, soundfile as sf
    vv, vsr = sf.read(vsrc, dtype="float32")  # เวลา sfx = เวลา v2 → ต้องดูเสียงพูด v2 (เดิมอ่าน voice_clean = คนละไทม์ไลน์)
    vv = vv.mean(1) if vv.ndim > 1 else vv

    def speaking(t):
        a, b = int(max(0, t - 0.1) * vsr), int((t + 0.6) * vsr)
        x = vv[a:b]
        return len(x) and 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9) > -32 + vl + 16 - 16
    use = {}
    sx = []
    for c in D["sfx"]:
        opts = SFXF[c["sfx"]]
        k = use.get(c["sfx"], 0)
        use[c["sfx"]] = k + 1
        name, how = opts[k % len(opts)]
        out = f"{R}/a/{name}.wav"
        if not os.path.exists(out + ".gain"):
            g0 = sfx_clip(name, how, out)
            open(out + ".gain", "w").write(str(g0))
        g0 = float(open(out + ".gain").read())
        # พีกเสียงพูด ≈ -3 dBFS หลังปรับ; gain_db -12 ⇒ พีก sfx ≈ -15 dBFS
        g = g0 + c["gain_db"] - 2.0 - (8.0 if speaking(c["t"]) else 0.0) - (2.0 if c["sfx"] == "counter-tick" else 0.0)
        idx = inp.count("-i")
        inp += ["-i", out]
        ms = int(c["t"] * 1000)
        fc.append(f"[{idx}:a]volume={g:.2f}dB,adelay={ms}|{ms}[x{len(sx)}]")
        sx.append(f"[x{len(sx)}]")
    fc.append(f"{''.join(sx)}amix=inputs={len(sx)}:normalize=0,apad=whole_dur={VEND}[fx]")
    fc.append("[duck]asplit=2[duck1][duckS]")
    fc.append("[fx]asplit=2[fx1][fxS]")
    fc.append(f"[voice][duck1][fx1]amix=inputs=3:normalize=0,atrim=0:{VEND},asetpts=PTS-STARTPTS[mix]")
    script = f"{R}/audio.ffscript"
    open(script, "w").write(";\n".join(fc))
    raw = f"{R}/mix-raw.wav"
    subprocess.run([FF, "-v", "error", "-y", *inp, "-filter_complex_script", script, "-map", "[mix]", "-c:a", "pcm_f32le", raw,
                    "-map", "[voS]", "-c:a", "pcm_f32le", f"{R}/stem-voice.wav", "-map", "[duckS]", "-c:a", "pcm_f32le", f"{R}/stem-bed.wav",
                    "-map", "[fxS]", "-c:a", "pcm_f32le", f"{R}/stem-fx.wav"], check=True)
    # ระดับสุดท้าย: gain คงที่ (float) ให้ได้ -15 LUFS + limiter เบา (ไม่ใช้ loudnorm: โหมด dynamic ทำปั๊ม/แตก)
    I = loud(raw)
    g = -15.0 - I
    subprocess.run([FF, "-v", "error", "-y", "-i", raw, "-af",
                    f"aformat=sample_fmts=flt,volume={g:.2f}dB,alimiter=limit=0.79:attack=5:release=60:level=disabled:latency=1,aresample=48000",
                    "-c:a", "pcm_f32le", f"{R}/mix.wav"], check=True)
    print("mix →", f"{R}/mix.wav", "raw", round(I, 2), "LUFS gain", round(g, 2))


# ---------------------------------------------------------------- final
def final(tag, chunk=60.0, jobs=3):
    """ทับซับ + ป้ายทีละช่วง 60 วิ (RC3: ทับทั้งคลิปในคำสั่งเดียวแล้วซับหายหลัง ~7:26) → concat + เสียง"""
    gdir = os.path.join(H, "graphics")
    labels = json.load(open(os.path.join(gdir, "labels.batch.json"), encoding="utf-8"))
    os.makedirs(R + "/final", exist_ok=True)
    total = F(VEND)
    cf = F(chunk)
    work = []
    for k, f0 in enumerate(range(0, total, cf)):
        nf = min(cf, total - f0)
        a, d = f0 / FPS, nf / FPS
        inp = ["-ss", f"{a:.4f}", "-i", f"{R}/timeline.mp4",
               "-c:v", "libvpx-vp9", "-ss", f"{a:.4f}", "-i", os.path.join(gdir, "out/subtitles.webm")]
        fc = [f"[0:v]trim=end_frame={nf},setpts=PTS-STARTPTS[base]",
              f"[1:v]format=yuva420p,trim=end_frame={nf},setpts=PTS-STARTPTS[sub]",
              "[base][sub]overlay=eof_action=pass:format=auto[v0]"]
        cur = "v0"
        for j, l in enumerate(labels):
            at, ld = l["_at"], l["dur"] + 0.1
            if at + ld <= a or at >= a + d:
                continue
            idx = inp.count("-i")
            # RC4: -itsoffset ทำให้ ffmpeg ข้ามเฟรมภาพหลัก ~30 วิ (ภาพสั้นกว่าเสียง) → เติมเฟรมโปร่งใสหน้าป้ายด้วย tpad แทน
            if at >= a:
                inp += ["-c:v", "libvpx-vp9", "-i", os.path.join(gdir, l["_out"])]
                pad = f",tpad=start={F(at - a)}:color=0x00000000"
            else:
                inp += ["-c:v", "libvpx-vp9", "-ss", f"{a - at:.4f}", "-i", os.path.join(gdir, l["_out"])]
                pad = ""
            fc.append(f"[{idx}:v]format=rgba,setpts=PTS-STARTPTS{pad},format=yuva420p[l{j}]")
            fc.append(f"[{cur}][l{j}]overlay=eof_action=pass:format=auto[w{j}]")
            cur = f"w{j}"
        if f0 + nf >= total:
            fc.append(f"[{cur}]fade=t=out:st={d - 1.0:.3f}:d=1[{cur}f]")
            cur += "f"
        fc.append(f"[{cur}]format=yuv420p[v]")
        out = f"{R}/final/c{k:02d}.mp4"
        work.append((out, [FF, "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-frames:v", str(nf),
                           "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-profile:v", "high",
                           "-pix_fmt", "yuv420p", "-g", "60", out]))

    def run(w):
        r = subprocess.run(w[1], capture_output=True, text=True)
        return w[0], r.returncode, r.stderr[-400:]

    with ThreadPoolExecutor(jobs) as ex:
        for o, rc, err in ex.map(run, work):
            print(os.path.basename(o), "ok" if rc == 0 else "ERR " + err, flush=True)
    lst = f"{R}/final/list.txt"
    open(lst, "w").write("".join("file '" + w[0] + "'" + chr(10) for w in work))
    out = f"{OUTDIR}/kodak-long-{tag}.mp4"
    subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", f"{R}/mix.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{VEND:.3f}", out], check=True)
    print("→", out)

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "plates":
        make_plates()
    elif a == "segs":
        j = int(sys.argv[sys.argv.index("-j") + 1]) if "-j" in sys.argv else 3
        only = [x for x in sys.argv[2:] if x.startswith("s")]
        render_segs(j, only or None)
    elif a == "join":
        join2()
    elif a == "audio":
        audio()
        # รอบ 2 (numpy, ไม่สร้างกราฟ ffmpeg ยาว): ช่วงที่เพลงใกล้เสียงพูด <9 dB → ลดเพลง 6 dB เฉพาะช่วง (ramp 150 ms) แล้วรวมใหม่
        import numpy as np, soundfile as sf
        vs, sr = sf.read(f"{R}/stem-voice.wav", dtype="float32")
        bs, _ = sf.read(f"{R}/stem-bed.wav", dtype="float32")
        fx, _ = sf.read(f"{R}/stem-fx.wav", dtype="float32")
        n = min(len(vs), len(bs), len(fx))
        vs, bs, fx = vs[:n], bs[:n], fx[:n]
        w = int(0.4 * sr)
        k = n // w
        rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x[:k * w, 0].reshape(k, w) ** 2, axis=1)) + 1e-9)
        vr, br = rms(vs), rms(bs)
        bad = np.where((vr > -30) & ((vr - br) < 8))[0]
        env = np.ones(n, np.float32)
        bnd = [a_ for a_, *_ in SECTIONS[1:]]
        for i in bad:
            if any(abs(i * 0.4 + 0.2 - b_) < 1.8 for b_ in bnd):  # รอยต่อครอสเฟด: เพลงลดเองแล้ว ไม่กดซ้ำ (C10 ไม่ขาด)
                continue
            env[max(0, int((i * 0.4 - 0.4) * sr)):min(n, int((i * 0.4 + 0.8) * sr))] = 0.22  # -13 dB
        ker = np.hanning(int(0.15 * sr)).astype(np.float32)
        env = np.convolve(env, ker / ker.sum(), "same").astype(np.float32)
        # กุญแจพลาด 1/2/3: เพลงดรอปเกือบเงียบ 0.4 วิ ตรงบูม แล้วกลับ (build-drop)
        drop = np.ones(n, np.float32)
        for s_ in SH:
            if s_["asset"] in ("G-KEY1", "G-KEY2", "G-KEY3"):
                a_ = int((s_["start"] - 0.05) * sr)
                drop[a_:a_ + int(0.45 * sr)] = 0.06
        kd = np.hanning(int(0.06 * sr)).astype(np.float32)
        drop = np.convolve(drop, kd / kd.sum(), "same").astype(np.float32)
        bs = bs * (env * drop)[:, None]
        if INTRO:  # intro: เลื่อนทุก stem +INTRO, riser (whoosh กลับหัว) 0–0.55 วิ + ชัตเตอร์ที่ 0.52 วิ (ตรงแฟลช)
            pad = np.zeros((int(INTRO * sr), 2), np.float32)
            vs, bs, fx = (np.concatenate([pad, a_]) for a_ in (vs, bs, fx))
            drop = np.concatenate([np.ones(len(pad), np.float32), drop])
            for nm, t0, gdb, rev in (("y-whooshB", 0.0, -16, True), ("x-shutter", 0.52, -14, False)):
                wv, wsr = sf.read(f"{R}/a/{nm}.wav", dtype="float32", always_2d=True)
                if rev:
                    wv = wv[::-1][-int(0.6 * wsr):]
                g0 = float(open(f"{R}/a/{nm}.wav.gain").read())
                wv = wv * (10 ** ((g0 + gdb) / 20))
                a_ = int(t0 * sr)
                fx[a_:a_ + len(wv)] += wv[:len(fx) - a_]
        if V3:  # ตัดช่วงประโยคที่ย้ายไปเปิด (ครอสเฟด: เสียงพูด 15 ms · เพลง 400 ms · sfx 15 ms) แล้วต่อ cold open ไว้หน้า
            a_, b_ = int(F(SPAN[0]) / FPS * sr), int(F(SPAN[1]) / FPS * sr)  # ขอบเฟรมเดียวกับวิดีโอ (ไม่ดริฟต์)

            def cut(x, xf):
                k_ = int(xf * sr)
                r_ = np.linspace(1, 0, k_, dtype=np.float32)[:, None]
                mid = x[a_ - k_:a_] * r_ + x[b_ - k_:b_] * (1 - r_)
                return np.concatenate([x[:a_ - k_], mid, x[b_:]])
            vs, bs, fx = cut(vs, 0.015), cut(bs, 0.4), cut(fx, 0.015)
            drop = np.concatenate([drop[:a_], drop[b_:]])
            sf.write(f"{R}/a/voice_v3.wav", vs, sr, subtype="FLOAT")  # เสียงพูดส่วนหลัก (ไม่รวม cold open) ใช้ตรวจ C3/C7
            cv, _ = sf.read(f"{R}/cold/stem-voice.wav", dtype="float32", always_2d=True)
            cb, _ = sf.read(f"{R}/cold/stem-bed.wav", dtype="float32", always_2d=True)
            cfx, _ = sf.read(f"{R}/cold/stem-fx.wav", dtype="float32", always_2d=True)
            vs, bs, fx = np.concatenate([cv, vs]), np.concatenate([cb, bs]), np.concatenate([cfx, fx])
            drop = np.concatenate([np.ones(len(cv), np.float32), drop])
        n = min(len(vs), len(bs), len(fx), len(drop))
        vs, bs, fx, drop = vs[:n], bs[:n], fx[:n], drop[:n]
        # sfx ไม่ทับคำ (C5): หน้าต่าง 0.4 วิที่เสียงพูด > -40 และ sfx ห่างเสียงพูด < 8 dB → ลด sfx ให้ต่ำกว่าเสียงพูด 8 dB (นุ่ม 80 ms)
        w4 = int(0.4 * sr)
        k4 = n // w4
        db_ = lambda x, w, k: 20 * np.log10(np.sqrt(np.mean(x[:k * w, 0].reshape(k, w) ** 2, axis=1)) + 1e-9)
        vr4, fr4 = db_(vs, w4, k4), db_(fx, w4, k4)
        cutdb = np.where((vr4 > -40) & (fr4 > -60) & (vr4 - fr4 < 8), np.minimum(vr4 - fr4 - 8, 0), 0)
        cutdb = np.minimum(cutdb, np.minimum(np.concatenate([[0], cutdb[:-1]]), np.concatenate([cutdb[1:], [0]])))
        gfx = np.concatenate([np.repeat(10 ** (cutdb / 20), w4), np.ones(n - k4 * w4)]).astype(np.float32)
        kx = np.hanning(int(0.08 * sr)).astype(np.float32)
        fx = fx * np.convolve(gfx, kx / kx.sum(), "same").astype(np.float32)[:, None]
        print("sfx ใต้เสียงพูด: ลด", int((cutdb < 0).sum()), "หน้าต่าง 0.4 วิ")
        # ปรับระดับเพลง (leveler 50 ms): พื้น ≥ -33 dB (C8 ช่วงหยุด / C11 ในประโยค ≥ -35; ดรอปกุญแจ -34 ยังได้ยินว่าดรอป)
        # เพดาน ≤ เสียงพูด(0.4 วิ) − 8.5 dB ขณะพูด (C5 คำชัดห่างเพลง ≥ 6 dB) · เกลี่ย 80 ms · วนซ้ำ 6 รอบให้ลู่เข้า
        # เว้น 1.5 วิแรก + 5 วิท้าย (เฟดเข้า/ออก) + เพลงเงียบจริง (bed < -75)
        w2 = int(0.05 * sr)
        k2 = n // w2
        tt = np.arange(k2) * w2 / sr
        dk = drop[:k2 * w2].reshape(k2, w2).min(1)
        pw = lambda x: np.mean(x[:k2 * w2, 0].reshape(k2, w2) ** 2, axis=1)
        pm = lambda x: np.mean(x[:k2 * w2].mean(1).reshape(k2, w2) ** 2, axis=1)
        v4 = 10 * np.log10(np.convolve(pw(vs), np.ones(8) / 8, "same") + 1e-12)
        ok_ = (tt > 1.5) & (tt < n / sr - 5)
        lo = np.where(dk > 0.9, -33.0, -34.0)
        if V3:  # เฟดอินเพลงต้นเนื้อหาหลัก (C10: ขึ้น > 6 dB ใน 1.4 วิ) — พื้นต่ำลง 1.6 วิแรกแต่มิกซ์ยัง ≥ -35 (C11)
            oc = COLD["frames"] / FPS
            lo = np.where((tt >= oc) & (tt < oc + 0.8), -34.6, lo)
        hi = np.where(v4 > -30, np.maximum(v4 - 8.5, lo), 0.0)
        tot = np.zeros(k2)
        for it_ in range(14):
            bb = 10 * np.log10(pw(bs) + 1e-12)  # เพดาน: ช่อง L (แบบเดียวกับ C5)
            bm = 10 * np.log10(pm(bs) + 1e-12)  # พื้น: เฉลี่ย L/R (แบบเดียวกับ C8/C11 — เพลงสเตอริโอเฉลี่ยแล้วเบากว่าช่องเดียว ~3 dB)
            mx = 10 * np.log10(pm(vs + bs + fx) + 1e-12)
            up = np.where((mx < lo + 0.5) & (bm > -75), np.minimum(lo + 1.0 - bm, 24 - tot), 0)
            dn = np.where(bb > hi, hi - 0.5 - bb, 0)
            need = np.where(ok_, np.where(up > 0, np.maximum(up, 0), np.maximum(dn, -20 - tot)), 0)
            if not (np.abs(need) > 0.3).any():
                break
            tot += need
            fl = np.concatenate([np.repeat(10 ** (need / 20), w2), np.ones(n - k2 * w2)]).astype(np.float32)
            kf = np.hanning(int(0.05 * sr)).astype(np.float32)
            bs = bs * np.convolve(fl, kf / kf.sum(), "same").astype(np.float32)[:, None]
        # อุดรูเพลง (C11): ช่วงเว้นจังหวะในตัวเพลงเอง (สั้น 50–150 ms) leveler ยกไม่ทัน → เติม "หางเสียงก้อง" ของเพลงเอง
        # (เพลง ⊛ IR สุ่มลดลงแบบเอ็กซ์โพเนนเชียล 1.2 วิ ≈ reverb tail) เฉพาะหน้าต่างที่มิกซ์ < -34 ให้ถึง -32.5 · เกลี่ย 40 ms
        from scipy.signal import oaconvolve
        ti = np.arange(int(1.2 * sr)) / sr
        irs = [np.random.default_rng(37 + c).standard_normal(len(ti)).astype(np.float32) * np.exp(-ti / 0.35).astype(np.float32) for c in range(2)]
        for ir in irs:
            ir[:int(0.01 * sr)] = 0  # ไม่มีเสียงตรง ให้เป็นหางล้วน
        rv = np.stack([oaconvolve(bs[:, c], irs[c], mode="full")[:n] for c in range(2)], 1).astype(np.float32)
        for it2 in range(3):
            mxm = pm(vs + bs + fx)
            rvm = pm(rv)
            want = 10 ** ((lo + 0.5) / 10)
            gf = np.where(ok_ & (10 * np.log10(mxm + 1e-12) < lo - 0.5) & (rvm > 1e-12), np.sqrt(np.maximum(want - mxm, 0) / (rvm + 1e-12)), 0)
            gf = np.minimum(gf, 10 ** (30 / 20))
            gf = np.maximum(gf, np.maximum(np.concatenate([[0], gf[:-1]]), np.concatenate([gf[1:], [0]])))
            if not (gf > 0).any():
                break
            ff_ = np.concatenate([np.repeat(gf, w2), np.zeros(n - k2 * w2)]).astype(np.float32)
            kf = np.hanning(int(0.04 * sr)).astype(np.float32)
            bs = bs + rv * np.convolve(ff_, kf / kf.sum(), "same").astype(np.float32)[:, None]
        print("อุดรูเพลง: รอบ", it2 + 1, "· หน้าต่าง", int((gf > 0).sum()))
        print("ปรับระดับเพลง: ยก", int((tot > 0.3).sum()), "· ลด", int((tot < -0.3).sum()), "หน้าต่าง 50 ms · รอบ", it_ + 1, "· มิกซ์ < -35:", int((10 * np.log10(pm(vs + bs + fx) + 1e-12) < -35).sum()))
        sf.write(f"{R}/stem-voice.wav", vs, sr, subtype="FLOAT")
        sf.write(f"{R}/stem-fx.wav", fx, sr, subtype="FLOAT")
        sf.write(f"{R}/stem-bed.wav", bs, sr, subtype="FLOAT")
        sf.write(f"{R}/mix-raw.wav", vs + bs + fx, sr, subtype="FLOAT")
        I = loud(f"{R}/mix-raw.wav")
        g = -15.0 - I
        subprocess.run([FF, "-v", "error", "-y", "-i", f"{R}/mix-raw.wav", "-af",
                        f"aformat=sample_fmts=flt,volume={g:.2f}dB,alimiter=limit=0.79:attack=5:release=60:level=disabled:latency=1",
                        "-c:a", "pcm_f32le", f"{R}/mix.wav"], check=True)
        print("รอบ 2: ลดเพลงเฉพาะ", len(bad), "หน้าต่าง · mix gain", round(g, 2))
    elif a == "final":
        final(sys.argv[2])
    elif a == "build":
        build(sys.argv[2])
