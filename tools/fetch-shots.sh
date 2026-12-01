#!/usr/bin/env bash
# โหลดภาพข่าว/สารคดีจาก YouTube ตามตารางช็อต (คลิปยาวเท่านั้น: style-long.md ข้อ 5b ผู้ใช้รับความเสี่ยงเอง)
# **รันบนเครื่องผู้ใช้** (IP บ้าน) — เครื่องคลาวด์โดน YouTube บล็อก ห้ามพยายามเลี่ยงด้วย cookies/proxy
#
# ใช้: bash tools/fetch-shots.sh <shots.tsv> [out-dir=./footage-news] [--dry-run] [--max-height=1080]
#        [--no-audio] [--keep-cache]
#
# shots.tsv: แท็บคั่น, บรรทัดขึ้นต้น # = คอมเมนต์ (ไฟล์ CRLF จาก Excel/Sheets ใช้ได้)
#   <รหัสช็อต>  <ลิงก์ YouTube>  <เริ่ม>  <จบ>  [หมายเหตุ/ฉากในบท]
#   เวลา: วินาที (83 / 83.5) หรือ MM:SS (1:23 / 1:23.5) หรือ HH:MM:SS
#   ตัวอย่าง: S07<TAB>https://youtu.be/xxxx<TAB>1:20<TAB>1:28<TAB>โอริงรั่ว
#
# ผลลัพธ์ใน out-dir:  <รหัสช็อต>.mp4 (H.264 + AAC, ตัดตรงเฟรม)  และ SOURCES.tsv (รหัส, ลิงก์, ช่วง, ชื่อคลิป, ช่อง, วันที่อัปโหลด)
#   SOURCES.tsv ใช้ไปเติม assets/CREDITS.md หัวข้อ "ภาพข่าว/สารคดี (ผู้ใช้รับความเสี่ยง)" (ข้อ 5b ข้อ 6)
# รันซ้ำได้: ช็อตที่มีไฟล์แล้วข้าม; ช็อตที่ล้มจดลง FAILED.txt แล้วทำช็อตถัดไปต่อ
# ไม่มีการอัปโหลด/แชร์ใดๆ ในสคริปต์นี้ — ผู้ใช้เอาโฟลเดอร์ขึ้น Google Drive เอง
# เสียงเดิมของคลิปถูกเก็บไว้ในไฟล์ (editor ต้องตัดทิ้งตอนตัดต่อ ข้อ 5b ข้อ 3) หรือใส่ --no-audio
#
# วิธีดึง (ทดสอบบน Windows/Git Bash 2026-11-29, yt-dlp 2026.11.23, ffmpeg 8.1):
#   1) HLS (หลัก): yt-dlp แปลงลิงก์ครั้งเดียวต่อคลิปต้นทาง แล้ว ffmpeg seek ดึงเฉพาะช่วง
#      ~2 วิต่อช็อต ไม่ว่าต้นทางยาวแค่ไหน (สารคดี 2 ชม. ก็ไม่ต้องโหลดทั้งไฟล์)
#   2) สำรอง: ถ้าไม่มี HLS/ดึงล้ม → โหลดต้นทางทั้งไฟล์ลง out-dir/.cache แล้วตัดในเครื่อง (ช้า/กินที่)
#   ไม่ใช้ --download-sections ของ yt-dlp: บน format https (DASH) ffmpeg โดนจำกัดความเร็ว ช็อต 5 วิใช้ ~11 นาที
set -uo pipefail

tsv="${1:?ใช้: bash tools/fetch-shots.sh <shots.tsv> [out-dir] [--dry-run] [--max-height=1080] [--no-audio] [--keep-cache]}"; shift
out="./footage-news"; dry=0; maxh=1080; audio=1; keep=0
for a in "$@"; do
  case "$a" in
    --dry-run) dry=1 ;;
    --max-height=*) maxh="${a#*=}" ;;
    --no-audio) audio=0 ;;
    --keep-cache) keep=1 ;;
    --*) echo "ไม่รู้จักตัวเลือก $a" >&2; exit 2 ;;
    *) out="$a" ;;
  esac
done
[ -f "$tsv" ] || { echo "ไม่พบไฟล์ $tsv" >&2; exit 2; }

if [ "$dry" = 0 ]; then
  for c in yt-dlp ffmpeg; do
    command -v "$c" >/dev/null 2>&1 || { echo "ไม่มี $c — ติดตั้งก่อน (yt-dlp: อัปเดตเป็นรุ่นล่าสุดเสมอ เช่น 'yt-dlp -U' / 'winget upgrade yt-dlp.yt-dlp' / 'pip install -U yt-dlp'; ffmpeg: brew/apt/winget)" >&2; exit 3; }
  done
