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
.op-pov #title{align-items:flex-start}
.op-pov #title .tl{text-align:left}
.kick{font-weight:var(--tw);white-space:nowrap;line-height:1}
.kick.pov{font-size:64px;color:var(--ink);background:var(--accent);padding:10px 28px;border-radius:999px;margin-bottom:10px}
/* cover layouts (frame 0 = the thumbnail) */
.cv-card #title{background:var(--panel);border-radius:44px;box-shadow:0 0 0 9px var(--ink),0 26px 60px rgba(0,0,0,.5);padding:34px 40px 40px}
.cv-card #title .tl{-webkit-text-stroke:0;color:var(--paneltext);text-shadow:none}
.cv-card #title em{color:var(--ink);background:var(--accent);padding:.38em 16px .24em;border-radius:16px}
/* midstory + card: the line already sits on an accent plate -> ink text, highlighted word inverted (accent on ink), no stroke */
.op-midstory.cv-card #title .tl{color:var(--ink)}
.op-midstory.cv-card #title em{-webkit-text-stroke:0;color:var(--accent);background:var(--ink);padding:.38em 16px .24em;border-radius:16px}
.cv-tilt #title{gap:30px;padding:0 16px}
.cv-tilt #title .tl:nth-of-type(odd){transform:rotate(-3deg)}
.cv-tilt #title .tl:nth-of-type(even){transform:rotate(2.5deg)}
.cv-tilt #title .tl em{padding:0 0 4px;background:none;border-bottom:16px solid var(--accent);color:var(--text)}
.kick.num{font-size:170px;color:var(--accent);-webkit-text-stroke:24px var(--ink);paint-order:stroke fill;text-shadow:0 14px 0 rgba(0,0,0,.4)}
/* ---- captions: centred X 510, Y ~1130-1250 (safe X 120-900 / Y 1100-1300) ---- */
#caps{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:60;pointer-events:none}
.cap{position:absolute;left:10px;width:1000px;top:1606px;height:0;text-align:center}
.cap span{position:absolute;left:0;width:1000px;bottom:-52px;display:block;font-weight:var(--cw);line-height:1.18;white-space:nowrap;transform-origin:50% 80%;color:#fff}
.cap em{font-style:normal}
.cap-stroke .cap span{-webkit-text-stroke:17px #000;paint-order:stroke fill}
.cap-stroke .cap em{color:var(--accent)}
.cap-box .cap span{left:50%;width:auto;transform-origin:50% 80%;padding:6px 30px 12px;border-radius:26px;background:var(--panel);box-shadow:0 0 0 6px var(--ink);color:var(--paneltext)}
.cap-box .cap em{color:var(--ink);background:var(--accent);padding:0 12px;border-radius:12px}
.cap-pop .cap span{-webkit-text-stroke:10px #000;paint-order:stroke fill}
.cap-pop .cap em{display:inline-block;color:var(--ink);-webkit-text-stroke:0;background:var(--accent);padding:0 18px;border-radius:16px;transform:rotate(-2deg)}
.cap-underline .cap span{-webkit-text-stroke:17px #000;paint-order:stroke fill}
.cap-underline .cap em{display:inline-block;line-height:1.05;padding-bottom:8px;border-bottom:18px solid var(--accent);border-radius:4px}
/* ---- EPISODE CSS (editor adds the episode's own graphics styles here) ---- */
/* ---- cat-meme-ranking: every colour is a palette variable (mint-paper via look.json) ---- */
.paper{background:radial-gradient(color-mix(in srgb,var(--bg2) 55%,transparent) 3px,transparent 4px) 0 0/60px 60px,radial-gradient(ellipse at 50% 40%,var(--bg) 0%,color-mix(in srgb,var(--bg2) 45%,var(--bg)) 100%)}
.gfill{position:absolute;left:0;top:0;width:1080px;height:1920px}
.sc{background:radial-gradient(color-mix(in srgb,var(--bg2) 55%,transparent) 3px,transparent 4px) 0 0/60px 60px,radial-gradient(ellipse at 50% 40%,var(--bg) 0%,color-mix(in srgb,var(--bg2) 45%,var(--bg)) 100%)}
.vig{display:none}
/* meme card: rounded, ink border, the clip fills it with object-fit: cover (9:16 or 16:9 sources) */
.mcard{position:absolute;left:60px;top:612px;width:960px;height:880px;border-radius:40px;overflow:hidden;background:var(--ink);
  box-shadow:0 0 0 8px var(--ink),0 24px 0 color-mix(in srgb,var(--ink) 22%,transparent);transform-origin:50% 50%}
.mz{position:absolute;left:0;top:0;width:100%;height:100%;transform-origin:50% 50%}
.mv{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}
/* keyed green-screen clip (prep_assets.py chroma key -> VP9 alpha webm, M04 Maxwell): the cat stands on the palette */
.mcard:has(video[src$=".webm"]),.cc:has(video[src$=".webm"]){background:radial-gradient(color-mix(in srgb,var(--bg2) 55%,transparent) 3px,transparent 4px) 0 0/48px 48px,linear-gradient(180deg,var(--bg) 0%,var(--bg2) 100%)}
.cc{position:absolute;border-radius:34px;overflow:hidden;background:var(--ink);box-shadow:0 0 0 7px var(--ink),0 16px 0 color-mix(in srgb,var(--ink) 25%,transparent);transform-origin:50% 50%}
.cc .tag{position:absolute;left:0;bottom:22px;width:100%;text-align:center;opacity:0}
.tag span,.chip span,.lbl3 span{display:inline-block;font-weight:900;font-size:50px;line-height:1.35;padding:4px 30px 10px;border-radius:999px;
  background:var(--panel);color:var(--paneltext);box-shadow:0 0 0 6px var(--ink),0 8px 0 color-mix(in srgb,var(--ink) 30%,transparent);white-space:nowrap}
.tag b,.chip b,.lbl3 b{color:var(--accent2)}
/* header band + rank list + sticker + year badge (the #ep layer, above the scenes) */
#ep{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:30;pointer-events:none}
#hdr{position:absolute;left:0;top:0;width:1080px;height:204px;background:var(--ink);display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;
  box-shadow:0 8px 0 var(--accent)}
#hdr .h1{font-weight:900;font-size:78px;line-height:1.3;color:var(--text);white-space:nowrap}
#hdr .h1 b{color:var(--accent)}
#hdr .h2{font-weight:700;font-size:44px;line-height:1.3;color:var(--bg2);white-space:nowrap}
#list{position:absolute;left:40px;top:222px;width:780px;height:370px;opacity:0}
#hlp{position:absolute;left:0;top:0;width:760px;height:68px;border-radius:999px;background:var(--panel);box-shadow:0 0 0 5px var(--ink);opacity:0}
.row{position:absolute;left:0;height:72px;width:780px;display:flex;align-items:center;opacity:0}
.row .rn{width:104px;text-align:center;font-weight:900;font-size:62px;line-height:1;-webkit-text-stroke:.16em var(--ink);paint-order:stroke fill}
.row .nm{font-weight:900;font-size:58px;line-height:1.2;color:var(--ink);white-space:nowrap;transform-origin:0 50%}
.row .nm.empty{color:color-mix(in srgb,var(--ink) 35%,transparent);letter-spacing:8px}
.n1{color:var(--accent2)} .n2{color:var(--accent)} .n3{color:var(--bg2)} .n4,.n5{color:var(--panel)}
#rk{position:absolute;left:842px;top:520px;width:190px;height:190px;border-radius:50%;background:var(--ink);box-shadow:0 0 0 8px var(--panel),0 12px 0 color-mix(in srgb,var(--ink) 35%,transparent);
  display:flex;align-items:center;justify-content:center;opacity:0;z-index:2}
#rk span{font-weight:900;font-size:120px;line-height:1;display:block;margin-top:22px;-webkit-text-stroke:.05em var(--ink);paint-order:stroke fill}
#rk small{position:absolute;top:16px;left:0;width:190px;text-align:center;font-weight:700;font-size:28px;color:var(--bg2)}
/* render round 2: 'ปี' sat on the card edge (x 60). left 120 + origin at the left edge = ink stays >= 40 px inside the card */
#yr{position:absolute;left:120px;top:1350px;text-align:left;opacity:0;white-space:nowrap;transform-origin:0% 60%}
#yr span{display:inline-block;font-weight:900;font-size:160px;line-height:1.1;color:var(--text);-webkit-text-stroke:.09em var(--ink);paint-order:stroke fill;
  text-shadow:0 14px 0 var(--accent2)}
#yr i{font-style:normal;font-size:84px;vertical-align:46px;margin-right:12px}
.chip{position:absolute;left:0;width:1080px;text-align:center;opacity:0}
#kbt{position:absolute;left:0;top:728px;width:1080px;text-align:center;opacity:0;white-space:nowrap}
#kbt>span{display:inline-block;font-weight:900;font-size:40px;line-height:1.35;padding:6px 26px 12px;border-radius:999px;
  background:var(--panel);color:var(--paneltext);box-shadow:0 0 0 6px var(--ink),0 8px 0 color-mix(in srgb,var(--ink) 30%,transparent)}
