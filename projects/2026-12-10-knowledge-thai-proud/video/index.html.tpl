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
/* thai-proud (ranking 5 -> 1): colours = look variables; the Thai flag keeps its own five stripes (--fr/--fw/--fb).
   Layout bands: rank header Y 262-524, content Y 540-1000, captions Y ~1016-1245, lower band Y 1270-1530 (above 80 %) */
#eps{--fr:#A51931;--fw:#F4F5F8;--fb:#2D2A4A}
.eg{position:absolute;left:0;top:0;opacity:0;pointer-events:none;z-index:30}
.thx{font-family:var(--font),sans-serif;font-weight:900;color:var(--text);-webkit-text-stroke:.12em var(--ink);paint-order:stroke fill;white-space:nowrap;line-height:1.25}
.tflag{background:linear-gradient(var(--fr) 0 16.67%,var(--fw) 16.67% 33.33%,var(--fb) 33.33% 66.67%,var(--fw) 66.67% 83.33%,var(--fr) 83.33%);
  border-radius:12px;box-shadow:0 0 0 7px var(--ink),0 14px 0 rgba(0,0,0,.35)}
.chip{display:inline-flex;align-items:center;gap:16px;font-weight:900;line-height:1.25;white-space:nowrap;padding:6px 34px 14px;border-radius:28px;
  background:var(--accent);color:var(--ink);box-shadow:0 0 0 8px var(--ink),0 14px 0 rgba(0,0,0,.35)}
.chip.dk{background:var(--panel);color:var(--text);box-shadow:0 0 0 7px var(--accent),0 14px 0 rgba(0,0,0,.35)}
.chip svg{width:1.05em;height:1.05em;stroke-width:2.8}
.low{left:0;top:1290px;width:1080px;display:flex;justify-content:center}
.low>div{transform-origin:50% 60%}
.big{font-weight:900;line-height:1;color:var(--accent);-webkit-text-stroke:.09em var(--ink);paint-order:stroke fill;text-shadow:0 16px 0 rgba(0,0,0,.4);font-variant-numeric:tabular-nums}
/* rank header */
#rk{width:1080px;height:540px;z-index:35}
#rk-tile{position:absolute;left:56px;top:262px;width:236px;height:262px;border-radius:44px;background:var(--accent);color:var(--ink);
  box-shadow:0 0 0 9px var(--ink),0 18px 0 rgba(0,0,0,.35);display:flex;flex-direction:column;align-items:center;transform-origin:50% 60%}
#rk-tile small{font-weight:900;font-size:46px;line-height:1;margin-top:22px}
#rk-tile b{font-weight:900;font-size:204px;line-height:.92}
#rk-name{position:absolute;left:322px;top:262px;font-size:66px;transform-origin:0 50%}
#rk-prog{position:absolute;left:322px;top:400px;display:flex;gap:16px}
#rk-prog i{font-style:normal;width:86px;height:86px;border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-weight:900;font-size:58px;line-height:1;transform-origin:50% 50%}
/* hook_last: 5 4 3 2 open, 1 is a shaking ??? box */
#hl{left:0;top:740px;width:1080px;display:flex;justify-content:center;align-items:flex-end;gap:22px}
#hl div{width:168px;height:196px;border-radius:32px;background:var(--accent);color:var(--ink);display:flex;align-items:center;justify-content:center;
  font-weight:900;font-size:150px;line-height:1;box-shadow:0 0 0 8px var(--ink),0 14px 0 rgba(0,0,0,.35);transform-origin:50% 80%}