fi
mkdir -p "$out"
src="$out/SOURCES.tsv"; fail="$out/FAILED.txt"; cache="$out/.cache"
# Windows ไม่แยกตัวพิมพ์: ตาราง input ชื่อ sources.tsv/failed.txt ในโฟลเดอร์เดียวกับ out จะโดนเขียนทับ/ต่อท้าย (เจอจริง 2026-12-01)
case "$(cd "$(dirname "$tsv")" && pwd)/$(basename "$tsv" | tr 'A-Z' 'a-z')" in
  "$(cd "$out" && pwd)/sources.tsv"|"$(cd "$out" && pwd)/failed.txt") echo "ตั้งชื่อตาราง input อื่น (ชนกับ SOURCES.tsv/FAILED.txt ใน $out)" >&2; exit 2 ;;
esac
[ -f "$src" ] || printf 'id\turl\tstart\tend\ttitle\tchannel\tupload_date\tnote\n' > "$src"
: > "$fail"

# เวลา -> วินาที (รับ 83 | 83.5 | 1:23 | 0:01:23.5)
to_sec() { awk -F: '{s=0; for(i=1;i<=NF;i++) s=s*60+$i; printf "%.3f\n", s}' <<<"$1"; }
to_hms() { awk '{s=$1; printf "%02d:%02d:%06.3f", int(s/3600), int(s%3600/60), s-int(s/60)*60}' <<<"$1"; }
calc()   { awk "BEGIN{print ($1)}"; }

# ข้อมูลต่อคลิปต้นทาง (แปลงครั้งเดียวต่อรอบ; ลิงก์ HLS หมดอายุ ~6 ชม. จึงแปลงใหม่ถ้าเก่ากว่า 2 ชม.)
declare -A M_META M_V M_A M_T
errf=$(mktemp 2>/dev/null || echo "$out/.yterr"); trap 'rm -f "$errf"' EXIT
# yt-dlp แบบลองซ้ำ (สูงสุด 3 ครั้ง ห่าง 3 วิ) — TikTok ตอบ 403 แบบสุ่ม ~1 ใน 6 ครั้ง (ทดสอบ 2026-11-29)
# ไม่ลองซ้ำถ้า format ที่ขอไม่มีจริง (เช่นเว็บที่ไม่มี HLS)
ytr() {
  local i out_
  for i in 1 2 3; do
    out_=$(yt-dlp "$@" 2>"$errf") && { printf '%s\n' "$out_"; return 0; }
    grep -qiE "Requested format is not available|logged-in|log in|IP address is blocked|Private video|Video unavailable|not available in your country" "$errf" && return 1
    [ "$i" -lt 3 ] && sleep 3
  done
  return 1
}
resolve() {  # $1=url  -> ตั้งค่า M_META/M_V/M_A ; คืน 1 ถ้าไม่มี HLS
  local u="$1" lines=() f
  if [ -n "${M_T[$u]:-}" ] && [ $(( $(date +%s) - M_T[$u] )) -lt 7200 ]; then [ -n "${M_V[$u]}" ]; return; fi
  if [ "$audio" = 1 ]; then
    f="bv*[protocol^=m3u8][vcodec^=avc1]+ba[protocol^=m3u8]/bv*[protocol^=m3u8]+ba[protocol^=m3u8]/b[protocol^=m3u8]"
  else
    f="bv*[protocol^=m3u8][vcodec^=avc1]/bv*[protocol^=m3u8]/b[protocol^=m3u8]"
  fi
  # -S res:N = เลือกด้านสั้น ≤N (ไม่ใช้ height<=N เพราะตัดคลิปแนวตั้ง 720x1280/1080x1920 ทิ้ง)
  mapfile -t lines < <(ytr --no-playlist --no-warnings -f "$f" -S "res:${maxh}" \
      --print '%(id)s	%(title)s	%(channel)s	%(upload_date)s' --print urls "$u")
  if [ "${#lines[@]}" -eq 0 ]; then  # ไม่มี HLS: เอาแค่ข้อมูลคลิปไว้ทำ SOURCES
    mapfile -t lines < <(ytr --no-playlist --no-warnings --skip-download \
        --print '%(id)s	%(title)s	%(channel)s	%(upload_date)s' "$u")
    M_META[$u]="${lines[0]:-}"; M_V[$u]=""; M_A[$u]=""; M_T[$u]=$(date +%s); return 1
  fi
  M_META[$u]="${lines[0]}"; M_V[$u]="${lines[1]:-}"; M_A[$u]="${lines[2]:-}"; M_T[$u]=$(date +%s)
  [ -n "${M_V[$u]}" ]
}

