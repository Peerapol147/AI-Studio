#!/usr/bin/env bash
# เรนเดอร์กราฟิกทั้งหมดลง out/ (รันในโฟลเดอร์นี้: bash render-all.sh)
set -e
cd "$(dirname "$0")"
mkdir -p out
npx --yes hyperframes@0.10.4 render -c g/g-2012.html --format webm -q delivery -o out/g-2012.webm
npx --yes hyperframes@0.10.4 render -c g/g-37y-gap50y-to.html --format webm -q delivery -o out/g-37y-gap50y-to.webm
npx --yes hyperframes@0.10.4 render -c g/g-37y.html --format webm -q delivery -o out/g-37y.webm
npx --yes hyperframes@0.10.4 render -c g/g-5000.html --format webm -q delivery -o out/g-5000.webm
npx --yes hyperframes@0.10.4 render -c g/g-ccd.html --format webm -q delivery -o out/g-ccd.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch01.html --format webm -q delivery -o out/g-ch01.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch02.html --format webm -q delivery -o out/g-ch02.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch03.html --format webm -q delivery -o out/g-ch03.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch04.html --format webm -q delivery -o out/g-ch04.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch05.html --format webm -q delivery -o out/g-ch05.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch06.html --format webm -q delivery -o out/g-ch06.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch07.html --format webm -q delivery -o out/g-ch07.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch08.html --format webm -q delivery -o out/g-ch08.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch09.html --format webm -q delivery -o out/g-ch09.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch10.html --format webm -q delivery -o out/g-ch10.webm
npx --yes hyperframes@0.10.4 render -c g/g-ch11.html --format webm -q delivery -o out/g-ch11.webm
npx --yes hyperframes@0.10.4 render -c g/g-chapter11.html --format webm -q delivery -o out/g-chapter11.webm
npx --yes hyperframes@0.10.4 render -c g/g-collagen-step1.html --format webm -q delivery -o out/g-collagen-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-collagen-step2.html --format webm -q delivery -o out/g-collagen-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-collagen-step3.html --format webm -q delivery -o out/g-collagen-step3.webm
npx --yes hyperframes@0.10.4 render -c g/g-crt-modeblur.html --format webm -q delivery -o out/g-crt-modeblur.webm
npx --yes hyperframes@0.10.4 render -c g/g-crt-modewire.html --format webm -q delivery -o out/g-crt-modewire.webm
npx --yes hyperframes@0.10.4 render -c g/g-crt.html --format webm -q delivery -o out/g-crt.webm
npx --yes hyperframes@0.10.4 render -c g/g-debate-step1.html --format webm -q delivery -o out/g-debate-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-debate-step2.html --format webm -q delivery -o out/g-debate-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-debate-step3.html --format webm -q delivery -o out/g-debate-step3.webm
npx --yes hyperframes@0.10.4 render -c g/g-debt.html --format webm -q delivery -o out/g-debt.webm
npx --yes hyperframes@0.10.4 render -c g/g-diptych.html --format webm -q delivery -o out/g-diptych.webm
npx --yes hyperframes@0.10.4 render -c g/g-drawer-modeend.html --format webm -q delivery -o out/g-drawer-modeend.webm
npx --yes hyperframes@0.10.4 render -c g/g-drawer.html --format webm -q delivery -o out/g-drawer.webm
npx --yes hyperframes@0.10.4 render -c g/g-ecosys.html --format webm -q delivery -o out/g-ecosys.webm
npx --yes hyperframes@0.10.4 render -c g/g-endq.html --format webm -q delivery -o out/g-endq.webm
npx --yes hyperframes@0.10.4 render -c g/g-filmpeak.html --format webm -q delivery -o out/g-filmpeak.webm
npx --yes hyperframes@0.10.4 render -c g/g-fuji-tl-step1.html --format webm -q delivery -o out/g-fuji-tl-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-fuji-tl-step2.html --format webm -q delivery -o out/g-fuji-tl-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-fuji-vs-step1.html --format webm -q delivery -o out/g-fuji-vs-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-fuji-vs-step2.html --format webm -q delivery -o out/g-fuji-vs-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-fuji-vs-step3.html --format webm -q delivery -o out/g-fuji-vs-step3.webm
npx --yes hyperframes@0.10.4 render -c g/g-hook.html --format webm -q delivery -o out/g-hook.webm
npx --yes hyperframes@0.10.4 render -c g/g-insta.html --format webm -q delivery -o out/g-insta.webm
npx --yes hyperframes@0.10.4 render -c g/g-key1.html --format webm -q delivery -o out/g-key1.webm
npx --yes hyperframes@0.10.4 render -c g/g-key2.html --format webm -q delivery -o out/g-key2.webm
npx --yes hyperframes@0.10.4 render -c g/g-key3.html --format webm -q delivery -o out/g-key3.webm
npx --yes hyperframes@0.10.4 render -c g/g-kodakword.html --format webm -q delivery -o out/g-kodakword.webm
npx --yes hyperframes@0.10.4 render -c g/g-loop1888.html --format webm -q delivery -o out/g-loop1888.webm
npx --yes hyperframes@0.10.4 render -c g/g-map-roc.html --format webm -q delivery -o out/g-map-roc.webm
npx --yes hyperframes@0.10.4 render -c g/g-map-us.html --format webm -q delivery -o out/g-map-us.webm
npx --yes hyperframes@0.10.4 render -c g/g-money-step1.html --format webm -q delivery -o out/g-money-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-money-step2.html --format webm -q delivery -o out/g-money-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-money-step3.html --format webm -q delivery -o out/g-money-step3.webm
npx --yes hyperframes@0.10.4 render -c g/g-money-step4.html --format webm -q delivery -o out/g-money-step4.webm
npx --yes hyperframes@0.10.4 render -c g/g-nofilm.html --format webm -q delivery -o out/g-nofilm.webm
npx --yes hyperframes@0.10.4 render -c g/g-ofoto.html --format webm -q delivery -o out/g-ofoto.webm
npx --yes hyperframes@0.10.4 render -c g/g-olympic-step1.html --format webm -q delivery -o out/g-olympic-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-olympic-step2.html --format webm -q delivery -o out/g-olympic-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-patent.html --format webm -q delivery -o out/g-patent.webm
npx --yes hyperframes@0.10.4 render -c g/g-pixel-step1.html --format webm -q delivery -o out/g-pixel-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-pixel-step2.html --format webm -q delivery -o out/g-pixel-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-pixel-step3.html --format webm -q delivery -o out/g-pixel-step3.webm
npx --yes hyperframes@0.10.4 render -c g/g-price.html --format webm -q delivery -o out/g-price.webm
npx --yes hyperframes@0.10.4 render -c g/g-quote-sasson.html --format webm -q delivery -o out/g-quote-sasson.webm
npx --yes hyperframes@0.10.4 render -c g/g-razor-step1.html --format webm -q delivery -o out/g-razor-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-razor-step2.html --format webm -q delivery -o out/g-razor-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-razor-step3.html --format webm -q delivery -o out/g-razor-step3.webm
npx --yes hyperframes@0.10.4 render -c g/g-razor-step4.html --format webm -q delivery -o out/g-razor-step4.webm
npx --yes hyperframes@0.10.4 render -c g/g-report-step1.html --format webm -q delivery -o out/g-report-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-report-step2.html --format webm -q delivery -o out/g-report-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-report-step3.html --format webm -q delivery -o out/g-report-step3.webm
npx --yes hyperframes@0.10.4 render -c g/g-report-step4.html --format webm -q delivery -o out/g-report-step4.webm
npx --yes hyperframes@0.10.4 render -c g/g-sale-step1.html --format webm -q delivery -o out/g-sale-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-sale-step2.html --format webm -q delivery -o out/g-sale-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-sale-step3.html --format webm -q delivery -o out/g-sale-step3.webm
npx --yes hyperframes@0.10.4 render -c g/g-sale-step4.html --format webm -q delivery -o out/g-sale-step4.webm
npx --yes hyperframes@0.10.4 render -c g/g-share-year2004.html --format webm -q delivery -o out/g-share-year2004.webm
npx --yes hyperframes@0.10.4 render -c g/g-share-year2005.html --format webm -q delivery -o out/g-share-year2005.webm
npx --yes hyperframes@0.10.4 render -c g/g-share-yearfade.html --format webm -q delivery -o out/g-share-yearfade.webm
npx --yes hyperframes@0.10.4 render -c g/g-slogan.html --format webm -q delivery -o out/g-slogan.webm
npx --yes hyperframes@0.10.4 render -c g/g-spec-step1.html --format webm -q delivery -o out/g-spec-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-squeeze.html --format webm -q delivery -o out/g-squeeze.webm
npx --yes hyperframes@0.10.4 render -c g/g-summary-step1.html --format webm -q delivery -o out/g-summary-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-summary-step2.html --format webm -q delivery -o out/g-summary-step2.webm
npx --yes hyperframes@0.10.4 render -c g/g-summary-step3.html --format webm -q delivery -o out/g-summary-step3.webm
npx --yes hyperframes@0.10.4 render -c g/g-timeline-focus19002012.html --format webm -q delivery -o out/g-timeline-focus19002012.webm
npx --yes hyperframes@0.10.4 render -c g/g-timeline-focus1981.html --format webm -q delivery -o out/g-timeline-focus1981.webm
npx --yes hyperframes@0.10.4 render -c g/g-timeline-focus2000.html --format webm -q delivery -o out/g-timeline-focus2000.webm
npx --yes hyperframes@0.10.4 render -c g/g-timer23.html --format webm -q delivery -o out/g-timer23.webm
npx --yes hyperframes@0.10.4 render -c g/g-title.html --format webm -q delivery -o out/g-title.webm
npx --yes hyperframes@0.10.4 render -c g/g-vs2012-step1.html --format webm -q delivery -o out/g-vs2012-step1.webm
npx --yes hyperframes@0.10.4 render -c g/g-vs2012-step2.html --format webm -q delivery -o out/g-vs2012-step2.webm
# ป้าย (พื้นโปร่งใส ProRes 4444): 1 ไฟล์ต่อแถวใน labels.batch.json
npx --yes hyperframes@0.10.4 render -c label.html --format webm -q delivery --batch labels.batch.json -o out/label.webm
# ซับทั้งคลิป (พื้นโปร่งใส) — หรือเบิร์น ../subs.srt ด้วย ffmpeg แทน
# npx --yes hyperframes@0.10.4 render -c subtitles.html --format mov -o out/subtitles.mov
