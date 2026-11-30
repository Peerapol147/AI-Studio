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
  ffmpeg -v error -y -i "$F/$2" -filter_complex "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.16:saturation=0.85[bg];[b]scale=1080:-2,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(Y,H-Y)/60)'[fg];[bg][fg]overlay=0:(H-h)/2,$GR${3:+,$3}" -q:v 2 assets/$1.jpg; }
vid hook    pixabay-7356.mp4 6 "crop=404:720:489:0"
img night   pixabay-10398079.jpg
vid clouds  pixabay-95188.mp4 4
img clear   pixabay-10324870.jpg
img notall  pixabay-4134934.jpg
vid share   pixabay-241224.mp4 4 "crop=810:1440:1100:0"
vid share2  pixabay-38084.mp4 3 "crop=404:720:377:0"
img camp    pixabay-8199764.jpg

# Death Valley map plate: NASA ECOSTRESS night map as a full-bleed darkened backdrop under the cards
ffmpeg -v error -y -i $F/nasa-PIA25482.jpg -filter_complex "[0:v]split[a][b];[a]crop=1920:1180:0:150,scale=1080:-2[fg];[b]scale=-2:1920,crop=1080:1920,gblur=sigma=30,eq=brightness=-0.35[bg];[bg][fg]overlay=0:(H-h)/2" -q:v 2 assets/dv.jpg
ls assets
