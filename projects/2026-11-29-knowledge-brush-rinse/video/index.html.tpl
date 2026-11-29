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
.cap{position:absolute;left:10px;width:1000px;top:1190px;height:0;text-align:center}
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
/* ---- brush-rinse: every colour is a palette variable (ocean-teal or any other look) ---- */
#root{--ivory:color-mix(in srgb,var(--text) 84%,var(--accent2));--ivory2:color-mix(in srgb,var(--text) 66%,var(--accent2));
  --dentin:color-mix(in srgb,color-mix(in srgb,var(--text) 52%,var(--accent2)) 70%,var(--bg));
  --water:color-mix(in srgb,var(--bg2) 70%,var(--accent) 30%)}
.card{position:absolute;border-radius:30px;overflow:hidden;box-shadow:0 0 0 8px var(--ink),0 30px 70px rgba(0,0,0,.6);transform-origin:50% 50%}
.card img{width:100%;height:100%;object-fit:cover;display:block}
.gx{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}
.gx>svg{position:absolute;left:0;top:0}
.xsbg{background:radial-gradient(ellipse at 50% 30%,color-mix(in srgb,var(--bg2) 55%,var(--bg)) 0%,var(--bg) 70%)}
.pill{position:absolute;white-space:nowrap;transform-origin:50% 100%}
.pill span{display:inline-block;font-weight:900;font-size:62px;line-height:1.38;padding:4px 34px 10px;border-radius:999px;
  color:var(--ink);background:var(--accent);box-shadow:0 0 0 6px var(--ink),0 10px 0 rgba(0,0,0,.3)}
.pill.dim span{background:var(--panel);color:var(--paneltext)}
.pill.sm span{font-size:44px;padding:2px 26px 8px}
.ptr{position:absolute;left:50%;bottom:-22px;width:0;height:0;margin-left:-16px;border:16px solid transparent;border-top:18px solid var(--accent)}
.meter{position:absolute;left:150px;top:1400px;width:780px}
.meter .mt{font-weight:700;font-size:40px;color:var(--text);margin-bottom:12px;display:flex;justify-content:space-between}
.meter .mt b{color:var(--accent);font-weight:900}
.meter .tr{height:40px;border-radius:20px;background:color-mix(in srgb,var(--ink) 70%,var(--bg2));box-shadow:0 0 0 5px var(--ink);overflow:hidden}
.meter .fi{height:100%;width:100%;border-radius:20px;background:linear-gradient(90deg,var(--bg2),var(--accent));transform-origin:0 50%}
.side{position:absolute;top:250px;width:520px;text-align:center}
.vdiv{position:absolute;top:170px;width:10px;height:880px;margin-left:-5px;background:var(--ink);box-shadow:0 0 0 3px color-mix(in srgb,var(--accent) 40%,transparent)}
.okb{position:absolute;width:130px;height:130px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 8px var(--ink),0 0 50px var(--accent);color:var(--ink)}
.okb svg{position:absolute;left:20px;top:20px;width:90px;height:90px;stroke-width:3.2}
/* NHS / advice card (no NHS logo: plain text) */
.ncard{position:absolute;left:90px;top:400px;width:900px;height:720px;border-radius:44px;background:var(--panel);
  box-shadow:0 0 0 9px var(--ink),0 30px 70px rgba(0,0,0,.5);transform-origin:50% 50%;overflow:hidden}
.ncard .ic{position:absolute;left:375px;top:56px;width:150px;height:150px;border-radius:50%;background:var(--accent);color:var(--ink);box-shadow:0 0 0 7px var(--ink)}
.ncard .ic svg{position:absolute;left:30px;top:28px;width:90px;height:90px;stroke-width:2.4}
.ncard .l1{position:absolute;left:0;top:236px;width:900px;text-align:center;font-weight:900;font-size:70px;line-height:1.4;color:var(--paneltext)}
.ncard .l2{position:absolute;left:0;top:340px;width:900px;display:flex;justify-content:center;align-items:center;gap:26px;font-weight:900;font-size:70px;line-height:1.4;color:var(--paneltext)}
.ncard .l2 svg{width:150px;height:90px;border-radius:8px;box-shadow:0 0 0 5px var(--ink)}
.ncard .l3{position:absolute;left:0;top:460px;width:900px;text-align:center;font-weight:900;font-size:170px;line-height:1.3;color:var(--accent);letter-spacing:6px}
.ncard .hd{position:absolute;left:0;top:60px;width:900px;text-align:center;font-weight:900;font-size:96px;line-height:1.4;color:var(--paneltext)}
.ncard .src{position:absolute;left:50%;top:-10px;transform:translateX(-50%)}
.row{position:absolute;left:80px;width:740px;height:130px;border-radius:30px;background:color-mix(in srgb,var(--ink) 55%,var(--panel));display:flex;align-items:center;gap:26px;padding:0 30px}
.row .bx{flex:none;width:76px;height:76px;border-radius:50%;box-shadow:0 0 0 6px var(--accent);color:var(--ink);position:relative}
.row .bx svg{position:absolute;left:10px;top:10px;width:56px;height:56px;stroke-width:3.4;opacity:0}
.row .tx{font-weight:900;font-size:60px;color:var(--paneltext);white-space:nowrap}
.row .sk{height:30px;border-radius:15px;background:color-mix(in srgb,var(--paneltext) 18%,transparent)}
/* clock / timeline */
.ck{position:absolute;left:190px;top:330px;width:700px;height:700px}
.tlx{position:absolute;left:0;top:0;width:1080px;height:1920px}
.node{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:14px}
.node .dot{width:180px;height:180px;border-radius:50%;background:var(--panel);box-shadow:0 0 0 8px var(--ink),0 0 0 14px var(--accent);position:relative;color:var(--accent)}
.node .dot svg{position:absolute;left:36px;top:36px;width:108px;height:108px}
.node .nl{font-weight:900;font-size:54px;color:var(--text);white-space:nowrap;-webkit-text-stroke:10px var(--ink);paint-order:stroke fill}
.badge{position:absolute;width:96px;height:96px;border-radius:50%;box-shadow:0 0 0 6px var(--ink)}
.badge svg,.node .dot .badge svg{position:absolute;left:14px;top:14px;width:68px;height:68px;stroke-width:3.6}
/* poll */
.pcard{position:absolute;left:110px;top:330px;width:860px;height:820px;border-radius:40px;background:var(--panel);box-shadow:0 0 0 9px var(--ink),0 30px 70px rgba(0,0,0,.5);transform-origin:50% 0}
.pclip{position:absolute;left:330px;top:-34px;width:200px;height:74px;border-radius:20px;background:var(--accent2);box-shadow:0 0 0 7px var(--ink)}
.ptitle{position:absolute;left:0;top:70px;width:860px;text-align:center;font-weight:900;font-size:84px;line-height:1.4;color:var(--paneltext);transform-origin:50% 0}
.ppl{position:absolute;left:0;top:0;width:1080px;height:1920px}
.pp{position:absolute;width:150px;height:200px;color:color-mix(in srgb,var(--paneltext) 30%,var(--panel));transform-origin:50% 100%}
.pp svg{width:150px;height:200px;overflow:visible}
/* vote buttons + overlay layer */
#ep{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:30;pointer-events:none}
#ep .g{position:absolute;opacity:0}
.vbtn{position:absolute;top:1360px;height:150px;border-radius:75px;display:flex;align-items:center;justify-content:center;gap:20px;
  font-weight:900;font-size:76px;line-height:1;box-shadow:0 0 0 8px var(--ink),0 14px 0 rgba(0,0,0,.35);transform-origin:50% 50%}
