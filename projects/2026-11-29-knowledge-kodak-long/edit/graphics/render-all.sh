#!/usr/bin/env bash
# เรนเดอร์กราฟิกทั้งหมดลง out/ (รันในโฟลเดอร์นี้: bash render-all.sh)
set -e
cd "$(dirname "$0")"
mkdir -p out
npx --yes hyperframes@0.10.4 render -c g-2012.html -o out/g-2012.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-37y-gap50y-to.html -o out/g-37y-gap50y-to.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-37y.html -o out/g-37y.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-5000.html -o out/g-5000.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ccd.html -o out/g-ccd.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch01.html -o out/g-ch01.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch02.html -o out/g-ch02.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch03.html -o out/g-ch03.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch04.html -o out/g-ch04.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch05.html -o out/g-ch05.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch06.html -o out/g-ch06.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch07.html -o out/g-ch07.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch08.html -o out/g-ch08.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch09.html -o out/g-ch09.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch10.html -o out/g-ch10.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ch11.html -o out/g-ch11.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-chapter11.html -o out/g-chapter11.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-collagen-step1.html -o out/g-collagen-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-collagen-step2.html -o out/g-collagen-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-collagen-step3.html -o out/g-collagen-step3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-crt-modeblur.html -o out/g-crt-modeblur.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-crt-modewire.html -o out/g-crt-modewire.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-crt.html -o out/g-crt.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-debate-step1.html -o out/g-debate-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-debate-step2.html -o out/g-debate-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-debate-step3.html -o out/g-debate-step3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-debt.html -o out/g-debt.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-diptych.html -o out/g-diptych.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-drawer-modeend.html -o out/g-drawer-modeend.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-drawer.html -o out/g-drawer.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ecosys.html -o out/g-ecosys.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-endq.html -o out/g-endq.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-filmpeak.html -o out/g-filmpeak.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-fuji-tl-step1.html -o out/g-fuji-tl-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-fuji-tl-step2.html -o out/g-fuji-tl-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-fuji-vs-step1.html -o out/g-fuji-vs-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-fuji-vs-step2.html -o out/g-fuji-vs-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-fuji-vs-step3.html -o out/g-fuji-vs-step3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-hook.html -o out/g-hook.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-insta.html -o out/g-insta.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-key1.html -o out/g-key1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-key2.html -o out/g-key2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-key3.html -o out/g-key3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-kodakword.html -o out/g-kodakword.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-loop1888.html -o out/g-loop1888.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-map-roc.html -o out/g-map-roc.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-map-us.html -o out/g-map-us.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-money-step1.html -o out/g-money-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-money-step2.html -o out/g-money-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-money-step3.html -o out/g-money-step3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-money-step4.html -o out/g-money-step4.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-nofilm.html -o out/g-nofilm.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-ofoto.html -o out/g-ofoto.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-olympic-step1.html -o out/g-olympic-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-olympic-step2.html -o out/g-olympic-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-patent.html -o out/g-patent.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-pixel-step1.html -o out/g-pixel-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-pixel-step2.html -o out/g-pixel-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-pixel-step3.html -o out/g-pixel-step3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-price.html -o out/g-price.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-quote-sasson.html -o out/g-quote-sasson.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-razor-step1.html -o out/g-razor-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-razor-step2.html -o out/g-razor-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-razor-step3.html -o out/g-razor-step3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-razor-step4.html -o out/g-razor-step4.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-report-step1.html -o out/g-report-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-report-step2.html -o out/g-report-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-report-step3.html -o out/g-report-step3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-report-step4.html -o out/g-report-step4.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-sale-step1.html -o out/g-sale-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-sale-step2.html -o out/g-sale-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-sale-step3.html -o out/g-sale-step3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-sale-step4.html -o out/g-sale-step4.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-share-year2004.html -o out/g-share-year2004.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-share-year2005.html -o out/g-share-year2005.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-share-yearfade.html -o out/g-share-yearfade.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-slogan.html -o out/g-slogan.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-spec-step1.html -o out/g-spec-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-squeeze.html -o out/g-squeeze.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-summary-step1.html -o out/g-summary-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-summary-step2.html -o out/g-summary-step2.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-summary-step3.html -o out/g-summary-step3.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-timeline-focus19002012.html -o out/g-timeline-focus19002012.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-timeline-focus1981.html -o out/g-timeline-focus1981.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-timeline-focus2000.html -o out/g-timeline-focus2000.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-timer23.html -o out/g-timer23.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-title.html -o out/g-title.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-vs2012-step1.html -o out/g-vs2012-step1.mp4 -q delivery
npx --yes hyperframes@0.10.4 render -c g-vs2012-step2.html -o out/g-vs2012-step2.mp4 -q delivery
# ป้าย (พื้นโปร่งใส ProRes 4444): 1 ไฟล์ต่อแถวใน labels.batch.json
npx --yes hyperframes@0.10.4 render -c label.html --format mov --batch labels.batch.json -o out/label.mov
# ซับทั้งคลิป (พื้นโปร่งใส) — หรือเบิร์น ../subs.srt ด้วย ffmpeg แทน
# npx --yes hyperframes@0.10.4 render -c subtitles.html --format mov -o out/subtitles.mov
