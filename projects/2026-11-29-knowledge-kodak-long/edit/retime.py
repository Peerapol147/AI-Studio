"""RC10: ตัด air ระหว่างประโยค (ผู้ใช้ 2026-12-02) → voice_v2.wav + time-map + เลื่อนทุกอย่างตาม

python -X utf8 retime.py
ช่องหยุดในบทเดียวกัน ≤0.30 วิ · ขึ้นย่อหน้าใหม่ (row ของซับเปลี่ยน) ≤0.45 วิ · เปลี่ยนบท ≤0.70 วิ
ตัดกลางช่องเงียบ (เก็บหางคำ/ลมหายใจครึ่งหน้า หัวคำครึ่งหลัง) crossfade 15 ms · ไม่แก้ voice_clean ต้นฉบับ
ออก: render/a/voice_v2.wav · timemap.json · shots_v2.json · subs_v2.srt · graphics/subtitles_v2.html · graphics/labels_v2.batch.json
"""
import json, os, re
import numpy as np
import soundfile as sf

H = os.path.dirname(os.path.abspath(__file__))
FOOT = "C:/Users/PC/Downloads/footage/kodak"
SRC = f"{FOOT}/render/a/voice_smooth.wav"  # = voice_clean + เฟด 8 ms ที่ขอบช่วงศูนย์ดิจิทัล (assemble.voice_smooth)
D = json.load(open(os.path.join(H, "shots.json"), encoding="utf-8"))
SH = D["shots"]
LIM_SENT, LIM_PARA, LIM_CH = 0.30, 0.35, 0.66  # CH 0.66 (เผื่อวัด C7 ≤0.70: RC12 รอบแรกวัดได้ 0.73)  # row ของซับ = บรรทัดบท (164 บรรทัด) ไม่ใช่ย่อหน้า → ขึ้นบรรทัดใหม่ ≤0.35
XF = 0.015

x, sr = sf.read(SRC, dtype="float32", always_2d=True)
mono = x.mean(1)
w = int(0.01 * sr)
n = len(mono) // w
db = 20 * np.log10(np.sqrt(np.mean(mono[:n * w].reshape(n, w) ** 2, axis=1)) + 1e-9)
quiet = db < -42

# ช่องเงียบ ≥0.3 วิ
gaps, i = [], 0
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]:
            j += 1
        if (j - i) * 0.01 >= LIM_SENT:
            gaps.append((i * 0.01, j * 0.01))
        i = j
    else:
        i += 1

subs = D["subtitles"]
ch_starts = [s["start"] for s in SH if s["asset"].startswith("G-CH")] + [s["start"] for k, s in enumerate(SH) if k and s["chapter"] != SH[k - 1]["chapter"]]


def kind(a, b):
    if any(a - 0.4 <= c <= b + 0.4 for c in ch_starts):
        return "chapter", LIM_CH
    prev = [s for s in subs if s["end"] <= a + 0.25]
    nxt = [s for s in subs if s["start"] >= b - 0.25]
    if prev and nxt and prev[-1].get("row") != nxt[0].get("row"):
        return "paragraph", LIM_PARA
    return "sentence", LIM_SENT


cuts = []  # (เริ่มช่วงที่ตัด, ยาวที่ตัด) เวลาเก่า
for a, b in gaps:
    if b >= D["voice_end"] - 0.05:
        continue
    k, lim = kind(a, b)
    L = b - a
    if L > lim + 0.02:
        rm = L - lim
        cuts.append({"t": round(a + lim / 2, 3), "len": round(rm, 3), "kind": k, "gap": [round(a, 2), round(b, 2)]})


def tmap(t):
    s = 0.0
    for c in cuts:
        if t >= c["t"] + c["len"]:
            s += c["len"]
        elif t > c["t"]:
            return round(c["t"] - s, 4)
    return round(t - s, 4)


# voice_v2: ต่อชิ้นด้วย crossfade 15 ms
f = int(XF * sr)
pieces, pos = [], 0
for c in cuts:
    a, b = int(c["t"] * sr), int((c["t"] + c["len"]) * sr)
    pieces.append(x[pos:a])
    pos = b - f  # ชิ้นถัดไปเริ่มก่อนจุดตัด f (ยังอยู่ในช่องเงียบ) → ครอสเฟดไม่กินเวลาเพิ่ม (เดิม 207 รอย × 15 ms = ซับ/ภาพช้าสะสม 3.1 วิ)
pieces.append(x[pos:])
out = pieces[0]
ramp = np.linspace(0, 1, f, dtype=np.float32)[:, None]
for p in pieces[1:]:
    if len(out) > f and len(p) > f:
        mid = out[-f:] * (1 - ramp) + p[:f] * ramp
        out = np.concatenate([out[:-f], mid, p[f:]])
    else:
        out = np.concatenate([out, p])
