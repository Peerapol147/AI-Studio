#!/usr/bin/env python3
"""วัดค่าอัตโนมัติสำหรับ renders/QA-long.md (คลิปยาว Nokia) — พิมพ์ JSON
python3 edit-long/qa_measure.py renders/nokia-long-th.mp4"""
import json, re, subprocess, sys, os
mp4 = sys.argv[1]
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def run(a): return subprocess.run(a, capture_output=True, text=True)
def probe(sel, ent):
    return run(["ffprobe", "-v", "error", "-select_streams", sel, "-show_entries", ent, "-of", "json", mp4]).stdout
out = {}
v = json.loads(probe("v:0", "stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,duration,bit_rate"))["streams"][0]
a = json.loads(probe("a:0", "stream=codec_name,sample_rate,channels,duration,bit_rate"))["streams"][0]
out["video"] = v; out["audio"] = a
out["A1_dur_diff"] = round(abs(float(v["duration"]) - float(a["duration"])), 3)
out["size_MB"] = round(os.path.getsize(mp4) / 1e6, 1)
# faststart: moov ก่อน mdat
head = open(mp4, "rb").read(200000)
out["faststart"] = head.find(b"moov") < head.find(b"mdat") if b"mdat" in head else True
# loudness
r = run(["ffmpeg", "-nostats", "-i", mp4, "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
m = re.search(r"I:\s+(-?[\d.]+) LUFS.*?Peak:\s+(-?[\d.]+) dBFS", r, re.S)
out["C1_lufs"], out["C1_true_peak"] = (float(m.group(1)), float(m.group(2))) if m else (None, None)
# silence >1.2s
r = run(["ffmpeg", "-nostats", "-i", mp4, "-map", "0:a", "-af", "silencedetect=n=-45dB:d=1.2", "-f", "null", "-"]).stderr
out["C2_silences"] = re.findall(r"silence_start: ([\d.]+)", r)
# black >0.1s
r = run(["ffmpeg", "-nostats", "-i", mp4, "-map", "0:v", "-vf", "blackdetect=d=0.1:pix_th=0.08", "-f", "null", "-"]).stderr
out["B1_black"] = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r)
# freeze >1.5s
r = run(["ffmpeg", "-nostats", "-i", mp4, "-map", "0:v", "-vf", "freezedetect=n=0.001:d=1.5", "-f", "null", "-"]).stderr
fr = re.findall(r"freeze_start: ([\d.]+).*?freeze_duration: ([\d.]+)", r, re.S)
out["B2_freeze"] = [(float(s), float(d)) for s, d in fr]
json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
