#!/usr/bin/env python3
"""autoclip: โยนเสียงพากย์ + รูป/คลิป ลงโฟลเดอร์ รันทีเดียวได้ MP4 พร้อมซับ คุมโทนสีด้วย LUT

ใช้:  python3 tools/autoclip.py <โฟลเดอร์> [--format short|long] [--look clean|warm|film|pastel|none]
                                   [--lang tha|eng] [--no-subs] [--out ชื่อ.mp4]

ในโฟลเดอร์:
  voice.mp3 (หรือ .wav/.m4a)   เสียงพากย์ ไฟล์เสียงแรกที่ชื่อไม่ขึ้นต้นด้วย bgm
  bgm.mp3                      เพลงประกอบ ไม่บังคับ ผสมให้เบากว่าเสียงพูดประมาณ 19 dB (ต้องเป็นเพลงที่ไลเซนส์ใช้ได้)
  01.jpg 02.png 03.mp4 ...     ภาพ/คลิป เรียงตามชื่อไฟล์ ภาพนิ่งได้ Ken Burns ซูมเข้า-ออกช้าๆ สลับกัน
  cues.txt                     ไม่บังคับ บรรทัดที่ i = คำ/วลีที่ภาพที่ i ตัดเข้า (จับคู่ภาพกับคำพูดตามเวลา)
                               ไม่มีไฟล์นี้ = ตัดตรงช่วงหายใจที่ใกล้จุดแบ่งเท่าๆ กันที่สุด
  *.cube                       ไม่บังคับ LUT ของเราเอง ใช้แทน look ในตัว (ทั้งคลิปโทนเดียวกัน)

  asr-segments.json            ไฟล์ถอดเสียงเป็นช่วงเวลา (whisper บนคอม แบบเดียวกับห้องอื่น)
                               {"segments":[{"start":0.0,"end":2.8,"text":"..."}]}
  script.txt                   ไม่บังคับ บทที่เราพากย์จริง (บรรทัดละช่วง เท่าจำนวน segments) ใช้ทำซับแทนคำที่ whisper ถอดผิด
  (ไม่ใช้ ElevenLabs แล้ว ถ้ามี .autoclip/words.json แบบ Scribe เก่าอยู่ก็ยังอ่านได้)

ขั้นตอน: อ่านเวลาคำพูดจากไฟล์ถอดเสียง → หาจุดตัดตามคำพูด
→ เรนเดอร์ทีละช็อต → ต่อแบบตัดชน → LUT → ซับ (Kanit) → ผสมเสียง → loudnorm -14 LUFS, true peak ≤ -1.5 dBTP
ผลลัพธ์: <โฟลเดอร์>/_out/out.mp4 และ <โฟลเดอร์>/.autoclip/check.jpg (เฟรมกลางทุกช็อต ไว้ตรวจว่าภาพตรงกับคำ)
"""
import argparse, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
AUDIO_EXT = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac"}
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp"}
VID_EXT = {".mp4", ".mov", ".m4v", ".webm", ".mkv"}
FPS = 30

LOOKS = {  # ปรับเบาๆ ให้ทั้งคลิปโทนเดียวกัน ไม่จัดจ้าน
    "clean":  dict(lift=0.00, con=0.25, sat=1.08, warm=0.00, split=0.00, tint=(0, 0, 0)),
    "warm":   dict(lift=0.02, con=0.25, sat=1.10, warm=0.035, split=0.00, tint=(0, 0, 0)),
    "film":   dict(lift=0.03, con=0.35, sat=0.95, warm=0.01, split=0.04, tint=(0, 0, 0)),
    "pastel": dict(lift=0.06, con=0.10, sat=0.92, warm=0.01, split=0.00, tint=(0.015, -0.005, 0.01)),
}


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def probe_dur(f):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", str(f)], text=True).strip()
    return float(out) if out and out != "N/A" else 0.0


def make_cube(path, p, n=33):
    def g(r, gg, b):
        r, gg, b = (p["lift"] + (1 - p["lift"]) * c for c in (r, gg, b))
        r, gg, b = (c + p["con"] * (c * c * (3 - 2 * c) - c) for c in (r, gg, b))
        l = 0.2126 * r + 0.7152 * gg + 0.0722 * b
        r, gg, b = (l + (c - l) * p["sat"] for c in (r, gg, b))
        r, b = r * (1 + p["warm"]), b * (1 - p["warm"])
        s = p["split"]  # เงาอมฟ้า ไฮไลต์อมส้ม
        sh, hi = (1 - l) ** 2, l ** 2
        r += s * (hi - sh); b += s * (sh - hi) * 0.8
        r, gg, b = r + p["tint"][0], gg + p["tint"][1], b + p["tint"][2]
        return [min(1, max(0, c)) for c in (r, gg, b)]
    lines = [f"LUT_3D_SIZE {n}"]
    for bi in range(n):
        for gi in range(n):
            for ri in range(n):
                lines.append("%.5f %.5f %.5f" % tuple(g(ri / (n - 1), gi / (n - 1), bi / (n - 1))))
    path.write_text("\n".join(lines) + "\n")