# room tone แทนศูนย์ดิจิทัล (noise gate ของ voice_clean ตัดลมหายใจ/ท้ายคำเป็น 0 → รูกลางประโยค 124+ จุด)
# เติมทุกช่วงที่เป็นศูนย์ ≥5 ms ด้วย noise กรองต่ำ -60 dBFS RMS ครอสเฟด 10 ms (เสียงพูดเดิมไม่แตะ)
z = (np.abs(out).max(1) < 1e-6)
mask = np.zeros(len(out), np.float32)
i, N = 0, len(out)
dz = np.flatnonzero(np.diff(np.concatenate([[0], z.astype(np.int8), [0]])))
for a_, b_ in zip(dz[::2], dz[1::2]):
    if b_ - a_ >= int(0.005 * sr):
        mask[a_:b_] = 1
r = int(0.01 * sr)
k_ = np.ones(r, np.float32) / r
mask = np.minimum(np.convolve(mask, k_, "same"), 1) * z  # ramp เข้าในช่วงศูนย์เท่านั้น ไม่ทับเสียงพูด
rng = np.random.default_rng(1975)
nz = rng.standard_normal((N, out.shape[1])).astype(np.float32)
bb = np.ones(int(sr / 2500), np.float32)
nz = np.stack([np.convolve(nz[:, c], bb / len(bb), "same") for c in range(nz.shape[1])], 1)
nz *= 10 ** (-60 / 20) / (np.sqrt(np.mean(nz ** 2)) + 1e-12)
out = out + nz * mask[:, None]
print("room tone:", round(float(mask.sum()) / sr, 1), "วิ ที่เคยเป็นศูนย์")
sf.write(f"{FOOT}/render/a/voice_v2.wav", out, sr, subtype="FLOAT")
removed = sum(c["len"] for c in cuts)
v_end = round(len(out) / sr, 3)
json.dump({"cuts": cuts, "removed": round(removed, 3), "old_voice_end": D["voice_end"], "new_voice_end": v_end},
          open(os.path.join(H, "timemap.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# shots_v2.json
D2 = json.loads(json.dumps(D))
D2["source"] = "voice_v2.wav (voice_clean ตัด air, timemap.json)"
D2["voice_end"] = v_end
D2["video_end"] = round(v_end + (D["video_end"] - D["voice_end"]), 3)
for s in D2["shots"]:
    s["start"], s["end"] = tmap(s["start"]), tmap(s["end"])
    for l in s.get("labels", []):
        l["start"], l["end"] = tmap(l["start"]), tmap(l["end"])
    for c in s.get("sfx", []):
        c["t"] = tmap(c["t"])
D2["shots"][-1]["end"] = D2["video_end"]
for s in D2["shots"]:
    s["dur"] = round(s["end"] - s["start"], 3)
for c in D2["sfx"]:
    c["t"] = tmap(c["t"])
for s in D2["subtitles"]:
    s["start"], s["end"] = tmap(s["start"]), tmap(s["end"])
json.dump(D2, open(os.path.join(H, "shots_v2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def T(t):
    return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round((t - int(t)) * 1000)) % 1000:03d}"


# subs_v2.srt (จาก subs.srt ที่แก้เวลาแล้ว)
srt = open(os.path.join(H, "subs.srt"), encoding="utf-8").read().replace("\r", "")


def rs(m):
    g = [int(v) for v in m.groups()]
    a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
    b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
    return f"{T(tmap(a))} --> {T(tmap(b))}"


open(os.path.join(H, "subs_v2.srt"), "w", encoding="utf-8").write(
    re.sub(r"(\d\d):(\d\d):(\d\d),(\d+) --> (\d\d):(\d\d):(\d\d),(\d+)", rs, srt))
# subtitles_v2.html
html = open(os.path.join(H, "graphics/subtitles.html"), encoding="utf-8").read()


def rh(m):
    a, d = float(m.group(2)), float(m.group(3))
    na, nb = tmap(a), tmap(a + d)
    return f'{m.group(1)}data-start="{na:.2f}" data-duration="{max(0.2, nb - na):.2f}"'


html = re.sub(r'(<div id="c\d+" class="clip cue" )data-start="([\d.]+)" data-duration="([\d.]+)"', rh, html)
html = re.sub(r'data-duration="776\.83"', f'data-duration="{D2["video_end"]:.2f}"', html)
open(os.path.join(H, "graphics/subtitles_v2.html"), "w", encoding="utf-8").write(html)
# labels
lb = json.load(open(os.path.join(H, "graphics/labels.batch.json"), encoding="utf-8"))
for l in lb:
    l["_at"] = tmap(l["_at"])
json.dump(lb, open(os.path.join(H, "graphics/labels_v2.batch.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(f"ตัด {len(cuts)} ช่อง รวม {removed:.2f} วิ {dict(Counter(c['kind'] for c in cuts))} · เสียงพูด {D['voice_end']} → {v_end} · วิดีโอ {D2['video_end']}")
for t in (339, 483, 538):
    print(t, [c for c in cuts if t - 5 < c["t"] < t + 5])
