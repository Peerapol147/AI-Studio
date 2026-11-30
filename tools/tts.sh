#!/usr/bin/env bash
# พากย์เสียงด้วย ElevenLabs. key ถูกแนบโดย proxy ของ environment (ไม่เก็บใน repo)
# ใช้: tools/tts.sh <voice_id> <text-file> <out.mp3> [model]
# ภาษาไทยต้องใช้ eleven_v3 หรือใหม่กว่า (eleven_multilingual_v2 ไม่รองรับไทย)
# env (dev v3.8, ไม่ตั้ง = ค่าของเสียง): TTS_STABILITY (eleven_v3 รับ 0.0 Creative / 0.5 Natural / 1.0 Robust),
#   TTS_SPEED (0.7-1.2, โมเดลที่รองรับ), TTS_SEED (เทคซ้ำได้) — ช่อง knowledge ใช้ค่าจาก looks.json channel_lock
set -euo pipefail
voice="$1"; text_file="$2"; out="$3"; model="${4:-eleven_v3}"
body=$(python3 -c '
import json,os,sys
b={"text":open(sys.argv[1],encoding="utf-8").read(),"model_id":sys.argv[2]}
vs={k:float(os.environ[e]) for k,e in (("stability","TTS_STABILITY"),("speed","TTS_SPEED")) if os.environ.get(e)}
if vs: b["voice_settings"]=vs
if os.environ.get("TTS_SEED"): b["seed"]=int(os.environ["TTS_SEED"])
print(json.dumps(b))' "$text_file" "$model")
# ผ่าน get.sh: หมดเวลา 180 วิ, 403/429/5xx = exit 75, ล้มแล้วไม่เขียนทับ out เดิม
GET_MAX_TIME="${GET_MAX_TIME:-180}" bash "$(dirname "$0")/get.sh" \
  "${ELEVENLABS_BASE:-https://api.elevenlabs.io}/v1/text-to-speech/$voice?output_format=mp3_44100_128" "$out" \
  -X POST -H "xi-api-key: ${ELEVENLABS_API_KEY:-proxy-injected}" -H 'Content-Type: application/json' --data-binary "$body"
echo "$out"
