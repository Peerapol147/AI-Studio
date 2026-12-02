"""RC12 cold open (ผู้ใช้ 2026-12-02 "เปิดคลิปทำไงให้น่าสนใจ" → ห้องวางแผน): ใช้เสียงที่อัดไว้แล้ว ไม่อัดใหม่

python -X utf8 coldopen.py
1) มอนทาจเร็ว 17 คัต (~0.55 วิ) ใต้ 2 ประโยค "แต่อีก 37 ปีต่อมา Kodak กลับต้องยื่นล้มละลาย / แล้วสิ่งที่ทำให้ Kodak ล้มละลาย ก็คือกล้องดิจิทัลนี่แหละครับ"
   (voice_v2 24.24–33.46 = ช็อต s006+s007 เดิม ย้ายมาเปิด และตัดออกจากตำแหน่งเดิม)
   โฆษณา Kodak ยุครุ่งเรือง → glitch+แฟลช+impact ที่ "ล้มละลาย" → ข่าวล้มละลาย 2012 → กล้องดิจิทัล/มือถือ · ซับจาก subtitles_v2.webm ช่วงเดียวกัน
2) การ์ดชื่อเรื่อง (G-TITLE) บนฟุตเทจฟิล์มเบลอ + แสงฟิล์มไหม้ + บูม + เครื่องฉายติด 2.5 วิ
3) กรอเทปย้อน 0.84 วิ: ภาพมอนทาจย้อนเร็ว ×3 + ปี 2012→1975 (x-rewind.webm) + เสียงกรอเทป
ออก: render/cold/cold.mp4 · render/cold/stem-{voice,bed,fx}.wav (ระดับเดียวกับ stem หลักก่อน gain สุดท้าย) · render/cold/cold.json
"""
import json, os, subprocess
import numpy as np
import soundfile as sf

H = os.path.dirname(os.path.abspath(__file__))
FOOT = "C:/Users/PC/Downloads/footage/kodak"
R = FOOT + "/render"
OD = R + "/cold"
os.makedirs(OD, exist_ok=True)
FF = "ffmpeg"
FPS = 30
V0, V1 = 24.24, 33.46  # ช่วงเสียง (เวลา voice_v2) ที่ย้ายมาเปิด
NV = round((V1 - V0) * FPS)  # 277 เฟรม
NT, NR = 75, 25  # การ์ดชื่อเรื่อง 2.5 วิ, กรอย้อน 0.84 วิ
PRE, A04T, A04L = 132, 51.90, 4.25  # ผู้ใช้: เปิดด้วยโฆษณา Kodak 1976 + จิงเกิล "…the times of your life" (A04 51.90–56.15 จบวลีพอดี, ห้อง Footage ถอดเนื้อร้อง) ไม่มีตัวหนังสือ → scratch → เสียงผู้ใช้ 4.4 วิ
VLEAD = 8  # เฟรม: เสียงพูด/ซับ cold open วางที่ PRE - VLEAD (span มีเงียบนำ ~0.3 วิ)
GRADE = "eq=saturation=0.95:contrast=1.06,colorbalance=rs=0.04:gs=0.01:bs=-0.05"
CLIPS = [  # หลังจิงเกิล: ประโยค 1–2 = ข่าวล้มละลาย 2012 (8) · "ก็คือกล้องดิจิทัล" = ดิจิทัล/มือถือ (8)
    ("A10", 18, (.08, .08, .84, .84)), ("lib/L38_ap_bankruptcy", 10, (.08, .08, .84, .84)), ("lib/L48_vox_digital_headlines", 12, (0, .1, .9, .9)),
    ("lib/L33_wroc_kodak_signs", 8, (.08, .02, .68, .68)), ("lib/L39_files_bankruptcy", 20, (.02, .02, .76, .76)), ("lib/L34_wroc_winter_bldg", 6, (0, 0, .8, .8)),
    ("lib/L25_tower_city", 2, (0, 0, .9, .9)), ("lib/L19_building_implosion", 3, (.08, .08, .84, .84)),
    ("lib/L36_wroc_digicam", 4, (0, 0, .8, .8)), ("lib/P03_man_phone_142641", 1, None), ("lib/P01_phone_photo_179", 1, None),
    ("lib/P05_scroll_photos_169445", 3, None), ("lib/L08_proto_vs_modern", 1, (0, 0, .85, .85)), ("lib/P02_iphone_photo_8255", 2, None),
    ("lib/L41_insta_app", 5, (.02, .02, .78, .78)), ("lib/L07_laptop_printer", 2, (0, 0, .9, .9)),
]
IMPACT = 0  # คัตแรกหลัง record scratch (ป้าย Kodak HQ) = เสียงผู้ใช้เข้า → glitch + แฟลช


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-800:])


