#!/usr/bin/env bash
# Speed ramp on a real video plate (dev v3.8): fast -> slow -> fast, continuous (no jump in time), 30 fps out.
# Use: tools/speed_ramp.sh <in.mp4> <out.mp4> [fast=2.0] [slow=0.6] [a=0.25] [b=0.7] [len=source]
#   a, b = where (fraction of the SOURCE) the slow part starts and ends. Out length = a*L/fast + (b-a)*L/slow + (1-b)*L/fast.
set -euo pipefail
in="$1"; out="$2"; fast="${3:-2.0}"; slow="${4:-0.6}"; a="${5:-0.25}"; b="${6:-0.7}"
L="${7:-$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")}"
read -r A B < <(python3 -c "import sys; L=float(sys.argv[1]); print(L*float(sys.argv[2]), L*float(sys.argv[3]))" "$L" "$a" "$b")
# out time of source time T: piecewise linear, continuous at A and B
e="if(lt(T,$A),T/$fast,if(lt(T,$B),$A/$fast+(T-$A)/$slow,$A/$fast+($B-$A)/$slow+(T-$B)/$fast))"
ffmpeg -v error -y -t "$L" -i "$in" -an -vf "setpts='($e)/TB',fps=30" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p "$out"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$out" | python3 -c "import sys; print('$out', round(float(sys.stdin.read()),2), 's (ramp $fast/$slow/$fast)')"