.vbtn svg{width:70px;height:70px;stroke-width:2.8}
.vbtn span{display:block;transform:translateY(-4px)}
#vb1{left:110px;width:380px;background:var(--panel);color:var(--paneltext)}
#vb2{left:530px;width:440px;background:var(--accent);color:var(--ink)}
#lclock{left:700px;top:330px;width:300px;height:300px}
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
<div id="gpool" style="display:none">
 <!-- tooth-surface cross-section: one scene that morphs fluor -> shield -> dense -> dense2 -> dilute -> split -->
 <div class="gx xsbg" id="gx-xs">
  <svg id="xsv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>
  <div class="pill" id="xl"><span id="xlt">ฟลูออไรด์</span><i class="ptr"></i></div>
  <div class="pill sm dim" id="xen" style="left:60px;top:790px"><span>เคลือบฟัน</span></div>
  <div class="meter" id="xm"><div class="mt"><span>ฟลูออไรด์ที่ผิวฟัน</span><b id="xmv">ปานกลาง</b></div><div class="tr"><div class="fi" id="xmf"></div></div></div>
  <div class="vdiv" id="xdiv" style="left:1100px"></div>
  <div class="side" id="xsl" style="left:10px"><div class="pill dim" style="position:relative;display:inline-block"><span>บ้วนน้ำ</span></div></div>
  <div class="side" id="xsr" style="left:550px"><div class="pill" style="position:relative;display:inline-block"><span>ไม่บ้วน</span></div></div>
  <div class="okb" id="xok" style="left:745px;top:390px"><svg><use href="#ic-check"/></svg></div>
 </div>
 <!-- waste: glowing dots spiral down a plug hole -->
 <div class="gx" id="gx-waste"><img src="assets/waste-bg.jpg" style="position:absolute;left:0;top:0;width:1080px;height:1920px" alt=""/>
  <svg id="wsv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg></div>
 <!-- NHS card -> advice card (no NHS logo: plain text only) -->
 <div class="gx xsbg" id="gx-nhs">
  <div class="ncard" id="nc">
   <div id="nA" style="position:absolute;left:0;top:0;width:900px;height:720px">
    <div class="ic" id="nic"><svg><use href="#ic-shield"/></svg></div>
    <div class="l1" id="nl1">หน่วยงานสุขภาพ</div>
    <div class="l2" id="nl2"><svg id="ukf" width="150" height="90" viewBox="0 0 60 36"></svg><span>อังกฤษ</span></div>
    <div class="l3" id="nl3">(NHS)</div>
   </div>
   <div id="nB" style="position:absolute;left:0;top:0;width:900px;height:720px;opacity:0">
    <div class="hd" id="nhd">คำแนะนำ</div>
    <div class="pill sm" id="nchip" style="left:0;top:196px;width:900px;text-align:center"><span>NHS แนะนำ</span></div>
    <div class="row" id="nr1" style="top:330px"><div class="bx"><svg id="nr1c"><use href="#ic-check"/></svg></div><div class="tx">แปรงเสร็จ</div></div>
    <div class="row" id="nr2" style="top:500px"><div class="bx" id="nr2b"></div><div class="tx">ถุยฟองทิ้ง</div></div>
   </div>
  </div>
 </div>
 <!-- clock: after brushing (07:00) -> noon -->
 <div class="gx xsbg" id="gx-clock">
  <svg id="cksv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>
  <div class="pill" id="ckl" style="left:0;top:960px;width:1080px;text-align:center"><span id="cklt">หลังแปรงฟัน</span></div>
 </div>
 <!-- timeline: brush -> mouthwash (crossed) -> after lunch -->
 <div class="gx xsbg" id="gx-notnow">
  <svg id="tlsv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>
  <div class="node" id="nd1" style="left:170px;top:820px"><div class="dot"><svg id="tb1" viewBox="0 0 90 90"></svg></div><div class="nl">แปรงฟัน</div></div>
  <div class="node" id="nd3" style="left:870px;top:820px"><div class="dot" style="box-shadow:0 0 0 8px var(--ink),0 0 0 14px var(--accent2);color:var(--accent2)"><svg><use href="#ic-clock"/></svg></div><div class="nl">หลังมื้อเที่ยง</div></div>
  <div class="node" id="nd2" style="left:400px;top:820px"><div class="dot" style="background:var(--accent);color:var(--ink)"><svg id="mwb" viewBox="0 0 90 90"></svg>
   <div class="badge" id="bdx" style="left:120px;top:110px;background:var(--accent2);color:var(--ink)"><svg><use href="#ic-x"/></svg></div>
   <div class="badge" id="bdok" style="left:120px;top:110px;background:var(--text);color:var(--ink)"><svg><use href="#ic-check"/></svg></div></div><div class="nl">น้ำยาบ้วนปาก</div></div>
 </div>
 <!-- poll: clipboard card, 10 people, 6 light up on "10" -->
 <div class="gx xsbg" id="gx-poll">
  <div class="pcard" id="pc"><div class="pclip"></div><div class="ptitle" id="pt">โพลในอังกฤษ</div></div>
  <div class="ppl" id="ppl"></div>
 </div>
</div>
<div id="ep">
 <svg class="g" id="spo" width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0">
  <path id="spa" d="M612 1006C760 1000 930 1090 905 1230C890 1310 865 1350 842 1392" fill="none" style="stroke:var(--accent2)" stroke-width="15" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1"/>
  <path id="sph" d="M806 1352L840 1400L892 1372" fill="none" style="stroke:var(--accent2)" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>
  <g id="spb"></g>
 </svg>
 <div class="g pill" id="spp" style="left:640px;top:1418px;width:420px;text-align:center"><span><svg width="50" height="50" style="vertical-align:-8px;margin-right:12px;stroke-width:3.4"><use href="#ic-check"/></svg>ถุยฟองทิ้ง</span></div>
 <svg class="g" id="drs" width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0"></svg>
 <div class="g" id="lclock"><svg id="lcsv" width="300" height="300" viewBox="0 0 300 300"></svg>
  <div class="pill sm" style="left:-20px;top:300px;width:340px;text-align:center"><span>เที่ยง</span></div></div>
 <div class="g vbtn" id="vb1"><svg><use href="#ic-droplets"/></svg><span>บ้วน</span></div>
 <div class="g vbtn" id="vb2"><span>ไม่บ้วน</span></div>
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
// EPISODE MOTION (brush-rinse). Word times from words.json (const W), shot times from shots-th.json; every change lands on a word.
const W=%%WORDS%%;
const NS='http://www.w3.org/2000/svg';
const mk=(tag,at,par)=>{const e=document.createElementNS(NS,tag); for(const k in at) e.setAttribute(k,at[k]); if(par) par.appendChild(e); return e;};
const hh=(i,k)=>{const v=Math.sin(i*12.9898+k*78.233)*43758.5453; return v-Math.floor(v);};
const shotAt=id=>SC.find(s=>s.id===id);
const pop=(t,a,w=20,z=0.55)=>t<a?0:S(t-a,w,z);
const P=(t,v0,keys)=>{let v=v0,prev=v0; for(const [a,val,w,z] of keys){ v+=(val-prev)*pop(t,a,w||12,z||0.7); prev=val;} return v;};
const op=(el,o)=>{el.style.opacity=f2(clamp(o));};
const setT=(el,s)=>{if(el.textContent!==s) el.textContent=s;};
// ---- graphics nodes live in the slot of the shot that is on screen (one scene carried across its shots) ----
const GROUPS=[['gx-xs',['fluor','shield','dense','dense2','dilute','split']],['gx-waste',['waste']],['gx-nhs',['nhs','advice']],
  ['gx-clock',['clock']],['gx-notnow',['notnow']],['gx-poll',['pollcard','poll']]];
