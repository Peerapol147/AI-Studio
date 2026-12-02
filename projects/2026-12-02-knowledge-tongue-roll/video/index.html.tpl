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
/* tongue-roll: ONE twin-pair grid across shots pairs + seven (33 identical-twin pairs -> the 7 that differ light up) */
#tg{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:2}
#tg .tg-bg{position:absolute;left:-40px;top:-40px;width:1160px;height:2000px;background:url(assets/pairsbg.jpg) center/cover}
#tg .tg-tint{position:absolute;inset:0;background:radial-gradient(ellipse 620px 520px at 50% 46%,color-mix(in srgb,var(--accent) 38%,transparent) 0%,transparent 100%),
  linear-gradient(180deg,color-mix(in srgb,var(--ink) 55%,transparent) 0%,color-mix(in srgb,var(--ink) 30%,transparent) 50%,color-mix(in srgb,var(--ink) 80%,transparent) 100%)}
#tg .tg-floor{position:absolute;left:-540px;top:1020px;width:2160px;height:1300px;transform-origin:50% 0;transform:perspective(700px) rotateX(62deg);
  background:repeating-linear-gradient(90deg,color-mix(in srgb,var(--accent) 45%,transparent) 0 3px,transparent 3px 120px),
  repeating-linear-gradient(0deg,color-mix(in srgb,var(--accent) 45%,transparent) 0 3px,transparent 3px 120px);opacity:.55;
  -webkit-mask-image:linear-gradient(180deg,#000 0%,transparent 70%);mask-image:linear-gradient(180deg,#000 0%,transparent 70%)}
#tg .tg-bok{position:absolute;border-radius:50%;background:radial-gradient(circle,color-mix(in srgb,var(--accent) 55%,transparent) 0%,transparent 70%)}
#tg .tg-bok.b2{background:radial-gradient(circle,color-mix(in srgb,var(--accent2) 45%,transparent) 0%,transparent 70%)}
#tg-grid{position:absolute;left:60px;top:528px;width:960px;height:562px;display:grid;grid-template-columns:repeat(6,150px);grid-auto-rows:82px;
  column-gap:12px;row-gap:14px;justify-content:center;transform-origin:50% 50%}
#tg-grid .pr{display:flex;align-items:center;justify-content:center;gap:4px;border-radius:24px;color:var(--ink);opacity:0;
  background:linear-gradient(180deg,#fff 0%,color-mix(in srgb,var(--bg) 85%,#fff) 100%);
  box-shadow:0 0 0 4px var(--ink),0 12px 18px rgba(0,0,0,.45)}
#tg-grid .pr:nth-child(31){grid-column:2}
#tg-grid .pr svg{width:58px;height:58px;stroke-width:2.6}
#tg-grid .pr.lit svg.b{color:var(--accent2)}
/* split: keep the lower label out of the bottom 20 % (Shorts/TikTok buttons) */
.h1 .half-lab{top:40px;bottom:auto}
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
<div id="tg" data-layout-allow-overflow data-layout-allow-overlap><div class="tg-bg"></div><div class="tg-tint"></div><div class="tg-floor"></div><i class="tg-bok" style="left:60px;top:240px;width:260px;height:260px"></i><i class="tg-bok" style="left:780px;top:380px;width:320px;height:320px"></i><i class="tg-bok b2" style="left:120px;top:1180px;width:220px;height:220px"></i><i class="tg-bok" style="left:860px;top:1300px;width:280px;height:280px"></i><i class="tg-bok" style="left:420px;top:140px;width:180px;height:180px"></i><i class="tg-bok b2" style="left:640px;top:1500px;width:240px;height:240px"></i>
<div id="tg-grid"><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div><div class="pr"><svg class="a" viewBox="0 0 24 24"><use href="#ic-user"/></svg><svg class="b" viewBox="0 0 24 24"><use href="#ic-user"/></svg></div></div></div>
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
  const tr=`translateY(${f2(16*(1-a))}px) scale(${(0.94+0.06*a).toFixed(4)})`;   // near-constant size (review round 4)
  capEls[i].style.transform=BOX?`translateX(-50%) ${tr}`:tr;
  capWords(i,t);
}
// EPISODE MOTION: editor adds functions of t for the episode graphics and calls them in render()
// tongue-roll: one twin-pair grid lives in shot pairs, then moves (same element) into shot seven: 33 pairs pop in with
// the counter, then on the flash the 7 pairs where one twin rolls and the other cannot light up and the rest fade
const TG=$('tg'), TGG=$('tg-grid'), PRS=[...TGG.children], SPA=SC.find(s=>s.id==='pairs'), SSE=SC.find(s=>s.id==='seven');
const LIT=[2,8,13,16,21,26,31];
PRS.forEach((p,k)=>{ if(LIT.includes(k)) p.dataset.lit='1'; });
function episode(t){
  if(!SPA||!SSE) return;
  const host=t<SSE.a?$('sh-pairs'):$('sh-seven');
  if(TG.parentNode!==host) host.insertBefore(TG,host.querySelector('.vig'));
  const u=t-SPA.a, v=t-SSE.a, span=(SC[SC.indexOf(SSE)+1]||{a:DUR}).a-SPA.a;
  TG.querySelector('.tg-bg').style.transform=`translate(${f2(-24*clamp(u/span))}px,${f2(10*Math.sin(u*1.3))}px) scale(${(1.04+0.05*clamp(u/span)).toFixed(4)})`;
  TG.querySelector('.tg-floor').style.backgroundPosition=`0px ${f2(u*90)}px`;
  [...TG.querySelectorAll('.tg-bok')].forEach((b,k)=>{b.style.transform=`translate(${f2(18*Math.sin(u*1.1+k))}px,${f2(-30*u-6*k*Math.cos(u+k))}px)`; b.style.opacity=f2(0.55+0.35*Math.sin(u*2+k));});
  TGG.style.transform=`scale(${(1+0.035*clamp(u/span)).toFixed(4)}) rotate(${f2(-1.2+1.2*clamp(u/span))}deg)`;
  PRS.forEach((p,k)=>{
    const a=S(u-0.02-k*0.0135,18,0.55), lit=p.dataset.lit==='1', w=v-LIT.indexOf(k)*0.035;
    const on=v>=0?S(w,20,0.5):0, fade=v>=0?eo(v/0.25):0;
    let sc=0.4+0.6*a, op=clamp((u-0.02-k*0.0135)/0.06), y=3*Math.sin(u*3+k*0.7);
    if(lit){ sc*=1+0.16*on; p.classList.toggle('lit',on>0.5);
      p.style.background=on>0.5?'var(--accent)':''; p.style.color=on>0.5?'var(--text)':'';
      p.style.boxShadow=on>0.5?`0 0 0 5px var(--ink),0 0 ${f2(30+12*Math.sin(v*9))}px var(--accent),0 12px 18px rgba(0,0,0,.45)`:'';
      p.style.zIndex='2'; }
    else { op*=1-0.75*fade; sc*=1-0.08*fade; }
    p.style.opacity=f2(op); p.style.transform=`translateY(${f2(y)}px) scale(${sc.toFixed(4)})`;
  });
}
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
