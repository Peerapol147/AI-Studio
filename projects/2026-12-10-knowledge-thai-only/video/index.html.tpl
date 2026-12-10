<!doctype html>
<!-- GENERATED: edit index.html.tpl / episode.json / ../look.json, then run `python3 build_index.py` -->
<!-- look: %%LOOKNAME%% -->
<html lang="th"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<link rel="stylesheet" href="fonts/fonts.css"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{%%VARS%%}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:var(--font),sans-serif;background:var(--bg)}
#stage{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:50% 40%}
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;opacity:0;background:radial-gradient(ellipse at 50% 38%,var(--bg2) 0%,var(--bg) 100%)}
.kb{position:absolute;left:0;top:0;width:1080px;height:1920px}
.vid{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.gslot{position:absolute;left:0;top:0;width:1080px;height:1920px}
.vig{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%)}
#flash{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0;z-index:40;pointer-events:none}
/* ---- hook title (Y 240-700 band); opening variants ---- */
#tshade{position:absolute;left:0;top:0;width:1080px;height:880px;opacity:0;z-index:45;
  background:linear-gradient(rgba(0,0,0,.62) 0%,rgba(0,0,0,.4) 55%,rgba(0,0,0,0) 100%)}
#title{position:absolute;left:60px;top:250px;width:960px;z-index:50;display:flex;flex-direction:column;align-items:center;gap:14px;transform-origin:50% 40%}
#title .tl{font-weight:var(--tw);line-height:1.42;white-space:nowrap;color:var(--text);text-align:center;
  -webkit-text-stroke:.15em var(--ink);paint-order:stroke fill;stroke-linejoin:round;text-shadow:0 10px 0 rgba(0,0,0,.4)}
#title em{font-style:normal;color:var(--accent)}
/* Thai: upper vowel + tone mark stack ~1.07-1.25 em above the baseline (ทั้ง, เพิ่ง). A highlight plate is an
   inline-block of line-height 1.12 so it does not hang into the next line (stomach-growl frame 0 bug) */
