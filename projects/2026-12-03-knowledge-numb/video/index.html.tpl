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
/* numb: chunky caption outline (caption prompt) */
.cap-stroke .cap>span{-webkit-text-stroke:0;z-index:1}
.cap-stroke .cap>span.ol{-webkit-text-stroke:24px #000;paint-order:stroke fill;color:#000;z-index:0}
.cap-stroke .cap>span.ol em{color:#000}
.cap>span,.stmp .lab,#pt .lab,.lab,.ctr-num{font-family:var(--font),sans-serif}
/* numb: second title line = pink emphasis stamp (user caption prompt) */
.op-midstory #title .tl:nth-of-type(2){background:var(--accent2);color:#fff;-webkit-text-stroke:12px var(--ink);paint-order:stroke fill;
  box-shadow:0 0 0 8px var(--ink);transform:rotate(-4deg);padding:.12em 44px .02em}
/* numb: nerve map of the legs (pixabay-7485672.png, lines turned white) over the neuron plate, signal pulses run up to the brain */
#nv{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}
#nv img{position:absolute;left:-117px;top:-1058px;width:1404px;height:2803px;filter:drop-shadow(0 0 10px rgba(255,255,255,.55))}
#nv svg{position:absolute;left:0;top:0;overflow:visible}
#nv polyline{fill:none;stroke:var(--accent);stroke-width:14;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:100 100;stroke-dashoffset:100;
  filter:drop-shadow(0 0 14px var(--accent))}
#nv circle{fill:#fff;stroke:var(--accent);stroke-width:8;filter:drop-shadow(0 0 18px var(--accent))}
/* numb: English name tag on the pin cushion (said by the voice right after: pins and needles) */
#pt{position:absolute;left:540px;top:640px;width:0;height:0;opacity:0}
#pt .str{position:absolute;left:-3px;top:-240px;width:6px;height:250px;background:#fff;box-shadow:0 0 0 3px #000}
#pt .pin{position:absolute;left:-26px;top:-270px;width:52px;height:52px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 6px #000}
#pt .lab{position:absolute;left:0;top:0;transform:translateX(-50%);font-weight:900;font-size:80px;line-height:1.4;color:#fff;
  -webkit-text-stroke:12px #000;paint-order:stroke fill;background:var(--accent2);padding:4px 40px 6px;border-radius:14px;box-shadow:0 0 0 8px #000,0 18px 0 rgba(0,0,0,.35)}

</style></head><body>
<div id="root" class="%%CAPSTYLE%% %%OPENING%%" data-composition-id="main" data-start="0" data-duration="%%DUR%%" data-width="1080" data-height="1920"
 data-motion-blur="on" data-motion-blur-events="on">
