#!/usr/bin/env bash
# Rebuilds video/assets/ (gitignored) from ../assets: copies VO/music, bakes every footage plate 1080x1920 30 fps with ONE
# night-violet grade for the whole clip. Stills are cards on blurred backdrops.
# Video plates keep the source clock (start at source 0) so data-media-start = shots-th.json media_start.
set -e
cd "$(dirname "$0")"; mkdir -p assets
cp ../assets/audio/vo-th.mp3 assets/
M=$(python3 -c 'import json;print(json.load(open("../look.json")).get("music_file") or "")')
[ -n "$M" ] && cp ../assets/audio/"$M" assets/
F=../assets/footage
GR="eq=contrast=1.05:saturation=0.9,colorbalance=rs=-0.04:gs=-0.03:bs=0.08:rm=0.02:gm=-0.03:bm=0.07:rh=0.02:bh=0.05"
ENC="-an -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -r 30 -g 6"
C="crop=trunc(ih*9/16/2)*2:ih"      # centre 9:16
vid(){ # name src seconds [crop]
  ffmpeg -v error -y -t "$3" -i "$F/$2" -vf "fps=30,${4:-$C},scale=1080:1920:flags=lanczos,$GR,vignette=PI/6" $ENC assets/$1.mp4; }
img(){ # name src [extra eq]  (Pixabay stills are <= 1280 px: card on a blurred backdrop of the same photo, never blown up full screen)
  ffmpeg -v error -y -i "$F/$2" -filter_complex "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.16:saturation=0.85[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,$GR${3:+,$3}" -q:v 2 assets/$1.jpg; }
vid hook    pixabay-284568.mp4 5 "scale=1080:1920"
img night   pixabay-10398079.jpg
vid clouds  pixabay-95188.mp4 4
img dry     pixabay-21799.jpg
img clear   pixabay-1775745.jpg "eq=gamma=1.7:contrast=1.15"
img sand    pixabay-10407209.jpg
vid notall  pixabay-92842.mp4 4
vid share   pixabay-241224.mp4 4 "crop=810:1440:1100:0"
vid share2  pixabay-47743.mp4 3 "crop=810:1440:1500:0"
img camp    pixabay-8199764.jpg
ls assets