#title .tl em{display:inline-block;line-height:1.12;padding-top:.38em;padding-bottom:.24em}
.op-midstory #title{top:250px}
.op-midstory #title{gap:14px}
.op-midstory #title .tl{-webkit-text-stroke:0;color:var(--ink);background:var(--accent);padding:.16em 26px 0;border-radius:18px;text-shadow:none}
.op-midstory #title em{color:var(--text);-webkit-text-stroke:10px var(--ink);paint-order:stroke fill}
/* pov: kicker + question centred like every other opening (itch 2026-11-27: left-aligned 65 px read as a small corner note) */
.kick{font-weight:var(--tw);white-space:nowrap;line-height:1}
.kick.pov{margin-bottom:10px}   /* its look = .lab (fx.css): the same box as the captions */
/* frame-0 title layouts (look.json "cover" axis; the uploaded A/B covers are cover.html, separate) */
.cv-card #title{background:var(--panel);border-radius:44px;box-shadow:0 0 0 9px var(--ink),0 26px 60px rgba(0,0,0,.5);padding:34px 40px 40px}
.cv-card #title .tl{-webkit-text-stroke:0;color:var(--paneltext);text-shadow:none}
.cv-card #title em{color:var(--ink);background:var(--accent);padding:.38em 16px .24em;border-radius:16px}
/* midstory + card: the line already sits on an accent plate -> ink text, highlighted word inverted (accent on ink), no stroke */
.op-midstory.cv-card #title .tl{color:var(--ink)}
.op-midstory.cv-card #title em{-webkit-text-stroke:0;color:var(--accent);background:var(--ink);padding:.38em 16px .24em;border-radius:16px}
.cv-tilt #title{gap:30px;padding:0 16px}
/* tilt has no highlight plate (underline only; midstory keeps its line plates + 1.42): a tighter 1.26 line keeps 3-line titles big; title_fit.js checks the marks */
.cv-tilt:not(.op-midstory) #title .tl{line-height:1.26}
.cv-tilt #title .tl:nth-of-type(odd){transform:rotate(-3deg)}
.cv-tilt #title .tl:nth-of-type(even){transform:rotate(2.5deg)}
.cv-tilt #title .tl em{padding:0 0 4px;background:none;border-bottom:16px solid var(--accent);color:var(--text)}
.kick.num{font-size:170px;color:var(--accent);-webkit-text-stroke:24px var(--ink);paint-order:stroke fill;text-shadow:0 14px 0 rgba(0,0,0,.4)}
/* ---- captions: centred X 510, Y ~1130-1250 (safe X 120-900 / Y 1100-1300) ---- */
#caps{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:60;pointer-events:none}
.cap{position:absolute;left:10px;width:1000px;top:1190px;height:0;text-align:center}
.cap>span{position:absolute;left:0;width:1000px;bottom:-52px;display:block;font-weight:var(--cw);line-height:1.18;white-space:nowrap;transform-origin:50% 80%;color:#fff}
.cap em{font-style:normal}
.cap-stroke .cap>span{-webkit-text-stroke:17px #000;paint-order:stroke fill}
.cap-stroke .cap em{color:var(--accent)}
.cap-box .cap>span{left:50%;width:auto;transform-origin:50% 80%;padding:6px 30px 12px;border-radius:26px;background:var(--panel);box-shadow:0 0 0 6px var(--ink);color:var(--paneltext)}
.cap-box .cap em{color:var(--accent);background:none}   /* one box colour per line (review round 4: 27.0 s) */
.cap-pop .cap>span{-webkit-text-stroke:10px #000;paint-order:stroke fill}
.cap-pop .cap em{display:inline-block;color:var(--ink);-webkit-text-stroke:0;background:var(--accent);padding:0 18px;border-radius:16px;transform:rotate(-2deg)}
.cap-underline .cap>span{-webkit-text-stroke:17px #000;paint-order:stroke fill}
.cap-underline .cap em{display:inline-block;line-height:1.05;padding-bottom:8px;border-bottom:18px solid var(--accent);border-radius:4px}
/* ---- motion v3.8 (fx.css, inlined by build_index.py) ---- */
%%FXCSS%%
/* ---- EPISODE CSS (editor adds the episode's own graphics styles here) ---- */
/* thai-only (ranking 5 -> 1): every colour is a look variable. Layout bands: rank header Y 110-420, content Y 430-1020,
   captions Y ~1030-1245, lower band Y 1280-1530 (kept above 80 %) */
.eg{position:absolute;left:0;top:0;opacity:0;pointer-events:none;z-index:30}
.thx{font-family:var(--font),sans-serif;font-weight:900;color:var(--text);-webkit-text-stroke:.12em var(--ink);paint-order:stroke fill;white-space:nowrap;line-height:1.2}
/* rank header */
#rk{width:1080px;height:440px;z-index:35}
#rk-tile{position:absolute;left:56px;top:262px;width:236px;height:262px;border-radius:44px;background:var(--accent2);color:var(--ink);
  box-shadow:0 0 0 9px var(--ink),0 18px 0 rgba(0,0,0,.35);display:flex;flex-direction:column;align-items:center;transform-origin:50% 60%}
#rk-tile small{font-weight:900;font-size:46px;line-height:1;margin-top:22px}
#rk-tile b{font-weight:900;font-size:204px;line-height:.92}
#rk-name{position:absolute;left:322px;top:262px;font-size:66px;transform-origin:0 50%}
#rk-prog{position:absolute;left:322px;top:400px;display:flex;gap:16px}
#rk-prog i{font-style:normal;width:86px;height:86px;border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-weight:900;font-size:58px;line-height:1;transform-origin:50% 50%}
/* consonant grid ก-ฮ (44 real letters, set in the look font) */
#g44{left:60px;top:548px;width:960px;height:470px;display:grid;grid-template-columns:repeat(9,1fr);grid-template-rows:repeat(5,1fr);gap:6px}
#g44 i{font-style:normal;display:flex;align-items:center;justify-content:center;border-radius:18px;background:var(--panel);
  box-shadow:0 0 0 4px var(--ink);font-weight:900;font-size:66px;line-height:1;color:var(--text)}
#g44 i.on{background:var(--accent);color:var(--ink)}
#g44 i.bpp{background:var(--accent2);color:var(--ink);box-shadow:0 0 0 6px var(--ink),0 0 30px var(--accent2)}
/* counters */
#c44{left:0;top:1262px;width:1080px;display:flex;justify-content:center;align-items:flex-end;gap:22px}
#c44 b{font-weight:900;font-size:230px;line-height:1;color:var(--accent);-webkit-text-stroke:24px var(--ink);paint-order:stroke fill;font-variant-numeric:tabular-nums}
#c44 span{font-size:76px;margin-bottom:34px}
#cmp{left:0;top:1300px;width:1080px;display:flex;justify-content:center;gap:34px}
#cmp div{display:flex;align-items:baseline;gap:14px;padding:6px 34px 14px;border-radius:30px;background:var(--panel);box-shadow:0 0 0 7px var(--ink)}
#cmp small{font-weight:900;font-size:56px;color:var(--text)}
#cmp b{font-weight:900;font-size:120px;line-height:1.1;font-variant-numeric:tabular-nums}
#cmp .th b{color:var(--accent)} #cmp .en b{color:var(--accent2)}
#bigl{left:70px;top:1236px;width:330px;height:300px;display:flex;align-items:center;justify-content:center}
#bigl b{font-weight:900;font-size:270px;line-height:1;color:var(--accent);-webkit-text-stroke:26px var(--ink);paint-order:stroke fill}
/* r3: บ ป พ */
#bpp{left:0;top:540px;width:1080px;display:flex;justify-content:center;gap:40px}
#bpp div{display:flex;flex-direction:column;align-items:center;transform-origin:50% 70%}
#bpp b{font-weight:900;font-size:300px;line-height:1.05;color:var(--accent2);-webkit-text-stroke:26px var(--ink);paint-order:stroke fill}
#bpp span{font-size:62px}
#bp3{left:0;top:904px;width:1080px;display:flex;justify-content:center}
#bp3 div{padding:4px 40px 14px;border-radius:30px;background:var(--accent2);color:var(--ink);font-weight:900;font-size:66px;line-height:1.2;box-shadow:0 0 0 8px var(--ink)}
/* r4: spaces vs no spaces (words from the real sign) */
#gap{left:60px;top:1280px;width:960px;display:flex;flex-direction:column;gap:22px;align-items:center}
#gap .row{display:flex;gap:30px;align-items:center}
#gap .en i{font-style:normal;font-weight:700;font-size:64px;line-height:1.25;color:var(--ink);background:var(--text);padding:0 18px 4px;border-radius:14px}
#gap .th{position:relative;padding:0 22px 6px;border-radius:14px;background:var(--accent2)}
#gap .th b{font-weight:900;font-size:76px;line-height:1.3;color:var(--ink)}
#gap .th s{position:absolute;top:6px;width:10px;height:100px;border-radius:5px;background:var(--text);box-shadow:0 0 0 4px var(--ink);text-decoration:none;transform-origin:50% 50%}
/* r4: the space bar Thai writing does not use */
#key{left:0;top:1290px;width:1080px;display:flex;justify-content:center}
#key .kcap{position:relative;width:560px;height:150px;border-radius:30px;background:var(--text);box-shadow:0 14px 0 color-mix(in srgb,var(--text) 55%,var(--ink)),0 0 0 8px var(--ink);
  display:flex;align-items:center;justify-content:center;font-weight:900;font-size:64px;color:var(--ink);transform-origin:50% 100%}
#key .x{position:absolute;left:-30px;top:60px;width:620px;height:26px;border-radius:13px;background:var(--accent2);box-shadow:0 0 0 7px var(--ink);transform-origin:0 50%}
/* r2 */
#ka{left:0;top:530px;width:1080px;display:flex;flex-direction:column;align-items:center}
#ka b{font-weight:900;font-size:290px;line-height:1.15;color:var(--text);-webkit-text-stroke:26px var(--ink);paint-order:stroke fill}
#ka .dots{display:flex;gap:26px;margin-top:-10px}
#ka .dots i{font-style:normal;width:86px;height:86px;border-radius:50%;background:var(--accent);color:var(--ink);font-weight:900;font-size:54px;
  display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 6px var(--ink)}