// consecutive shots of one graphic scene: plain cut (a 0.1 s fade-in of the empty slot would dim the carried scene)
GROUPS.forEach(([,ids])=>ids.forEach((k,j)=>{ if(!j) return; const s=shotAt(k), i=SC.indexOf(s); if(i>0&&SC[i-1].id===ids[j-1]) s.k='cut'; }));
function slots(t){ GROUPS.forEach(([nid,ids])=>{ let id=ids[0]; ids.forEach(k=>{const s=shotAt(k); if(s&&t>=s.a-0.001) id=k;});
  const host=$('g-'+id), n=$(nid); if(host&&n.parentNode!==host) host.appendChild(n); }); }
// ---- still cards: parallax + punch on the hit word; the loop shot runs backwards so the last frame = frame 0 ----
const CARDS=SC.map(s=>({s,el:$('cd-'+s.id)})).filter(c=>c.el);
const HITS={spit1:W.bwn,gargle:W.klua,spit2:W.tui};
function cards(t){
  CARDS.forEach(({s,el})=>{ if(t<s.a-0.05||t>s.b+0.2) return;
    let u=clamp((t-s.a)/Math.max(0.3,s.b-s.a)); if(s.beat==='loop') u=1-clamp((t-s.a)/(DUR-s.a));
    const h=HITS[s.id], pu=h&&t>=h?0.07*clamp((t-h)/0.05)*Math.exp(-(t-h)*5):0;
    el.style.transform=`translateY(${f2(-30*u)}px) rotate(${((u-0.5)*1.4).toFixed(3)}deg) scale(${(1+0.07*u+pu).toFixed(4)})`; });
}
// ================= tooth-surface cross-section (fluor .. split): one scene, two clipped instances for the split ==========
const xsv=$('xsv');
const ys=x=>620+16*Math.sin(x/150+0.6)+7*Math.sin(x/53+2), yd=x=>905+9*Math.sin(x/34);
(function defs(){
  const d=mk('defs',{},xsv);
  const g1=mk('linearGradient',{id:'gEn',x1:0,y1:0,x2:0,y2:1},d);
  mk('stop',{offset:0,style:'stop-color:var(--ivory)'},g1); mk('stop',{offset:1,style:'stop-color:var(--ivory2)'},g1);
  const g2=mk('linearGradient',{id:'gDe',x1:0,y1:0,x2:0,y2:1},d);
  mk('stop',{offset:0,style:'stop-color:var(--dentin)'},g2); mk('stop',{offset:0.75,style:'stop-color:var(--dentin);stop-opacity:.55'},g2); mk('stop',{offset:1,style:'stop-color:var(--dentin);stop-opacity:0'},g2);
  const f=mk('filter',{id:'glow',x:'-50%',y:'-50%',width:'200%',height:'200%'},d);
  mk('feGaussianBlur',{in:'SourceGraphic',stdDeviation:7,result:'b'},f); const m=mk('feMerge',{},f); mk('feMergeNode',{in:'b'},m); mk('feMergeNode',{in:'b'},m); mk('feMergeNode',{in:'SourceGraphic'},m);
  const c1=mk('clipPath',{id:'cA',clipPathUnits:'userSpaceOnUse'},d); mk('rect',{id:'cAr',x:0,y:0,width:1080,height:1920},c1);
  const c2=mk('clipPath',{id:'cB',clipPathUnits:'userSpaceOnUse'},d); mk('rect',{id:'cBr',x:1080,y:0,width:0,height:1920},c2);
  const c3=mk('clipPath',{id:'cF',clipPathUnits:'userSpaceOnUse'},d); mk('rect',{id:'cFr',x:-400,y:0,width:2000,height:1920},c3);
  const c4=mk('clipPath',{id:'cTop',clipPathUnits:'userSpaceOnUse'},d); mk('rect',{x:0,y:0,width:1080,height:730},c4);
})();
// ambient specks (always drifting)
const AMB=[]; { const g=mk('g',{opacity:.5},xsv); for(let i=0;i<34;i++) AMB.push(mk('circle',{r:2+3*hh(i,9),style:'fill:var(--accent)'},g)); }
function pathTop(fn,x0=-420,x1=1500,n=90){let s=''; for(let k=0;k<=n;k++){const x=x0+(x1-x0)*k/n; s+=(k?'L':'M')+x.toFixed(1)+' '+fn(x).toFixed(1);} return s;}
function inst(name){
  const wrap=mk('g',{'clip-path':`url(#c${name})`},xsv), cam=mk('g',{},wrap);
  // enamel with prisms, scalloped junction, dentin with tubules
  let en=pathTop(ys); for(let k=90;k>=0;k--){const x=-420+1920*k/90; en+='L'+x.toFixed(1)+' '+yd(x).toFixed(1);} mk('path',{d:en+'Z',fill:'url(#gEn)'},cam);
  const pr=mk('g',{style:'stroke:var(--ink)',opacity:.11,'stroke-width':3,fill:'none'},cam);
  for(let x=-400;x<1500;x+=17){const y0=ys(x)+10,y1=yd(x)-8; mk('path',{d:`M${x} ${y0.toFixed(1)} Q${x+9} ${((y0+y1)/2).toFixed(1)} ${x+3} ${y1.toFixed(1)}`},pr);}
  let de='M-420 '+yd(-420).toFixed(1)+pathTop(yd).slice(1).replace(/^[^L]*/,''); de=pathTop(yd)+'L1500 1180L-420 1180Z'; mk('path',{d:de,fill:'url(#gDe)'},cam);
  mk('path',{d:pathTop(yd),fill:'none',style:'stroke:var(--ink)','stroke-width':4,opacity:.35},cam);
  const tu=mk('g',{style:'stroke:var(--ink)',opacity:.16,'stroke-width':3,fill:'none','stroke-linecap':'round'},cam);
  for(let x=-400;x<1500;x+=30){const y0=yd(x)+14; mk('path',{d:`M${x} ${y0.toFixed(1)} C${x+14} ${y0+60} ${x-14} ${y0+120} ${x+4} ${y0+190}`},tu);}
  mk('path',{d:pathTop(ys),fill:'none',style:'stroke:var(--ink)','stroke-width':5,opacity:.5},cam);
  // fluoride layer on the enamel surface
  const lay=mk('path',{style:'fill:var(--accent)',opacity:.55,filter:'url(#glow)'},cam);
  const layE=mk('path',{fill:'none',style:'stroke:var(--accent)','stroke-width':5},cam);
  // foam residue (clipped by the rinse wave front)
  const fo=mk('g',{'clip-path':'url(#cF)'},cam);
  const foP=mk('path',{style:'fill:var(--text);stroke:var(--text)','fill-opacity':.13,'stroke-opacity':.5,'stroke-width':4},fo);
  const bub=[]; for(let i=0;i<34;i++) bub.push(mk('circle',{style:'fill:var(--text);stroke:var(--text)','fill-opacity':.08,'stroke-opacity':.55,'stroke-width':3},fo));
  // fluoride dots
  const dg=mk('g',{filter:'url(#glow)'},cam), dots=[];
  for(let i=0;i<130;i++) dots.push({x:-60+1200*hh(i,1),d:hh(i,2),r:hh(i,3),s:5+6*hh(i,4),el:mk('circle',{style:'fill:var(--accent)'},dg)});
  // acid particles (shield) + impact ripple
  const ac=[]; for(let i=0;i<7;i++) ac.push(mk('rect',{width:22,height:22,rx:5,style:'fill:var(--accent2);stroke:var(--ink)','stroke-width':3},cam));
  const rip=mk('ellipse',{fill:'none',style:'stroke:var(--accent)','stroke-width':6},cam);
  // rinse water
  const wa=mk('path',{style:'fill:var(--water)',opacity:.42},cam);
  const waE=mk('path',{fill:'none',style:'stroke:var(--text)','stroke-width':6,opacity:.6,'stroke-linecap':'round'},cam);
  return {wrap,cam,lay,layE,foP,bub,dots,ac,rip,wa,waE,name};
}
// tooth silhouette for the zoom-in at the start of fluor
const SIL=mk('g',{},xsv);
{ const molar='M330 600C330 470 400 440 450 470C490 495 520 495 540 480C560 495 590 495 630 470C680 440 750 470 750 600C750 680 730 720 720 760C715 860 700 980 660 1060C640 1090 615 1070 610 1040L590 860C585 830 495 830 490 860L470 1040C465 1070 440 1090 420 1060C380 980 365 860 360 760C350 720 330 680 330 600Z';
  mk('path',{d:molar,style:'fill:var(--dentin);stroke:var(--ink)','stroke-width':10},SIL);
  mk('path',{d:molar,style:'fill:var(--ivory)','clip-path':'url(#cTop)'},SIL);
  mk('path',{d:molar,style:'fill:var(--dentin)',transform:'translate(540 720) scale(.78) translate(-540 -690)'},SIL);
  mk('path',{d:'M470 690C470 610 500 590 540 600C580 590 610 610 610 690C610 760 590 800 575 900L560 1000L540 860L520 1000L505 900C490 800 470 760 470 690Z',style:'fill:color-mix(in srgb,var(--accent2) 55%,var(--bg));stroke:var(--ink)','stroke-width':5},SIL);
  mk('path',{d:molar,fill:'none',style:'stroke:var(--ink)','stroke-width':10},SIL);
  SIL.box=mk('rect',{x:396,y:436,width:56,height:56,rx:8,fill:'none',style:'stroke:var(--accent)','stroke-width':7,filter:'url(#glow)'},SIL); }
