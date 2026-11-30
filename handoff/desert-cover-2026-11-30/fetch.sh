#!/usr/bin/env bash
# ดึงภาพ Pixabay + ฟอนต์ Mitr มาไว้ข้าง cover.html (ภาพ/ฟอนต์ไม่ commit)
# ต้องมี PIXABAY_API_KEY ใน env  รันจาก repo root: bash handoff/desert-cover-2026-11-30/fetch.sh
set -e
cd "$(dirname "$0")"
for id in 5778750 3281138; do   # 5778750 = อูฐนอนบนทราย (ตัวเด่น), 3281138 = เนินทราย+พระจันทร์+ทางช้างเผือก (ฟ้า)
  bash ../../tools/get.sh "https://pixabay.com/api/?key=$PIXABAY_API_KEY&id=$id" "j$id.json" >/dev/null
  u=$(python3 -I -c "import json;print(json.load(open('j$id.json'))['hits'][0]['largeImageURL'])")
  bash ../../tools/get.sh "$u" "q$id.jpg" >/dev/null
done
cp q3281138.jpg p3281138.jpg
npm pack @fontsource/mitr >/dev/null 2>&1 && tar xzf fontsource-mitr-*.tgz --wildcards 'package/files/mitr-thai-700-normal.woff2' && mv package/files/mitr-thai-700-normal.woff2 . && rm -rf package fontsource-mitr-*.tgz
python3 -I build_hero.py
echo done