.cell{position:absolute;width:490px;height:160px;border-radius:28px;overflow:hidden;background:var(--panel);box-shadow:0 0 0 7px var(--ink),0 14px 0 rgba(0,0,0,.35);transform-origin:50% 50%}
.cell video,.cell img{position:absolute;left:0;top:0;width:490px;height:160px;object-fit:cover}
.cell .shade{position:absolute;left:0;top:0;width:490px;height:160px;background:linear-gradient(90deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 62%)}
.cell b{position:absolute;left:24px;top:-2px;font-weight:900;font-size:116px;line-height:1.25;color:var(--text);-webkit-text-stroke:18px var(--ink);paint-order:stroke fill}
.cell small{position:absolute;right:18px;bottom:12px;font-weight:900;font-size:44px;line-height:1.2;padding:0 16px 4px;border-radius:14px;background:var(--accent);color:var(--ink)}
/* r2_words (review round 1): one word = one full-screen real picture, hard cut on the voice */
.wd{width:1080px;height:1920px;overflow:hidden;z-index:31}
.wd video,.wd img{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.wsh{position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(0,0,0,.35),rgba(0,0,0,0) 30%,rgba(0,0,0,0) 70%,rgba(0,0,0,.4))}
.wbig{position:absolute;left:0;top:540px;width:1080px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 60%}
.wbig b{font-weight:900;font-size:300px;line-height:1.2;color:var(--text);-webkit-text-stroke:28px var(--ink);paint-order:stroke fill;text-shadow:0 16px 0 rgba(0,0,0,.4)}
.wbig small{margin-top:-6px;font-weight:900;font-size:62px;line-height:1.3;padding:0 30px 8px;border-radius:24px;background:var(--accent);color:var(--ink);box-shadow:0 0 0 7px var(--ink)}
#wdots{left:0;top:1300px;width:1080px;display:flex;justify-content:center;gap:26px;z-index:32}
#wdots i{font-style:normal;width:100px;height:100px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:60px;box-shadow:0 0 0 7px var(--ink)}
/* r1 */
#r1dark{width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 40%,rgba(0,0,0,.35) 0%,rgba(0,0,0,.78) 80%)}
#big1{left:0;top:500px;width:1080px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 60%}
#big1 b{font-weight:900;font-size:520px;line-height:1;color:var(--accent2);-webkit-text-stroke:34px var(--ink);paint-order:stroke fill;text-shadow:0 0 80px var(--accent2)}
.rib{left:0;width:1080px;height:128px;background:color-mix(in srgb,var(--ink) 78%,transparent);box-shadow:0 0 0 5px var(--accent);overflow:hidden}
.rib p{position:absolute;left:0;top:8px;white-space:nowrap;font-weight:900;line-height:1.3}
#ribth{top:560px} #ribth p{font-size:80px;color:var(--accent2)}
#riben1{top:560px;height:108px} #riben2{top:1290px;height:108px}
.rib.en p{font-size:72px;color:var(--text);top:6px;letter-spacing:2px}
#c168{left:0;top:700px;width:1080px;display:flex;flex-direction:column;align-items:center}
#c168 b{font-weight:900;font-size:300px;line-height:1;color:var(--accent2);-webkit-text-stroke:28px var(--ink);paint-order:stroke fill;font-variant-numeric:tabular-nums}
#c168 span{font-size:72px;margin-top:-6px}
/* r1_song: karaoke of the full name */
#song{left:50px;top:540px;width:980px;padding:12px 0 16px;border-radius:36px;background:color-mix(in srgb,var(--ink) 74%,transparent);
  box-shadow:0 0 0 6px var(--accent);display:flex;flex-direction:column;align-items:center;gap:2px}