const XA=inst('A'), XB=inst('B');
function drawInst(X,st,t){
  const {k,cx,cy,D,H,T,G,F,wx,dil}=st;
  X.cam.setAttribute('transform',`translate(540 620) scale(${k.toFixed(4)}) translate(${(-cx).toFixed(1)} ${(-cy).toFixed(1)})`);
  // layer
  let top='',bot=''; for(let q=0;q<=90;q++){const x=-420+1920*q/90, th=T*(1+0.12*Math.sin(x/40+t*3)); top+=(q?'L':'M')+x.toFixed(1)+' '+(ys(x)-th).toFixed(1);}
  for(let q=90;q>=0;q--){const x=-420+1920*q/90; bot+='L'+x.toFixed(1)+' '+ys(x).toFixed(1);}
  X.lay.setAttribute('d',top+bot+'Z'); X.lay.setAttribute('opacity',f2(clamp(T/8)*(0.35+0.35*G)));
  X.layE.setAttribute('d',top); X.layE.setAttribute('opacity',f2(clamp(T/6)*(0.5+0.5*G)));
  // foam
  const Fh=200*F; let fp=''; for(let q=0;q<=240;q++){const x=-420+1920*q/240, b=0.66+0.2*Math.sin(x/61+1.3)+0.14*Math.abs(Math.sin(x/34+0.4));
    fp+=(q?'L':'M')+x.toFixed(1)+' '+(ys(x)-6-Fh*b+3*Math.sin(t*2+x/50)).toFixed(1);}
  for(let q=120;q>=0;q--){const x=-420+1920*q/120; fp+='L'+x.toFixed(1)+' '+(ys(x)-2).toFixed(1);}
  X.foP.setAttribute('d',fp+'Z'); X.foP.setAttribute('opacity',f2(clamp(F*3)));
  X.bub.forEach((b,i)=>{const x=-40+1160*hh(i,5), y=ys(x)-12-Fh*0.7*hh(i,6)+4*Math.sin(t*2.4+i);
    b.setAttribute('cx',x.toFixed(1)); b.setAttribute('cy',y.toFixed(1)); b.setAttribute('r',f2(F*(7+16*hh(i,7)))); });
  // dots
  X.dots.forEach((o,i)=>{ let a=clamp((D-o.r)/0.08), dx=0, dy=0;
    if(dil>0){ const p=clamp((wx-o.x)/180); if(o.r>0.3){ a*=1-p*dil; dx=170*p*dil*(0.5+o.d); dy=-90*p*o.d; } }
    const x=o.x+dx+6*Math.sin(t*1.3+i), y=ys(o.x)-10-o.d*H+dy+5*Math.sin(t*2.1+i*1.7);
    o.el.setAttribute('cx',x.toFixed(1)); o.el.setAttribute('cy',y.toFixed(1));
    o.el.setAttribute('r',f2(o.s*(0.6+0.4*a)*(1+0.12*G*Math.sin(t*5+i)))); o.el.setAttribute('opacity',f2(a*(0.65+0.35*G))); });
  // water
  if(wx>-300){ let wp='', we=''; for(let q=0;q<=40;q++){const y=150+(ys(wx)+4-150)*q/40, x=wx+28*Math.sin(y/45+t*6)+18*Math.sin(y/19-t*4);
      wp+=(q?'L':'M')+x.toFixed(1)+' '+y.toFixed(1); we+=(q?'L':'M')+x.toFixed(1)+' '+y.toFixed(1);}
    wp+=`L-420 ${ys(-420).toFixed(1)}L-420 150Z`; X.wa.setAttribute('d',wp); X.waE.setAttribute('d',we);
    X.wa.setAttribute('opacity',f2(0.42*(1-0.6*clamp((wx-1300)/500)))); X.waE.setAttribute('opacity',f2(0.6*clamp((1500-wx)/300)));
  } else { X.wa.setAttribute('d',''); X.waE.setAttribute('d',''); }
}
const xl=$('xl'), xlt=$('xlt'), xm=$('xm'), xmf=$('xmf'), xmv=$('xmv');
const LBL=[[W.fl,'ฟลูออไรด์'],[W.kan,'เกราะกันฟันผุ'],[W.kang,'ยาสีฟันที่ค้างอยู่'],[W.khem,'เข้มข้น'],[W.jue,'เจือจาง']];
function xs(t){
  const F0=shotAt('fluor').a, SP=shotAt('split').a;
  if(t<F0-0.2||t>SP+3) return;
  // intro: zoom from the whole tooth into the enamel surface
  const iz=eio((t-F0-0.05)/0.55);
  SIL.setAttribute('transform',`translate(424 464) scale(${(1+10*iz*iz).toFixed(3)}) translate(-424 -464)`); SIL.setAttribute('opacity',f2(1-clamp((iz-0.45)/0.35)));
  SIL.box.setAttribute('opacity',f2(0.6+0.4*Math.sin(t*12)));
  const det=clamp((iz-0.35)/0.45);
  // camera + state of instance A (springs land on words)
  const k=P(t,0.62,[[F0+0.05,1.0,7,0.9],[W.fp-0.12,1.1,10,0.7],[shotAt('dense').a+0.02,0.94,10,0.8],[W.khem,1.32,9,0.75],[shotAt('dilute').a+0.01,1.0,10,0.8],[SP+0.02,0.96,10,0.8]]);
  const cx=P(t,424,[[F0+0.05,540,7,0.9],[W.khem,560,9,0.75],[shotAt('dilute').a,540,10,0.8]]);
  const cy=P(t,560,[[F0+0.05,590,7,0.9],[W.fp-0.12,600,10,0.7],[shotAt('dense').a,540,10,0.8],[W.khem,550,9,0.75],[shotAt('dilute').a,580,10,0.8]]);
  const D=P(t,0,[[W.fl+0.05,0.42,6,0.95],[W.fp,0.55,8,0.8],[W.kang+0.15,0.84,7,0.9],[W.khem,0.99,9,0.8]]);
  const F=P(t,0,[[W.kang,1,9,0.62]]);
  const H=36+190*F;
  const T=P(t,0,[[W.fl+0.3,10,10,0.8],[W.fp,30,14,0.42],[W.jue+0.35,13,8,0.85]]);
  const G=P(t,0.7,[[W.fp,1,12,0.5],[W.khem,1.35,12,0.5],[W.jue+0.3,0.55,8,0.85]]);
  const wx=-320+1900*eio((t-W.jue+0.04)/1.05);
  drawInst(XA,{k,cx,cy,D,H,T,G,F,wx,dil:0.78},t);
  $('cFr').setAttribute('x',f2(Math.max(-400,wx+20))); $('cFr').setAttribute('width','3000');
  // instance B (split, right): the same surface not rinsed: dense, layer still glowing
  const dv=1100-560*pop(t,W.mai,13,0.62);
  $('cAr').setAttribute('width',f2(Math.max(0,dv))); $('cBr').setAttribute('x',f2(dv)); $('cBr').setAttribute('width',f2(Math.max(0,1080-dv)));
  XB.wrap.style.display=t>=W.mai-0.05?'':'none';
  if(t>=W.mai-0.05) drawInst(XB,{k,cx,cy,D:0.97,H:36+190*0.32,T:30,G:1.25+0.1*Math.sin(t*6),F:0.32,wx:-400,dil:0},t);
  XA.wrap.setAttribute('opacity',f2(det)); XB.wrap.setAttribute('opacity',f2(det));
  // acid particles bounce off the shield on "ฟันผุ"
  const t0=W.kan-0.15;
  XA.ac.forEach((r,i)=>{ const x=300+90*i+20*hh(i,8), surf=ys(x)-T-14;
    if(t<t0||t>W.fp+0.9){r.setAttribute('opacity',0);return;}
    let y,xx=x,al=1; if(t<W.fp){const p=clamp((t-t0)/(W.fp-t0)); y=lerp(200+60*hh(i,9),surf,p*p);} else {const ta=t-W.fp; y=surf-260*(1-Math.exp(-4*ta))*(0.6+0.5*hh(i,3)); xx=x+(i-3)*60*(1-Math.exp(-3*ta)); al=1-clamp(ta/0.8);}
    r.setAttribute('x',f2(xx-11)); r.setAttribute('y',f2(y-11)); r.setAttribute('opacity',f2(al)); r.setAttribute('transform',`rotate(${(45+t*120+i*30).toFixed(1)} ${f2(xx)} ${f2(y)})`); });
  { const ta=t-W.fp; XA.rip.setAttribute('opacity',f2(ta>0?0.9*(1-clamp(ta/0.5)):0)); XA.rip.setAttribute('cx',540); XA.rip.setAttribute('cy',f2(ys(540)-20));
    XA.rip.setAttribute('rx',f2(60+700*eo(ta/0.5))); XA.rip.setAttribute('ry',f2(14+60*eo(ta/0.5))); }
  // ambient specks
  AMB.forEach((c,i)=>{const u=(hh(i,10)+t*0.04*(0.5+hh(i,11)))%1; c.setAttribute('cx',f2(1080*hh(i,12)+20*Math.sin(t+i))); c.setAttribute('cy',f2(1500-1400*u)); c.setAttribute('opacity',f2(Math.sin(Math.PI*u)*0.5));});
  // label pill (one pill, text morphs on the word); hidden in the split
  let li=-1; LBL.forEach(([a],i)=>{if(t>=a) li=i;});
  const lp=li<0?0:pop(t,LBL[li][0],18,0.5), lin=li<0?0:1;
  if(li>=0) setT(xlt,LBL[li][1]);
  const splitOut=clamp((t-W.mai)/0.12);
  xl.style.left='0px'; xl.style.width='1080px'; xl.style.textAlign='center'; xl.style.top='200px';
  xl.style.opacity=f2(lin*(1-splitOut)); xl.style.transform=`scale(${(0.55+0.45*lp).toFixed(3)},${(0.8+0.2*lp).toFixed(3)})`;
  $('xen').style.opacity=f2(det*(1-clamp((t-W.kang)/0.2))); $('xen').style.transform=`translateY(${f2(8*Math.sin(t*2))}px)`;
  // meter
  const M=P(t,0.08,[[W.fl+0.1,0.5,7,0.9],[W.fp,0.64,9,0.7],[W.kang+0.15,0.84,8,0.8],[W.khem,0.97,9,0.7],[W.jue+0.3,0.3,7,0.85]]);
  xmf.style.transform=`scaleX(${clamp(M,0.02,1).toFixed(4)})`; setT(xmv,M<0.42?'จางลง':M<0.75?'ปานกลาง':'สูง');
  xm.style.opacity=f2(det*(1-splitOut)); xm.style.transform=`translateY(${f2(10*(1-det))}px)`;
  // split furniture
  $('xdiv').style.left=f2(dv)+'px';
  const s1=pop(t,W.mai+0.05,16,0.55), s2=pop(t,W.mai+0.22,16,0.55), ok=pop(t,W.mai+0.6,16,0.45);
  $('xsl').style.opacity=f2(clamp(s1*3)); $('xsl').style.transform=`translateY(${f2(40*(1-s1))}px) scale(${(0.6+0.4*s1).toFixed(3)})`;
  $('xsr').style.opacity=f2(clamp(s2*3)); $('xsr').style.transform=`translateY(${f2(40*(1-s2))}px) scale(${(0.6+0.4*s2).toFixed(3)})`;
  $('xok').style.opacity=f2(clamp(ok*3)); $('xok').style.transform=`scale(${(0.3+0.7*ok).toFixed(3)}) rotate(${f2(-20*(1-ok))}deg)`;
}
// ================= waste: glowing dots spiral down the plug hole; drain shot: a few over the footage ==========
const wsv=$('wsv'), WD=[], DD=[];
{ const d=mk('defs',{},wsv); const rg=mk('radialGradient',{id:'gMet'},d);
  mk('stop',{offset:0.55,style:'stop-color:color-mix(in srgb,var(--text) 70%,var(--bg2))'},rg); mk('stop',{offset:1,style:'stop-color:color-mix(in srgb,var(--text) 25%,var(--bg))'},rg);
  const f=mk('filter',{id:'glow2',x:'-50%',y:'-50%',width:'200%',height:'200%'},d); mk('feGaussianBlur',{in:'SourceGraphic',stdDeviation:6,result:'b'},f);
  const m=mk('feMerge',{},f); mk('feMergeNode',{in:'b'},m); mk('feMergeNode',{in:'SourceGraphic'},m);
  const g=mk('g',{id:'wdr'},wsv);
  mk('circle',{cx:540,cy:1000,r:250,fill:'url(#gMet)',style:'stroke:var(--ink)','stroke-width':10},g);
  mk('circle',{cx:540,cy:1000,r:170,style:'fill:var(--ink)'},g);
  for(let i=0;i<6;i++){const a=i*Math.PI/3; mk('circle',{cx:540+95*Math.cos(a),cy:1000+95*Math.sin(a),r:30,style:'fill:var(--bg)'},g);}
  mk('circle',{cx:540,cy:1000,r:28,style:'fill:var(--bg)'},g);
  const sw=mk('g',{id:'wsw',fill:'none',style:'stroke:var(--text)','stroke-width':5,'stroke-linecap':'round',opacity:.35},wsv);
  for(let i=0;i<9;i++){const a=i*2*Math.PI/9, r1=520, r2=230; let p=''; for(let q=0;q<=16;q++){const u=q/16, r=r1+(r2-r1)*u, an=a+1.6*u; p+=(q?'L':'M')+(540+r*Math.cos(an)).toFixed(1)+' '+(1000+r*0.9*Math.sin(an)).toFixed(1);} mk('path',{d:p},sw);}
  const dg=mk('g',{filter:'url(#glow2)'},wsv); for(let i=0;i<54;i++) WD.push(mk('circle',{style:'fill:var(--accent)'},dg));
  const d2=mk('defs',{},$('drs')); const f2_=mk('filter',{id:'glow3',x:'-50%',y:'-50%',width:'200%',height:'200%'},d2); mk('feGaussianBlur',{in:'SourceGraphic',stdDeviation:6,result:'b'},f2_);
  const m2=mk('feMerge',{},f2_); mk('feMergeNode',{in:'b'},m2); mk('feMergeNode',{in:'SourceGraphic'},m2);
  const g2=mk('g',{filter:'url(#glow3)'},$('drs')); for(let i=0;i<26;i++) DD.push(mk('circle',{style:'fill:var(--accent)'},g2)); }
