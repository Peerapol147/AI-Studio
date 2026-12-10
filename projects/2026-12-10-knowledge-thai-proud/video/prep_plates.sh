#!/usr/bin/env bash
# thai-proud: re-framed / blurred / thumbnail plates (plates.json "_custom"); full-frame plates: python3 ../../../tools/plates.py <project>
set -euo pipefail
cd "$(dirname "$0")"
F=../assets/footage; O=assets; G="eq=contrast=1.06:saturation=1.1,colorbalance=rm=0.03:bm=-0.03"
V="-an -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -r 30"
mkdir -p $O
COVER="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
DARK="boxblur=22:3,eq=brightness=-0.22:saturation=0.95"
# hook_people: the khon dancers, 2x crop of the 4K vertical source
ffmpeg -v error -y -ss 0 -t 2.2 -i $F/pixabay-374828.mp4 -vf "crop=1080:1920:540:1230,$G,fps=30" $V $O/khondance.mp4
ffmpeg -v error -y -i $F/pixabay-7147058.jpg -vf "$COVER,boxblur=16:2,eq=brightness=-0.16,$G" -q:v 2 $O/hookbg.jpg
ffmpeg -v error -y -i $F/pixabay-4916416.jpg -vf "$COVER,$DARK,$G" -q:v 2 $O/unescobg.jpg
th(){ ffmpeg -v error -y -i "$1" -vf "scale=300:300:force_original_aspect_ratio=increase,crop=300:300,$G" -q:v 2 "$2"; }
th $F/pixabay-2251015.jpg $O/th_tomyum.jpg
th $F/pixabay-4916416.jpg $O/th_song.jpg
th $F/pixabay-2371842.jpg $O/th_nuad.jpg
th $F/pixabay-2889149.jpg $O/th_khon.jpg
# review: no "FESTIVAL DE CANNES" sign / palm logo at all (crop below y 440); small reflection digits + vacuum label blurred
CLEAN="[0]split=4[s][a][b][c];[a]crop=26:32:350:567,gblur=sigma=4[ra];[b]crop=24:20:384:533,gblur=sigma=4[rb];[c]crop=50:20:803:772,gblur=sigma=3[rc];[s][ra]overlay=350:567[s2];[s2][rb]overlay=384:533[s3];[s3][rc]overlay=803:772"
ffmpeg -v error -y -i $F/pixabay-392720.jpg -filter_complex "$CLEAN,crop=292:520:358:440,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,$G" -q:v 2 $O/cannes1.jpg
ffmpeg -v error -y -i $F/pixabay-392720.jpg -filter_complex "$CLEAN,crop=292:520:560:440,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,$G" -q:v 2 $O/cannes2.jpg
ffmpeg -v error -y -ss 4.5 -t 1.4 -i $F/pixabay-244977.mp4 -vf "$COVER,eq=brightness=-0.12,$G,fps=30" $V $O/flag17.mp4
ffmpeg -v error -y -i $F/pixabay-10323739.jpg -vf "scale=-2:2800,crop=1080:1920:2232:720,$G" -q:v 2 $O/court2.jpg
ffmpeg -v error -y -i $F/pixabay-2502213.jpg -vf "scale=-2:1920,crop=1080:1920:0:0,boxblur=4:2,eq=brightness=-0.02:contrast=1.1,$G" -q:v 2 $O/cinema2.jpg
ffmpeg -v error -y -i $F/pixabay-3782913.jpg -filter_complex "[0]split[a][b];[a]$COVER,$DARK[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:470,$G" -q:v 2 $O/hollywood.jpg
ffmpeg -v error -y -i $F/pixabay-2889149.jpg -vf "crop=iw*0.28:ih*0.5:iw*0.5:ih*0.48,$COVER,boxblur=10:2,eq=brightness=-0.2,$G" -q:v 2 $O/bridgebg.jpg
ffmpeg -v error -y -ss 4 -t 6 -i $F/pixabay-132233.mp4 -vf "$COVER,boxblur=14:2,eq=brightness=-0.3:saturation=0.9,$G,fps=30" $V $O/r1bg.mp4
ffmpeg -v error -y -i $F/pixabay-2163345.png -vf "scale=560:-2" $O/medal.png
echo done