def load_tokens(words_json, lang):
    """คืน list ของคำ {text,start,end}: ไทยตัดคำด้วย pythainlp จากเวลาระดับตัวอักษร"""
    d = json.load(open(words_json))
    raw = [w for w in d["words"] if w.get("type") == "word"]
    if lang != "tha":
        return [{"text": w["text"], "start": w["start"], "end": w["end"]} for w in raw]
    from pythainlp.tokenize import word_tokenize
    runs, cur = [], []
    for w in raw:
        if cur and w["start"] - cur[-1]["end"] > 0.3:
            runs.append(cur); cur = []
        cur.append(w)
    if cur: runs.append(cur)
    out = []
    for r in runs:
        text, ct = "", []
        for w in r:
            L = len(w["text"])
            for j in range(L):
                ct.append(w["start"] + (w["end"] - w["start"]) * j / max(1, L))
            text += w["text"]
        ct.append(r[-1]["end"])
        i = 0
        for tok in word_tokenize(text, engine="newmm", keep_whitespace=False):
            k = text.find(tok, i)
            if k < 0: continue
            out.append({"text": tok, "start": ct[k], "end": ct[min(k + len(tok), len(ct) - 1)]})
            i = k + len(tok)
    return out


def load_segments(path, script, lang):
    """segments ระดับวลี (whisper) → คำพร้อมเวลา โดยกระจายเวลาตามตำแหน่งตัวอักษรในวลี
    มี script = ใช้ข้อความจากบทแทนข้อความที่ถอดได้ (ต้องมีจำนวนบรรทัดเท่า segments)"""
    segs = [x for x in json.load(open(path))["segments"] if x.get("text", "").strip()]
    if script and len(script) != len(segs):
        sys.exit(f"script.txt มี {len(script)} บรรทัด แต่ asr-segments มี {len(segs)} ช่วง ให้แบ่งบรรทัดให้เท่ากัน")
    if lang == "tha":
        from pythainlp.tokenize import word_tokenize
        cut = lambda t: word_tokenize(t, engine="newmm", keep_whitespace=False)
    else:
        cut = str.split
    out = []
    for i, x in enumerate(segs):
        text = (script[i] if script else x["text"]).strip()
        toks = [t for t in cut(text) if t.strip()]
        L = sum(len(t) for t in toks) or 1
        s, d, k = x["start"], x["end"] - x["start"], 0
        for t in toks:
            out.append({"text": t, "start": s + d * k / L, "end": s + d * (k + len(t)) / L}); k += len(t)
    return out


def cut_times(tokens, n, total, cues):
    norm = lambda s: re.sub(r"[\s\W_]+", "", s.lower())
    if cues:
        stream, pos = "", []
        for t in tokens:
            for ch in norm(t["text"]):
                stream += ch; pos.append(t["start"])
        cuts, at, rows = [0.0], 0, []
        for i, c in enumerate(cues[1:n], start=1):
            k = stream.find(norm(c), at)
            if k < 0:
                sys.exit(f"cues.txt บรรทัด {i+1}: หาคำ '{c}' ในเสียงพูดไม่เจอ (ค้นต่อจากคำก่อนหน้า)")
            cuts.append(max(cuts[-1] + 0.3, pos[k] - 0.08)); at = k + 1
        if len(cues) < n:
            sys.exit(f"cues.txt มี {len(cues)} บรรทัด แต่มีภาพ {n} ไฟล์")
        return cuts
    # ไม่มี cues: เลือกจุดเริ่มประโยค (หลังเว้นหายใจ) ที่ใกล้จุดแบ่งเท่าๆ กัน
    starts = [tokens[0]["start"]] if tokens else []
    starts += [tokens[i]["start"] for i in range(1, len(tokens)) if tokens[i]["start"] - tokens[i-1]["end"] > 0.25]
    cuts = [0.0]
    for i in range(1, n):
        target = total * i / n
        cand = [s - 0.08 for s in starts if s - 0.08 > cuts[-1] + 0.8]
        best = min(cand, key=lambda s: abs(s - target)) if cand else None
        cuts.append(best if best is not None and abs(best - target) < total / n * 0.6 else max(target, cuts[-1] + 0.8))
    return cuts


def ass_time(x):
    return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"