function spiral(arr,t,cx,cy,R,rate,lastSpawn,t0,squash){
  arr.forEach((c,i)=>{ const s=(hh(i,1)+(t-t0)*rate)%1, born=t-s/rate;
    const r=18+R*Math.pow(1-s,1.35), an=hh(i,2)*6.283+8*Math.pow(s,1.5)+t*0.6;
    let a=clamp(s*6)*clamp((1-s)*3.5); if(born>lastSpawn||born<t0-1.2) a=0;
    c.setAttribute('cx',f2(cx+r*Math.cos(an))); c.setAttribute('cy',f2(cy+r*squash*Math.sin(an))); c.setAttribute('r',f2((5+7*hh(i,3))*(0.4+0.6*(1-s))));
    c.setAttribute('opacity',f2(a)); });
}
function waste(t){
  const s=shotAt('waste'); if(t>=s.a-0.15&&t<=s.b+0.2){ spiral(WD,t,540,1000,470,0.85,W.ting+0.55,s.a-1.2,0.9);
    $('wsw').setAttribute('transform',`rotate(${f2(t*70)} 540 1000)`); $('wdr').setAttribute('transform',`rotate(${f2(t*8)} 540 1000)`); }
  const d=shotAt('drain'), on=t>=d.a&&t<d.b;
  op($('drs'),on?clamp((t-W.ldee)/0.15):0); if(on) spiral(DD,t,470,900,420,0.9,d.b,d.a-1,0.85);
}
// ================= NHS card -> advice ==========
{ const u=$('ukf'); u.setAttribute('viewBox','0 0 60 36'); u.setAttribute('preserveAspectRatio','none');
  u.innerHTML='<rect width="60" height="36" fill="#012169"/><path d="M0 0L60 36M60 0L0 36" stroke="#fff" stroke-width="7"/><path d="M0 0L60 36M60 0L0 36" stroke="#C8102E" stroke-width="2.6"/><path d="M30 0V36M0 18H60" stroke="#fff" stroke-width="11"/><path d="M30 0V36M0 18H60" stroke="#C8102E" stroke-width="6.5"/>'; }