# ffmpeg ตัดช่วงจาก input (URL หรือไฟล์) — re-encode เพื่อให้ตรงเฟรม
# บั๊กที่เจอ 2026-12-01: -ss ก่อน -i บน HLS กระโดดไป segment ถัดไป (ภาพหาย 2-6 วิแรก, เสียงยังอยู่ ไฟล์ดูยาวครบ)
# แก้: seek ก่อน -i แค่ถึง (start-12 วิ) แล้ว seek ที่เหลือหลัง -i (ตรงเฟรม) + ตรวจว่าภาพเริ่มที่ 0 และยาวครบ ไม่งั้นลองใหม่แบบไม่ seek ก่อน -i
cut_clip() {  # $1=out $2=start $3=dur $4=video-input [$5=audio-input]
  local o="$1" s="$2" d="$3" v="$4" a="${5:-}" pre post try
  for try in 1 2; do
    if [ "$try" = 1 ]; then pre=$(calc "($s>12)?$s-12:0"); else pre=0; fi
    post=$(calc "$s-$pre")
    _cut_once "$o.part" "$pre" "$post" "$d" "$v" "$a" && _cut_ok "$o.part" "$d" && { mv -f "$o.part" "$o"; return 0; }
    echo "  ตรวจไม่ผ่าน (ภาพเริ่มช้า/สั้น) ลองใหม่แบบอ่านตั้งแต่ต้น" >&2
  done
  rm -f "$o.part"; return 1
}
_cut_once() {  # $1=out $2=pre-seek $3=post-seek $4=dur $5=v [$6=a]
  local o="$1" pre="$2" post="$3" d="$4" v="$5" a="${6:-}" net=() in map=(-map 0:v:0)
  case "$v" in http*) net=(-rw_timeout 30000000 -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5) ;; esac
  in=("${net[@]}"); [ "$(calc "$pre>0")" = 1 ] && in+=(-ss "$pre"); in+=(-i "$v")
  if [ "$audio" = 1 ]; then
    if [ -n "$a" ]; then in+=("${net[@]}"); [ "$(calc "$pre>0")" = 1 ] && in+=(-ss "$pre"); in+=(-i "$a"); map+=(-map 1:a:0); else map+=(-map '0:a:0?'); fi
    map+=(-c:a aac -b:a 160k)
  else map+=(-an); fi
  ffmpeg -nostdin -hide_banner -loglevel error -y "${in[@]}" -ss "$post" -t "$d" "${map[@]}" \
    -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart -avoid_negative_ts make_zero -f mp4 "$o"
}
_cut_ok() {  # $1=file $2=dur : ภาพเริ่ม ≤0.15 วิ และยาว ≥ dur-0.25 วิ
  local st du
  IFS=, read -r st du < <(ffprobe -v error -select_streams v:0 -show_entries stream=start_time,duration -of csv=p=0 "$1" | tr -d '\r')
  [ -n "$st" ] && [ "$(calc "$st<=0.15 && ${du:-0}>=$2-0.25")" = 1 ]
}

fallback_full() {  # $1=url $2=out $3=start $4=dur  : โหลดทั้งไฟล์ลง cache แล้วตัด
  local u="$1" vid cached
  [ -n "${M_META[$u]:-}" ] || { unset 'M_T[$u]'; resolve "$u"; }  # ข้อมูลคลิปว่าง: ขอใหม่
  IFS=$'\t' read -r vid _ <<<"${M_META[$u]:-}"; vid="${vid//[^A-Za-z0-9_-]/_}"
  [ -n "$vid" ] || { sed 's/^/  /' "$errf" | tail -1 >&2; return 1; }
  mkdir -p "$cache"; cached="$cache/${vid}_${maxh}.mp4"
  echo "  (สำรอง) โหลดต้นทางทั้งไฟล์ → $cached"
  [ -f "$cached" ] || ytr --no-playlist --no-warnings -q \
       -f "bv*+ba/b" -S "res:${maxh}" \
       --merge-output-format mp4 -o "$cached" "$u" >/dev/null || { sed 's/^/  /' "$errf" | tail -2 >&2; return 1; }
  [ -f "$cached" ] && cut_clip "$2" "$3" "$4" "$cached"
}

