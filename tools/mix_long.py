#!/usr/bin/env python3
"""มิกซ์เสียงคลิปยาว v2 (docs/formula-long-v2.md A) — รับเสียงพากย์ที่ผู้ใช้ตัดมาเอง (ไม่ตัดเงียบ/retime)

python3 tools/mix_long.py <voice.wav|m4a|mp3> <music_cues.json> <out_dir> [--sfx sfx.json] [--tail 10]
  music_cues.json = [{"file": ".../m1.flac", "start": 0.0, "end": 44.0, "src_offset": 0.0, "gain_db": 0, "fade_in": 1.5, "fade_out": 2.0}, ...]
  (เวลา = วินาทีบนไทม์ไลน์เสียงพากย์; ครอสเฟด = ให้ cue ถัดไปเริ่มก่อน cue ก่อนจบเท่ากับ fade)
  sfx.json = [{"file": ..., "t": 12.3, "gain_db": -14}, ...]
ผล: mix.wav (float) · mix.m4a (AAC 320k, TP ≤ -1.5 หลังถอด) · stems · mix.json · preview-30s.m4a (ให้ผู้ใช้ฟังก่อนเรนเดอร์)
แล้วรัน: python3 tools/audio_gate_long.py <out_dir> --pre-render
"""
import json
import sys

import longaudio as LA


def main():
    voice, cues, out = sys.argv[1:4]
    sfx = json.load(open(sys.argv[sys.argv.index("--sfx") + 1])) if "--sfx" in sys.argv else None
    tail = float(sys.argv[sys.argv.index("--tail") + 1]) if "--tail" in sys.argv else 0.0
    man = LA.mix(voice, json.load(open(cues)), out, sfx=sfx, tail=tail)
    pv = LA.preview(out)
    print(json.dumps({k: man[k] for k in ("lufs", "true_peak_aac", "overs_aac", "master_gain_db", "tp_cut_db", "cue_gain_db")}, ensure_ascii=False))
    print("ตัวอย่าง 30 วิ →", pv["file"], "(เพลงล้วนจาก", pv["music_only_from"], "วิ · พูดทับจาก", pv["speech_from"], "วิ) — ส่งผู้ใช้ฟังก่อนเรนเดอร์ทั้งคลิป")


if __name__ == "__main__":
    main()
