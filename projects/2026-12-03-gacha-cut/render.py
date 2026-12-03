"""Build ffmpeg concat from keep list. usage: python render.py a.mp4 b.mp4 out.mp4 b.json"""
import json, sys, subprocess
a, b, out, bj = sys.argv[1:5]
A_END = 379.4   # game restarted here: rest of file A = logos + idle title screen
B_START = 28.6  # file B starts with shader compile + 'now loading'
keepb = [(max(s, B_START), e) for s, e in json.load(open(bj))["keep"] if e > B_START]
segs = [(0, 0, A_END)] + [(1, s, e) for s, e in keepb]
F = 0.02; parts = []; labels = ""
for i, (src, s, e) in enumerate(segs):
    d = e - s
    parts.append(f"[{src}:v]trim={s}:{e},setpts=PTS-STARTPTS[v{i}]")
    parts.append(f"[{src}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d={F},afade=t=out:st={d-F:.3f}:d={F}[a{i}]")
    labels += f"[v{i}][a{i}]"
parts.append(f"{labels}concat=n={len(segs)}:v=1:a=1[v][a]")
print(json.dumps(segs))
subprocess.run(["ffmpeg","-v","error","-y","-i",a,"-i",b,"-filter_complex",";".join(parts),"-map","[v]","-map","[a]",
  "-c:v","libx264","-preset","faster","-crf","18","-pix_fmt","yuv420p","-r","60","-c:a","aac","-b:a","256k","-movflags","+faststart",out], check=True)
