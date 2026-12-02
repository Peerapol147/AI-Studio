"""เวลาคำจริงของเสียงพูดที่ใช้ในคลิป (faster-whisper large-v3) → render/a/<ชื่อ>.words.json

python -X utf8 whisper_words.py C:/.../render/a/voice_v2.wav
ใช้เป็นตัวอ้างอิงตั้งเวลาซับ (subsync.py --words) แทน transcript.json เดิม (ASR อีกตัว เวลาช้ากว่าบางคิว ~0.3 วิ)
"""
import json, os, subprocess, sys

src = sys.argv[1]
wav = src[:-4] + ".16k.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "16000", wav], check=True)
from faster_whisper import WhisperModel

try:
    if os.environ.get("WHISPER_CPU"):
        raise RuntimeError("cpu")
    md = WhisperModel("large-v3", device="cuda", compute_type="float16")
    segs = list(md.transcribe(wav, language="th", word_timestamps=True, vad_filter=False, beam_size=5)[0])
except Exception:
    md = None
    import gc
    gc.collect()
    md = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=8)
    segs = list(md.transcribe(wav, language="th", word_timestamps=True, vad_filter=False, beam_size=1, temperature=0.0)[0])
out = [{"s": round(w.start, 3), "e": round(w.end, 3), "w": w.word} for sg in segs for w in (sg.words or [])]
json.dump(out, open(src[:-4] + ".words.json", "w", encoding="utf-8"), ensure_ascii=False)
print(len(out), "คำ →", src[:-4] + ".words.json")