def write_ass(path, tokens, W, H, short, lang):
    size, mv, maxc = (84, int(H * 0.27), 14) if short else (62, 80, 32)
    if lang != "tha": maxc = 22 if short else 42
    head = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "",
            "[V4+ Styles]",
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
            f"Style: Cap,Kanit Black,{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,{8 if short else 5},3,2,60,60,{mv},1",
            "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    pop = r"{\fscx80\fscy80\t(0,90,\fscx104\fscy104)\t(90,160,\fscx100\fscy100)}" if short else ""
    sep = "" if lang == "tha" else " "
    groups, cur = [], []
    for t in tokens:
        if cur and (len(sep.join(x["text"] for x in cur + [t])) > maxc or t["start"] - cur[-1]["end"] > 0.35):
            groups.append(cur); cur = []
        cur.append(t)
    if cur: groups.append(cur)
    ev = []
    for i, g in enumerate(groups):
        s, e = g[0]["start"], g[-1]["end"]
        nxt = groups[i + 1][0]["start"] if i + 1 < len(groups) else e + 0.6
        e = min(max(e + 0.15, s + 0.5), nxt)
        txt = ""
        for x in g:  # ใส่วรรคระหว่างคำอังกฤษที่ติดกันในซับไทย
            if txt and (lang != "tha" or (x["text"][:1].isascii() and x["text"][:1].isalnum() and txt[-1:].isascii() and txt[-1:].isalnum())):
                txt += " "
            txt += x["text"]
        txt = re.sub(r"([a-z])([A-Z])", r"\1 \2", txt)  # SakuraOracle -> Sakura Oracle
        ev.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Cap,,0,0,0,,{pop}{txt}")
    path.write_text("\n".join(head + ev) + "\n", encoding="utf-8")