#song p{position:relative;font-weight:900;font-size:40px;line-height:1.28;white-space:nowrap;color:var(--text)}
#song p span{position:absolute;left:0;top:0;color:var(--accent2);clip-path:inset(-20% 100% -20% 0)}
.note{left:0;top:0;width:120px;height:120px;color:var(--accent);filter:drop-shadow(0 0 0 var(--ink)) drop-shadow(0 6px 0 rgba(0,0,0,.4))}
.note svg{width:120px;height:120px;stroke-width:2.6}
/* cta checklist */
#cta{left:60px;top:330px;width:960px;padding:26px 40px 34px;border-radius:44px;background:color-mix(in srgb,var(--panel) 92%,transparent);box-shadow:0 0 0 9px var(--ink),0 24px 0 rgba(0,0,0,.35)}
#cta h2{font-weight:900;font-size:82px;line-height:1.3;color:var(--accent2);text-align:center;margin-bottom:10px}
#cta .it{display:flex;align-items:center;gap:22px;height:104px}
#cta .bx{flex:none;width:78px;height:78px;border-radius:18px;border:7px solid var(--text);display:flex;align-items:center;justify-content:center;color:var(--ink)}
#cta .bx svg{width:62px;height:62px;stroke-width:4;opacity:0}
#cta .it em{font-style:normal;flex:none;width:62px;font-weight:900;font-size:62px;color:var(--accent)}
#cta .it span{font-weight:700;font-size:58px;color:var(--text);line-height:1.3}
</style></head><body>
<div id="root" class="%%CAPSTYLE%% %%OPENING%%" data-composition-id="main" data-start="0" data-duration="%%DUR%%" data-width="1080" data-height="1920"
 data-motion-blur="on" data-motion-blur-events="on">
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
%%ICONS%%
<!-- v3.8 RGB split (glitch): red and green/blue channels pushed apart, dx set per frame by fx.js -->
<filter id="rgbx" x="-4%" y="0" width="108%" height="100%" color-interpolation-filters="sRGB">
<feColorMatrix in="SourceGraphic" type="matrix" values="1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0" result="r"/>
<feOffset id="rgbR" in="r" dx="0" dy="0" result="r2"/>
<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 1 0" result="gb"/>
<feOffset id="rgbG" in="gb" dx="0" dy="0" result="gb2"/>
<feBlend in="r2" in2="gb2" mode="screen"/>
</filter>
</defs></svg>
<div id="stage" data-layout-allow-overflow data-layout-allow-overlap>
<div id="cam" data-layout-allow-overflow data-layout-allow-overlap>
<div id="scenes" data-layout-allow-overflow data-layout-allow-overlap style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:0;isolation:isolate">
%%SCENES%%
</div>
<!-- captions/title: motion blur off (review round 5: moving words left a doubled ghost "ไม่ได้ ไม่ได้", 15.4 s) -->
<!-- EPISODE GRAPHICS: editor adds the episode's own layers here (charts, icons, cards); fill #g-<shot id> slots -->
<div id="eps" data-layout-allow-overflow data-layout-allow-overlap style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:30">
<div id="rk" class="eg"><div id="rk-tile"><small>อันดับ</small><b id="rk-n">5</b></div><div id="rk-name" class="thx">ท่อง ก-ฮ</div><div id="rk-prog"><i id="rp5">5</i><i id="rp4">4</i><i id="rp3">3</i><i id="rp2">2</i><i id="rp1">1</i></div></div>
<div id="g44" class="eg"><i id="gl0">ก</i><i id="gl1">ข</i><i id="gl2">ฃ</i><i id="gl3">ค</i><i id="gl4">ฅ</i><i id="gl5">ฆ</i><i id="gl6">ง</i><i id="gl7">จ</i><i id="gl8">ฉ</i><i id="gl9">ช</i><i id="gl10">ซ</i><i id="gl11">ฌ</i><i id="gl12">ญ</i><i id="gl13">ฎ</i><i id="gl14">ฏ</i><i id="gl15">ฐ</i><i id="gl16">ฑ</i><i id="gl17">ฒ</i><i id="gl18">ณ</i><i id="gl19">ด</i><i id="gl20">ต</i><i id="gl21">ถ</i><i id="gl22">ท</i><i id="gl23">ธ</i><i id="gl24">น</i><i id="gl25">บ</i><i id="gl26">ป</i><i id="gl27">ผ</i><i id="gl28">ฝ</i><i id="gl29">พ</i><i id="gl30">ฟ</i><i id="gl31">ภ</i><i id="gl32">ม</i><i id="gl33">ย</i><i id="gl34">ร</i><i id="gl35">ล</i><i id="gl36">ว</i><i id="gl37">ศ</i><i id="gl38">ษ</i><i id="gl39">ส</i><i id="gl40">ห</i><i id="gl41">ฬ</i><i id="gl42">อ</i><i id="gl43">ฮ</i></div>
<div id="c44" class="eg"><b id="c44n">0</b><span class="thx">ตัว</span></div>
<div id="cmp" class="eg"><div class="th"><small>ไทย</small><b>44</b></div><div class="en"><small>อังกฤษ</small><b id="c26n">0</b></div></div>
<div id="bigl" class="eg"><b id="bigl-c">ก</b></div>
<div id="bpp" class="eg"><div id="bp0"><b>บ</b><span class="thx">บอ ใบไม้</span></div><div id="bp1"><b>ป</b><span class="thx">ปอ ปลา</span></div><div id="bp2"><b>พ</b><span class="thx">พอ พาน</span></div></div>
<div id="bp3" class="eg"><div>ไทยมี 3 เสียง</div></div>
<div id="gap" class="eg"><div class="row en"><i>Read</i><i>not</i><i>only</i><i>books</i></div><div class="row"><div class="th"><b>อย่าอ่านแต่หนังสือ</b><s id="gs0"></s><s id="gs1"></s><s id="gs2"></s></div></div></div>
<div id="key" class="eg"><div class="kcap" id="keycap">เคาะวรรค<div class="x" id="keyx"></div></div></div>
<div id="ka" class="eg"><b>คา</b><div class="dots"><i id="kd0">1</i><i id="kd1">2</i><i id="kd2">3</i><i id="kd3">4</i><i id="kd4">5</i></div></div>
<div id="wd0" class="eg wd"><video id="wv0" class="clip" data-start="19.82" data-duration="1.08" data-media-start="0" data-track-index="8" muted playsinline src="assets/kabg.mp4"></video><div class="wsh"></div><div class="wbig" id="wb0"><b>คา</b><small>ติดคา</small></div></div>
<div id="wd1" class="eg wd"><img src="assets/galangal_full.jpg" alt=""/><div class="wsh"></div><div class="wbig" id="wb1"><b>ข่า</b><small>สมุนไพร</small></div></div>
<div id="wd2" class="eg wd"><video id="wv2" class="clip" data-start="21.32" data-duration="0.62" data-media-start="0" data-track-index="8" muted playsinline src="assets/khabg.mp4"></video><div class="wsh"></div><div class="wbig" id="wb2"><b>ข้า</b><small>ฉัน (คำโบราณ)</small></div></div>
<div id="wd3" class="eg wd"><video id="wv3" class="clip" data-start="21.9" data-duration="0.52" data-media-start="0" data-track-index="9" muted playsinline src="assets/trade_full.mp4"></video><div class="wsh"></div><div class="wbig" id="wb3"><b>ค้า</b><small>ค้าขาย</small></div></div>
<div id="wd4" class="eg wd"><video id="wv4" class="clip" data-start="22.38" data-duration="0.54" data-media-start="0" data-track-index="8" muted playsinline src="assets/leg_full.mp4"></video><div class="wsh"></div><div class="wbig" id="wb4"><b>ขา</b><small>ขาคน</small></div></div>
<div id="wdots" class="eg"><i id="wdt0">1</i><i id="wdt1">2</i><i id="wdt2">3</i><i id="wdt3">4</i><i id="wdt4">5</i></div>
<div id="r1dark" class="eg"></div>
<div id="big1" class="eg"><b>1</b></div>
<div id="ribth" class="eg rib"><p id="ribth-p">กรุงเทพมหานคร อมรรัตนโกสินทร์ มหินทรายุธยา มหาดิลกภพ นพรัตนราชธานีบูรีรมย์ อุดมราชนิเวศน์มหาสถาน อมรพิมานอวตารสถิต สักกะทัตติยวิษณุกรรมประสิทธิ์</p></div>
<div id="riben1" class="eg rib en"><p id="riben1-p">krungthepmahanakhonamornratanakosinmahintarayutthayamahadilokphopnopparatratchathaniburiromudomratchaniwetmahasathanamornphimanavatarnsathitsakkathattiyavisnukarmprasit</p></div>
<div id="riben2" class="eg rib en"><p id="riben2-p">krungthepmahanakhonamornratanakosinmahintarayutthayamahadilokphopnopparatratchathaniburiromudomratchaniwetmahasathanamornphimanavatarnsathitsakkathattiyavisnukarmprasit</p></div>
<div id="c168" class="eg"><b id="c168n">0</b></div>
<div id="song" class="eg"><p id="sl0">กรุงเทพมหานคร<span>กรุงเทพมหานคร</span></p><p id="sl1">อมรรัตนโกสินทร์<span>อมรรัตนโกสินทร์</span></p><p id="sl2">มหินทรายุธยา<span>มหินทรายุธยา</span></p><p id="sl3">มหาดิลกภพ<span>มหาดิลกภพ</span></p><p id="sl4">นพรัตนราชธานีบูรีรมย์<span>นพรัตนราชธานีบูรีรมย์</span></p><p id="sl5">อุดมราชนิเวศน์มหาสถาน<span>อุดมราชนิเวศน์มหาสถาน</span></p><p id="sl6">อมรพิมานอวตารสถิต<span>อมรพิมานอวตารสถิต</span></p><p id="sl7">สักกะทัตติยวิษณุกรรมประสิทธิ์<span>สักกะทัตติยวิษณุกรรมประสิทธิ์</span></p></div>
<div id="note0" class="eg note" data-x="880" data-y="1300"><svg viewBox="0 0 24 24"><use href="#ic-music"/></svg></div>
<div id="note1" class="eg note" data-x="90" data-y="1330"><svg viewBox="0 0 24 24"><use href="#ic-music"/></svg></div>
<div id="cta" class="eg"><h2>ทำได้กี่ข้อ? พิมพ์มา</h2><div class="it" id="it0"><div class="bx" id="bx0"><svg viewBox="0 0 24 24"><use href="#ic-check"/></svg></div><em>5</em><span>ท่อง ก-ฮ 44 ตัว</span></div><div class="it" id="it1"><div class="bx" id="bx1"><svg viewBox="0 0 24 24"><use href="#ic-check"/></svg></div><em>4</em><span>อ่านไทยไม่มีวรรค</span></div><div class="it" id="it2"><div class="bx" id="bx2"><svg viewBox="0 0 24 24"><use href="#ic-check"/></svg></div><em>3</em><span>แยกเสียง บ ป พ</span></div><div class="it" id="it3"><div class="bx" id="bx3"><svg viewBox="0 0 24 24"><use href="#ic-check"/></svg></div><em>2</em><span>คา ข่า ข้า ค้า ขา</span></div><div class="it" id="it4"><div class="bx" id="bx4"><svg viewBox="0 0 24 24"><use href="#ic-check"/></svg></div><em>1</em><span>ชื่อเต็มกรุงเทพ</span></div></div>
</div>
<div id="flash"></div>
</div>
</div>
%%FXHTML%%
<div id="tshade"></div>
<div id="title" data-motion-blur="off">
%%TITLE%%
</div>
<div id="caps" data-motion-blur="off">
%%CAPS%%
</div>
<audio id="vo" class="clip" data-start="0" data-duration="%%DUR%%" data-track-index="30" data-volume="1" src="%%VO%%"></audio>
%%MUSIC%%
</div>