<div id="fontwarm" aria-hidden="true" style="position:absolute;left:-4000px;top:0;white-space:nowrap;font-family:Kanit"><b style="font-weight:400">0123456789 abcdefghijklmnopqrstuvwxyz ABCDEFGHIJKLMNOPQRSTUVWXYZ ?!./% กขค่้</b><b style="font-weight:700">0123456789 abcdefghijklmnopqrstuvwxyz ABCDEFGHIJKLMNOPQRSTUVWXYZ ?!./% กขค่้</b><b style="font-weight:900">0123456789 abcdefghijklmnopqrstuvwxyz ABCDEFGHIJKLMNOPQRSTUVWXYZ ?!./% กขค่้</b></div>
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
<div id="nv" data-layout-allow-overflow data-layout-allow-overlap><img src="assets/nerve-w.png" alt=""/><svg width="1080" height="1920" viewBox="0 0 1080 1920"><polyline id="nv-p0" points="398,1636 376,1351 354,1044 332,694 409,344 441,256" pathLength="100"/><polyline id="nv-p1" points="803,1636 759,1351 715,1044 628,694 540,366 441,256" pathLength="100"/><circle id="nv-d00" r="22"/><circle id="nv-d01" r="22"/><circle id="nv-d02" r="22"/><circle id="nv-d10" r="22"/><circle id="nv-d11" r="22"/><circle id="nv-d12" r="22"/></svg></div>
<div id="pt" data-layout-allow-overflow data-layout-allow-overlap><div class="str"></div><div class="pin"></div><div class="lab">ชื่อเล่นฝรั่ง</div></div>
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
  const ol=capEls[i].nextElementSibling; if(ol&&ol.classList.contains('ol')){ ol.style.opacity=capEls[i].style.opacity; ol.style.transform=capEls[i].style.transform; }
  capWords(i,t);
}
// EPISODE MOTION: editor adds functions of t for the episode graphics and calls them in render()
const EPI={nerve:SC.find(s=>s.id==='nerve'), eng:SC.find(s=>s.id==='english'), flashAt:15.24};
// the nerve map and the name tag ride inside their shot (scene opacity, transitions and camera apply to them too)
if(EPI.nerve) $('kb-nerve').appendChild($('nv'));
if(EPI.eng) $('kb-english').appendChild($('pt'));
function episode(t){
  if(EPI.nerve){ const s=EPI.nerve, u=t-s.a, on=t>=s.a&&t<s.b+0.4, nv=$('nv');
    nv.style.opacity=on?'1':'0';
    if(on){ const a=S(u,14,0.7); nv.firstElementChild.style.transform=`scale(${(1.12-0.12*a).toFixed(4)})`;
      nv.firstElementChild.style.transformOrigin='540px 1000px';
      for(let i=0;i<2;i++){ const pl=$('nv-p'+i), L=pl.getTotalLength();
        pl.style.strokeDashoffset=f2(100*(1-eo((u-0.15-0.1*i)/0.55)));
        for(let k=0;k<3;k++){ const c=$(`nv-d${i}${k}`), v=((u-0.25-0.18*k-0.07*i)/0.6);
          const ph=v-Math.floor(v), vis=v>=0?1:0, P=pl.getPointAtLength(L*ph);
          c.setAttribute('cx',f2(P.x)); c.setAttribute('cy',f2(P.y)); c.style.opacity=f2(vis*Math.sin(Math.PI*ph)); } } } }
  if(EPI.eng){ const u=t-21.95, out=t-22.68, el=$('pt');
    if(u<0||out>0.1){ el.style.opacity='0'; }
    else { const p=u/0.2, k=p>=1?1:0.55+0.45*(1+3.4*Math.pow(clamp(p)-1,3)+2.4*Math.pow(clamp(p)-1,2)), o=out>0?1-out/0.1:1;
      el.style.opacity=f2(clamp(u/0.04)*o);
      el.style.transform=`scale(${(k*(out>0?1-0.5*out/0.1:1)).toFixed(4)}) rotate(${f2(7*Math.exp(-u*2.2)*Math.sin(u*9))}deg)`;
      el.style.transformOrigin='0px -250px'; } }
  // reveal flash on "โดนกด" (press enters with a zoom; the flash lands on the word)
  const fu=t-EPI.flashAt; if(fu>=0&&fu<0.1){ const fl=$('flash'); fl.style.opacity=f2(Math.max(+fl.style.opacity||0,0.85*(1-fu/0.1))); }
}
// MOTION v3.8 (fx.js, inlined by build_index.py): kinetic words, impacts, cut accents, focus/counter/sticker, parallax
%%FXJS%%
function render(t){ scenes(t); title(t); captions(t); fxRender(t); episode(t); }
const proxy={_t:0}; Object.defineProperty(proxy,'t',{get(){return this._t;},set(v){this._t=v;render(v);}});
const tl=gsap.timeline({paused:true});
tl.to(proxy,{t:%%DUR%%,duration:%%DUR%%,ease:'none'},0);
render(0);
if(document.fonts){ ['400','700','900'].forEach(w=>{ document.fonts.load(`${w} 80px Kanit`,'0123456789 pins ก่'); });
  document.fonts.ready.then(()=>render(proxy._t)); }
window.__timelines=window.__timelines||{}; window.__timelines["main"]=tl;
})();
</script>
</body></html>