function nhs(t){
  const a=shotAt('nhs').a; if(t<a-0.2||t>shotAt('advice').b+0.2) return;
  const c=pop(t,a+0.02,15,0.6); $('nc').style.transform=`translateY(${f2(160*(1-c))}px) scale(${(0.72+0.28*c).toFixed(4)})`; op($('nc'),c*3);
  const i=pop(t,a+0.12,18,0.5); $('nic').style.transform=`scale(${(0.2+0.8*i).toFixed(3)}) rotate(${f2(-30*(1-i)+4*Math.sin(t*3))}deg)`;
  const l1=pop(t,W.nuay,16,0.7), l2=pop(t,W.ang-0.04,16,0.55), l3=pop(t,W.nhs,15,0.5);
  op($('nl1'),l1*2); $('nl1').style.transform=`translateY(${f2(40*(1-l1))}px)`;
  op($('nl2'),l2*2); $('nl2').style.transform=`translateX(${f2(-80*(1-l2))}px)`;
  op($('nl3'),l3*2); $('nl3').style.transform=`scale(${(1.5-0.5*l3).toFixed(3)})`;
  const b=pop(t,W.nae-0.06,14,0.7);
  op($('nA'),1-clamp(b*2)); $('nA').style.transform=`translateY(${f2(-120*b)}px)`;
  op($('nB'),clamp(b*2)); $('nB').style.transform=`translateY(${f2(120*(1-b))}px)`;
  // rows enter one by one on their own words (no empty placeholder rows)
  [['nr1',W.prng-0.04],['nr2',W.hai-0.04]].forEach(([id,a])=>{const r=pop(t,a,16,0.65); $(id).style.opacity=f2(clamp(r*3)); $(id).style.transform=`translateX(${f2(-700*(1-r))}px)`;});
  const chp=pop(t,W.nae+0.1,18,0.5); $('nchip').style.opacity=f2(clamp(chp*3)); $('nchip').style.transform=`scale(${(0.5+0.5*chp).toFixed(3)})`;
  $('nr2b').style.transform=`scale(${(1+0.08*Math.sin(t*9)).toFixed(3)})`;
  $('nhd').style.transform=`scale(${(0.7+0.3*pop(t,W.nae,18,0.5)).toFixed(3)})`;
  const ck=pop(t,W.prng+0.2,18,0.45); $('nr1c').style.opacity=f2(clamp(ck*3)); $('nr1c').style.transform=`scale(${(0.3+0.7*ck).toFixed(3)})`;
  $('nr1').querySelector('.bx').style.background=ck>0.05?'var(--accent)':'transparent';

}
// ================= clock 07:00 -> 12:00 ==========
const ck=$('cksv'), CX=540, CY=600, CR=320;
{ mk('circle',{cx:CX,cy:CY,r:CR,style:'fill:var(--panel);stroke:var(--ink)','stroke-width':16},ck);
  mk('circle',{cx:CX,cy:CY,r:CR-22,fill:'none',style:'stroke:var(--accent)','stroke-width':5,opacity:.6},ck);
  ck.sec=mk('path',{style:'fill:var(--accent)',opacity:.28},ck);
  for(let i=0;i<60;i++){const a=i*Math.PI/30, L=i%5?16:38, r=CR-40; mk('line',{x1:CX+r*Math.sin(a),y1:CY-r*Math.cos(a),x2:CX+(r-L)*Math.sin(a),y2:CY-(r-L)*Math.cos(a),style:'stroke:var(--paneltext)','stroke-width':i%5?4:10,'stroke-linecap':'round',opacity:i%5?.45:.9},ck);}
  [[12,0],[3,1],[6,2],[9,3]].forEach(([n,q])=>{const a=q*Math.PI/2, r=CR-118; const tx=mk('text',{x:CX+r*Math.sin(a),y:CY-r*Math.cos(a)+26,'text-anchor':'middle','font-size':76,'font-weight':900,style:'fill:var(--paneltext);font-family:var(--font)'},ck); tx.textContent=n;});
  ck.hh=mk('line',{x1:CX,y1:CY,x2:CX,y2:CY-180,style:'stroke:var(--text)','stroke-width':26,'stroke-linecap':'round'},ck);
  ck.mm=mk('line',{x1:CX,y1:CY,x2:CX,y2:CY-262,style:'stroke:var(--accent)','stroke-width':14,'stroke-linecap':'round'},ck);
  mk('circle',{cx:CX,cy:CY,r:26,style:'fill:var(--accent2);stroke:var(--ink)','stroke-width':6},ck);
  const lc=$('lcsv'); mk('circle',{cx:150,cy:150,r:132,style:'fill:var(--panel);stroke:var(--ink)','stroke-width':12},lc);
  for(let i=0;i<12;i++){const a=i*Math.PI/6; mk('line',{x1:150+105*Math.sin(a),y1:150-105*Math.cos(a),x2:150+88*Math.sin(a),y2:150-88*Math.cos(a),style:'stroke:var(--paneltext)','stroke-width':7,'stroke-linecap':'round'},lc);}
  lc.hh=mk('line',{x1:150,y1:150,x2:150,y2:78,style:'stroke:var(--text)','stroke-width':16,'stroke-linecap':'round'},lc);
  lc.mm=mk('line',{x1:150,y1:150,x2:150,y2:50,style:'stroke:var(--accent)','stroke-width':10,'stroke-linecap':'round'},lc);
  mk('circle',{cx:150,cy:150,r:14,style:'fill:var(--accent2)'},lc); }