# ---- 1 มอนทาจ
cuts = [round(i * NV / len(CLIPS)) for i in range(len(CLIPS))] + [NV]
parts = []
for i, (f, a, cr) in enumerate(CLIPS):
    n = cuts[i + 1] - cuts[i]
    vf = ["fps=30"]
    if cr:
        vf.append(f"crop=iw*{cr[2]}:ih*{cr[3]}:iw*{cr[0]}:ih*{cr[1]}")
    vf += ["scale=2112:1188:force_original_aspect_ratio=increase", "crop=2112:1188", "setsar=1",
           f"zoompan=z='1+0.06*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=30", GRADE]
    if i == IMPACT:
        vf += ["rgbashift=rh=18:bh=-18:gv=6:enable='lt(n,8)'", "noise=alls=40:allf=t:enable='lt(n,8)'",
               "eq=brightness='if(lt(n,3),0.6*(1-n/3),0)':eval=frame"]
    vf += ["vignette=PI/5", "noise=alls=5:allf=t", "format=yuv420p"]
    o = f"{OD}/m{i:02d}.mp4"
    run([FF, "-v", "error", "-y", "-ss", str(a), "-i", f"{FOOT}/{f}.mp4", "-vf", ",".join(vf), "-frames:v", str(n), "-an",
         "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", o])
    parts.append(o)
