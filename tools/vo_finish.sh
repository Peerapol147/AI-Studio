#!/usr/bin/env bash
# เสียงพากย์ขั้นสุดท้าย (ล็อกจังหวะช่อง knowledge, ผู้ใช้ 2026-11-26 "จังหวะเดิม เสียงเดิมไปตลอด"):
#   [ตัดช่วงหยุดกลางประโยคให้เหลือ <= pause_max วิ] -> atempo (ค่าเริ่ม 1.2) -> normalize ความดัง (ค่าเริ่ม -18 LUFS
#   integrated, true peak <= -2 dBTP) แบบ loudnorm 2 รอบ
# dev v3.8 (ผู้ใช้ 2026-11-30 "จังหวะพูดเร็วๆ หน่อย"): เทค Liam ดิบมีช่วงหยุด 17 ครั้งรวม 6.6 วิ (-35 dB) -> ตัดช่วงหยุดเหลือ
#   ~0.2 วิ + atempo 1.2 = 28.0 วิ จาก 32.8 วิ (เทคเดิม 1.1) ถอดเสียงตรงบท 99.8% (ตัวอย่าง projects/_demo-v3.8/voice-samples/)
# ทำหลัง tools/trim_silence.sh และ "ก่อน" tools/words.sh (words ต้องจับเวลาจากไฟล์นี้)
# ที่มา -18: feedback palmaris ข้อ 4 (vo ดิบ -23.8 LUFS ทำให้เพลงดังเกินเมื่อเทียบกับเสียงพูด)
# Use: tools/vo_finish.sh <in.mp3> <out.mp3> [look.json | atempo=1.2] [lufs=-18] [pause_max=off] [pause_db=-35]
#   with a look.json: atempo / vo_lufs / pause_max / pause_db from it (look.py writes the channel_lock values there), so
#   the numbers live in one place (templates/looks/looks.json channel_lock: knowledge = Liam, atempo 1.2, pause 0.2 s);
#   a look.json without them falls back to 1.2 / -18 / no pause cap
set -euo pipefail
in="$1"; out="$2"; tempo="${3:-1.2}"; lufs="${4:--18}"; pmax="${5:-}"; pdb="${6:--35}"
if [[ "$tempo" == *.json ]]; then
  read -r tempo lufs pmax pdb < <(python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("atempo",1.2), d.get("vo_lufs",-18), d.get("pause_max") or "off", d.get("pause_db",-35))' "$tempo")
fi
pre=""
if [[ -n "$pmax" && "$pmax" != "off" ]]; then
  # pauses (< pause_db) longer than pause_max shrink to ~0.12 s; head silence goes too. Words stay as recorded.
  pre="silenceremove=start_periods=1:start_threshold=${pdb}dB:start_silence=0.05:stop_periods=-1:stop_threshold=${pdb}dB:stop_duration=${pmax}:stop_silence=0.12,"
fi
stats=$(ffmpeg -hide_banner -nostats -i "$in" -af "${pre}atempo=${tempo},loudnorm=I=${lufs}:TP=-2:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
filt=$(python3 -c '
import json,sys
s=json.loads(sys.argv[1]); t,l=sys.argv[2],sys.argv[3]
g=lambda k: s[k]
print(sys.argv[4]+"atempo=%s,loudnorm=I=%s:TP=-2:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true"
      % (t, l, g("input_i"), g("input_tp"), g("input_lra"), g("input_thresh"), g("target_offset")))
' "$stats" "$tempo" "$lufs" "$pre")
tmp="${out%.*}.tmp.${out##*.}"
ffmpeg -v error -y -i "$in" -af "$filt" -ar 44100 "$tmp" && mv "$tmp" "$out"
ffmpeg -hide_banner -nostats -i "$out" -af ebur128=peak=true -f null - 2>&1 | python3 -c '
import re,sys
o=sys.stdin.read(); i=re.findall(r"I:\s+([-\d.]+) LUFS",o)[-1]; p=re.findall(r"Peak:\s+([-\d.]+) dBFS",o)[-1]
print(f"'"$out"': {i} LUFS integrated, true peak {p} dBFS (target '"$lufs"' LUFS, atempo '"$tempo"', pause cap '"${pmax:-off}"')")'