ok=0; bad=0; skip=0; secs=0; n=0; t0=$(date +%s)
total=$(tr -d '\r' < "$tsv" | grep -cv '^\s*\(#\|$\)')
while IFS=$'\t' read -r id url st en note || [ -n "${id:-}" ]; do
  case "${id:-}" in ''|'#'*) continue ;; esac
  n=$((n+1)); id="${id//[^A-Za-z0-9_-]/_}"
  if [ -z "${url:-}" ] || [ -z "${st:-}" ] || [ -z "${en:-}" ]; then echo "ข้าม $id: ต้องมี ลิงก์ เริ่ม จบ"; echo "$id: ข้อมูลไม่ครบ" >> "$fail"; bad=$((bad+1)); continue; fi
  s=$(to_sec "$st"); e=$(to_sec "$en"); d=$(calc "$e-$s")
  if [ "$(calc "$d<=0")" = 1 ]; then echo "ข้าม $id: เวลาจบ ($en) ต้องมากกว่าเริ่ม ($st)"; echo "$id: เวลาผิด" >> "$fail"; bad=$((bad+1)); continue; fi
  secs=$(calc "$secs+$d")
  [ "$(calc "$d>15")" = 1 ] && echo "เตือน $id: ช่วงยาว ${d} วิ (ข้อ 5b แนะนำ ≲5-10 วิต่อครั้ง)"
  if [ -f "$out/$id.mp4" ]; then echo "มีแล้ว $id (ข้าม)"; skip=$((skip+1)); continue; fi
  if [ "$dry" = 1 ]; then echo "[dry-run] $id  $url  $(to_hms "$s")-$(to_hms "$e")  (${d} วิ)  ${note:-}"; continue; fi

  echo "[$n/$total] $id  $(to_hms "$s")-$(to_hms "$e")  $url"
  done_=0
  if resolve "$url"; then
    cut_clip "$out/$id.mp4" "$s" "$d" "${M_V[$url]}" "${M_A[$url]}" && done_=1
    if [ "$done_" = 0 ]; then  # ลิงก์อาจหมดอายุ: แปลงใหม่แล้วลองอีกครั้ง
      unset 'M_T[$url]'; resolve "$url" && cut_clip "$out/$id.mp4" "$s" "$d" "${M_V[$url]}" "${M_A[$url]}" && done_=1
    fi
  fi
  if [ "$done_" = 0 ]; then  # สำรอง + ลองซ้ำ 1 ครั้ง (TikTok ฯลฯ ตอบ 403 เป็นพักๆ)
    fallback_full "$url" "$out/$id.mp4" "$s" "$d" || { sleep 3; fallback_full "$url" "$out/$id.mp4" "$s" "$d"; } && done_=1
  fi

  if [ "$done_" = 1 ] && [ -f "$out/$id.mp4" ]; then
    IFS=$'\t' read -r _ title chan date <<<"${M_META[$url]:-}"
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$id" "$url" "$st" "$en" "${title:-?}" "${chan:-?}" "${date:-?}" "${note:-}" >> "$src"
    ok=$((ok+1))
  else
    echo "ล้ม $id — ดู FAILED.txt (อัปเดต yt-dlp แล้วลองใหม่; คลิปอาจถูกบล็อกประเทศ/ลบ/จำกัดอายุ)" >&2
    echo "$id: $url" >> "$fail"; bad=$((bad+1)); rm -f "$out/$id.mp4.part"
  fi
done < <(tr -d '\r' < "$tsv")

if [ -d "$cache" ] && [ "$dry" = 0 ]; then
  if [ "$keep" = 1 ]; then echo "cache ต้นทาง: $(du -sh "$cache" | cut -f1) ใน $cache"
  else rm -rf "${cache:?}"; echo "ลบ cache ต้นทางแล้ว (ใส่ --keep-cache ถ้าจะเก็บไว้)"; fi
fi
echo "---- สรุป: โหลดได้ $ok | มีแล้ว $skip | ล้ม $bad | รวมความยาวที่ขอ ${secs} วิ | ใช้เวลา $(( $(date +%s) - t0 )) วิ → $out"
[ "$bad" -gt 0 ] && echo "ช็อตที่ล้มอยู่ใน $fail (ส่งให้ทีมเพื่อหาแหล่งใหม่)"
[ "$dry" = 1 ] && echo "(dry-run: ยังไม่ได้โหลดอะไร)"
exit 0