def lufs_tp(f):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(f), "-af", "ebur128=peak=true",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)[-1])
    return I, tp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--format", choices=["short", "long"], default="short")
    ap.add_argument("--look", default="clean", help="clean|warm|film|pastel|none (มี *.cube ในโฟลเดอร์ = ใช้ไฟล์นั้น)")
    ap.add_argument("--lang", default="tha")
    ap.add_argument("--no-subs", action="store_true")
    ap.add_argument("--out", default="out.mp4")
    a = ap.parse_args()

    F = pathlib.Path(a.folder).resolve()
    C = F / ".autoclip"; C.mkdir(exist_ok=True)
    short = a.format == "short"
    W, H = (1080, 1920) if short else (1920, 1080)
    files = sorted(p for p in F.iterdir() if p.is_file())
    voices = [p for p in files if p.suffix.lower() in AUDIO_EXT and not p.stem.lower().startswith("bgm")]
    if not voices: sys.exit("ไม่เจอไฟล์เสียงพากย์ในโฟลเดอร์")
    voice = voices[0]
    bgm = next((p for p in files if p.suffix.lower() in AUDIO_EXT and p.stem.lower().startswith("bgm")), None)
    media = [p for p in files if p.suffix.lower() in IMG_EXT | VID_EXT]
    if not media: sys.exit("ไม่เจอรูป/คลิปในโฟลเดอร์")
    cues_f = F / "cues.txt"
    cues = [l.strip() for l in cues_f.read_text(encoding="utf-8").splitlines() if l.strip()] if cues_f.exists() else None

    # 1) ถอดเสียงเป็นเวลา (cache ไว้ รันซ้ำไม่เสียเครดิต)
    seg, wj = F / "asr-segments.json", C / "words.json"
    if seg.exists():
        sc = F / "script.txt"
        script = [l.strip() for l in sc.read_text(encoding="utf-8").splitlines() if l.strip()] if sc.exists() else None
        tokens = load_segments(seg, script, a.lang)
    elif wj.exists():
        tokens = load_tokens(wj, a.lang)
    else:
        sys.exit("ไม่เจอไฟล์ถอดเสียง: วาง asr-segments.json (whisper) ไว้ในโฟลเดอร์ก่อน")
    vdur = probe_dur(voice)
    total = vdur + 0.4

    # 2) จุดตัด
    cuts = cut_times(tokens, len(media), total, cues)
    spans = [(cuts[i], (cuts[i + 1] if i + 1 < len(cuts) else total)) for i in range(len(media))]

    # 3) เรนเดอร์ทีละช็อต (ภาพนิ่ง = Ken Burns ช้าๆ สลับเข้า/ออก, คลิป = ตัดจากต้นไฟล์)
    shots = []
    for i, (m, (s, e)) in enumerate(zip(media, spans)):
        dur = e - s
        nf = max(1, round(dur * FPS))
        out = C / f"shot{i:02d}.mp4"
        cover = f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2}"
        if m.suffix.lower() in IMG_EXT:
            z = f"1+0.08*on/{nf}" if i % 2 == 0 else f"1.08-0.08*on/{nf}"
            vf = f"{cover},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nf}:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p"
            cmd = ["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(m), "-vf", vf, "-frames:v", str(nf)]
        else:
            vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration={dur:.3f},setsar=1,format=yuv420p"
            cmd = ["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(m), "-vf", vf, "-an", "-frames:v", str(nf)]
        run(cmd + ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-r", str(FPS), str(out)])
        shots.append(out)
    lst = C / "list.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in shots))
    vcat = C / "video.mp4"
    run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vcat)])

    # 4) LUT + ซับ
    vf = []
    own = [p for p in files if p.suffix.lower() == ".cube"]
    lut = own[0] if own else None
    if not lut and a.look != "none":
        if a.look not in LOOKS: sys.exit(f"look ต้องเป็น {', '.join(LOOKS)} หรือ none")
        lut = C / f"{a.look}.cube"; make_cube(lut, LOOKS[a.look])
    if lut: vf.append(f"lut3d=file='{lut}'")
    if not a.no_subs:
        ass = C / "subs.ass"; write_ass(ass, tokens, W, H, short, a.lang)
        vf.append(f"subtitles='{ass}':fontsdir='{FONTS}'")
    vf.append("format=yuv420p")

    # 5) เสียง: พากย์ + เพลง (เบากว่าเสียงพูด ~19 dB) → -14 LUFS
    cmd = ["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(vcat), "-i", str(voice)]
    af = f"[1:a]aresample=48000,apad=whole_dur={total:.3f}[v]"
    mix = "[v]"
    if bgm:
        vI, _ = lufs_tp(voice); bI, _ = lufs_tp(bgm)
        gain = (vI - 19) - bI
        cmd += ["-stream_loop", "-1", "-i", str(bgm)]
        af += f";[2:a]aresample=48000,atrim=0:{total:.3f},volume={gain:.2f}dB,afade=t=in:d=0.5,afade=t=out:st={max(0,total-2):.3f}:d=2[b]"
        mix += "[b]"
    af += f";{mix}amix=inputs={2 if bgm else 1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    tmp = C / "mix.mp4"
    run(cmd + ["-filter_complex", af + f";[0:v]{','.join(vf)}[vo]", "-map", "[vo]", "-map", "[a]",
               "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
               "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", str(tmp)])
    I, tp = lufs_tp(tmp)
    (F / "_out").mkdir(exist_ok=True)
    outp = F / "_out" / a.out
    if tp > -1.5:  # loudnorm รอบเดียวบางทีเกินนิดหน่อย ลดให้ต่ำกว่า -1.5 dBTP
        run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(tmp), "-c:v", "copy", "-af",
             f"volume={-1.5 - tp - 0.3:.2f}dB", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(outp)])
        I, tp = lufs_tp(outp)
    else:
        tmp.replace(outp)

    # 6) แผ่นตรวจ: เฟรมกลางทุกช็อต
    for i, (s, e) in enumerate(spans):
        run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", f"{(s + e) / 2:.2f}", "-i", str(outp), "-frames:v", "1",
             "-vf", f"scale=-1:360,drawtext=text='{i+1}  {s:.1f}s':fontcolor=yellow:fontsize=22:x=8:y=8:box=1:boxcolor=black@0.5",
             str(C / f"chk{i:02d}.png")])
    cols = min(6, len(spans))
    run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-start_number", "0", "-i", str(C / "chk%02d.png"),
         "-frames:v", "1", "-vf", f"tile={cols}x{-(-len(spans) // cols)}", str(C / "check.jpg")])

    print(f"{'#':>2} {'เริ่ม':>6} {'ยาว':>5}  ไฟล์  [คำที่ตัดเข้า]")
    for i, (m, (s, e)) in enumerate(zip(media, spans)):
        near = "".join(t["text"] for t in tokens if s - 0.05 <= t["start"] < s + 0.9)[:16]
        warn = "  ⚠ สั้นเกิน" if e - s < 0.6 else ("  ⚠ ยาวเกิน (คนเลื่อนผ่าน)" if short and e - s > 6 else "")
        print(f"{i+1:>2} {s:6.2f} {e-s:5.2f}  {m.name}  [{near}]{warn}")
    print(f"ไฟล์: {outp}  ยาว {probe_dur(outp):.1f} วิ  {I:.1f} LUFS  true peak {tp:.1f} dBTP  LUT: {lut.name if lut else 'none'}")
    print(f"ตรวจภาพ: {C / 'check.jpg'}")


if __name__ == "__main__":
    main()
