#!/usr/bin/env bash
# Fitted / split / cell plates (see plates.json "_custom"); full-frame plates: python3 ../../../tools/plates.py <project>
set -euo pipefail
cd "$(dirname "$0")"
F=../assets/footage; O=assets; G="eq=contrast=1.06:saturation=1.1"
V="-an -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -r 30"
# r4: handwriting animation (text on the left of a 16:9 frame) fitted to the width on black
ffmpeg -v error -y -ss 0 -t 3.4 -i $F/pixabay-9234.mp4 -vf "scale=1080:-2,pad=1080:1920:0:560:black,$G,fps=30" $V $O/r4hand.mp4
# still fitted on a blurred, darkened copy of itself
fit(){ ffmpeg -v error -y -i "$1" -filter_complex "[0]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.18[bg];[b]scale=$3[fg];[bg][fg]overlay=(W-w)/2:$4,$G" -q:v 2 "$2"; }
fit $F/pixabay-925017.jpg $O/abc.jpg 1000:1000 380
fit $F/pixabay-1668143.jpg $O/sign.jpg 1080:-2 330
# B / P halves (black backgrounds)
python3 fix_bee.py $F/pixabay-1350096.jpg /tmp/bee_clean.png   # transparent holes had garbage colours
ffmpeg -v error -y -i /tmp/bee_clean.png -vf "scale=-2:900,pad=1080:960:(ow-iw)/2:(oh-ih)/2:black,$G" -q:v 2 $O/bee.jpg
ffmpeg -v error -y -i $F/pixabay-3195053.jpg -vf "crop=1000:960:140:0,scale=-2:900,pad=1080:960:(ow-iw)/2:(oh-ih)/2:black,$G" -q:v 2 $O/pee.jpg
# r2 cells 960x400 (shown at 480x200)
ffmpeg -v error -y -i $F/pixabay-3270069.jpg -vf "scale=960:400:force_original_aspect_ratio=increase,crop=960:400,$G" -q:v 2 $O/galangal.jpg
ffmpeg -v error -y -ss 7.0 -t 3.6 -i $F/pixabay-44662.mp4 -vf "scale=960:400:force_original_aspect_ratio=increase,crop=960:400,$G,fps=30" $V $O/trade.mp4
ffmpeg -v error -y -ss 0.5 -t 3.6 -i $F/pixabay-109139.mp4 -vf "scale=960:400:force_original_aspect_ratio=increase,crop=960:400,$G,fps=30" $V $O/leg.mp4

# skyline: the source is HDR (PQ / BT.2020): tone-map to SDR BT.709, or the renderer promotes the whole clip to HDR
ffmpeg -v error -y -ss 0 -t 2.2 -i $F/pixabay-381015.mp4 -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,$G,fps=30" $V -color_primaries bt709 -color_trc bt709 -colorspace bt709 $O/skyline.mp4

# r2 backdrop: the same market video (other part), blurred + darkened under the big "คา"
ffmpeg -v error -y -ss 0 -t 2.6 -i $F/pixabay-44662.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=14:2,eq=brightness=-0.22:saturation=0.9,$G,fps=30" $V $O/marketbg.mp4
echo done