function sector(h0,h1){const a0=h0/12*2*Math.PI, a1=h1/12*2*Math.PI, r=CR-24; if(a1-a0<0.01) return '';
  return `M${CX} ${CY}L${f2(CX+r*Math.sin(a0))} ${f2(CY-r*Math.cos(a0))}A${r} ${r} 0 ${a1-a0>Math.PI?1:0} 1 ${f2(CX+r*Math.sin(a1))} ${f2(CY-r*Math.cos(a1))}Z`;}
function clock(t){
  const s=shotAt('clock'); if(t>=s.a-0.2&&t<=s.b+0.2){
    const h=7+5*pop(t,W.yai,6.5,0.78)+0.02*Math.sin(t*20)*(t<W.yai?1:0);
    ck.hh.setAttribute('transform',`rotate(${f2(h*30)} ${CX} ${CY})`); ck.mm.setAttribute('transform',`rotate(${f2(h*360)} ${CX} ${CY})`);
    ck.sec.setAttribute('d',sector(7,h));
    const c=pop(t,s.a,14,0.6); ck.style.transform=`scale(${(0.8+0.2*c).toFixed(4)})`; ck.style.transformOrigin='540px 600px';
    const sw=t>=W.yai+0.7; setT($('cklt'),sw?'ย้ายไปตอนเที่ยง':'หลังแปรงฟัน');
    const lp=pop(t,sw?W.yai+0.7:s.a+0.05,18,0.5); $('ckl').style.transform=`scale(${(0.6+0.4*lp).toFixed(3)})`; op($('ckl'),clamp(lp*3)); }
  const L=shotAt('lunch'), on=t>=L.a&&t<L.b; op($('lclock'),on?clamp((t-L.a)/0.08):0);
  if(on){ const p=pop(t,L.a,16,0.5), hm=12-0.25*(1-pop(t,L.a,9,0.7)); $('lclock').style.transform=`scale(${(0.4+0.6*p).toFixed(3)}) rotate(${f2(-12*(1-p))}deg)`;
    $('lcsv').hh.setAttribute('transform',`rotate(${f2(hm*30)} 150 150)`); $('lcsv').mm.setAttribute('transform',`rotate(${f2(hm*360)} 150 150)`); }
}
// ================= timeline: mouthwash right after brushing -> crossed -> moves to after lunch ==========
{ $('tb1').innerHTML='<g fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M14 74L58 30"/><rect x="50" y="10" width="30" height="20" rx="6" transform="rotate(45 65 20)"/></g>';
  $('mwb').innerHTML='<g fill="none" stroke="currentColor" stroke-width="7" stroke-linejoin="round"><rect x="33" y="8" width="24" height="14" rx="3"/><path d="M30 22h30l8 16v40a6 6 0 0 1-6 6H28a6 6 0 0 1-6-6V38z"/><path d="M24 52h42"/></g>';
  const tl=$('tlsv'); mk('line',{x1:170,y1:820,x2:960,y2:820,style:'stroke:var(--text)','stroke-width':12,'stroke-linecap':'round',opacity:.3,'stroke-dasharray':'2 26'},tl);
  tl.tr=mk('path',{fill:'none',style:'stroke:var(--accent)','stroke-width':10,'stroke-linecap':'round','stroke-dasharray':'26 22'},tl);
  $('nd2').style.flexDirection='column-reverse'; }