pre = f"{OD}/pre.mp4"  # โฆษณา 1976 เป็นการ์ดฟิล์ม 4:3 กลางจอบนตัวเองเบลอ + แสงกะพริบเครื่องฉาย + เกรนหนา (ขลัง) ไม่มีตัวหนังสือ
run([FF, "-v", "error", "-y", "-ss", str(A04T), "-i", f"{FOOT}/A04.mp4", "-filter_complex",
     "[0:v]fps=30,split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=26,eq=brightness=-0.25:saturation=0.8[bg];"
     "[b]scale=1400:1050,setsar=1," + GRADE + ",eq=brightness='0.025*sin(t*47)':eval=frame,"
     "colorbalance=rs=0.06:gs=0.02:bs=-0.06,noise=alls=14:allf=t[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,"
     f"zoompan=z='1.0+0.04*on/{PRE}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=30,fade=t=in:d=0.35,vignette=PI/4,format=yuv420p[v]",
     "-map", "[v]", "-frames:v", str(PRE), "-an", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", pre])
open(f"{OD}/m.txt", "w").write("".join(f"file '{p}'\n" for p in [pre] + parts))
_ins = [pre] + parts  # concat demuxer ทิ้งเฟรม (timestamp ชิ้นสั้นซ้อนกัน → 200/409) → concat filter รีเซ็ตเวลาทีละชิ้น
_fc = "".join(f"[{k}:v]setpts=PTS-STARTPTS,setsar=1[c{k}];" for k in range(len(_ins))) + "".join(f"[c{k}]" for k in range(len(_ins))) +     f"concat=n={len(_ins)}:v=1:a=0,setpts=N/(30*TB),format=yuv420p[v]"
run([FF, "-v", "error", "-y"] + sum([["-i", x] for x in _ins], []) + ["-filter_complex", _fc, "-map", "[v]", "-r", "30",
     "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", f"{OD}/montage.mp4"])
# ---- 2 การ์ดชื่อเรื่อง
g = os.path.join(H, "graphics")
run([FF, "-v", "error", "-y", "-ss", "2", "-i", f"{FOOT}/lib/L23_film_coating.mp4", "-c:v", "libvpx-vp9", "-ss", "0.3", "-i", f"{g}/out/g-title.webm",
     "-f", "lavfi", "-i", f"color=c=0xFF9A3C:s=1920x1080:r=30:d=3",
     "-filter_complex",
     "[0:v]fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=14,eq=brightness=-0.12," + GRADE + "[bg];"
     "[bg][2:v]blend=all_expr='A+(B-A)*0.45*max(0,1-abs(T-0.25)/0.35)'[burn];"
     "[1:v]format=rgba,setpts=PTS-STARTPTS[t];[burn][t]overlay=eof_action=repeat,vignette=PI/4.5,noise=alls=8:allf=t,format=yuv420p[v]",
     "-map", "[v]", "-frames:v", str(NT), "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", f"{OD}/title.mp4"])
# ---- 3 กรอย้อน: เฟรมท้ายมอนทาจย้อนทีละ 3 เฟรม (เร็ว ×3) + ปี 2012→1975 (x-rewind.webm)
#      (trim/reverse ใน filtergraph บนไฟล์ concat-copy ได้ 0 เฟรม → แตกเป็นภาพแล้วต่อกลับ)
import shutil
rwd = f"{OD}/rwf"
shutil.rmtree(rwd, ignore_errors=True)
os.makedirs(rwd)
run([FF, "-v", "error", "-sseof", "-2.5", "-i", f"{OD}/montage.mp4", f"{rwd}/%03d.png"])
fs = sorted(os.listdir(rwd))[::-1][::3][:NR]
open(f"{OD}/rw.txt", "w").write("".join("file 'rwf/" + x + "'" + chr(10) + f"duration {1 / FPS:.7f}" + chr(10) for x in fs))
run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OD}/rw.txt", "-c:v", "libvpx-vp9", "-i", f"{g}/out/x-rewind.webm",
     "-filter_complex", "[0:v]fps=30,rgbashift=rh=10:bh=-10,eq=saturation=0.6:brightness=-0.08,noise=alls=25:allf=t[b];"
     "[1:v]format=rgba[y];[b][y]overlay=eof_action=repeat,format=yuv420p[v]",
     "-map", "[v]", "-frames:v", str(NR), "-r", "30", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", f"{OD}/rewind.mp4"])
json.dump({"montage_frames": PRE + NV, "pre_frames": PRE, "voice_frame": PRE - VLEAD, "title_frames": NT, "rewind_frames": NR, "frames": PRE + NV + NT + NR,
           "seconds": (PRE + NV + NT + NR) / FPS,
           "voice_span_v2": [V0, V1], "cuts": [PRE + c for c in cuts], "impact_frame": PRE + cuts[IMPACT]}, open(f"{OD}/cold.json", "w"), indent=1)

# ---- เสียง (float, ระดับเดียวกับ stem หลักก่อน gain สุดท้าย) — sound design ตามช็อต (ห้องวางแผน/ผู้ใช้)
SR = 48000
N = round((PRE + NV + NT + NR) / FPS * SR)
P0 = PRE / FPS  # คัตกระแทก/ข่าว (เสียงพูดวางที่ PRE - VLEAD)
TI = P0  # scratch → เสียงผู้ใช้ + ข่าว
TT = P0 + NV / FPS  # การ์ดชื่อเรื่อง
TR = TT + NT / FPS  # กรอย้อน


def load(p, gain_db=0.0, ss=0.0):
    raw = subprocess.run([FF, "-v", "error", "-ss", str(ss), "-i", p, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2) * (10 ** (gain_db / 20))


def lufs(p, ss=None, t=None):
    a_ = (["-ss", str(ss)] if ss is not None else []) + (["-t", str(t)] if t else [])
    e = subprocess.run([FF, "-hide_banner", "-nostats", *a_, "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float([l for l in e.splitlines() if l.strip().startswith("I:")][-1].split()[1])


def ramp(n_, up=True):
    r_ = np.linspace(0, 1, max(1, n_), dtype=np.float32)
    return (r_ if up else r_[::-1])[:, None]


vfile = f"{R}/a/voice_v2.wav"
vv = load(vfile, -16 - lufs(vfile))[int(V0 * SR):int(V1 * SR)].copy()
f = int(0.015 * SR)
vv[:f] *= ramp(f)
vv[-f:] *= ramp(f, False)
voice = np.zeros((N, 2), np.float32)
a0 = int((PRE - VLEAD) / FPS * SR)  # span มีเงียบนำ ~0.3 วิ → วางก่อน 8 เฟรม ให้คำแรกเข้า ~4.43 วิ (G1 ≤4.5)
voice[a0:a0 + len(vv)] = vv[:N - a0]
bed = np.zeros((N, 2), np.float32)
# 1) จิงเกิล A04 (เสียงต้นฉบับโฆษณา 1976) เต็มๆ 4.25 วิ ไม่มีเสียงพูดทับ → ตัดขาดด้วย record scratch ที่หาง "life"
j = load(f"{FOOT}/A04.mp4", -17 - lufs(f"{FOOT}/A04.mp4", A04T, A04L), A04T)[:int(A04L * SR)].copy()
j[:int(0.2 * SR)] *= ramp(int(0.2 * SR))
j[-int(0.06 * SR):] *= ramp(int(0.06 * SR), False)
bed[:len(j)] += j
# 2) หลังเสียงผู้ใช้เข้า: m4b-tension (เงียบแวบ 0.2 วิหลัง scratch) duck ใต้เสียงพูด, ยกขึ้นที่การ์ด, เฟดลงเข้ากรอย้อน
mp = f"{FOOT}/music/m4b-tension.mp3"
mus = load(mp, -21.5 - lufs(mp))
s0 = int((P0 + 0.2) * SR)
L = N - s0
seg = mus[:L].copy()
e2 = np.ones(L, np.float32) * 0.5
e2[int((TT - P0 - 0.2) * SR):] = 1.0
e2[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))
tr0 = int((TR - P0 - 0.2 - 0.35) * SR)
e2[tr0:] *= np.linspace(1, 0, L - tr0)
k2 = np.hanning(int(0.08 * SR))
e2 = np.convolve(e2, k2 / k2.sum(), "same").astype(np.float32)
bed[s0:] += seg * e2[:, None]
fx = np.zeros((N, 2), np.float32)


def put(name, t, gdb, speed=1.0, reverse=False, maxlen=None, ss=0.0, src=None):
    if src:  # ไฟล์ mp3 ตรง: ตั้งพีก -1 dBFS ก่อน
        w = load(src, 0, ss)
        w = w / (np.abs(w).max() + 1e-9) * (10 ** (-1 / 20))
        g0 = 0.0
    else:
        w, _ = sf.read(f"{R}/a/{name}.wav", dtype="float32", always_2d=True)
        g0 = float(open(f"{R}/a/{name}.wav.gain").read())
    if speed != 1.0:
        w = w[np.arange(0, len(w), speed).astype(int)]
    if reverse:
        w = w[::-1]
    if maxlen:
        w = w[:int(maxlen * SR)].copy()
        kk = min(len(w), int(0.05 * SR))
        w[-kk:] *= ramp(kk, False)
    w = w * (10 ** ((g0 + gdb) / 20))
    a_ = max(0, int(t * SR))
    L_ = min(len(w), N - a_)
    if L_ > 0:
        fx[a_:a_ + L_] += w[:L_]


M = f"{FOOT}/music"
# จิงเกิล: เครื่องฉายฟิล์มหมุนเบาๆ ใต้โฆษณา (ขลัง) → record scratch ทับหาง "life" ก่อนเสียงผู้ใช้
put(None, 0.0, -30, src=f"{M}/x-projector.mp3", ss=5, maxlen=A04L)
put(None, P0 - 0.3, -13, src=f"{M}/z-scratch.mp3", maxlen=0.5)
# ข่าวล้มละลาย (คัต 0–7): บูมต่ำตรงคำ "ล้มละลาย" ท้ายประโยคแรก + พิมพ์ดีดสั้น 1 ครั้งที่พาดหัว
put("x-boom", P0 + 4.2, -12)
put("y-keys", P0 + cuts[2] / FPS, -22)
# ดิจิทัล/มือถือ (คัต 8–15): ชัตเตอร์มือถือดิจิทัล 2 ครั้ง
put(None, P0 + cuts[9] / FPS, -18, src=f"{M}/z-phoneshutter.mp3")
put(None, P0 + cuts[13] / FPS, -18, src=f"{M}/z-phoneshutter.mp3")
# การ์ดชื่อเรื่อง: ไฟไหม้ฟิล์ม ฟู่ + บูม + เครื่องฉายติดแล้วหยุด
put(None, TT - 0.1, -14, src=f"{M}/z-fireburn.mp3", maxlen=1.6)
put("y-lowhit", TT, -9)
put("y-reel", TT + 0.3, -18, maxlen=1.6)
# กรอย้อน: เทปกรอ + ติ๊กเร็วไล่ปีลง + ชัตเตอร์ฟิล์ม 1 ครั้งตอนลง 1975
put(None, TR, -14, src=f"{M}/z-rewind.mp3", ss=1.0, maxlen=NR / FPS)
for i in range(6):
    put("y-tick", TR + 0.08 + i * 0.1, -24)
put("x-shutter", TR + NR / FPS - 0.08, -16)
for nm, x in (("voice", voice), ("bed", bed), ("fx", fx)):
    sf.write(f"{OD}/stem-{nm}.wav", x, SR, subtype="FLOAT")
print("cold open", PRE + NV + NT + NR, "เฟรม =", round((PRE + NV + NT + NR) / FPS, 3), "วิ · จิงเกิล", PRE, "เฟรม · คัตมอนทาจ", len(CLIPS),
      "· ล้มละลาย/scratch ที่", round(TI, 2), "วิ · การ์ด", round(TT, 2), "· กรอย้อน", round(TR, 2))
