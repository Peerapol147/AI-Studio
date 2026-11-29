#!/usr/bin/env bash
# Rebuilds video/assets/ plates from ../assets (ocean-teal grade "teal cyan underwater": one curves/eq/colorbalance for all).
# Video plates keep the source clock (start at source 0) so data-media-start = shots-th.json media_start.
# Stills (Pixabay <=1280 px) are never blown up full screen: <id>-bg.jpg = blurred backdrop, <id>.jpg = card on top.
set -e
cd "$(dirname "$0")"; mkdir -p assets
cp ../assets/audio/vo-th.mp3 ../assets/audio/music-jamendo-3b4580e1.mp3 assets/
F=../assets/footage
GR="curves=all='0/0.04 0.5/0.5 1/0.97',eq=contrast=1.04:saturation=0.86,colorbalance=rs=-0.07:gs=0.01:bs=0.06:rm=-0.05:gm=0.01:bm=0.04:rh=-0.02:bh=0.02"
ENC="-an -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -r 30 -g 6"
# drain: 9:16 crop around the plug hole (source 1920x1080)
ffmpeg -v error -y -t 6 -i "$F/pixabay-4344.mp4" -vf "fps=30,crop=608:1080:226:0,scale=1080:1920:flags=lanczos,$GR,vignette=PI/5" $ENC assets/drain.mp4
# paste: 9:16 crop on brush head + tube; the small print on the tube (top right of the crop) is blurred so nothing is legible
ffmpeg -v error -y -t 6 -i "$F/pixabay-49463.mp4" -filter_complex \
 "[0:v]fps=30,crop=608:1080:500:0,split[a][b];[b]crop=608:430:0:0,boxblur=20:3[bl];[a][bl]overlay=0:0,scale=1080:1920:flags=lanczos,$GR,vignette=PI/5" \
 $ENC assets/paste.mp4
BG="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,$GR,eq=brightness=-0.16:saturation=0.8,vignette=PI/4"
still(){ # name src
  ffmpeg -v error -y -i "$F/$2" -vf "$GR" -q:v 2 "assets/$1.jpg"
  ffmpeg -v error -y -i "$F/$2" -vf "$BG" -q:v 3 "assets/$1-bg.jpg"; }
still hook      pixabay-4818711.jpg
still spit1     pixabay-1138985.jpg
still foam      pixabay-4620915.jpg
still gargle    pixabay-18650.jpg
still spit2     pixabay-18729.jpg
still mouthwash pixabay-4967843.jpg
# lunch: the source has a beer glass at the right edge -> crop to the man + sandwich (x 0-640 of 850) for card and backdrop
ffmpeg -v error -y -i "$F/pixabay-3347551.jpg" -vf "crop=640:1280:0:0,$GR" -q:v 2 assets/lunch.jpg
ffmpeg -v error -y -i "$F/pixabay-3347551.jpg" -vf "crop=640:1280:0:0,$BG" -q:v 3 assets/lunch-bg.jpg
still relax     pixabay-6348296.jpg
still same      pixabay-3436657.jpg
still cta       pixabay-4818757.jpg
# waste graphic backdrop: a frame of the drain plate, blurred + darkened
ffmpeg -v error -y -ss 3.1 -i assets/drain.mp4 -frames:v 1 -vf "gblur=sigma=26,eq=brightness=-0.22:saturation=0.7" -q:v 3 assets/waste-bg.jpg
ls -la assets