#kbt b{display:inline-block;font-weight:900;opacity:0;transform-origin:50% 60%}
#kbt .st i{font-style:normal;color:var(--accent2)}
#kbt .st.hot{background:var(--accent2);color:var(--text);border-radius:999px;padding:0 16px 4px;margin:0 -6px}
#kbt .st.hot i{color:var(--text)}
#kbt .ar{margin:0 12px;color:var(--accent)}
#tapc{position:absolute;right:84px;top:1390px;opacity:0;transform-origin:100% 50%}
#tapc span{display:inline-block;font-weight:900;font-size:64px;line-height:1.3;padding:2px 28px 8px;border-radius:24px;background:var(--accent2);color:var(--text);box-shadow:0 0 0 6px var(--ink)}
/* graphic slots: a panel card in the card region (Y 612-1492) */
.pcard{position:absolute;left:60px;top:612px;width:960px;height:880px;border-radius:40px;background:var(--panel);box-shadow:0 0 0 8px var(--ink),0 24px 0 color-mix(in srgb,var(--ink) 22%,transparent);overflow:hidden}
.pcard.dark{background:var(--ink)}
.cat{position:absolute;width:300px;height:270px;overflow:visible}
#in-cat,#i2-cat{left:60px;top:110px}
.fiveone{position:absolute;left:390px;top:70px;width:540px;height:340px;display:flex;align-items:center;justify-content:center;gap:10px}
.bign{font-weight:900;font-size:240px;line-height:1;-webkit-text-stroke:.07em var(--ink);paint-order:stroke fill;display:inline-block;opacity:0}
.arr{width:170px;height:60px;overflow:visible}
.arrp{fill:none;stroke:var(--ink);stroke-width:14;stroke-linecap:round;stroke-dasharray:160;stroke-dashoffset:160}
.arrh{fill:none;stroke:var(--ink);stroke-width:14;stroke-linecap:round;stroke-linejoin:round;opacity:0}
.ha{position:absolute;left:420px;top:90px;font-weight:900;font-size:190px;line-height:1.2;color:var(--accent);-webkit-text-stroke:.06em var(--ink);paint-order:stroke fill;opacity:0}
.ha b{color:var(--accent2)}
.stampx{position:absolute;left:400px;top:330px;opacity:0;transform-origin:50% 50%}
.stampx span{display:inline-block;font-weight:900;font-size:64px;line-height:1.3;padding:4px 30px 10px;border-radius:20px;color:var(--accent2);border:8px solid var(--accent2);background:var(--panel)}
.stampx span b{color:var(--accent2)}
.stampx.top{left:0;top:34px;width:960px;text-align:center}
.pola{position:absolute;left:80px;top:50px;width:340px;height:390px;background:var(--panel);box-shadow:0 0 0 6px var(--ink),0 12px 0 color-mix(in srgb,var(--ink) 30%,transparent);border-radius:12px;transform-origin:50% 50%}
.pola .pimg{position:absolute;left:22px;top:22px;width:296px;height:270px;background:var(--bg2);border-radius:6px;overflow:hidden}
.pola .pimg .cat{left:8px;top:10px;width:280px;height:252px}
.pola .pcap{position:absolute;left:0;top:300px;width:340px;text-align:center;font-weight:900;font-size:62px;line-height:1.3;color:var(--ink)}
.pola.sm{left:60px;top:80px;width:280px;height:320px}
.pola.sm .pimg{left:18px;top:18px;width:244px;height:220px}.pola.sm .pimg .cat{width:228px;height:205px;left:8px;top:8px}
.pola.sm .pcap{top:244px;width:280px;font-size:52px}
.side{position:absolute;left:470px;top:110px;width:460px;opacity:0}
.side .s1{font-weight:700;font-size:56px;line-height:1.4;color:var(--ink)}
.side .s2{font-weight:900;font-size:96px;line-height:1.35;color:var(--ink);white-space:nowrap}
.side .s2 b{color:var(--accent)}
.arr.mid{position:absolute;left:380px;top:200px}
.cubew{position:absolute;left:640px;top:90px;width:240px;height:240px;perspective:900px;opacity:0}
.cube{position:absolute;left:0;top:0;width:240px;height:240px;transform-style:preserve-3d}
.cf{position:absolute;left:0;top:0;width:240px;height:240px;background:var(--bg2);border:6px solid var(--ink);border-radius:18px;backface-visibility:hidden}
.cf .cat{left:20px;top:26px;width:200px;height:180px}
.f1{transform:translateZ(120px)} .f2{transform:rotateY(90deg) translateZ(120px);background:var(--accent)} .f3{transform:rotateY(180deg) translateZ(120px)}
.f4{transform:rotateY(-90deg) translateZ(120px);background:var(--accent)} .f5{transform:rotateX(90deg) translateZ(120px);background:var(--panel)} .f6{transform:rotateX(-90deg) translateZ(120px);background:var(--panel)}
.lbl3{position:absolute;left:560px;top:370px;width:400px;text-align:center;opacity:0}
.wgrid{position:absolute;left:40px;top:150px;width:880px;display:flex;flex-wrap:wrap;justify-content:center;gap:10px 26px}
.wp{display:inline-block;font-weight:900;font-size:104px;line-height:1.25;color:var(--text);opacity:0}
.wp:nth-child(2n){color:var(--accent)} .wp:nth-child(4){color:var(--accent2)}
.who{position:absolute;top:640px;width:420px;height:440px;border-radius:40px;background:var(--panel);box-shadow:0 0 0 8px var(--ink),0 20px 0 color-mix(in srgb,var(--ink) 22%,transparent);text-align:center;opacity:0}
.who .ico{width:150px;height:150px;margin-top:40px;fill:none;stroke:var(--ink);stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.who .w1{font-weight:900;font-size:76px;line-height:1.35;color:var(--ink)}
.who .w2{font-weight:700;font-size:52px;line-height:1.4;color:var(--ink);white-space:nowrap}
.who .w2 b{color:var(--accent2);font-weight:900}
.neq{position:absolute;left:470px;top:760px;width:140px;text-align:center;font-weight:900;font-size:180px;line-height:1;color:var(--accent2);-webkit-text-stroke:.06em var(--ink);paint-order:stroke fill;opacity:0;z-index:2}
.q1{position:absolute;left:0;top:70px;width:960px;text-align:center;font-weight:900;font-size:96px;line-height:1.4;color:var(--ink);opacity:0}
.q1 b{display:inline-block;color:var(--text);background:var(--accent2);padding:0 34px 6px;border-radius:26px;font-size:120px}
.bub{position:absolute;left:770px;top:300px;width:140px;height:140px;fill:var(--accent);stroke:var(--ink);stroke-width:1.6;opacity:0}
/* ---- tall card layout (director r2: card + year + caption fill to ~85 % of the height) ---- */
#in-cat,#i2-cat{left:270px;top:60px;width:420px;height:378px}
.fiveone{left:40px;top:470px;width:880px;height:360px;gap:20px}
.bign{font-size:300px}
.arr{width:220px;height:78px}
.ha{left:0;top:430px;width:960px;text-align:center;font-size:230px}
#i2-st{left:0;top:720px;width:960px;text-align:center}
#i2-st span{font-size:76px}
#r4a-pola{left:40px;top:60px;width:440px;height:500px}
#r4a-pola .pimg{left:24px;top:24px;width:392px;height:370px}
#r4a-pola .pimg .cat{left:16px;top:24px;width:360px;height:324px}
#r4a-pola .pcap{top:398px;width:440px;font-size:80px}
.side{left:500px;top:120px;width:440px;text-align:center}
.side .s1{font-size:64px}
.side .s2{font-size:112px;white-space:normal;line-height:1.25}
.pola.sm{left:40px;top:220px;width:330px;height:390px}
.pola.sm .pimg{left:20px;top:20px;width:290px;height:270px}.pola.sm .pimg .cat{width:270px;height:243px;left:10px;top:14px}
.pola.sm .pcap{top:290px;width:330px;font-size:64px}
.arr.mid{left:385px;top:380px}
.cubew{left:630px;top:280px;width:280px;height:280px}
.cube,.cf{width:280px;height:280px}
.cf .cat{left:24px;top:30px;width:232px;height:209px}
.f1{transform:translateZ(140px)} .f2{transform:rotateY(90deg) translateZ(140px)} .f3{transform:rotateY(180deg) translateZ(140px)}
.f4{transform:rotateY(-90deg) translateZ(140px)} .f5{transform:rotateX(90deg) translateZ(140px)} .f6{transform:rotateX(-90deg) translateZ(140px)}
.lbl3{left:0;top:60px;width:960px}
.lbl3 span{font-size:72px}
.stampx.top{top:50px}
.stampx.top span{font-size:80px}
.wgrid{left:30px;top:230px;width:900px;gap:0 34px}
.wp{font-size:140px}
.who{top:640px;width:450px;height:830px}
.who .ico{width:240px;height:240px;margin-top:110px}
.who .w1{font-size:100px;margin-top:40px}
.who .w2{font-size:64px}
.neq{left:470px;top:940px;font-size:220px}
.q1{top:170px;font-size:120px}
.q1 b{font-size:180px;margin-top:20px}
.bub{left:680px;top:620px;width:200px;height:200px}

</style></head><body>
<div id="root" class="%%CAPSTYLE%% %%OPENING%%" data-composition-id="main" data-start="0" data-duration="%%DUR%%" data-width="1080" data-height="1920"
 data-motion-blur="on" data-motion-blur-events="on">
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
%%ICONS%%
</defs></svg>
<div id="stage" data-layout-allow-overflow data-layout-allow-overlap>
<div id="scenes" data-layout-allow-overflow data-layout-allow-overlap style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:0;isolation:isolate">
%%SCENES%%
</div>
<!-- EPISODE GRAPHICS: editor adds the episode's own layers here (charts, icons, cards); fill #g-<shot id> slots -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="catA" viewBox="0 0 200 180"><path d="M30 70 L38 8 L82 46 Q100 40 118 46 L162 8 L170 70 Q186 100 176 130 Q160 172 100 174 Q40 172 24 130 Q14 100 30 70Z" style="fill:var(--panel);stroke:var(--ink);stroke-width:8;stroke-linejoin:round"/>
<path d="M46 34 L72 54 L50 64Z M154 34 L128 54 L150 64Z" style="fill:var(--accent2)"/>
<path d="M92 118 L108 118 L100 128Z" style="fill:var(--accent2);stroke:var(--ink);stroke-width:4;stroke-linejoin:round"/>
<path d="M100 128 Q96 140 84 140 M100 128 Q104 140 116 140 M18 112 L66 118 M20 136 L66 128 M182 112 L134 118 M180 136 L134 128" style="fill:none;stroke:var(--ink);stroke-width:5;stroke-linecap:round"/><ellipse cx="70" cy="98" rx="11" ry="15" style="fill:var(--ink)"/><ellipse cx="130" cy="98" rx="11" ry="15" style="fill:var(--ink)"/></symbol>
<symbol id="catL" viewBox="0 0 200 180"><path d="M30 70 L38 8 L82 46 Q100 40 118 46 L162 8 L170 70 Q186 100 176 130 Q160 172 100 174 Q40 172 24 130 Q14 100 30 70Z" style="fill:var(--panel);stroke:var(--ink);stroke-width:8;stroke-linejoin:round"/>
<path d="M46 34 L72 54 L50 64Z M154 34 L128 54 L150 64Z" style="fill:var(--accent2)"/>
<path d="M92 118 L108 118 L100 128Z" style="fill:var(--accent2);stroke:var(--ink);stroke-width:4;stroke-linejoin:round"/>
<path d="M100 128 L100 132 M18 112 L66 118 M20 136 L66 128 M182 112 L134 118 M180 136 L134 128" style="fill:none;stroke:var(--ink);stroke-width:5;stroke-linecap:round"/><path d="M56 100 Q70 84 84 100 M116 100 Q130 84 144 100" style="fill:none;stroke:var(--ink);stroke-width:8;stroke-linecap:round"/>
<path d="M80 136 Q100 170 120 136Z" style="fill:var(--accent2);stroke:var(--ink);stroke-width:5;stroke-linejoin:round"/></symbol>
</defs></svg>
<div id="ep">
 <div id="hdr"><div class="h1">จัดอันดับ<b>มีมแมว</b></div><div class="h2">ดังระดับโลก 5 ตัว (ความเห็นเรา)</div></div>
 <div id="list"><div id="hlp"></div>
  <div class="row" id="row1" style="top:0px"><span class="rn n1">1.</span><span class="nm" id="nm1"></span></div>
  <div class="row" id="row2" style="top:74px"><span class="rn n2">2.</span><span class="nm" id="nm2"></span></div>
  <div class="row" id="row3" style="top:148px"><span class="rn n3">3.</span><span class="nm" id="nm3"></span></div>
  <div class="row" id="row4" style="top:222px"><span class="rn n4">4.</span><span class="nm" id="nm4"></span></div>
  <div class="row" id="row5" style="top:296px"><span class="rn n5">5.</span><span class="nm" id="nm5"></span></div>
 </div>
 <div id="rk"><small>อันดับ</small><span id="rk-n">5</span></div>
 <div id="tapc"><span id="tapc-t">กด!</span></div>
 <div class="chip" id="chA"><span id="chA-t"></span></div>
 <div class="chip" id="chB"><span id="chB-t"></span></div>
 <div id="kbt"><span><b class="st" id="kbt0"><i>1984</i> ถ่าย</b><b class="ar" id="kba1">→</b><b class="st" id="kbt1"><i>2007</i> อัปยูทูบ</b><b class="ar" id="kba2">→</b><b class="st" id="kbt2"><i>2009</i> ดังจริง</b></span></div>
 <div id="yr"><span><i>ปี</i><b id="yr-t" style="font-weight:900">2020</b></span></div>
</div>

<div id="flash"></div>
</div>
<div id="tshade"></div>
<div id="title">
%%TITLE%%
</div>
<div id="caps">
%%CAPS%%
</div>
<audio id="vo" class="clip" data-start="0" data-duration="%%DUR%%" data-track-index="30" data-volume="1" src="%%VO%%"></audio>
%%MUSIC%%
</div>

<script>
/* Brainrot v3: closed-form motion, everything a function of t (seek-safe). Look (palette/font/caption/opening/
   transition) comes from look.json via CSS variables + classes. Pacing: hook/twist shots = fast camera (punchier
   push + drift + the look's transition); setup/explain/reveal/share/cta = hold the picture (slow push only). */
(function(){
const D=%%DATA%%, DUR=D.dur, CAPT=D.capt, SC=D.sc, TR=D.look.transition;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,u)=>a+(b-a)*u;
const eo=x=>{x=clamp(x);return 1-Math.pow(1-x,3)}, eio=x=>{x=clamp(x);return x*x*x*(x*(6*x-15)+10)};
const S=(tau,w,z)=>{if(tau<=0)return 0; if(z<1){const wd=w*Math.sqrt(1-z*z);
  return 1-Math.exp(-z*w*tau)*(Math.cos(wd*tau)+z*w/wd*Math.sin(wd*tau));} return 1-Math.exp(-w*tau)*(1+w*tau);};
const $=id=>document.getElementById(id), f2=v=>v.toFixed(2);
const FASTB={hook:1,twist:1};
const XF=0.12;
// entry of shot s (the look's transition; fast beats always get it, hold beats get a soft 0.1 s match)
// the look's transition: inside hook/twist and wherever the beat changes; other cuts inside one beat = soft match
const kind=(s,prev)=>(s.beat==='loop')?'match':(FASTB[s.beat]||s.beat!==prev.beat)?TR:'match';
SC.forEach((s,i)=>{s.next=SC[i+1]; s.el=$('sh-'+s.id); s.kb=$('kb-'+s.id); s.el.style.zIndex=String(i+1); s.k=i?kind(s,SC[i-1]):'none';});
function sceneState(s,t){
  if(t<s.a) return null;
  const nx=s.next, end=nx?nx.a:DUR+1, u=t-s.a; let o=1,tx=0,ty=0,sc=1;
  if(s.k==='whip') tx=1080*(1-eo(u/XF)); else if(s.k==='slide') ty=1920*(1-eo(u/0.16));
  else if(s.k==='zoom'){o=eio(u/0.1); sc=1+0.3*(1-S(u,18,0.9));} else if(s.k==='match') o=eio(u/0.1);
  if(nx){ if(nx.k==='flash'){ if(t>=end) return null; }
    else { if(t>=end+(nx.k==='slide'?0.16:XF)) return null;
      if(t>=end&&nx.k==='whip') tx=-1080*eo((t-end)/XF); if(t>=end&&nx.k==='slide') ty=-480*eo((t-end)/0.16); } }
  return {o,tx,ty,sc};
}
function scenes(t){
  let fl=0;
  SC.forEach(s=>{const r=sceneState(s,t);
    if(s.k==='flash'&&t>=s.a&&t<s.a+0.067) fl=1-(t-s.a)/0.067;
    if(!r){s.el.style.opacity='0';return;}
    s.el.style.opacity=r.o.toFixed(4); s.el.style.transform=`translate(${f2(r.tx)}px,${f2(r.ty)}px) scale(${r.sc.toFixed(4)})`;
    const uu=clamp((t-s.a)/Math.max(0.3,s.b-s.a));
    if(s.card){ s.kb.style.transform='none'; return; }   // cat-meme-ranking: cards/panels move on their own (episode())
    if(s.beat==='hook'&&s.still){ s.kb.style.transform=`scale(${lerp(1.0,1.06,uu).toFixed(5)})`; return; }
    if(s.beat==='loop'){ s.kb.style.transform=`scale(${lerp(1.06,1.0,uu).toFixed(5)})`; return; } // ends on the frame-0 scale
    if(FASTB[s.beat]){ const k=lerp(1.04,1.12,eio(uu)), rr=lerp(0.8,-0.8,uu), dx=12*Math.sin(t*1.9+s.a), dy=9*Math.cos(t*1.4+s.a);
      s.kb.style.transform=`translate(${f2(dx)}px,${f2(dy)}px) rotate(${rr.toFixed(3)}deg) scale(${k.toFixed(5)})`; }
    else { const k=lerp(1.0,1.08,eio(uu)), dy=-18*uu, rr=lerp(-0.5,0.5,uu);  // hold: 8 % push + 1 deg drift, no cut
      s.kb.style.transform=`translateY(${f2(dy)}px) rotate(${rr.toFixed(3)}deg) scale(${k.toFixed(5)})`; }
  });
  $('flash').style.opacity=f2(clamp(fl));
}
// hook title: full from frame 0 (no fade-in), breathes, leaves at the end of the hook, springs back for the loop seam
function title(t){
  const he=D.hookEnd, back=DUR-0.3;
  let v=1; if(t>=he&&t<back) v=1-clamp((t-he)/0.12); if(t>=back) v=S(t-back,22,0.7);
  const br=1+0.02*(1-Math.cos(t*Math.PI*2/1.6));
  $('title').style.opacity=f2(clamp(v)); $('tshade').style.opacity=f2(clamp(v));
  $('title').style.transform=`scale(${(br*(0.9+0.1*clamp(v))).toFixed(4)})`;
}
// captions: spring in on the word; last chunk clears before the loop seam
const capEls=CAPT.map((s,i)=>$('c'+i).querySelector('span'));
const BOX=document.getElementById('root').classList.contains('cap-box');
function captions(t){
  let i=-1; for(let k=0;k<CAPT.length;k++) if(t>=CAPT[k]) i=k;
  if(i<0) return; const a=S(t-CAPT[i],30,0.6), fade=i===CAPT.length-1?1-clamp((t-(DUR-0.17))/0.1):1;
  capEls[i].style.opacity=f2(fade);
  const tr=`translateY(${f2(22*(1-a))}px) scale(${(0.78+0.22*a).toFixed(4)})`;
  capEls[i].style.transform=BOX?`translateX(-50%) ${tr}`:tr;
}
// EPISODE MOTION: editor adds functions of t for the episode graphics and calls them in render()
// ---- EPISODE MOTION (cat-meme-ranking). Shot times = shots-th.json (SC), word times W = words.json; every change lands on a word ----
const W=%%WORDS%%;
const win=(t,a,b,fi=0.12,fo=0.12)=>clamp(Math.min((t-a)/fi,(b-t)/fo));
const show=(el,o,tr)=>{el.style.opacity=f2(clamp(o)); if(tr!==undefined) el.style.transform=tr;};
const pop=(t,a,w=20,z=0.55)=>t<a?0:S(t-a,w,z);
const bump=(t,a)=>t<a?0:Math.exp(-(t-a)*5)*(1-Math.exp(-(t-a)*30));
const setH=(el,s)=>{if(el.innerHTML!==s) el.innerHTML=s;};
const shotAt=id=>SC.find(s=>s.id===id);
const SH=id=>shotAt(id), ON_A=SH('intro').a, ON_B=SH('loop').a, CTA=SH('cta').a;
// ---- meme cards: each footage shot zooms/pans inside its rounded card; punch-in on the shot's key words ----
const CF={r5:{z:[1.05,1.14],p:18,k:[W.n5,W.mouth]},r5b:{z:[1.12,1.24],p:26,k:[W.y2020],tap:1},r4:{z:[1.05,1.15],p:18,k:[W.n4]},
  r3:{z:[1.05,1.14],p:18,k:[W.n3]},r3a:{z:[1.1,1.2],p:24,k:[W.y1984,W.y2007]},r3b:{z:[1.14,1.3],p:22,f:2,k:[W.famous,W.y2009]},
  r3c:{z:[1.12,1.6],p:10,k:[W.owner,W.paw],o:'50% 82%'},
  r2:{z:[1.05,1.15],p:18,k:[W.n2]},r2c:{z:[1.12,1.42],p:16,k:[W.walk]},r1:{z:[1.05,1.16],p:20,k:[W.n1]},r1a:{z:[1.22,1.3],p:70,f:3,k:[W.rainbow,W.y2011]}};
const FIRST={r5:1,r4:1,r3:1,r2:1,r1:1};
const ALT=[null,{o:'28% 38%',z:0.22},{o:'72% 64%',z:0.22}];
function memeCards(t){
  SC.forEach(s=>{ const c=CF[s.id]; if(!c||t<s.a-0.05||t>s.b+0.2) return;
    const u=clamp((t-s.a)/(s.b-s.a)), tt=t-s.a, f=c.f||1;
    let z=lerp(c.z[0],c.z[1],eio(u)); c.k.forEach(k=>{z+=0.07*bump(t,k);});
    if(c.tap&&t>=W.tap&&t<W.tap+1.1) z+=0.03*Math.abs(Math.sin((t-W.tap)*Math.PI/0.12));
    // short clip played again (build_index fit_media: wrap / repeat) -> another crop of the same footage, hard cut on the segment
    let alt=0; (s.seg||[]).forEach(g=>{if(t>=g[0]) alt=g[1];});
    // build_index footage_frame: fz/fo = extra zoom + origin (M05 curtain), fao = alt origin; low-res clips (zmax) never
    // zoom past zmax (soft knee) and their repeats change object-position + play reversed instead of a tighter crop
    let o=c.o||s.fo||'50% 50%';
    if(alt&&!s.low){ o=s.fao||ALT[alt].o; z+=ALT[alt].z; } else if(!alt&&s.fz) z*=s.fz;
    if(s.zmax&&z>s.zmax-0.1) z=s.zmax-0.1*Math.exp(-(z-s.zmax+0.1)/0.1);
    const m=$('mz-'+s.id); m.style.transformOrigin=o;
    m.style.transform=`translate(${f2(c.p*Math.sin(tt*1.3*f))}px,${f2(c.p*0.5*Math.cos(tt*1.1*f))}px) scale(${z.toFixed(4)})`;
    const e=FIRST[s.id]?0.9+0.1*S(tt,16,0.6):1;
    $('cd-'+s.id).style.transform=`translateY(${f2(5*Math.sin(t*1.7))}px) rotate(${f2(0.5*Math.sin(t*1.2))}deg) scale(${e.toFixed(4)})`; });
}
// ---- hook collage (frame 0) and the loop copy: same function of time, the loop runs on t-DUR so the last frame = frame 0 ----
const ROT=[-5,4,3,-4,-1];
function collage(P,tt){ for(let i=0;i<5;i++){ const el=$(P+'-c'+i);
  el.style.transform=`translateY(${f2(8*Math.sin(tt*2.2+i*1.3))}px) rotate(${f2(ROT[i]+1.2*Math.sin(tt*1.6+i))}deg)`; } }
function hookGfx(t){
  const H2=SH('hook2');
  if(t<H2.a+0.2) collage('hk',t);
  if(t>=ON_B-0.2) collage('lp',t-DUR);
  if(t>=H2.a-0.05&&t<H2.b+0.2){ const tt=t-H2.a;
    [0,1].forEach(i=>{ const a=pop(t,H2.a+i*0.06,18,0.6), d=i?1:-1;
      $('h2-c'+i).style.transform=`translate(${f2(d*420*(1-clamp(a,0,1.2)))}px,${f2(7*Math.sin(tt*2.4+i*2))}px) rotate(${f2(d*4+1.2*Math.sin(tt*1.8+i))}deg)`;
      const ta=W.notreal+i*0.24, p=pop(t,ta,20,0.45);
      show($('h2-t'+i),clamp((t-ta)/0.05),`scale(${(0.4+0.6*clamp(p,0,1.2)).toFixed(4)}) rotate(${f2(-3+6*i)}deg)`); }); }
}
// ---- header band + rank list (5 -> 1, one highlight pill slides to the current row) + rank sticker ----
const R=[{n:5,hit:W.r5,na:W.n5,name:'Pop Cat'},{n:4,hit:W.r4,na:W.n4,name:'แมวหมุน Maxwell'},{n:3,hit:W.r3,na:W.n3,name:'Keyboard Cat'},
  {n:2,hit:W.r2,na:W.n2,name:'แมวเยอรมัน'},{n:1,hit:W.r1,na:W.n1,name:'Nyan Cat'}];
const RY=n=>(n-1)*74+2;
function board(t){
  const hin=S(t-ON_A,16,0.8), hout=eo((t-ON_B)/0.25), on=t>=ON_A&&t<ON_B+0.3;
  show($('hdr'),on?1:0,`translateY(${f2(-230*(1-clamp(hin,0,1.1))-230*hout)}px)`);
  $('list').style.opacity=f2(on?1-hout:0);
  if(!on){ show($('rk'),0); return; }
  for(let n=1;n<=5;n++){ const ta=W.rank+(5-n)*0.07, a=pop(t,ta,18,0.7), r=R[5-n], el=$('row'+n), nm=$('nm'+n);
    const cta=t>=CTA?0.05*Math.max(0,Math.sin((t-CTA)*7-(n-1)*0.9)):0;
    show(el,clamp((t-ta)/0.06),`translateX(${f2(-520*(1-clamp(a,0,1.1)))}px) scale(${(1+cta).toFixed(4)})`);
    if(t<r.na){ setH(nm,'? ? ?'); nm.className='nm empty'; nm.style.transform=''; }
    else { setH(nm,r.name); nm.className='nm'; const p=pop(t,r.na,20,0.45); nm.style.transform=`scale(${(0.5+0.5*clamp(p,0,1.2)).toFixed(4)})`; } }
  let c=-1; R.forEach((r,i)=>{if(t>=r.hit) c=i;});
  const hl=$('hlp');
  if(c<0){ hl.style.opacity='0'; } else {
    const r=R[c], y0=c?RY(R[c-1].n):RY(r.n), y=lerp(y0,RY(r.n),clamp(S(t-r.hit,14,0.8),0,1.1)), w=t>=r.na?1:0.2+0.8*eo((t-r.hit)/0.3);
    hl.style.opacity='1'; hl.style.transform=`translateY(${f2(y)}px) scaleX(${w.toFixed(4)})`; hl.style.transformOrigin='0 50%'; }
  const rk=$('rk');
  const RB=SH('r1b').a;   // the two r1b panels fill the card region: sticker steps out
  if(c<0||t>=RB){ show(rk,c<0?0:1-clamp((t-RB)/0.12)); return; }
  const r=R[c], p=pop(t,r.hit,18,0.5), sp=$('rk-n'); sp.textContent=String(r.n); sp.className='n'+r.n;
  show(rk,1,`rotate(${f2(-90*(1-clamp(p,0,1))+4*Math.sin((t-r.hit)*2.4))}deg) scale(${((0.3+0.7*clamp(p,0,1.2))*(1+0.025*Math.sin((t-r.hit)*5))).toFixed(4)})`);
}
// ---- year badge (big, centre bottom, ink outline) on the spoken year; 1984 flips to 2007 ----
const YR=[[W.y2020,SH('r4').a,'2020'],[W.y2017,SH('r4b').a,'2017'],[W.y2022,SH('r3').a,'2022'],[W.shoot,W.up,'1984'],
  [W.up,W.famous,'2007'],[W.famous,SH('r3c').a,'2009'],[W.y2011,SH('r1b').a,'2011']];
function year(t){
  let c=null; YR.forEach(y=>{if(t>=y[0]-0.01&&t<y[1]) c=y;});
  if(!c){ show($('yr'),0); return; }
  const flip=(c[2]==='2007'||c[2]==='2009')&&t<c[0]+0.2;   // continuing badge 1984 -> 2007 -> 2009: squash-flip instead of a new pop
  $('yr-t').textContent=c[2]; const a=pop(t,c[0],18,0.45);
  const sc=flip?1:(0.4+0.6*clamp(a,0,1.2)), sy=flip?0.3+0.7*eo((t-c[0])/0.2):1;
  show($('yr'),win(t,c[0],c[1],0.05,0.12),`translateY(${f2(-6*Math.sin((t-c[0])*2.6))}px) rotate(${f2(-2+1.5*Math.sin((t-c[0])*1.8))}deg) scale(${sc.toFixed(4)},${(sc*sy).toFixed(4)})`);
}
// ---- chips (card bottom A / card top B) + tap counter ----
const CA=[[W.mouth,SH('r5b').a,'แค่<b>อ้าปาก</b>-หุบปาก',1384],[W.owner,SH('r2').a,'<b>เจ้าของ</b>ขยับให้',1384],
  [W.kym,SH('r2b').a,'ที่มา: <b>Know Your Meme</b>',1384],[W.rainbow,SH('r1b').a,'แมว + <b>ป๊อปทาร์ต</b> + สายรุ้ง',650]];
const CB=[];   // Keyboard Cat timeline is its own 3-step chip (kbt)
function chip(id,L,t){
  const el=$(id); let c=null; L.forEach(x=>{if(t>=x[0]-0.01&&t<x[1]+0.1) c=x;});
  if(!c){ show(el,0); return; }
  setH($(id+'-t'),c[2]); el.style.top=c[3]+'px';
  const a=pop(t,c[0]); show(el,win(t,c[0],c[1]+0.1,0.06,0.12),`translateY(${f2(-4*Math.sin((t-c[0])*2.5))}px) rotate(${f2(-1.5)}deg) scale(${(0.5+0.5*clamp(a,0,1.15)).toFixed(4)})`);
}
// ---- Keyboard Cat timeline chip (card top): each step pops on its word: 1984 ถ่าย / 2007 อัปยูทูบ / 2009 ดังจริง ----
const KBT=[W.shoot,W.up,W.famous];
function kbt(t){
  const el=$('kbt'), e=SH('r2').a; if(t<W.shoot-0.01||t>=e+0.1){ show(el,0); return; }
  show(el,win(t,W.shoot,e+0.1,0.06,0.12),`translateY(${f2(-4*Math.sin((t-W.shoot)*2.5))}px) rotate(${f2(-1.5)}deg)`);
  KBT.forEach((ta,i)=>{ const p=pop(t,ta,18,0.5), st=$('kbt'+i);
    show(st,clamp((t-ta)/0.05),`scale(${(0.4+0.6*clamp(p,0,1.2)).toFixed(4)})`);
    st.className='st'+(i===2&&t>=ta?' hot':'');
    if(i) show($('kba'+i),clamp((t-ta)/0.05)); });
}
function tap(t){
  const e=SH('r4').a, on=win(t,W.tap,e,0.05,0.12); if(on<=0){ show($('tapc'),0); return; }
  const n=Math.floor((t-W.tap)*9)%4; $('tapc-t').textContent='กด'+' กด'.repeat(n)+'!'; // ไม่แสดงตัวเลขจำนวนครั้ง (ไม่มีใน research)
  const k=t<W.tap+1.1?0.06*Math.abs(Math.sin((t-W.tap)*Math.PI/0.12)):0, a=pop(t,W.tap);
  show($('tapc'),on,`rotate(-3deg) scale(${((0.5+0.5*clamp(a,0,1.15))*(1+k)).toFixed(4)})`);
}
// ---- graphic shots (panels in the card region) ----
function cardIn(id,t,a){ const p=pop(t,a,16,0.6); $(id).style.transform=`translateY(${f2(5*Math.sin(t*1.7))}px) rotate(${f2(0.5*Math.sin(t*1.2))}deg) scale(${(0.9+0.1*clamp(p,0,1.1)).toFixed(4)})`; }
function draw(arr,t,a){ const p=arr.querySelector('.arrp'), h=arr.querySelector('.arrh'); p.style.strokeDashoffset=f2(160*(1-eo((t-a)/0.3))); h.style.opacity=t>=a+0.25?'1':'0'; }
function introGfx(t){
  const A=SH('intro'), B=SH('intro2');
  if(t>=A.a-0.05&&t<A.b+0.2){ cardIn('in-card',t,A.a);
    $('in-cat').style.transform=`translateY(${f2(-18*Math.abs(Math.sin((t-A.a)*4)))}px) rotate(${f2(6*Math.sin((t-A.a)*4))}deg)`;
    [['in-5',W.rank],['in-1',W.meme]].forEach(([id,ta])=>{const p=pop(t,ta,18,0.45);
      show($(id),clamp((t-ta)/0.05),`translateY(${f2(-5*Math.sin((t-ta)*3))}px) scale(${(0.3+0.7*clamp(p,0,1.25)).toFixed(4)})`);});
    draw($('in-arr'),t,W.rank+0.12); }
  if(t>=B.a-0.05&&t<B.b+0.2){ cardIn('i2-card',t,B.a-1);
    const sh=t>=W.ha?10*Math.exp(-(t-W.ha)*2.2)*Math.sin((t-W.ha)*28):0;
    $('i2-cat').style.transform=`translateY(${f2(-10*Math.abs(Math.sin((t-B.a)*5)))}px) rotate(${f2(sh+3*Math.sin((t-B.a)*3))}deg)`;
    const h=pop(t,W.ha,18,0.4); show($('i2-ha'),clamp((t-W.ha)/0.05),`rotate(${f2(-6+4*Math.sin((t-W.ha)*6))}deg) scale(${(0.3+0.7*clamp(h,0,1.25)).toFixed(4)})`);
    const s=pop(t,W.opin,16,0.5); show($('i2-st'),clamp((t-W.opin)/0.05),`rotate(${f2(-7)}deg) scale(${(1.8-0.8*clamp(s,0,1.1)).toFixed(4)})`); }
}
function maxGfx(t){
  const A=SH('r4a'), B=SH('r4b');
  if(t>=A.a-0.05&&t<A.b+0.2){ cardIn('r4a-card',t,A.a); const p=pop(t,A.a,14,0.55);
    $('r4a-pola').style.transform=`translateY(${f2(-120*(1-clamp(p,0,1.1)))}px) rotate(${f2(lerp(-16,-5,clamp(p,0,1.1))+2*Math.sin((t-A.a)*1.6))}deg)`;
    const j=pop(t,W.jess,20,0.45); $('r4a-cap').style.opacity=f2(clamp((t-W.jess)/0.06)); $('r4a-cap').style.transform=`scale(${(0.4+0.6*clamp(j,0,1.2)).toFixed(4)})`;
    const s=pop(t,W.photo,18,0.6); show($('r4a-side'),clamp((t-W.photo)/0.08),`translateX(${f2(80*(1-clamp(s,0,1.1)))}px)`); }
  if(t>=B.a-0.05&&t<B.b+0.2){ cardIn('r4b-card',t,B.a); const tt=t-B.a;
    $('r4b-pola').style.transform=`rotate(${f2(-5+2*Math.sin(tt*1.6))}deg) translateY(${f2(4*Math.sin(tt*2))}px)`;
    draw($('r4b-arr'),t,W.model);
    const ca=W.model+0.2, p=pop(t,ca,16,0.5), ang=70*tt+(t>W.spin?520*(t-W.spin)-120*Math.min(1,(t-W.spin)):0);
    show($('r4b-cw'),clamp((t-ca)/0.06),`scale(${(0.3+0.7*clamp(p,0,1.2)).toFixed(4)}) translateY(${f2(-8*Math.sin(tt*2.2))}px)`);
    $('r4b-cube').style.transform=`rotateX(-16deg) rotateY(${f2(ang)}deg)`;
    const l=pop(t,ca+0.15); show($('r4b-lbl'),clamp((t-ca-0.15)/0.06),`scale(${(0.5+0.5*clamp(l,0,1.15)).toFixed(4)})`); }
}
function germanGfx(t){
  const A=SH('r2b'); if(t<A.a-0.05||t>A.b+0.2) return;
  let sh=0; [W.w1,W.w2,W.w3,W.w4].forEach(k=>{ if(t>=k) sh+=8*Math.exp(-(t-k)*8)*Math.sin((t-k)*40); });
  const p=pop(t,A.a,16,0.6);
  $('r2b-card').style.transform=`translateX(${f2(sh)}px) rotate(${f2(0.6*Math.sin(t*1.4))}deg) scale(${(0.9+0.1*clamp(p,0,1.1)).toFixed(4)})`;
  const s=pop(t,W.made,16,0.5); show($('r2b-st'),clamp((t-W.made)/0.05),`rotate(${f2(-4)}deg) scale(${(1.8-0.8*clamp(s,0,1.1)).toFixed(4)})`);
  [W.w1,W.w2,W.w3,W.w4].forEach((k,i)=>{ const a=pop(t,k,20,0.42);
    show($('r2b-w'+i),clamp((t-k)/0.04),`translateY(${f2(-6*Math.sin((t-k)*3+i))}px) rotate(${f2((i%2?4:-4)*(1-clamp(a,0,1))+2*Math.sin((t-k)*2+i))}deg) scale(${(0.2+0.8*clamp(a,0,1.25)).toFixed(4)})`); });
}
function nyanGfx(t){
  const A=SH('r1b'); if(t<A.a-0.05||t>A.b+0.2) return; const tt=t-A.a;
  const l=pop(t,A.a,16,0.6), r=pop(t,W.nyan2,16,0.6), n=pop(t,W.upl,20,0.4);
  show($('r1b-l'),clamp(tt/0.06),`translate(${f2(-500*(1-clamp(l,0,1.1)))}px,${f2(6*Math.sin(tt*2))}px) rotate(${f2(-3+Math.sin(tt*1.5))}deg)`);
  show($('r1b-r'),clamp((t-W.nyan2)/0.06),`translate(${f2(500*(1-clamp(r,0,1.1)))}px,${f2(6*Math.sin(tt*2+2))}px) rotate(${f2(3+Math.sin(tt*1.5+1))}deg)`);
  show($('r1b-ne'),clamp((t-W.upl)/0.05),`rotate(${f2(8*Math.sin((t-W.upl)*4))}deg) scale(${(0.2+0.8*clamp(n,0,1.3)).toFixed(4)})`);
}
function ctaGfx(t){
  const A=SH('cta'); if(t<A.a-0.05||t>A.b+0.2) return;
  cardIn('cta-card',t,A.a);
  const q=pop(t,W.cta,18,0.5); show($('cta-q'),clamp((t-W.cta)/0.05),`scale(${(0.5+0.5*clamp(q,0,1.15)).toFixed(4)})`);
  const b=pop(t,W.ment,18,0.4); show($('cta-b'),clamp((t-W.ment)/0.04),`rotate(${f2(12*Math.sin((t-W.ment)*6))}deg) scale(${(0.2+0.8*clamp(b,0,1.3)).toFixed(4)})`);
  if(t<W.ment) show($('cta-b'),0);
}
function episode(t){ memeCards(t); hookGfx(t); board(t); year(t); chip('chA',CA,t); chip('chB',CB,t); kbt(t); tap(t); introGfx(t); maxGfx(t); germanGfx(t); nyanGfx(t); ctaGfx(t); }

function render(t){ scenes(t); title(t); captions(t); episode(t); }
const proxy={_t:0}; Object.defineProperty(proxy,'t',{get(){return this._t;},set(v){this._t=v;render(v);}});
const tl=gsap.timeline({paused:true});
tl.to(proxy,{t:%%DUR%%,duration:%%DUR%%,ease:'none'},0);
render(0);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>render(proxy._t));
window.__timelines=window.__timelines||{}; window.__timelines["main"]=tl;
})();
</script>
</body></html>
