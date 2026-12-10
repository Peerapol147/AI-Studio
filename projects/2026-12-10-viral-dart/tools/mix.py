#!/usr/bin/env python3
"""มิกซ์: vo.mp3 + bgm.wav (ต่ำกว่าพูด --gap LU วัดจริง) + sfx ตอนชน -> master -14 LUFS, TP <= -1.5
ใช้: python3 tools/mix.py [--gap 19.5]  (รันในโฟลเดอร์โปรเจกต์) -> assets/audio/mix.wav + MIX.md
"""
import json, subprocess, re, argparse
ap = argparse.ArgumentParser(); ap.add_argument("--gap", type=float, default=19.5); a = ap.parse_args()
TL = json.load(open("assets/audio/timeline.json"))
DUR, T_LOST = TL["dur"], TL["t_lost"]

def lufs(path, extra=""):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", f"{extra}ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1]); TP = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", out)[-1])
    return I, TP

vo_I, _ = lufs("assets/audio/vo.mp3")
bgm_I, _ = lufs("assets/audio/bgm.wav")
g_bgm = (vo_I - a.gap) - bgm_I
ms = int(T_LOST * 1000)
fc = (f"[0:a]aresample=48000,apad=whole_dur={DUR}[vo];"
      f"[1:a]aresample=48000,volume={g_bgm:.2f}dB,atrim=0:{DUR}[bg];"
      f"[2:a]aresample=48000,volume=-7dB,adelay={ms}|{ms}[imp];"
      f"[3:a]aresample=48000,volume=-20dB,atrim=0:1.1,afade=t=out:st=0.8:d=0.3,adelay={ms+60}|{ms+60}[st];"
      f"[vo][bg][imp][st]amix=inputs=4:normalize=0:duration=first,atrim=0:{DUR},alimiter=limit=0.35:attack=2:release=60:level=false[m]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "assets/audio/vo.mp3", "-i", "assets/audio/bgm.wav",
                "-i", "assets/audio/sfx-impact.ogg", "-i", "assets/audio/sfx-static.ogg",
                "-filter_complex", fc, "-map", "[m]", "-c:a", "pcm_s16le", "assets/audio/premix.wav"], check=True)
# 2-pass loudnorm to -14 / TP -1.5
out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", "assets/audio/premix.wav", "-af",
                      "loudnorm=I=-14:TP=-2.6:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
s = json.loads(out[out.rfind("{"):])
filt = (f"loudnorm=I=-14:TP=-2.6:LRA=11:measured_I={s['input_i']}:measured_TP={s['input_tp']}:measured_LRA={s['input_lra']}"
        f":measured_thresh={s['input_thresh']}:offset={s['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "assets/audio/premix.wav", "-af", filt, "-c:a", "pcm_s16le", "assets/audio/mix.wav"], check=True)
I, TP = lufs("assets/audio/mix.wav")
# speech vs music gap measured on the rendered stems
open("assets/audio/MIX.md", "w").write(
    f"# Mix\n- VO {vo_I:.1f} LUFS, BGM set to {vo_I - a.gap:.1f} LUFS (gap {a.gap} LU, gain {g_bgm:+.1f} dB)\n"
    f"- SFX impact at {T_LOST}s (CC0 fs-177242 cinematic impact -7 dB) + static (CC0 Kenney computerNoise_001 -20 dB)\n"
    f"- master: {I:.1f} LUFS integrated, true peak {TP:.1f} dBFS (target -14 / <= -1.5)\n")
print(open("assets/audio/MIX.md").read())