<script>
/* Brainrot v3: closed-form motion, everything a function of t (seek-safe). Look (palette/font/caption/opening/
   transition) comes from look.json via CSS variables + classes. Camera: every shot moves at the speed of its real
   length (s.cam from build_index.py camera(): short cut = faster push; hook/twist stronger), never a still frame. */
(function(){
const D=%%DATA%%, DUR=D.dur, CAPT=D.capt, SC=D.sc, TR=D.look.transition;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,u)=>a+(b-a)*u;
const eo=x=>{x=clamp(x);return 1-Math.pow(1-x,3)}, eio=x=>{x=clamp(x);return x*x*x*(x*(6*x-15)+10)};
const S=(tau,w,z)=>{if(tau<=0)return 0; if(z<1){const wd=w*Math.sqrt(1-z*z);
  return 1-Math.exp(-z*w*tau)*(Math.cos(wd*tau)+z*w/wd*Math.sin(wd*tau));} return 1-Math.exp(-w*tau)*(1+w*tau);};
const $=id=>document.getElementById(id), f2=v=>v.toFixed(2);
const FASTB={hook:1,twist:1};
const XF=0.12, MASK=0.24, ZXF=0.3;   // ZXF: a zoom reads as a zoom, not a flicker (review round 4)
// entry of shot s = s.k from build_index.py cut_kind(): the look's transition inside hook/twist and wherever the beat
// changes, a HARD cut inside one beat (v3.7, brainrot-v2 feel; was a 0.1 s crossfade), a 0.1 s match into the loop seam
SC.forEach((s,i)=>{s.next=SC[i+1]; s.el=$('sh-'+s.id); s.kb=$('kb-'+s.id); s.el.style.zIndex=String(i+1);});
function sceneState(s,t){
  if(t<s.a) return null;
  const nx=s.next, end=nx?nx.a:DUR+1, u=t-s.a; let o=1,tx=0,ty=0,sc=1,clip='';
  if(s.k==='whip') tx=1080*(1-eo(u/XF)); else if(s.k==='slide') ty=1920*(1-eo(u/0.16));
  else if(s.k==='zoom'){o=eio(u/0.24); sc=1+0.3*(1-eo(u/ZXF));}   // slower fade-in: the old shot's rush stays visible else if(s.k==='match') o=eio(u/0.1);
  // v3.8 mask reveals: diagonal wipe / iris circle from the middle (the outgoing shot stays under it until covered)
  else if(s.k==='wipe'&&u<MASK){const x=f2(-500+2080*eo(u/MASK)); clip=`polygon(0px 0px,${x}px 0px,${f2(+x-500)}px 1920px,0px 1920px)`;}
  else if(s.k==='iris'&&u<MASK){clip=`circle(${f2(1150*eo(u/MASK))}px at 540px 860px)`;}
  if(nx){ if(nx.k==='flash'||nx.k==='cut'){ if(t>=end) return null; }
    else { if(t>=end+(nx.k==='slide'?0.16:(nx.k==='wipe'||nx.k==='iris')?MASK:nx.k==='zoom'?ZXF:XF)) return null;
      if(t>=end&&nx.k==='whip') tx=-1080*eo((t-end)/XF); if(t>=end&&nx.k==='slide') ty=-480*eo((t-end)/0.16);
      // v3.8 zoom-through: the outgoing shot rushes into the screen while the next one lands from 1.3x
      if(t>=end&&nx.k==='zoom'){ sc=1+0.8*eio((t-end)/ZXF); } } }   // polish: rushes in without fading out
  return {o,tx,ty,sc,clip};
}
function scenes(t){
  let fl=0;
  SC.forEach(s=>{const r=sceneState(s,t);
    if(s.k==='flash'&&t>=s.a&&t<s.a+0.067) fl=1-(t-s.a)/0.067;
    if(!r){s.el.style.opacity='0';return;}
    s.el.style.opacity=r.o.toFixed(4); s.el.style.transform=`translate(${f2(r.tx)}px,${f2(r.ty)}px) scale(${r.sc.toFixed(4)})`;
    s.el.style.clipPath=r.clip;
    const uu=clamp((t-s.a)/Math.max(0.3,s.b-s.a));
    if(D.camStatic){
      if(SC.indexOf(s)===0){ const tt=t-s.a; s.kb.style.transform=`scale(${(1+0.14*eo(tt/0.28)+0.04*clamp(tt/1.4)).toFixed(5)})`; }
      else if(s.kind==='still'){ const sg=(SC.indexOf(s)%2?1:-1); s.kb.style.transform=`translateX(${f2(sg*30*(uu-0.5))}px) scale(1.04)`; }
      else s.kb.style.transform='none';
      shotFx(s,t,uu); return; }
    if(s.beat==='hook'&&s.still){ s.kb.style.transform=`scale(${lerp(1.0,1.06,uu).toFixed(5)})`; shotFx(s,t,uu); return; }
    if(s.beat==='loop'){ s.kb.style.transform=`scale(${lerp(1.06,1.0,uu).toFixed(5)})`; shotFx(s,t,1-uu); return; } // ends on the frame-0 scale
    // push fast off the cut (2.2x mean), ease out but keep >= 40 % speed to the next cut; drift (sin/cos) never stops
    const c=s.cam, ue=D.fx.ramp==='on'?rampU(uu):0.4*uu+0.6*eo(uu), rr=lerp(c.r0,c.r1,uu);
    let k=lerp(c.k0,c.k1,ue), dx=c.dr*Math.sin(t*1.7+s.a), dy=0.8*c.dr*Math.cos(t*1.3+s.a)-c.pan*(uu-0.5);
    // v3.8 camera variety (fx.camera): pull out / pan left-right / rise, not only push (scale keeps the plate edge out)
    if(c.mode==='pull') k=lerp(c.k1,c.k0,ue);
    else if(c.mode==='panL'||c.mode==='panR'){ k=1.17; dx+=(c.mode==='panL'?1:-1)*150*(ue-0.5); }
    else if(c.mode==='rise'){ k=1.14; dy+=200*(0.5-ue); }
    s.kb.style.transform=`translate(${f2(dx)}px,${f2(dy)}px) rotate(${rr.toFixed(3)}deg) scale(${k.toFixed(5)})`;
    shotFx(s,t,uu);
  });
  $('flash').style.opacity=f2(clamp(fl));
  // zoom punch on key words (brainrot v2): damped scale kick of the picture layer only (title/captions stay put)
  let p=0; D.punch.forEach(a=>{const u=t-a; if(u>=0&&u<0.8) p+=D.punchFeel.amp*Math.exp(-u*D.punchFeel.decay)*(1+Math.cos(u*13))/2;});  // >= 0: never shrinks below the frame
  p+=beatPulse(t);
  $('stage').style.transform=`scale(${(1+p).toFixed(4)})`;
}
// hook title: full from frame 0 (no fade-in), breathes, leaves at the end of the hook, springs back for the loop seam
function title(t){
  const he=D.hookEnd, back=DUR-0.3;
  let v=1; if(t>=he&&t<back) v=1-clamp((t-he)/0.12); if(t>=back) v=D.titleBack?S(t-back,22,0.7):0;
  const br=1+0.02*(1-Math.cos(t*Math.PI*2/1.6));
  $('title').style.opacity=f2(clamp(v)); $('tshade').style.opacity=f2(clamp(v));
  $('title').style.transform=`scale(${(br*(0.9+0.1*clamp(v))).toFixed(4)})`;
}
// captions: spring in on the word; last chunk clears before the loop seam
const capEls=CAPT.map((s,i)=>$('c'+i).querySelector('span'));
const BOX=document.getElementById('root').classList.contains('cap-box');
function captions(t){
  let i=-1; for(let k=0;k<CAPT.length;k++) if(t>=CAPT[k]) i=k;
  if(i<0) return; const a=(i===0&&CAPT[0]===0)?1:S(t-CAPT[i],30,0.6), fade=i===CAPT.length-1?1-clamp((t-(DUR-0.17))/0.1):1;
  capEls[i].style.opacity=f2(fade);
  const tr=`translateY(${f2(16*(1-a))}px) scale(${(0.94+0.06*a).toFixed(4)})`;   // near-constant size (review round 4)
  capEls[i].style.transform=BOX?`translateX(-50%) ${tr}`:tr;
  capWords(i,t);
}
// EPISODE MOTION: editor adds functions of t for the episode graphics and calls them in render()
// EPISODE MOTION (thai-only ranking 5 -> 1). Shot times = shots-th.json (SC), word times = words.json (numbers below,
// read from assets/audio/words.json). Rule (planning room 2026-12-10): rank 1 is never named before 26.6 s.
const SH={}; SC.forEach(s=>{SH[s.id]=s;});
const inS=(id,t)=>t>=SH[id].a&&t<SH[id].b;
const pk=(t,a,w=18,z=0.5)=>t<a?0:S(t-a,w,z);
const show=(id,o,tf)=>{const e=$(id); e.style.opacity=f2(clamp(o)); if(tf!==undefined) e.style.transform=tf;};
const RK=[[2.88,5,'ท่อง ก-ฮ'],[7.46,4,'อ่านแบบไม่มีวรรค'],[12.16,3,'หูแยก บ ป พ'],[17.80,2,'ฟังวรรณยุกต์'],[25.48,1,'???']];
const R1NAME=26.60;
let lastName='';
function rank(t){
  let cur=null; RK.forEach(r=>{if(t>=r[0]) cur=r;});
  if(!cur||t>=SH.cta.a){ show('rk',0); return; }
  const [a,n,name0]=cur, p=pk(t,a,17,0.45), name=(n===1&&t>=R1NAME)?'ชื่อเต็มเมืองหลวง':name0;
  show('rk',1); $('rk-n').textContent=String(n);
  if(name!==lastName){ $('rk-name').textContent=name; lastName=name; }
  $('rk-tile').style.transform=`scale(${(0.25+0.75*p).toFixed(4)}) rotate(${f2(-4-40*(1-clamp(p)))}deg)`;
  const na=(n===1&&t>=R1NAME)?R1NAME:a+0.08, np=eo((t-na)/0.22);
  $('rk-name').style.opacity=f2(clamp((t-na)/0.08)); $('rk-name').style.transform=`translateX(${f2(-50*(1-np))}px) scale(${(0.85+0.15*np).toFixed(4)})`;
  [5,4,3,2,1].forEach(k=>{ const el=$('rp'+k);
    if(k===n){ const q=pk(t,a+0.1,20,0.4); el.style.background='var(--accent2)'; el.style.color='var(--ink)'; el.style.boxShadow='0 0 0 6px var(--ink)';
      el.style.transform=`scale(${(0.6+0.55*q).toFixed(4)})`; el.style.opacity='1'; }
    else if(k>n){ el.style.background='var(--accent)'; el.style.color='var(--ink)'; el.style.boxShadow='0 0 0 5px var(--ink)'; el.style.transform='scale(0.82)'; el.style.opacity='0.9'; }
    else { el.style.background='color-mix(in srgb,var(--ink) 55%,transparent)'; el.style.color='var(--text)'; el.style.boxShadow='inset 0 0 0 5px var(--text)'; el.style.transform='scale(0.82)'; el.style.opacity='0.85'; } });
}
// consonant grid: r5 cascade in, r5_44 lights up one by one with the counter, r3 dims all but บ ป พ
const GL=[...Array(44)].map((_,k)=>$('gl'+k)), BPP=[25,26,29];
function grid(t){
  const r5=inS('r5',t), r44=inS('r5_44',t), r3=inS('r3',t);
  if(!(r5||r44||r3)){ show('g44',0); return; }
  show('g44',1);
  GL.forEach((el,k)=>{ let o=1, sc=1, cls='';
    if(r5){ const a=SH.r5.a+0.06+k*0.011, q=pk(t,a,24,0.55); o=clamp((t-a)/0.06); sc=0.4+0.6*q; }
    if(r44){ const a=4.90+k*0.02, on=t>=a; o=on?1:0.35; sc=on?1+0.25*Math.exp(-(t-a)*14):0.92; cls=on?'on':''; }
    if(r3){ const d=t>=12.50; if(BPP.includes(k)&&d){ cls='bpp'; sc=1+0.22*pk(t,12.50,16,0.35)-0.12*clamp(t-12.9); } else o=d?0.28:1; }
    el.className=cls; el.style.opacity=f2(o); el.style.transform=`scale(${sc.toFixed(4)})`; });
}
function counters(t){
  if(inS('r5_44',t)){ const v=Math.round(44*clamp((t-4.90)/0.88)), land=pk(t,5.78,22,0.35);
    $('c44n').textContent=String(v); show('c44',clamp((t-4.86)/0.06),`scale(${(1+0.18*Math.sin(Math.PI*clamp(land))*(t>=5.78?1:0)).toFixed(4)})`); }
  else show('c44',0);
  if(inS('r5_26',t)){ const v=Math.round(26*clamp((t-6.54)/0.38)), q=pk(t,SH.r5_26.a+0.05,18,0.5);
    $('c26n').textContent=String(v); show('cmp',1,`translateY(${f2(80*(1-q))}px)`); } else show('cmp',0);
  if(inS('r1_168',t)||(t>=SH.r1_168.a&&t<SH.r1_song.a)){ const v=Math.round(168*eo(clamp((t-29.40)/0.68))), land=t>=30.08?pk(t,30.08,20,0.3):0;
    $('c168n').textContent=String(v); show('c168',clamp((t-29.36)/0.06),`scale(${(0.9+0.1*clamp((t-29.36)/0.12)+0.16*Math.sin(Math.PI*clamp(land))).toFixed(4)})`); }
  else show('c168',0);
}
function letters(t){
  // ก on the rooster (spoken 3.72), ฮ on the owl (4.16)
  let a=null, c='';
  if(inS('r5_kai',t)&&t>=3.72){a=3.72;c='ก';} if(inS('r5_owl',t)&&t>=4.16){a=4.16;c='ฮ';}
  if(a===null){ show('bigl',0); return; }
  $('bigl-c').textContent=c; const q=pk(t,a,20,0.4);
  show('bigl',1,`scale(${(0.3+0.7*q).toFixed(4)}) rotate(${f2(-14*(1-clamp(q)))}deg)`);
  // บ ป พ pop on the voice (13.48 / 13.94 / 14.36)
  }
function bpp(t){
  if(!inS('r3_bpp',t)){ show('bpp',0); } else { show('bpp',1);
    [13.48,13.94,14.36].forEach((a,k)=>{ const q=pk(t,a,20,0.38), el=$('bp'+k);
      el.style.opacity=f2(clamp((t-a)/0.04)); el.style.transform=`scale(${(0.2+0.8*q).toFixed(4)}) translateY(${f2(-12*Math.sin(Math.max(0,t-a)*7)*Math.exp(-Math.max(0,t-a)*2))}px)`; }); }
  if(inS('r3_en',t)&&t>=15.52){ const q=pk(t,15.52,20,0.4); show('bp3',1,`scale(${(0.3+0.7*q).toFixed(4)})`); } else show('bp3',0);
}
// r4_text: English words have spaces, the Thai line is one block; at "อ่านรู้เรื่อง"-side we show where the words split
function gaps(t){
  if(!inS('r4_text',t)){ show('gap',0); return; }
  const q=pk(t,SH.r4_text.a+0.05,18,0.55); show('gap',1,`translateY(${f2(60*(1-q))}px)`);
  const th=$('gap').querySelector('.th b'), w=th.offsetWidth, x0=th.offsetLeft;
  // word ends of อย่า|อ่าน|แต่|หนังสือ measured on the rendered line (fractions of the line width)
  [0.215,0.445,0.6].forEach((f,k)=>{ const el=$('gs'+k), a=10.40+k*0.14, u=pk(t,a,22,0.5);
    el.style.left=f2(x0+f*w)+'px'; el.style.opacity=f2(clamp((t-a)/0.05)); el.style.transform=`scaleY(${u.toFixed(4)})`; });
}
function r2(t){
  if(inS('r2',t)&&t>=17.90){ show('ka',1);
    const q=pk(t,18.68,18,0.45), kb=$('ka').firstElementChild; kb.style.opacity=f2(clamp((t-18.68)/0.04)); kb.style.transform=`scale(${(0.4+0.6*q).toFixed(4)})`;
    for(let k=0;k<5;k++){ const a=17.90+k*0.09, b=19.02+k*0.08, el=$('kd'+k), num=t>=b, u=num?pk(t,b,22,0.4):pk(t,a,22,0.45);
      el.textContent=num?String(k+1):'?'; el.style.background=num?'var(--accent)':'var(--text)';
      el.style.opacity=f2(clamp((t-a)/0.04)); el.style.transform=`scale(${(num?0.6+0.4*u:u).toFixed(4)}) rotate(${f2(num?0:8*Math.sin((t-a)*9))}deg)`; } }
  else show('ka',0);
  const on=inS('r2_words',t), WT=[SH.r2_words.a,20.86,21.32,21.90,22.38], WB=[20.32,20.86,21.32,21.90,22.38];
  let cur=-1; WT.forEach((a,k)=>{ if(on&&t>=a) cur=k; });
  for(let k=0;k<5;k++){ if(k!==cur){ show('wd'+k,0); continue; } show('wd'+k,1);
    const a=WB[k], q=pk(t,a,20,0.45), wb=$('wb'+k); wb.style.opacity=t>=a?'1':'0';
    wb.style.transform=`scale(${(0.45+0.55*q).toFixed(4)}) rotate(${f2((k%2?3:-3)*(1-clamp(q)))}deg)`; }
  if(!on){ show('wdots',0); } else { show('wdots',1);
    for(let k=0;k<5;k++){ const el=$('wdt'+k), a=WB[k], done=t>=a, curk=done&&(k===4||t<WB[k+1]), u=pk(t,a,22,0.4);
      el.style.background=curk?'var(--accent2)':done?'var(--accent)':'color-mix(in srgb,var(--ink) 70%,transparent)';
      el.style.color=done?'var(--ink)':'var(--text)'; el.style.transform=`scale(${(curk?0.8+0.35*u:done?0.85:0.75).toFixed(4)})`; } }
}
function r1(t){
  if(inS('r1',t)){ show('r1dark',clamp((t-SH.r1.a)/0.1));
    const q=pk(t,25.48,16,0.4); show('big1',t>=25.48?1:0,`scale(${(0.2+0.8*q+0.03*Math.max(0,t-25.9)).toFixed(4)})`); }
  else { show('r1dark',0); show('big1',0); }
  if(inS('r1_name',t)&&t>=R1NAME){ show('ribth',clamp((t-R1NAME)/0.06)); $('ribth-p').style.transform=`translateX(${f2(40-520*(t-R1NAME))}px)`; } else show('ribth',0);
  const e=t>=SH.r1_gwr.a&&t<SH.r1_song.a;
  if(e){ const u=t-SH.r1_gwr.a, p1=$('riben1-p'), w=p1.offsetWidth;
    show('riben1',clamp(u/0.08)); p1.style.transform=`translateX(${f2(40-480*u)}px)`;
    show('riben2',clamp((u-0.1)/0.08)); $('riben2-p').style.transform=`translateX(${f2(1080-w+480*u-300)}px)`; }
  else { show('riben1',0); show('riben2',0); }
}
// karaoke: the 8 parts of the full name lit in order while "แต่เรามีเพลงไว้ร้องจำนี่แหละ" plays (30.86 -> 32.30)
const SL=[...Array(8)].map((_,k)=>$('sl'+k)), SLW=[13,15,12,9,20,20,16,27], SLT=SLW.reduce((a,b)=>a+b,0);
function song(t){
  if(!inS('r1_song',t)){ show('song',0); show('note0',0); show('note1',0); return; }
  const q=pk(t,SH.r1_song.a,18,0.55); show('song',1,`translateY(${f2(70*(1-q))}px)`);
  const t0=30.86, t1=32.26; let acc=0;
  SL.forEach((el,k)=>{ const a=t0+(t1-t0)*acc/SLT, b=t0+(t1-t0)*(acc+SLW[k])/SLT; acc+=SLW[k];
    const p=clamp((t-a)/(b-a)); el.firstElementChild.style.clipPath=`inset(-20% ${f2(100*(1-p))}% -20% 0)`; });
  [0,1].forEach(k=>{ const el=$('note'+k), u=t-SH.r1_song.a-0.15*k;
    el.style.left=el.dataset.x+'px'; el.style.top=f2(+el.dataset.y-40*u)+'px';
    show('note'+k,clamp(u/0.1),`rotate(${f2(12*Math.sin(u*6+k))}deg) scale(${(0.6+0.4*pk(t,SH.r1_song.a+0.15*k,18,0.4)).toFixed(4)})`); });
}
function cta(t){
  if(t<SH.cta.a||t>=SH.cta.b){ show('cta',0); return; }   // loop shot: flag + hook title only (frame-0 seam)
  const q=pk(t,SH.cta.a+0.04,17,0.55); show('cta',1,`translateY(${f2(120*(1-q))}px) scale(${(0.9+0.1*q).toFixed(4)})`);
  for(let k=0;k<5;k++){ const a=SH.cta.a+0.12+k*0.06, it=$('it'+k); it.style.opacity=f2(clamp((t-a)/0.08)); it.style.transform=`translateX(${f2(-60*(1-eo((t-a)/0.2)))}px)`;
    const c=32.62+k*0.22, bx=$('bx'+k), on=t>=c, u=pk(t,c,24,0.4);
    bx.style.background=on?'var(--accent)':'transparent'; bx.style.borderColor=on?'var(--ink)':'var(--text)';
    bx.firstElementChild.style.opacity=on?'1':'0'; bx.style.transform=`scale(${(on?0.7+0.3*u:1).toFixed(4)})`; }
}
function key(t){
  if(!(inS('r4',t)&&t>=8.40)){ show('key',0); return; }
  const q=pk(t,8.40,18,0.5); show('key',1,`translateY(${f2(90*(1-q))}px)`);
  $('keycap').style.transform=`scaleY(${(1-0.12*Math.exp(-Math.max(0,t-8.86)*10)*(t>=8.86?1:0)).toFixed(4)})`;
  const x=$('keyx'), u=eo((t-8.90)/0.18); x.style.opacity=t>=8.90?'1':'0'; x.style.transform=`rotate(-14deg) scaleX(${u.toFixed(4)})`;
}
function episode(t){ key(t); rank(t); grid(t); counters(t); letters(t); bpp(t); gaps(t); r2(t); r1(t); song(t); cta(t); }

// MOTION v3.8 (fx.js, inlined by build_index.py): kinetic words, impacts, cut accents, focus/counter/sticker, parallax
%%FXJS%%
function render(t){ scenes(t); title(t); captions(t); fxRender(t); episode(t); }
const proxy={_t:0}; Object.defineProperty(proxy,'t',{get(){return this._t;},set(v){this._t=v;render(v);}});
const tl=gsap.timeline({paused:true});
tl.to(proxy,{t:%%DUR%%,duration:%%DUR%%,ease:'none'},0);
render(0);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>render(proxy._t));
window.__timelines=window.__timelines||{}; window.__timelines["main"]=tl;
})();
</script>
</body></html>
