"""Air = silence (silencedetect -40dB/1.5s) AND frozen picture (freezedetect) overlapping.
usage: python find_air.py name.sil name.frz duration  -> prints keep segments JSON"""
import re, sys, json
def iv(path, k):
    s=[float(x) for x in re.findall(k+r'_start: ([\d.]+)', open(path).read())]
    e=[float(x) for x in re.findall(k+r'_end: ([\d.]+)', open(path).read())]
    return list(zip(s,e))
sil, frz, dur = iv(sys.argv[1],'silence'), iv(sys.argv[2],'freeze'), float(sys.argv[3])
PAD, MIN = 0.3, 1.0
air=[]
for a,b in sil:
    for c,d in frz:
        s,e=max(a,c)+PAD,min(b,d)-PAD
        if e-s>=MIN: air.append((round(s,2),round(e,2)))
air.sort(); keep=[]; t=0
for s,e in air:
    if s>t: keep.append((round(t,2),s))
    t=max(t,e)
if t<dur: keep.append((round(t,2),round(dur,2)))
print(json.dumps({"air":air,"keep":keep,"cut_sec":round(sum(e-s for s,e in air),1)}))
