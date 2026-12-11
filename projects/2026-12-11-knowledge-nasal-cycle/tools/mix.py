#!/usr/bin/env python3
"""มิกซ์: vo.mp3 + bgm.wav (ต่ำกว่าพูด --gap LU วัดจริง) + SFX เฉพาะเหตุการณ์ (คลิกตอนปุ่มโหวตโผล่)
-> master -14 LUFS, TP <= -1.5  ใช้: python3 tools/mix.py [--gap 19.5] -> assets/audio/mix.wav + MIX.md
"""
import json, subprocess, re, argparse
ap = argparse.ArgumentParser(); ap.add_argument("--gap", type=float, default=19.5); a = ap.parse_args()
TL = json.load(open("assets/audio/timeline.json"))
DUR = TL["dur"]; tL, tR = TL["t_left"], TL["t_right"]
SFX = "../../.claude/skills/media-use/audio/assets/sfx/click-soft.mp3"

def lufs(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", out)[-1])

vo_I, _ = lufs("assets/audio/vo.mp3"); bgm_I, _ = lufs("assets/audio/bgm.wav")
g = (vo_I - a.gap) - bgm_I
ms1, ms2 = int(tL * 1000), int(tR * 1000)
fc = (f"[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,apad=whole_dur={DUR}[vo];"
      f"[1:a]aresample=48000,volume={g:.2f}dB,atrim=0:{DUR}[bg];"
      f"[2:a]aresample=48000,volume=-14dB,adelay={ms1}|{ms1}[c1];"
      f"[3:a]aresample=48000,volume=-14dB,adelay={ms2}|{ms2}[c2];"
      f"[vo][bg][c1][c2]amix=inputs=4:normalize=0:duration=first,atrim=0:{DUR},alimiter=limit=0.4:attack=2:release=60:level=false[m]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "assets/audio/vo.mp3", "-i", "assets/audio/bgm.wav", "-i", SFX, "-i", SFX,
                "-filter_complex", fc, "-map", "[m]", "-c:a", "pcm_s16le", "assets/audio/premix.wav"], check=True)
out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", "assets/audio/premix.wav", "-af",
                      "loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
s = json.loads(out[out.rfind("{"):])
filt = (f"loudnorm=I=-14:TP=-2.2:LRA=11:measured_I={s['input_i']}:measured_TP={s['input_tp']}:measured_LRA={s['input_lra']}"
        f":measured_thresh={s['input_thresh']}:offset={s['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "assets/audio/premix.wav", "-af", filt, "-c:a", "pcm_s16le", "assets/audio/mix.wav"], check=True)
I, TP = lufs("assets/audio/mix.wav")
open("assets/audio/MIX.md", "w").write(
    f"# Mix\n- VO {vo_I:.1f} LUFS, BGM (สังเคราะห์เอง tools/make_bgm.py 116 BPM) ตั้งไว้ {vo_I - a.gap:.1f} LUFS = ต่ำกว่าพูด {a.gap} LU (gain {g:+.1f} dB)\n"
    f"- SFX: click-soft (Pixabay Content License, ชุด media-use) -14 dB ตอนปุ่ม 'ข้างซ้าย' {tL}s และ 'ข้างขวา' {tR}s เท่านั้น\n"
    f"- master: {I:.1f} LUFS integrated, true peak {TP:.1f} dBFS (เป้า -14 / <= -1.5)\n")
print(open("assets/audio/MIX.md").read())