function notnow(t){
  const s=shotAt('notnow'); if(t<s.a-0.2||t>s.b+0.2) return;
  const n1=pop(t,s.a,16,0.6), n3=pop(t,s.a+0.12,16,0.6);
  $('nd1').style.transform=`translate(-50%,-50%) scale(${(0.5+0.5*n1).toFixed(3)})`; $('nd3').style.transform=`translate(-50%,-50%) scale(${(0.5+0.5*n3).toFixed(3)})`;
  const x=pop(t,W.maichai,18,0.45), mv=pop(t,W.langp-0.2,8.5,0.72), shake=t>W.maichai&&t<W.langp-0.2?14*Math.sin((t-W.maichai)*40)*Math.exp(-(t-W.maichai)*5):0;
  const nx=400+470*mv, ny=820-290*eio(mv)-110*Math.sin(Math.PI*clamp(mv));
  $('nd2').style.left=f2(nx+shake)+'px'; $('nd2').style.top=f2(ny)+'px';
  $('nd2').style.transform=`translate(-50%,-50%) scale(${(0.5+0.5*pop(t,s.a+0.05,16,0.6)).toFixed(3)})`;
  const ok=pop(t,W.langp+0.25,16,0.45), xo=clamp(x*3)*(1-clamp((t-W.langp+0.15)/0.12));
  $('bdx').style.opacity=f2(xo); $('bdx').style.transform=`scale(${(0.3+0.7*x).toFixed(3)})`;
  $('bdok').style.opacity=f2(clamp(ok*3)); $('bdok').style.transform=`scale(${(0.3+0.7*ok).toFixed(3)})`;
  const tl=$('tlsv'); tl.tr.setAttribute('d',mv>0.01?`M400 820Q600 ${820-420*clamp(mv)} ${f2(nx)} ${f2(ny)}`:''); tl.tr.setAttribute('opacity',f2(clamp(mv*4)*0.8));
}
// ================= poll: 10 people, 6 light up on "10" ==========
const PP=[]; { const box=$('ppl');
  for(let i=0;i<10;i++){const d=document.createElement('div'); d.className='pp'; d.style.left=(540+(i%5-2)*170-75)+'px'; d.style.top=(i<5?560:830)+'px';
    d.innerHTML='<svg viewBox="0 0 150 200"><circle cx="75" cy="52" r="40" fill="currentColor"/><path d="M8 196C8 118 142 118 142 196Z" fill="currentColor"/></svg>'; box.appendChild(d); PP.push(d);} }
function poll(t){
  const a=shotAt('pollcard').a, b=shotAt('poll'); if(t<a-0.2||t>b.b+0.2) return;
  const c=pop(t,a+0.01,15,0.55); $('pc').style.transform=`scale(${(0.6+0.4*c).toFixed(4)})`; op($('pc'),clamp(c*3));
  const sh=pop(t,b.a+0.02,12,0.8); $('pt').style.transform=`translateY(${f2(-22*sh)}px) scale(${(1-0.4*sh).toFixed(3)})`;
  PP.forEach((d,i)=>{ const p=pop(t,a+0.08+0.035*i,18,0.55), lit=i<6?pop(t,W.sib+0.07*i,18,0.45):0;
    d.style.opacity=f2(clamp(p*3)); d.style.color=lit>0.05?'var(--accent)':'';
    d.style.transform=`translateY(${f2(60*(1-p)-30*lit*Math.exp(-(t-W.sib-0.07*i)*4)*(lit>0?1:0))}px) scale(${(0.5+0.5*p+0.12*lit).toFixed(3)})`;
    d.style.filter=lit>0.05?'drop-shadow(0 0 18px var(--accent))':'none'; });
}
// ================= vote buttons over the loop shot (gone before the seam so the last frame = frame 0) ==========
function vote(t){
  const out=1-clamp((t-(DUR-0.27))/0.12);
  [['vb1',W.ment+0.05,W.b1],['vb2',W.ment+0.17,W.b2]].forEach(([id,a,hit])=>{ const p=pop(t,a,16,0.55), k=t>=hit?0.16*Math.sin(Math.min(Math.PI,(t-hit)*14))*Math.exp(-(t-hit)*3):0;
    op($(id),clamp(p*3)*out); $(id).style.transform=`translateY(${f2(80*(1-p))}px) scale(${(0.6+0.4*p+k).toFixed(4)})`; });
}
// spit2: hand-drawn arrow from the mouth + foam drops down it on "ถุย" (the picture is brushing, the graphic shows the spit)
const SPB=[]; for(let i=0;i<7;i++) SPB.push(mk('circle',{style:'fill:var(--text);stroke:var(--ink)','stroke-width':3},$('spb')));
function spit(t){
  const s=shotAt('spit2'), on=t>=s.a&&t<s.b; op($('spo'),on?1:0); if(!on){op($('spp'),0);return;}
  const a=W.tui, d=eo((t-a)/0.38), path=$('spa'), L=path.getTotalLength();
  path.setAttribute('stroke-dashoffset',f2(1-d)); $('sph').setAttribute('opacity',f2(clamp((d-0.85)/0.15)));
  SPB.forEach((c,i)=>{ const u=clamp((t-a-0.06-0.07*i)/0.55), pt=path.getPointAtLength(L*eio(u)*0.94);
    c.setAttribute('cx',f2(pt.x+6*Math.sin(i*2.1))); c.setAttribute('cy',f2(pt.y)); c.setAttribute('r',f2(15+9*hh(i,4)));
    c.setAttribute('opacity',f2(u>0&&u<1?clamp(u*8)*clamp((1-u)*5):0)); });
  const p=pop(t,a+0.62,16,0.5); op($('spp'),clamp(p*3)); $('spp').style.transform=`scale(${(0.5+0.5*p).toFixed(3)}) rotate(${f2(-3*p)}deg)`;
}
function episode(t){ spit(t); slots(t); cards(t); xs(t); waste(t); nhs(t); clock(t); notnow(t); poll(t); vote(t); }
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
