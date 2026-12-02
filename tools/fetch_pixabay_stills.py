#!/usr/bin/env python3
"""โหลดภาพ Pixabay ตามรายการ stills.json (แม่แบบ/ตัวอย่างไม่ commit ภาพ Pixabay เดี่ยวๆ ลง repo สาธารณะ — สัญญา Pixabay)

python3 tools/fetch_pixabay_stills.py <dir ที่มี stills.json>
stills.json = [{"file": "S04p-kodak-brownie-box.jpg", "pixabay_id": 2627941, "author": "...", "page": "..."}]
ใช้ PIXABAY_API_KEY จาก env หรือ .env (ไม่ commit key) · ข้ามไฟล์ที่มีอยู่แล้ว · เช็กป้าย AI ไม่โหลดภาพ AI
"""
import json
import os
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]


def key():
    k = os.environ.get("PIXABAY_API_KEY")
    if not k and (ROOT / ".env").exists():
        for line in (ROOT / ".env").read_text().splitlines():
            if line.startswith("PIXABAY_API_KEY="):
                k = line.split("=", 1)[1].strip().strip('"')
    if not k:
        sys.exit("ไม่มี PIXABAY_API_KEY (env หรือ .env)")
    return k


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ai-studio-fetch/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    d = pathlib.Path(sys.argv[1])
    items = json.loads((d / "stills.json").read_text(encoding="utf-8"))
    k = key()
    for it in items:
        out = d / it["file"]
        if out.exists():
            print("มีแล้ว", out.name)
            continue
        j = json.loads(get(f"https://pixabay.com/api/?key={k}&id={int(it['pixabay_id'])}"))
        hit = (j.get("hits") or [None])[0]
        if not hit:
            print("ไม่พบ", it["pixabay_id"])
            continue
        if hit.get("isAiGenerated"):
            print("ข้าม (AI)", it["pixabay_id"])
            continue
        out.write_bytes(get(hit.get("largeImageURL") or hit["webformatURL"]))
        print("โหลด", out.name, hit.get("user"))


if __name__ == "__main__":
    main()