#hl #hl1{width:220px;height:250px;background:var(--panel);color:var(--accent2);font-size:96px;box-shadow:0 0 0 8px var(--accent2),0 0 50px var(--accent2)}
/* r5 year chips + r5_unesco list */
#yr .chip{font-size:64px}
#yr b{font-size:84px;line-height:1.1}
#un{left:60px;top:546px;width:960px;padding:14px 30px 22px;border-radius:40px;background:color-mix(in srgb,var(--panel) 90%,transparent);box-shadow:0 0 0 8px var(--ink),0 20px 0 rgba(0,0,0,.35)}
#un h3{font-weight:900;font-size:66px;line-height:1.3;color:var(--accent);text-align:center}
#un .row{display:flex;align-items:center;gap:24px;height:94px;margin-top:4px}
#un .row img{width:84px;height:84px;border-radius:18px;object-fit:cover;box-shadow:0 0 0 4px var(--text)}
#un .row span{flex:1;font-weight:900;font-size:58px;color:var(--text);line-height:1.3}
#un .row b{font-weight:900;font-size:60px;line-height:1.2;padding:0 22px 6px;border-radius:20px;background:var(--accent);color:var(--ink);font-variant-numeric:tabular-nums}
#unst{left:0;top:1290px;width:1080px;display:flex;justify-content:center}
#unst div{font-weight:900;font-size:76px;line-height:1.2;padding:4px 30px 12px;border-radius:24px;border:9px solid var(--accent2);color:var(--accent2);background:color-mix(in srgb,var(--ink) 70%,transparent);transform-origin:50% 50%}
/* r4_field: top-down map drawn here (no campaign photo) */
#map{width:1080px;height:1920px;z-index:29}
#map svg{position:absolute;left:0;top:0;width:1080px;height:1920px}
#pin{left:634px;top:606px}
#pin .chip{font-size:48px;padding:4px 26px 10px}
/* r4_first / r3 / r2 / r1 */
#y17{left:0;top:540px;width:1080px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 60%}
#y17 b{font-size:330px}
#nm{left:0;top:1270px;width:1080px;display:flex;flex-direction:column;align-items:center}
#nm div{padding:4px 40px 14px;border-radius:30px;background:var(--panel);box-shadow:0 0 0 8px var(--accent),0 14px 0 rgba(0,0,0,.35);text-align:center}
#nm b{display:block;font-weight:900;font-size:84px;line-height:1.3;color:var(--text)}
#nm small{display:block;font-weight:700;font-size:52px;line-height:1.2;color:var(--accent)}
#tro{left:690px;top:560px;width:300px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 60%}
#tro .ring{width:230px;height:230px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 9px var(--ink),0 16px 0 rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;color:var(--ink)}
#tro .ring svg{width:140px;height:140px;stroke-width:2.2}
#tro b{margin-top:6px;font-size:84px}
#age{left:0;top:520px;width:1080px;display:flex;justify-content:center;align-items:flex-end;gap:18px;transform-origin:50% 70%}
#age b{font-size:360px}
#age span{font-size:110px;margin-bottom:46px}
#rec{left:0;top:560px;width:1080px;display:flex;flex-direction:column;align-items:center;gap:10px}
#rec b{font-size:150px;transform-origin:50% 60%}
#rec .chip{font-size:56px}
#film{left:0;top:570px;width:1080px;display:flex;justify-content:center}
#film div{position:relative;padding:10px 70px 24px;border-radius:26px;background:var(--fw);color:var(--ink);box-shadow:0 0 0 9px var(--ink),0 18px 0 rgba(0,0,0,.35);text-align:center;transform-origin:50% 60%}
#film div:before,#film div:after{content:'';position:absolute;top:50%;width:56px;height:56px;margin-top:-28px;border-radius:50%;background:var(--ink)}
#film div:before{left:-28px} #film div:after{right:-28px}
#film small{display:block;font-weight:700;font-size:46px;line-height:1.3;border-bottom:5px dashed var(--ink);margin-bottom:6px}
#film b{display:block;font-weight:900;font-size:150px;line-height:1.15}
#money{left:0;top:540px;width:1080px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 60%}
#money b{font-size:230px}
#money span{font-size:96px;margin-top:-4px}
#first{left:0;top:560px;width:1080px;display:flex;flex-direction:column;align-items:center;gap:8px}
#first .tflag{width:200px;height:134px;transform-origin:50% 80%}
#first .l1{font-size:108px;transform-origin:50% 60%}
#first .l2{font-size:128px;color:var(--accent);transform-origin:50% 60%}
#o15{left:130px;top:520px;width:820px;display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
#o15 i{display:block;height:58px;border-radius:12px;background:color-mix(in srgb,var(--text) 88%,transparent);box-shadow:0 0 0 5px var(--ink);transform-origin:50% 50%}
#o15 i.th{background:linear-gradient(var(--fr) 0 16.67%,var(--fw) 16.67% 33.33%,var(--fb) 33.33% 66.67%,var(--fw) 66.67% 83.33%,var(--fr) 83.33%);box-shadow:0 0 0 7px var(--accent),0 0 40px var(--accent)}
#o15n{left:0;top:600px;width:1080px;display:flex;justify-content:center}
#oscar .chip{font-size:56px}
#b1{left:0;top:440px;width:1080px;display:flex;justify-content:center;transform-origin:50% 60%}
#b1 b{font-size:560px;color:var(--accent);text-shadow:0 0 90px var(--accent)}
#qq .chip{font-size:110px;padding:0 60px 14px}
#card{left:0;top:470px;width:1080px;display:flex;flex-direction:column;align-items:center;gap:6px}
#card .tflag{width:270px;height:180px;margin-bottom:18px}
#card .n1{font-size:230px;color:var(--accent);line-height:1.15}
#card .n2{font-size:92px}
#med{left:358px;top:460px;width:364px;height:509px;transform-origin:50% 50%}
#med img{width:364px;height:509px}
#med .eng{position:absolute;left:0;top:262px;width:364px;text-align:center;font-weight:900;font-size:88px;line-height:1.2;color:color-mix(in srgb,var(--ink) 75%,var(--accent))}
#med .shine{position:absolute;left:52px;top:200px;width:260px;height:260px;border-radius:50%;overflow:hidden}
#med .shine i{position:absolute;left:-120px;top:-40px;width:70px;height:360px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.85),rgba(255,255,255,0));transform:rotate(25deg)}
#g4{left:40px;top:540px;width:1000px;display:flex;justify-content:space-between}
#g4 div{width:236px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 100%}
#g4 img{width:200px;height:280px}
#g4 b{font-size:66px;margin-top:-6px}
#p9{left:195px;top:520px;width:690px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px 30px}
#p9 div{width:210px;height:150px;border-radius:30px;background:color-mix(in srgb,var(--panel) 92%,transparent);box-shadow:0 0 0 6px var(--ink);display:flex;align-items:center;justify-content:center;color:var(--text);transform-origin:50% 60%}
#p9 div svg{width:110px;height:110px;stroke-width:2.4}
#p9 div.th{background:linear-gradient(var(--fr) 0 16.67%,var(--fw) 16.67% 33.33%,var(--fb) 33.33% 66.67%,var(--fw) 66.67% 83.33%,var(--fr) 83.33%);color:var(--ink);box-shadow:0 0 0 9px var(--accent),0 0 60px var(--accent)}
#w9 div{display:flex;flex-direction:column;align-items:center;padding:4px 40px 14px}
#w9 b{font-weight:900;font-size:80px;line-height:1.25}
#w9 small{font-weight:700;font-size:46px;line-height:1.2}
#cbox{left:60px;top:1280px;width:960px;height:170px;padding:0 26px;border-radius:44px;background:var(--fw);box-shadow:0 0 0 9px var(--ink),0 20px 0 rgba(0,0,0,.35);display:flex;align-items:center;gap:22px}
#cbox .av{flex:none;width:110px;height:110px;border-radius:50%;background:var(--accent2);color:var(--ink);display:flex;align-items:center;justify-content:center}
#cbox .av svg{width:66px;height:66px;stroke-width:2.6}
#cbox .tx{flex:1;position:relative;height:110px;overflow:hidden}
#cbox .tx p{position:absolute;left:0;top:10px;font-weight:700;font-size:62px;line-height:1.3;white-space:nowrap;color:var(--ink)}
#cbox .tx p.ph{color:color-mix(in srgb,var(--ink) 40%,var(--fw))}
#cbox .tx i{position:absolute;top:22px;width:7px;height:70px;background:var(--ink)}
#cbox .go{flex:none;padding:8px 30px 16px;border-radius:30px;background:var(--accent);color:var(--ink);font-weight:900;font-size:58px;line-height:1.2;box-shadow:0 0 0 6px var(--ink);transform-origin:50% 50%}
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
<div id="rk" class="eg"><div id="rk-tile"><small>อันดับ</small><b id="rk-n">5</b></div><div id="rk-name" class="thx">มรดกยูเนสโก</div><div id="rk-prog"><i id="rp5">5</i><i id="rp4">4</i><i id="rp3">3</i><i id="rp2">2</i><i id="rp1">1</i></div></div>
<div id="hl" class="eg"><div id="hl5">5</div><div id="hl4">4</div><div id="hl3">3</div><div id="hl2">2</div><div id="hl1">???</div></div>
<div id="yr" class="eg low"><div class="chip dk" id="yrc"><span>ยูเนสโก</span><b id="yrn">2024</b></div></div>
<div id="un" class="eg"><h3>มรดกวัฒนธรรม ยูเนสโก</h3>
<div class="row" id="un0"><img src="assets/th_tomyum.jpg" alt=""/><span>ต้มยำกุ้ง</span><b>2024</b></div>
<div class="row" id="un1"><img src="assets/th_song.jpg" alt=""/><span>สงกรานต์</span><b>2023</b></div>
<div class="row" id="un2"><img src="assets/th_nuad.jpg" alt=""/><span>นวดไทย</span><b>2019</b></div>
<div class="row" id="un3"><img src="assets/th_khon.jpg" alt=""/><span>โขน</span><b>2018</b></div></div>
<div id="unst" class="eg"><div>ครบ 4 ✓</div></div>
<div id="map" class="eg"><svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
<defs><filter id="grit" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/><feComposite in2="SourceGraphic" operator="in"/><feBlend in2="SourceGraphic" mode="multiply"/></filter></defs>
<g filter="url(#grit)"><rect x="0" y="0" width="1080" height="1920" fill="#4a4743"/>
<g id="roofs"><rect x="-14" y="-14" width="178" height="135" rx="4" fill="#5d6670"/><rect x="-4" y="-4" width="79" height="115" fill="rgba(255,255,255,.08)"/><rect x="176" y="-14" width="177" height="135" rx="4" fill="#8a8580"/><rect x="186" y="-4" width="78" height="115" fill="rgba(255,255,255,.08)"/><rect x="365" y="-14" width="133" height="135" rx="4" fill="#5d6670"/><rect x="510" y="-14" width="169" height="135" rx="4" fill="#7b5b4a"/><rect x="520" y="-4" width="74" height="115" fill="rgba(255,255,255,.08)"/><rect x="691" y="-14" width="106" height="135" rx="4" fill="#7b5b4a"/><rect x="701" y="-4" width="43" height="115" fill="rgba(255,255,255,.08)"/><rect x="809" y="-14" width="171" height="135" rx="4" fill="#6d6a66"/><rect x="992" y="-14" width="118" height="135" rx="4" fill="#5d6670"/><rect x="-14" y="159" width="88" height="161" rx="4" fill="#6d6a66"/><rect x="86" y="159" width="76" height="161" rx="4" fill="#6d6a66"/><rect x="96" y="169" width="28" height="141" fill="rgba(255,255,255,.08)"/><rect x="174" y="159" width="180" height="161" rx="4" fill="#8a8580"/><rect x="366" y="159" width="167" height="161" rx="4" fill="#5d6670"/><rect x="376" y="169" width="73" height="141" fill="rgba(255,255,255,.08)"/><rect x="545" y="159" width="143" height="161" rx="4" fill="#8a8580"/><rect x="700" y="159" width="149" height="161" rx="4" fill="#4f5b63"/><rect x="710" y="169" width="64" height="141" fill="rgba(255,255,255,.08)"/><rect x="861" y="159" width="152" height="161" rx="4" fill="#5a5752"/><rect x="871" y="169" width="66" height="141" fill="rgba(255,255,255,.08)"/><rect x="1025" y="159" width="103" height="161" rx="4" fill="#9a948c"/><rect x="-14" y="332" width="100" height="168" rx="4" fill="#6e4f45"/><rect x="98" y="332" width="133" height="168" rx="4" fill="#4f5b63"/><rect x="108" y="342" width="56" height="148" fill="rgba(255,255,255,.08)"/><rect x="243" y="332" width="140" height="168" rx="4" fill="#5a5752"/><rect x="253" y="342" width="60" height="148" fill="rgba(255,255,255,.08)"/><rect x="395" y="332" width="176" height="168" rx="4" fill="#4f5b63"/><rect x="405" y="342" width="78" height="148" fill="rgba(255,255,255,.08)"/><rect x="583" y="332" width="70" height="168" rx="4" fill="#6d6a66"/><rect x="593" y="342" width="25" height="148" fill="rgba(255,255,255,.08)"/><rect x="665" y="332" width="186" height="168" rx="4" fill="#6d6a66"/><rect x="675" y="342" width="83" height="148" fill="rgba(255,255,255,.08)"/><rect x="863" y="332" width="158" height="168" rx="4" fill="#9a948c"/><rect x="873" y="342" width="69" height="148" fill="rgba(255,255,255,.08)"/><rect x="1033" y="332" width="140" height="168" rx="4" fill="#8a8580"/><rect x="-14" y="512" width="79" height="121" rx="4" fill="#4f5b63"/><rect x="-4" y="522" width="29" height="101" fill="rgba(255,255,255,.08)"/><rect x="679" y="512" width="85" height="121" rx="4" fill="#8a8580"/><rect x="776" y="512" width="69" height="121" rx="4" fill="#6d6a66"/><rect x="786" y="522" width="24" height="101" fill="rgba(255,255,255,.08)"/><rect x="857" y="512" width="130" height="121" rx="4" fill="#7b5b4a"/><rect x="999" y="512" width="92" height="121" rx="4" fill="#5d6670"/><rect x="1103" y="512" width="161" height="121" rx="4" fill="#7b5b4a"/><rect x="1113" y="522" width="70" height="101" fill="rgba(255,255,255,.08)"/><rect x="-14" y="645" width="118" height="92" rx="4" fill="#9a948c"/><rect x="955" y="645" width="181" height="92" rx="4" fill="#6d6a66"/><rect x="965" y="655" width="80" height="72" fill="rgba(255,255,255,.08)"/><rect x="1013" y="749" width="166" height="155" rx="4" fill="#6e4f45"/><rect x="-14" y="916" width="77" height="87" rx="4" fill="#5a5752"/><rect x="-4" y="926" width="28" height="67" fill="rgba(255,255,255,.08)"/><rect x="997" y="916" width="126" height="87" rx="4" fill="#7b5b4a"/><rect x="-14" y="1015" width="85" height="151" rx="4" fill="#9a948c"/><rect x="-4" y="1025" width="32" height="131" fill="rgba(255,255,255,.08)"/><rect x="83" y="1015" width="87" height="151" rx="4" fill="#4f5b63"/><rect x="182" y="1015" width="172" height="151" rx="4" fill="#8a8580"/><rect x="1000" y="1015" width="138" height="151" rx="4" fill="#8a8580"/><rect x="-14" y="1178" width="145" height="139" rx="4" fill="#5a5752"/><rect x="-4" y="1188" width="62" height="119" fill="rgba(255,255,255,.08)"/><rect x="143" y="1178" width="81" height="139" rx="4" fill="#5a5752"/><rect x="153" y="1188" width="30" height="119" fill="rgba(255,255,255,.08)"/><rect x="236" y="1178" width="100" height="139" rx="4" fill="#8a8580"/><rect x="348" y="1178" width="118" height="139" rx="4" fill="#4f5b63"/><rect x="358" y="1188" width="49" height="119" fill="rgba(255,255,255,.08)"/><rect x="478" y="1178" width="183" height="139" rx="4" fill="#5d6670"/><rect x="488" y="1188" width="81" height="119" fill="rgba(255,255,255,.08)"/><rect x="673" y="1178" width="90" height="139" rx="4" fill="#5a5752"/><rect x="683" y="1188" width="35" height="119" fill="rgba(255,255,255,.08)"/><rect x="775" y="1178" width="129" height="139" rx="4" fill="#5a5752"/><rect x="785" y="1188" width="54" height="119" fill="rgba(255,255,255,.08)"/><rect x="916" y="1178" width="185" height="139" rx="4" fill="#8a8580"/><rect x="-14" y="1329" width="120" height="112" rx="4" fill="#5d6670"/><rect x="-4" y="1339" width="50" height="92" fill="rgba(255,255,255,.08)"/><rect x="118" y="1329" width="73" height="112" rx="4" fill="#7b5b4a"/><rect x="128" y="1339" width="26" height="92" fill="rgba(255,255,255,.08)"/><rect x="203" y="1329" width="135" height="112" rx="4" fill="#7b5b4a"/><rect x="213" y="1339" width="57" height="92" fill="rgba(255,255,255,.08)"/><rect x="350" y="1329" width="85" height="112" rx="4" fill="#5d6670"/><rect x="447" y="1329" width="152" height="112" rx="4" fill="#7b5b4a"/><rect x="611" y="1329" width="186" height="112" rx="4" fill="#6d6a66"/><rect x="621" y="1339" width="83" height="92" fill="rgba(255,255,255,.08)"/><rect x="809" y="1329" width="113" height="112" rx="4" fill="#4f5b63"/><rect x="934" y="1329" width="70" height="112" rx="4" fill="#5a5752"/><rect x="944" y="1339" width="25" height="92" fill="rgba(255,255,255,.08)"/><rect x="1016" y="1329" width="161" height="112" rx="4" fill="#4f5b63"/><rect x="1026" y="1339" width="70" height="92" fill="rgba(255,255,255,.08)"/><rect x="-14" y="1453" width="125" height="87" rx="4" fill="#6e4f45"/><rect x="123" y="1453" width="183" height="87" rx="4" fill="#7b5b4a"/><rect x="318" y="1453" width="185" height="87" rx="4" fill="#6e4f45"/><rect x="328" y="1463" width="82" height="67" fill="rgba(255,255,255,.08)"/><rect x="515" y="1453" width="155" height="87" rx="4" fill="#5d6670"/><rect x="682" y="1453" width="179" height="87" rx="4" fill="#9a948c"/><rect x="873" y="1453" width="71" height="87" rx="4" fill="#5d6670"/><rect x="956" y="1453" width="147" height="87" rx="4" fill="#9a948c"/><rect x="966" y="1463" width="63" height="67" fill="rgba(255,255,255,.08)"/><rect x="-14" y="1552" width="77" height="155" rx="4" fill="#5a5752"/><rect x="-4" y="1562" width="28" height="135" fill="rgba(255,255,255,.08)"/><rect x="75" y="1552" width="82" height="155" rx="4" fill="#4f5b63"/><rect x="169" y="1552" width="161" height="155" rx="4" fill="#6e4f45"/><rect x="179" y="1562" width="70" height="135" fill="rgba(255,255,255,.08)"/><rect x="342" y="1552" width="162" height="155" rx="4" fill="#5d6670"/><rect x="352" y="1562" width="71" height="135" fill="rgba(255,255,255,.08)"/><rect x="516" y="1552" width="175" height="155" rx="4" fill="#5a5752"/><rect x="703" y="1552" width="133" height="155" rx="4" fill="#6d6a66"/><rect x="713" y="1562" width="56" height="135" fill="rgba(255,255,255,.08)"/><rect x="848" y="1552" width="79" height="155" rx="4" fill="#5d6670"/><rect x="858" y="1562" width="29" height="135" fill="rgba(255,255,255,.08)"/><rect x="939" y="1552" width="157" height="155" rx="4" fill="#5a5752"/><rect x="949" y="1562" width="68" height="135" fill="rgba(255,255,255,.08)"/><rect x="-14" y="1745" width="185" height="162" rx="4" fill="#5d6670"/><rect x="-4" y="1755" width="82" height="142" fill="rgba(255,255,255,.08)"/><rect x="183" y="1745" width="69" height="162" rx="4" fill="#6e4f45"/><rect x="193" y="1755" width="24" height="142" fill="rgba(255,255,255,.08)"/><rect x="264" y="1745" width="154" height="162" rx="4" fill="#8a8580"/><rect x="430" y="1745" width="164" height="162" rx="4" fill="#6e4f45"/><rect x="606" y="1745" width="124" height="162" rx="4" fill="#5d6670"/><rect x="742" y="1745" width="109" height="162" rx="4" fill="#9a948c"/><rect x="863" y="1745" width="93" height="162" rx="4" fill="#9a948c"/><rect x="968" y="1745" width="164" height="162" rx="4" fill="#8a8580"/><rect x="-14" y="1919" width="142" height="106" rx="4" fill="#6e4f45"/><rect x="-4" y="1929" width="61" height="86" fill="rgba(255,255,255,.08)"/><rect x="140" y="1919" width="85" height="106" rx="4" fill="#5d6670"/><rect x="150" y="1929" width="32" height="86" fill="rgba(255,255,255,.08)"/><rect x="237" y="1919" width="182" height="106" rx="4" fill="#6d6a66"/><rect x="431" y="1919" width="103" height="106" rx="4" fill="#7b5b4a"/><rect x="441" y="1929" width="41" height="86" fill="rgba(255,255,255,.08)"/><rect x="546" y="1919" width="128" height="106" rx="4" fill="#4f5b63"/><rect x="686" y="1919" width="174" height="106" rx="4" fill="#9a948c"/><rect x="696" y="1929" width="77" height="86" fill="rgba(255,255,255,.08)"/><rect x="872" y="1919" width="134" height="106" rx="4" fill="#5d6670"/><rect x="1018" y="1919" width="159" height="106" rx="4" fill="#5d6670"/><rect x="1028" y="1929" width="69" height="86" fill="rgba(255,255,255,.08)"/></g>
<polygon id="fgrass" points="150,600 620,600 620,700 930,700 930,1000 450,1000 450,900 150,900" fill="#3f8f3a"/></g>
<g id="flines" fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round" stroke-linecap="round">
<polygon pathLength="1" points="150,600 620,600 620,700 930,700 930,1000 450,1000 450,900 150,900"/>
<line pathLength="1" x1="540" y1="600" x2="540" y2="1000"/>
<circle pathLength="1" cx="540" cy="800" r="70"/>
<polyline pathLength="1" points="150,680 250,680 250,820 150,820"/>
<polyline pathLength="1" points="930,780 830,780 830,920 930,920"/>
</g>
<g id="goals" stroke="#fff" stroke-width="7" fill="none"><rect x="128" y="722" width="22" height="56"/><rect x="930" y="822" width="22" height="56"/></g>
<circle id="ball" cx="540" cy="800" r="17" fill="#fff" stroke="#111" stroke-width="5"/>
</svg></div>
<div id="pin" class="eg"><div class="chip"><svg viewBox="0 0 24 24"><use href="#ic-map-pin"/></svg>คลองเตย</div></div>
<div id="gp" class="eg low"><div class="chip" style="font-size:58px"><svg viewBox="0 0 24 24"><use href="#ic-trophy"/></svg>รางวัลสูงสุด สาขาดีไซน์</div></div>
<div id="y17" class="eg"><b class="big">2017</b></div>
<div id="f17" class="eg low"><div class="chip" style="font-size:66px">ครั้งแรกของไทย</div></div>
<div id="nm" class="eg"><div><b>รัชนก อินทนนท์</b><small>น้องเมย์ · แบดมินตัน</small></div></div>
<div id="tro" class="eg"><div class="ring"><svg viewBox="0 0 24 24"><use href="#ic-trophy"/></svg></div><b class="thx">2013</b></div>
<div id="age" class="eg"><b class="big" id="agen">0</b><span class="thx">ปี</span></div>
<div id="agec" class="eg low"><div class="chip" style="font-size:62px">แชมป์โลก 2013</div></div>
<div id="rec" class="eg"><b class="big" id="recb">18 ปี 6 เดือน</b><div class="chip dk" id="recc">สถิติแชมป์โลกหญิงเดี่ยว</div></div>
<div id="film" class="eg"><div><small>หนังไทย</small><b>หลานม่า</b></div></div>
<div id="money" class="eg"><b class="big" id="moneyn">0</b><span class="thx">ล้านบาท</span></div>
<div id="moneyc" class="eg low"><div class="chip dk" style="font-size:60px">รายได้ทั่วโลก</div></div>
<div id="first" class="eg"><div class="tflag" id="fflag"></div><b class="thx l1" id="fl1">หนังไทย</b><b class="thx l2" id="fl2">เรื่องแรก!</b></div>
<div id="o15" class="eg"><i id="o0"></i><i id="o1"></i><i id="o2"></i><i id="o3"></i><i id="o4"></i><i id="o5"></i><i id="o6"></i><i id="o7"></i><i id="o8"></i><i id="o9"></i><i id="o10"></i><i id="o11"></i><i id="o12"></i><i id="o13"></i><i id="o14"></i></div>
<div id="oscar" class="eg low"><div class="chip">สาขาภาพยนตร์นานาชาติ</div></div>
<div id="b1" class="eg"><b class="big">1</b></div>
<div id="qq" class="eg low"><div class="chip dk">???</div></div>
<div id="card" class="eg"><div class="tflag"></div><b class="thx n1">นิปุณ</b><b class="thx n2">พิทิมานะอารีย์</b></div>
<div id="cardc" class="eg low"><div class="chip" style="font-size:64px">คณิตศาสตร์โอลิมปิก</div></div>
<div id="med" class="eg"><img src="assets/medal.png" alt=""/><div class="eng">IMO</div><div class="shine"><i id="medsh"></i></div></div>
<div id="medc" class="eg low"><div class="chip" style="font-size:64px">เหรียญทอง IMO</div></div>
<div id="g4" class="eg"><div id="g40"><img src="assets/medal.png" alt=""/><b class="thx">2011</b></div><div id="g41"><img src="assets/medal.png" alt=""/><b class="thx">2012</b></div><div id="g42"><img src="assets/medal.png" alt=""/><b class="thx">2013</b></div><div id="g43"><img src="assets/medal.png" alt=""/><b class="thx">2014</b></div></div>
<div id="p9" class="eg"><div id="p0"><svg viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div id="p1"><svg viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div id="p2"><svg viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div id="p3"><svg viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div id="p4" class="th"><svg viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div id="p5"><svg viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div id="p6"><svg viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div id="p7"><svg viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div id="p8"><svg viewBox="0 0 24 24"><use href="#ic-user"/></svg></div></div>
<div id="w9" class="eg low"><div class="chip"><b>ทั้งโลกมีแค่ 9 คน</b><small>ที่ได้ทอง 4 ครั้งขึ้นไป</small></div></div>
<div id="cbox" class="eg"><div class="av"><svg viewBox="0 0 24 24"><use href="#ic-message-circle"/></svg></div><div class="tx"><p class="ph" id="cph">เขียนความคิดเห็น...</p><p id="ctx"></p><i id="ccur"></i></div><div class="go" id="cgo">ส่ง</div></div>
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
// EPISODE MOTION (thai-proud ranking 5 -> 1). Shot times = shots-th.json (SC); word times = assets/audio/words.json
// (numbers below). Planning room 2026-12-10: nothing says นิปุณ / โอลิมปิก / คณิต before 27.20 s (the spoken name).
const SH={}; SC.forEach(s=>{SH[s.id]=s;});
const inS=(id,t)=>t>=SH[id].a&&t<SH[id].b;
const pk=(t,a,w=18,z=0.5)=>t<a?0:S(t-a,w,z);
const show=(id,o,tf)=>{const e=$(id); e.style.opacity=f2(clamp(o)); if(tf!==undefined) e.style.transform=tf;};
const pop=(id,t,a,w=20,z=0.45,from=0.3)=>{ if(t<a){show(id,0);return 0;} const q=pk(t,a,w,z); show(id,clamp((t-a)/0.05),`scale(${(from+(1-from)*q).toFixed(4)})`); return q; };
const shake=(t,a,amp=6,f=38)=>t<a?0:amp*Math.sin((t-a)*f);
const RK=[[3.74,5,'มรดกยูเนสโก'],[9.86,4,'สนามบอลคลองเตย'],[15.06,3,'น้องเมย์ รัชนก'],[20.20,2,'หนังหลานม่า'],[26.36,1,'???']];
const R1NAME=27.20;
let lastName='';
function rank(t){
  let cur=null; RK.forEach(r=>{if(t>=r[0]) cur=r;});
  if(!cur||t>=SH.cta.a||inS('bridge',t)||inS('r1',t)){ show('rk',0); return; }
  const [a0,n,name0]=cur, a=(n===1)?SH.r1_nipun.a:a0, p=pk(t,a,17,0.45), name=(n===1&&t>=R1NAME)?'นิปุณ':name0;
  show('rk',1); $('rk-n').textContent=String(n);
  if(name!==lastName){ $('rk-name').textContent=name; lastName=name; }
  $('rk-tile').style.transform=`scale(${(0.25+0.75*p).toFixed(4)}) rotate(${f2(-4-40*(1-clamp(p)))}deg)`;
  const na=a+0.08, np=eo((t-na)/0.22);
  $('rk-name').style.opacity=f2(clamp((t-na)/0.08)); $('rk-name').style.transform=`translateX(${f2(-50*(1-np))}px) scale(${(0.85+0.15*np).toFixed(4)})`;
  [5,4,3,2,1].forEach(k=>{ const el=$('rp'+k);
    if(k===n){ const q=pk(t,a+0.1,20,0.4); el.style.background='var(--accent2)'; el.style.color='var(--ink)'; el.style.boxShadow='0 0 0 6px var(--ink)';
      el.style.transform=`scale(${(0.6+0.55*q).toFixed(4)})`; el.style.opacity='1'; }
    else if(k>n){ el.style.background='var(--accent)'; el.style.color='var(--ink)'; el.style.boxShadow='0 0 0 5px var(--ink)'; el.style.transform='scale(0.82)'; el.style.opacity='0.9'; }
    else { el.style.background='color-mix(in srgb,var(--ink) 55%,transparent)'; el.style.color='var(--text)'; el.style.boxShadow='inset 0 0 0 5px var(--text)'; el.style.transform='scale(0.82)'; el.style.opacity='0.85'; } });
}
// hook_last: 5 4 3 2 pop on "แต่ข้อสุดท้าย", the ??? box of 1 shakes from "น้อยคนจะรู้"
function hookLast(t){
  if(!inS('hook_last',t)){ show('hl',0); return; } show('hl',1);
  [5,4,3,2].forEach((n,k)=>{ const a=2.06+k*0.09, el=$('hl'+n), q=pk(t,a,22,0.42);
    el.style.opacity=f2(clamp((t-a)/0.04)); el.style.transform=`translateY(${f2(-10*Math.sin(t*3+k))}px) scale(${(0.2+0.8*q).toFixed(4)})`; });
  const a=2.42, el=$('hl1'), q=pk(t,a,18,0.4);
  el.style.opacity=f2(clamp((t-a)/0.04)); el.style.transform=`rotate(${f2(shake(t,2.60,4,40))}deg) scale(${(0.2+0.8*q+0.05*Math.sin(Math.max(0,t-2.6)*9)).toFixed(4)})`;
}
// r5: UNESCO year on each real picture, on its word
const YR=[['r5',4.82,'2024'],['r5_song',5.52,'2023'],['r5_nuad',6.10,'2019'],['r5_khon',6.68,'2018']];
function years(t){
  const y=YR.find(r=>inS(r[0],t)&&t>=r[1]);
  if(!y){ show('yr',0); return; }
  $('yrn').textContent=y[2]; show('yr',1); const q=pk(t,y[1],22,0.45);
  $('yrc').style.transform=`rotate(${f2(-3+2*Math.sin(t*4))}deg) scale(${(0.4+0.6*q).toFixed(4)})`;
}
function unesco(t){
  if(!inS('r5_unesco',t)){ show('un',0); show('unst',0); return; }
  const q=pk(t,SH.r5_unesco.a,18,0.55); show('un',1,`translateY(${f2(70*(1-q))}px)`);
  for(let k=0;k<4;k++){ const a=7.40+k*0.32, el=$('un'+k), u=eo((t-a)/0.2), b=el.lastElementChild, v=pk(t,a+0.12,22,0.4);
    el.style.opacity=f2(clamp((t-a)/0.06)); el.style.transform=`translateX(${f2(-90*(1-u))}px)`; b.style.display='inline-block'; b.style.transform=`scale(${(0.3+0.7*v).toFixed(4)})`; }
  const st=9.34; if(t<st) show('unst',0); else { const s=pk(t,st,20,0.4); show('unst',1); $('unst').firstElementChild.style.transform=`rotate(-5deg) scale(${(2.2-1.2*s).toFixed(4)})`; }
}
// r4_field: the oddly shaped pitch between buildings, lines drawn on, pin on "คลองเตย", a ball rolls to the goal
const FL=[...$('flines').children];
function field(t){
  const on=inS('r4_field',t);
  if(!on){ show('map',0); show('pin',0); return; }
  const u=t-SH.r4_field.a; show('map',1,`translateY(${f2(-30*u)}px)`);
  $('fgrass').style.opacity=f2(clamp((u-0.05)/0.3));
  FL.forEach((el,k)=>{ const a=SH.r4_field.a+0.1+k*0.16; el.style.strokeDasharray='1 1'; el.style.strokeDashoffset=f2(1-eio((t-a)/0.42)).toString(); });
  $('goals').style.opacity=f2(clamp((t-11.4)/0.1));
  const b=$('ball'), r=clamp((t-12.50)/0.62), e=eio(r);
  b.style.opacity=t>=11.5?'1':'0';
  b.setAttribute('cx',f2(540+(918-540)*e)); b.setAttribute('cy',f2(800+(850-800)*e-60*Math.sin(Math.PI*e)));
  if(t<11.84) show('pin',0); else { const q=pk(t,11.84,20,0.45); show('pin',1,`translateY(${f2(-30*u-24*(1-q))}px) scale(${(0.4+0.6*q).toFixed(4)})`); }
}
function cannes(t){
  if(inS('r4_gp',t)) pop('gp',t,13.32,20,0.45,0.4); else show('gp',0);
  if(inS('r4_first',t)){ const q=pk(t,14.28,24,0.35); show('y17',clamp((t-14.28)/0.03),`scale(${(1.9-0.9*q).toFixed(4)})`); pop('f17',t,14.44,22,0.45,0.4); }
  else { show('y17',0); show('f17',0); }
}
function ratchanok(t){
  if(inS('r3',t)&&t>=15.72){ const q=pk(t,15.72,18,0.55); show('nm',1,`translateY(${f2(120*(1-q))}px)`); } else show('nm',0);
  if(inS('r3',t)) pop('tro',t,16.72,20,0.4,0.2); else show('tro',0);
  if(inS('r3_age',t)){ const v=Math.round(18*eo(clamp((t-17.56)/0.62))), land=pk(t,18.18,22,0.3);
    $('agen').textContent=String(v); show('age',clamp((t-17.52)/0.05),`scale(${(1+0.14*Math.sin(Math.PI*clamp(land))*(t>=18.18?1:0)).toFixed(4)})`);
    pop('agec',t,17.74,22,0.45,0.4); }
  else { show('age',0); show('agec',0); }
  if(inS('r3_young',t)){ show('rec',1); const q=pk(t,18.56,22,0.4); $('recb').style.transform=`scale(${(0.3+0.7*q).toFixed(4)})`; $('recb').style.opacity=t>=18.56?'1':'0';
    const c=pk(t,19.16,20,0.45); $('recc').style.opacity=t>=19.16?'1':'0'; $('recc').style.transform=`rotate(${f2(-3*(1-c)+1.5*Math.sin(t*3))}deg) scale(${(0.4+0.6*c).toFixed(4)})`; }
  else show('rec',0);
}
function lahnma(t){
  if(inS('r2',t)&&t>=20.98){ const q=pk(t,20.98,18,0.45); show('film',1); $('film').firstElementChild.style.transform=`rotate(${f2(-6*(1-q)+2*Math.sin((t-21)*2.4))}deg) scale(${(0.3+0.7*q).toFixed(4)})`; } else show('film',0);
  if(inS('r2_money',t)){ const r=eo(clamp((t-22.26)/0.58)), v=Math.round(2000*r), land=pk(t,22.84,22,0.3);
    $('moneyn').textContent=v.toLocaleString('en-US')+(r>=1?'+':''); show('money',clamp((t-22.22)/0.05),`scale(${(1+0.12*Math.sin(Math.PI*clamp(land))*(t>=22.84?1:0)).toFixed(4)})`);
    pop('moneyc',t,22.40,22,0.45,0.4); }
  else { show('money',0); show('moneyc',0); }
  if(inS('r2_first',t)){ show('first',1);
    [['fflag',23.24],['fl1',23.46],['fl2',23.76]].forEach(([id,a])=>{ const q=pk(t,a,22,0.4), el=$(id); el.style.opacity=t>=a?'1':'0';
      el.style.transform=`rotate(${f2((id==='fl2'?-3:0)*(1)+(id==='fflag'?3*Math.sin((t-a)*4):0))}deg) scale(${((id==='fl2'?1.8-0.8*q:0.3+0.7*q)).toFixed(4)})`; }); }
  else show('first',0);
  if(inS('r2_oscar',t)){ show('o15',1);
    for(let k=0;k<15;k++){ const a=24.62+k*0.03, el=$('o'+k), q=pk(t,a,22,0.45), th=k===7&&t>=25.30, s=th?pk(t,25.30,18,0.35):0;
      el.className=th?'th':''; el.style.opacity=f2(clamp((t-a)/0.04)); el.style.transform=`scale(${(0.2+0.8*q+0.25*Math.sin(Math.PI*clamp(s))).toFixed(4)})`; }
    pop('oscar',t,25.58,20,0.45,0.4); }
  else { show('o15',0); show('oscar',0); }
}
function bridge(t){
  if(!inS('bridge',t)){ show('b1',0); show('qq',0); return; }
  const q=pk(t,26.36,24,0.35); show('b1',clamp((t-26.36)/0.03),`scale(${(2.2-1.2*q+0.02*(t-26.36)).toFixed(4)})`);
  if(t>=26.60){ const s=pk(t,26.60,20,0.45); show('qq',1,`rotate(${f2(shake(t,26.7,5,44))}deg) scale(${(0.4+0.6*s).toFixed(4)})`); } else show('qq',0);
}
function nipun(t){
  if(inS('r1',t)&&t>=R1NAME){ show('card',1); const els=$('card').children;
    [0,1,2].forEach(k=>{ const a=R1NAME+k*0.07, q=pk(t,a,22,0.42); els[k].style.opacity=t>=a?'1':'0'; els[k].style.transform=`scale(${(0.4+0.6*q).toFixed(4)})`; });
    pop('cardc',t,27.40,22,0.45,0.4); }
  else { show('card',0); show('cardc',0); }
  if(inS('r1_nipun',t)){ const a=27.86, q=pk(t,a,14,0.5), ry=t<a?90:90*(1-eo((t-a)/0.5))*Math.cos((t-a)*3);
    show('med',t>=a?1:0,`perspective(900px) rotateY(${f2(ry)}deg) scale(${(0.5+0.5*q).toFixed(4)}) translateY(${f2(8*Math.sin((t-a)*2.6))}px)`);
    $('medsh').style.transform=`translateX(${f2(460*eio((t-28.52)/0.42))}px) rotate(25deg)`;
    pop('medc',t,28.46,22,0.45,0.4); }
  else { show('med',0); show('medc',0); }
  if(inS('r1_gold',t)){ show('g4',1);
    for(let k=0;k<4;k++){ const a=29.60+k*0.10, el=$('g4'+k), q=pk(t,a,24,0.38); el.style.opacity=t>=a?'1':'0';
      el.style.transform=`translateY(${f2(-160*(1-q))}px) scale(${(0.6+0.4*q).toFixed(4)})`; } }
  else show('g4',0);
  if(inS('r1_world',t)){ show('p9',1);
    for(let k=0;k<9;k++){ const a=30.40+k*0.05, el=$('p'+k), q=pk(t,a,22,0.45), th=k===4, s=th&&t>=30.98?0.08*(1-Math.cos((t-30.98)*7)):0;
      el.style.opacity=f2(clamp((t-a)/0.05)*(th||t<30.98?1:1-0.45*clamp((t-30.98)/0.3))); el.style.transform=`scale(${(0.2+0.8*q+s).toFixed(4)})`; }
    pop('w9',t,31.64,20,0.45,0.4); }
  else { show('p9',0); show('w9',0); }
}
// cta: a comment box on the flag, typing on "ยังมีเรื่องไหน...", the send button pops on "พิมพ์มาเลย"
const CT=['ข้','อ',' ','6',' ','ข','อ','ง','ฉั','น','คื','อ','.','.','.'];
function cta(t){
  if(t<SH.cta.a){ show('cbox',0); return; }
  const q=pk(t,32.78,17,0.55), out=clamp((t-(DUR-0.32))/0.2); show('cbox',1-out,`translateY(${f2(160*(1-q))}px)`);
  const n=Math.floor(CT.length*clamp((t-33.10)/1.0)); $('ctx').textContent=CT.slice(0,n).join(''); $('cph').style.opacity=n>0?'0':'1';
  const cur=$('ccur'); cur.style.left=f2(n>0?$('ctx').offsetWidth+4:0)+'px'; cur.style.opacity=(Math.floor(t*3)%2===0||(t>33.1&&t<34.1))?'1':'0';
  const g=t>=34.32?pk(t,34.32,22,0.35):0; $('cgo').style.transform=`scale(${(1+0.35*Math.sin(Math.PI*clamp(g))).toFixed(4)})`;
  $('cgo').style.background=t>=34.32?'var(--accent2)':'var(--accent)';
}
function episode(t){ rank(t); hookLast(t); years(t); unesco(t); field(t); cannes(t); ratchanok(t); lahnma(t); bridge(t); nipun(t); cta(t); }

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
