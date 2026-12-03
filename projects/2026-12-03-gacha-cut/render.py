"""Render each keep segment separately (low memory), then concat losslessly.
usage: python render.py a.mp4 b.mp4 out.mp4 b.json workdir"""
import json, sys, subprocess, os
a, b, out, bj, wd = sys.argv[1:6]
A_END = 379.4   # game restarted here: rest of file A = logos + idle title screen
B_START = 28.6  # file B starts with shader compile + 'now loading'
keepb = [(max(s, B_START), e) for s, e in json.load(open(bj))["keep"] if e > B_START]
segs = [(a, 0, A_END)] + [(b, s, e) for s, e in keepb]
F = 0.02; lst = []
for i, (src, s, e) in enumerate(segs):
    d = e - s; p = os.path.join(wd, f"seg{i}.mp4"); lst.append(f"file '{p}'")
    if os.path.exists(p + ".ok"): continue
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s),"-i",src,"-t",f"{d:.3f}",
      "-af",f"afade=t=in:d={F},afade=t=out:st={d-F:.3f}:d={F}",
      "-c:v","libx264","-preset","faster","-crf","18","-pix_fmt","yuv420p","-r","60",
      "-c:a","aac","-b:a","256k","-ar","48000",p], check=True)
    open(p + ".ok", "w").close()
open(os.path.join(wd, "list.txt"), "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",os.path.join(wd,"list.txt"),
  "-c","copy","-movflags","+faststart",out], check=True)
