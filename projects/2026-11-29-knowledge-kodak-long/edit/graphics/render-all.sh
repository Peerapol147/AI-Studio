#!/usr/bin/env bash
# เรนเดอร์กราฟิกทั้งหมดลง out/ (รันในโฟลเดอร์นี้: bash render-all.sh)
set -e
cd "$(dirname "$0")"
mkdir -p out
npx --yes hyperframes@0.10.4 render -c g-2012.html --format mov -o out/g-2012.mov
npx --yes hyperframes@0.10.4 render -c g-37y-gap50y-to.html --format mov -o out/g-37y-gap50y-to.mov
npx --yes hyperframes@0.10.4 render -c g-37y.html --format mov -o out/g-37y.mov
npx --yes hyperframes@0.10.4 render -c g-5000.html --format mov -o out/g-5000.mov
npx --yes hyperframes@0.10.4 render -c g-ccd.html --format mov -o out/g-ccd.mov
npx --yes hyperframes@0.10.4 render -c g-ch01.html --format mov -o out/g-ch01.mov
npx --yes hyperframes@0.10.4 render -c g-ch02.html --format mov -o out/g-ch02.mov
npx --yes hyperframes@0.10.4 render -c g-ch03.html --format mov -o out/g-ch03.mov
npx --yes hyperframes@0.10.4 render -c g-ch04.html --format mov -o out/g-ch04.mov
npx --yes hyperframes@0.10.4 render -c g-ch05.html --format mov -o out/g-ch05.mov
npx --yes hyperframes@0.10.4 render -c g-ch06.html --format mov -o out/g-ch06.mov
npx --yes hyperframes@0.10.4 render -c g-ch07.html --format mov -o out/g-ch07.mov
npx --yes hyperframes@0.10.4 render -c g-ch08.html --format mov -o out/g-ch08.mov
npx --yes hyperframes@0.10.4 render -c g-ch09.html --format mov -o out/g-ch09.mov
npx --yes hyperframes@0.10.4 render -c g-ch10.html --format mov -o out/g-ch10.mov
npx --yes hyperframes@0.10.4 render -c g-ch11.html --format mov -o out/g-ch11.mov
npx --yes hyperframes@0.10.4 render -c g-chapter11.html --format mov -o out/g-chapter11.mov
npx --yes hyperframes@0.10.4 render -c g-collagen-step1.html --format mov -o out/g-collagen-step1.mov
npx --yes hyperframes@0.10.4 render -c g-collagen-step2.html --format mov -o out/g-collagen-step2.mov
npx --yes hyperframes@0.10.4 render -c g-collagen-step3.html --format mov -o out/g-collagen-step3.mov
npx --yes hyperframes@0.10.4 render -c g-crt-modeblur.html --format mov -o out/g-crt-modeblur.mov
npx --yes hyperframes@0.10.4 render -c g-crt-modewire.html --format mov -o out/g-crt-modewire.mov
npx --yes hyperframes@0.10.4 render -c g-crt.html --format mov -o out/g-crt.mov
npx --yes hyperframes@0.10.4 render -c g-debate-step1.html --format mov -o out/g-debate-step1.mov
npx --yes hyperframes@0.10.4 render -c g-debate-step2.html --format mov -o out/g-debate-step2.mov
npx --yes hyperframes@0.10.4 render -c g-debate-step3.html --format mov -o out/g-debate-step3.mov
npx --yes hyperframes@0.10.4 render -c g-debt.html --format mov -o out/g-debt.mov
npx --yes hyperframes@0.10.4 render -c g-diptych.html --format mov -o out/g-diptych.mov
npx --yes hyperframes@0.10.4 render -c g-drawer-modeend.html --format mov -o out/g-drawer-modeend.mov
npx --yes hyperframes@0.10.4 render -c g-drawer.html --format mov -o out/g-drawer.mov
npx --yes hyperframes@0.10.4 render -c g-ecosys.html --format mov -o out/g-ecosys.mov
npx --yes hyperframes@0.10.4 render -c g-endq.html --format mov -o out/g-endq.mov
npx --yes hyperframes@0.10.4 render -c g-filmpeak.html --format mov -o out/g-filmpeak.mov
npx --yes hyperframes@0.10.4 render -c g-fuji-tl-step1.html --format mov -o out/g-fuji-tl-step1.mov
npx --yes hyperframes@0.10.4 render -c g-fuji-tl-step2.html --format mov -o out/g-fuji-tl-step2.mov
npx --yes hyperframes@0.10.4 render -c g-fuji-vs-step1.html --format mov -o out/g-fuji-vs-step1.mov
npx --yes hyperframes@0.10.4 render -c g-fuji-vs-step2.html --format mov -o out/g-fuji-vs-step2.mov
npx --yes hyperframes@0.10.4 render -c g-fuji-vs-step3.html --format mov -o out/g-fuji-vs-step3.mov
npx --yes hyperframes@0.10.4 render -c g-hook.html --format mov -o out/g-hook.mov
npx --yes hyperframes@0.10.4 render -c g-insta.html --format mov -o out/g-insta.mov
npx --yes hyperframes@0.10.4 render -c g-key1.html --format mov -o out/g-key1.mov
npx --yes hyperframes@0.10.4 render -c g-key2.html --format mov -o out/g-key2.mov
npx --yes hyperframes@0.10.4 render -c g-key3.html --format mov -o out/g-key3.mov
npx --yes hyperframes@0.10.4 render -c g-kodakword.html --format mov -o out/g-kodakword.mov
npx --yes hyperframes@0.10.4 render -c g-loop1888.html --format mov -o out/g-loop1888.mov
npx --yes hyperframes@0.10.4 render -c g-map-roc.html --format mov -o out/g-map-roc.mov
npx --yes hyperframes@0.10.4 render -c g-map-us.html --format mov -o out/g-map-us.mov
npx --yes hyperframes@0.10.4 render -c g-money-step1.html --format mov -o out/g-money-step1.mov
npx --yes hyperframes@0.10.4 render -c g-money-step2.html --format mov -o out/g-money-step2.mov
npx --yes hyperframes@0.10.4 render -c g-money-step3.html --format mov -o out/g-money-step3.mov
npx --yes hyperframes@0.10.4 render -c g-money-step4.html --format mov -o out/g-money-step4.mov
npx --yes hyperframes@0.10.4 render -c g-nofilm.html --format mov -o out/g-nofilm.mov
npx --yes hyperframes@0.10.4 render -c g-ofoto.html --format mov -o out/g-ofoto.mov
npx --yes hyperframes@0.10.4 render -c g-olympic-step1.html --format mov -o out/g-olympic-step1.mov
npx --yes hyperframes@0.10.4 render -c g-olympic-step2.html --format mov -o out/g-olympic-step2.mov
npx --yes hyperframes@0.10.4 render -c g-patent.html --format mov -o out/g-patent.mov
npx --yes hyperframes@0.10.4 render -c g-pixel-step1.html --format mov -o out/g-pixel-step1.mov
npx --yes hyperframes@0.10.4 render -c g-pixel-step2.html --format mov -o out/g-pixel-step2.mov
npx --yes hyperframes@0.10.4 render -c g-pixel-step3.html --format mov -o out/g-pixel-step3.mov
npx --yes hyperframes@0.10.4 render -c g-price.html --format mov -o out/g-price.mov
npx --yes hyperframes@0.10.4 render -c g-quote-sasson.html --format mov -o out/g-quote-sasson.mov
npx --yes hyperframes@0.10.4 render -c g-razor-step1.html --format mov -o out/g-razor-step1.mov
npx --yes hyperframes@0.10.4 render -c g-razor-step2.html --format mov -o out/g-razor-step2.mov
npx --yes hyperframes@0.10.4 render -c g-razor-step3.html --format mov -o out/g-razor-step3.mov
npx --yes hyperframes@0.10.4 render -c g-razor-step4.html --format mov -o out/g-razor-step4.mov
npx --yes hyperframes@0.10.4 render -c g-report-step1.html --format mov -o out/g-report-step1.mov
npx --yes hyperframes@0.10.4 render -c g-report-step2.html --format mov -o out/g-report-step2.mov
npx --yes hyperframes@0.10.4 render -c g-report-step3.html --format mov -o out/g-report-step3.mov
npx --yes hyperframes@0.10.4 render -c g-report-step4.html --format mov -o out/g-report-step4.mov
npx --yes hyperframes@0.10.4 render -c g-sale-step1.html --format mov -o out/g-sale-step1.mov
npx --yes hyperframes@0.10.4 render -c g-sale-step2.html --format mov -o out/g-sale-step2.mov
npx --yes hyperframes@0.10.4 render -c g-sale-step3.html --format mov -o out/g-sale-step3.mov
npx --yes hyperframes@0.10.4 render -c g-sale-step4.html --format mov -o out/g-sale-step4.mov
npx --yes hyperframes@0.10.4 render -c g-share-year2004.html --format mov -o out/g-share-year2004.mov
npx --yes hyperframes@0.10.4 render -c g-share-year2005.html --format mov -o out/g-share-year2005.mov
npx --yes hyperframes@0.10.4 render -c g-share-yearfade.html --format mov -o out/g-share-yearfade.mov
npx --yes hyperframes@0.10.4 render -c g-slogan.html --format mov -o out/g-slogan.mov
npx --yes hyperframes@0.10.4 render -c g-spec-step1.html --format mov -o out/g-spec-step1.mov
npx --yes hyperframes@0.10.4 render -c g-squeeze.html --format mov -o out/g-squeeze.mov
npx --yes hyperframes@0.10.4 render -c g-summary-step1.html --format mov -o out/g-summary-step1.mov
npx --yes hyperframes@0.10.4 render -c g-summary-step2.html --format mov -o out/g-summary-step2.mov
npx --yes hyperframes@0.10.4 render -c g-summary-step3.html --format mov -o out/g-summary-step3.mov
npx --yes hyperframes@0.10.4 render -c g-timeline-focus19002012.html --format mov -o out/g-timeline-focus19002012.mov
npx --yes hyperframes@0.10.4 render -c g-timeline-focus1981.html --format mov -o out/g-timeline-focus1981.mov
npx --yes hyperframes@0.10.4 render -c g-timeline-focus2000.html --format mov -o out/g-timeline-focus2000.mov
npx --yes hyperframes@0.10.4 render -c g-timer23.html --format mov -o out/g-timer23.mov
npx --yes hyperframes@0.10.4 render -c g-title.html --format mov -o out/g-title.mov
npx --yes hyperframes@0.10.4 render -c g-vs2012-step1.html --format mov -o out/g-vs2012-step1.mov
npx --yes hyperframes@0.10.4 render -c g-vs2012-step2.html --format mov -o out/g-vs2012-step2.mov
# ป้าย (พื้นโปร่งใส ProRes 4444): 1 ไฟล์ต่อแถวใน labels.batch.json
npx --yes hyperframes@0.10.4 render -c label.html --format mov --batch labels.batch.json -o out/label.mov
# ซับทั้งคลิป (พื้นโปร่งใส) — หรือเบิร์น ../subs.srt ด้วย ffmpeg แทน
# npx --yes hyperframes@0.10.4 render -c subtitles.html --format mov -o out/subtitles.mov
