#!/usr/bin/env bash
# โหลดภาพข่าว/สารคดีจาก YouTube ตามตารางช็อต (คลิปยาวเท่านั้น: style-long.md ข้อ 5b ผู้ใช้รับความเสี่ยงเอง)
# **รันบนเครื่องผู้ใช้** (IP บ้าน) — เครื่องคลาวด์โดน YouTube บล็อก ห้ามพยายามเลี่ยงด้วย cookies/proxy
#
# ใช้: bash tools/fetch-shots.sh <shots.tsv> [out-dir=./footage-news] [--dry-run] [--max-height=1080]
#
# shots.tsv: แท็บคั่น, บรรทัดขึ้นต้น # = คอมเมนต์
#   <รหัสช็อต>  <ลิงก์ YouTube>  <เริ่ม>  <จบ>  [หมายเหตุ/ฉากในบท]
#   เวลา: วินาที (83) หรือ MM:SS (1:23) หรือ HH:MM:SS  ตัวอย่าง: S07<TAB>https://youtu.be/xxxx<TAB>1:20<TAB>1:28<TAB>โอริงรั่ว
#
# ผลลัพธ์ใน out-dir:  <รหัสช็อต>.mp4 (ช่วงที่ตัด)  และ SOURCES.tsv (รหัส, ลิงก์, ช่วง, ชื่อคลิป, ช่อง, วันที่อัปโหลด)
#   SOURCES.tsv ใช้ไปเติม assets/CREDITS.md หัวข้อ "ภาพข่าว/สารคดี (ผู้ใช้รับความเสี่ยง)" (ข้อ 5b ข้อ 6)
# รันซ้ำได้: ช็อตที่มีไฟล์แล้วข้าม; ช็อตที่ล้มจดลง FAILED.txt แล้วทำช็อตถัดไปต่อ
# ไม่มีการอัปโหลด/แชร์ใดๆ ในสคริปต์นี้ — ผู้ใช้เอาโฟลเดอร์ขึ้น Google Drive เอง
# เสียงเดิมของคลิปถูกเก็บไว้ในไฟล์ (editor ต้องตัดทิ้งตอนตัดต่อ ข้อ 5b ข้อ 3)
set -uo pipefail

tsv="${1:?ใช้: bash tools/fetch-shots.sh <shots.tsv> [out-dir] [--dry-run] [--max-height=1080]}"; shift
out="./footage-news"; dry=0; maxh=1080
for a in "$@"; do
  case "$a" in
    --dry-run) dry=1 ;;
    --max-height=*) maxh="${a#*=}" ;;
    *) out="$a" ;;
  esac
done
[ -f "$tsv" ] || { echo "ไม่พบไฟล์ $tsv" >&2; exit 2; }

if [ "$dry" = 0 ]; then
  for c in yt-dlp ffmpeg; do
    command -v "$c" >/dev/null 2>&1 || { echo "ไม่มี $c — ติดตั้งก่อน (yt-dlp: อัปเดตเป็นรุ่นล่าสุดเสมอ เช่น 'yt-dlp -U' หรือ 'pip install -U yt-dlp'; ffmpeg: brew/apt/winget)" >&2; exit 3; }
  done
fi
mkdir -p "$out"
src="$out/SOURCES.tsv"; fail="$out/FAILED.txt"
[ -f "$src" ] || printf 'id\turl\tstart\tend\ttitle\tchannel\tupload_date\tnote\n' > "$src"
: > "$fail"

# เวลา -> วินาที (รับ 83 | 1:23 | 0:01:23)
to_sec() { awk -F: '{s=0; for(i=1;i<=NF;i++) s=s*60+$i; print s}' <<<"$1"; }
# เวลา -> HH:MM:SS สำหรับ yt-dlp --download-sections
to_hms() { local s; s=$(to_sec "$1"); printf '%02d:%02d:%02d' $((s/3600)) $((s%3600/60)) $((s%60)); }

ok=0; bad=0; skip=0; secs=0
while IFS=$'\t' read -r id url st en note || [ -n "${id:-}" ]; do
  case "${id:-}" in ''|'#'*) continue ;; esac
  id="${id//[^A-Za-z0-9_-]/_}"
  if [ -z "${url:-}" ] || [ -z "${st:-}" ] || [ -z "${en:-}" ]; then echo "ข้าม $id: ต้องมี ลิงก์ เริ่ม จบ"; echo "$id: ข้อมูลไม่ครบ" >> "$fail"; bad=$((bad+1)); continue; fi
  s=$(to_sec "$st"); e=$(to_sec "$en")
  if [ "$e" -le "$s" ]; then echo "ข้าม $id: เวลาจบ ($en) ต้องมากกว่าเริ่ม ($st)"; echo "$id: เวลาผิด" >> "$fail"; bad=$((bad+1)); continue; fi
  d=$((e-s)); secs=$((secs+d))
  if [ "$d" -gt 15 ]; then echo "เตือน $id: ช่วงยาว ${d} วิ (ข้อ 5b แนะนำ ≲5-10 วิต่อครั้ง)"; fi
  if [ -f "$out/$id.mp4" ]; then echo "มีแล้ว $id (ข้าม)"; skip=$((skip+1)); continue; fi
  if [ "$dry" = 1 ]; then echo "[dry-run] $id  $url  $(to_hms "$st")-$(to_hms "$en")  (${d} วิ)  $note"; continue; fi

  echo "โหลด $id  $(to_hms "$st")-$(to_hms "$en")  $url"
  meta=$(yt-dlp --no-playlist --skip-download --print '%(title)s|%(channel)s|%(upload_date)s' "$url" 2>/dev/null | head -1)
  if yt-dlp --no-playlist --no-warnings -q --progress \
       --download-sections "*$(to_hms "$st")-$(to_hms "$en")" --force-keyframes-at-cuts \
       -f "bv*[height<=${maxh}]+ba/b[height<=${maxh}]/b" --merge-output-format mp4 \
       -o "$out/$id.%(ext)s" "$url" && [ -f "$out/$id.mp4" ]; then
    IFS='|' read -r title chan date <<<"${meta:-||}"
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$id" "$url" "$st" "$en" "${title:-?}" "${chan:-?}" "${date:-?}" "${note:-}" >> "$src"
    ok=$((ok+1))
  else
    echo "ล้ม $id — ดู FAILED.txt (อัปเดต yt-dlp แล้วลองใหม่; คลิปอาจถูกบล็อกประเทศ/ลบแล้ว)" >&2
    echo "$id: $url" >> "$fail"; bad=$((bad+1))
  fi
done < "$tsv"

echo "---- สรุป: โหลดได้ $ok | มีแล้ว $skip | ล้ม $bad | รวมความยาวที่ขอ ${secs} วิ → $out"
[ "$bad" -gt 0 ] && echo "ช็อตที่ล้มอยู่ใน $fail (ส่งให้ทีมเพื่อหาแหล่งใหม่)"
[ "$dry" = 1 ] && echo "(dry-run: ยังไม่ได้โหลดอะไร)"
exit 0
