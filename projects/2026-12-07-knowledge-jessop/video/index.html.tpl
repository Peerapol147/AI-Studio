<!doctype html>
<html lang="th">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<!-- GENERATED from index.html.tpl + shots.json by build.py: edit those, not index.html -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<link rel="stylesheet" href="fonts/fonts.css" />
<style>
:root{--ink:#fff;--ground:#07080a;--warm:#efe6d6;--font-cap:'Prompt',sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--ground)}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--ground);font-family:var(--font-cap)}
#scenes{position:absolute;inset:0;overflow:hidden;z-index:0;isolation:isolate}
.shot{position:absolute;inset:0;opacity:0;overflow:hidden;background:var(--ground)}
.shot .bg{position:absolute;inset:-40px;overflow:hidden}
.shot .bg img,.shot .bg video{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;opacity:.62}
.shot .box{position:absolute;left:0;width:1080px;overflow:hidden;
  -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 5%,#000 95%,transparent 100%);
          mask-image:linear-gradient(to bottom,transparent 0,#000 5%,#000 95%,transparent 100%)}
.shot .box .fg{position:absolute;left:0;top:0;transform-origin:0 0;max-width:none;object-fit:fill}
/* placeholder: quiet dark frame, a slow light drifting across, small note in the corner */
.ph-bg{position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 43%,#1a1c20 0%,#0b0c0e 60%,#060708 100%)}
.box.ph{background:linear-gradient(180deg,#191b1f,#101114);outline:1px solid rgba(255,255,255,.06)}
.ph-light{position:absolute;top:-20%;left:0;width:60%;height:140%;
  background:linear-gradient(100deg,transparent 0%,rgba(255,240,220,.05) 45%,rgba(255,240,220,.08) 50%,rgba(255,240,220,.05) 55%,transparent 100%)}
.wait{position:absolute;right:80px;top:250px;font:400 28px/1.3 var(--font-cap);color:rgba(255,255,255,.6);letter-spacing:.02em}
/* film look over the picture (not over the captions) */
#vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(110% 80% at 50% 45%,transparent 55%,rgba(0,0,0,.55) 100%)}
#grain{position:absolute;left:0;top:0;width:1080px;height:1920px;mix-blend-mode:overlay;opacity:.16;pointer-events:none}
#flick{position:absolute;inset:0;background:#fff4e0;opacity:0;pointer-events:none}
#topshade{position:absolute;left:0;right:0;top:0;height:460px;pointer-events:none;background:linear-gradient(180deg,rgba(0,0,0,.42),rgba(0,0,0,0))}
#capshade{position:absolute;left:0;right:0;top:1060px;bottom:0;pointer-events:none;
  background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.42) 30%,rgba(0,0,0,.42) 62%,rgba(0,0,0,.2) 100%)}
#flash{position:absolute;inset:0;background:#fffaf0;opacity:0;pointer-events:none}
/* captions: one whole phrase at a time, centred on y=1280 (67 %), max 2 lines, 90 px margins */
#caps{position:absolute;left:90px;right:90px;top:1280px;height:0}
.cap{position:absolute;left:0;right:0;top:0;transform:translateY(-50%);opacity:0;text-align:center;
  font:700 60px/1.42 var(--font-cap);color:var(--ink);text-wrap:balance;word-break:normal;line-break:auto;
  text-shadow:0 0 2px rgba(0,0,0,.85),0 2px 6px rgba(0,0,0,.7),0 4px 22px rgba(0,0,0,.55)}
.cap .ph1{display:inline-block;white-space:nowrap}
/* documentary tag, top-left, at most 4 in the clip */
.tag{position:absolute;left:84px;top:256px;opacity:0;display:flex;align-items:center;gap:18px;
  font:400 30px/1 var(--font-cap);letter-spacing:.24em;color:rgba(255,255,255,.88);text-shadow:0 0 2px rgba(0,0,0,.8),0 1px 10px rgba(0,0,0,.8),0 0 28px rgba(0,0,0,.6)}
.tag i{display:block;width:44px;height:2px;background:rgba(255,255,255,.75);transform-origin:0 50%}
#black{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%%DUR%%" data-width="1080" data-height="1920" data-fps="30">
<div id="scenes" data-layout-allow-overflow data-layout-allow-overlap>
%%SCENES%%
</div>
<canvas id="grain" width="270" height="480"></canvas>
<div id="flick"></div>
<div id="vig"></div>
<div id="flash"></div>
<div id="topshade"></div>
<div id="capshade"></div>
<div id="tags">
%%TAGS%%
</div>
<div id="caps" data-layout-allow-overflow>
%%CAPS%%
</div>
<div id="black"></div>
<audio id="vo" class="clip" data-start="0" data-duration="%%VODUR%%" data-track-index="30" data-volume="1" src="%%VO%%"></audio>
%%MUSIC%%
</div>
<script>
(function(){
const D=%%DATA%%, DUR=D.dur, FPS=30, W=1080;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const eio=x=>{x=clamp(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2};   // smooth in-out for the slow camera
const eo=x=>{x=clamp(x);return 1-Math.pow(1-x,3)};
const $=id=>document.getElementById(id);
const SH=D.shots;
SH.forEach((s,i)=>{s.el=$('sh-'+s.id); s.fg=$('fg-'+s.id); s.pl=$('pl-'+s.id); s.bgEl=$('bg-'+s.id);
  s.tagEl=s.tag?$('tag-'+s.id):null; s.next=SH[i+1]; s.el.style.zIndex=String(i+1);});

// camera: zoom z0->z1 and focus point (fraction of the picture placed at the box centre) f0->f1, never a hard stop
function camPath(c){
  const m=c.move||'push', a=c.amt==null?0.06:c.amt, f=c.focus||[0.5,0.5], tr=c.travel==null?0.08:c.travel;
  const base=c.from==null?0:c.from;
  if(m==='push')return {z:[1+base,1+base+a],f:[f,f]};
  if(m==='pull')return {z:[1+base+a,1+base],f:[f,f]};
  if(m==='pan-r')return {z:[1+base+a,1+base+a],f:[[f[0]-tr,f[1]],[f[0]+tr,f[1]]]};
  if(m==='pan-l')return {z:[1+base+a,1+base+a],f:[[f[0]+tr,f[1]],[f[0]-tr,f[1]]]};
  if(m==='rise')return {z:[1+base+a,1+base+a+0.04],f:[[f[0],f[1]+tr],[f[0],f[1]-tr]]};
  if(m==='sink')return {z:[1+base+a,1+base+a+0.04],f:[[f[0],f[1]-tr],[f[0],f[1]+tr]]};
  return {z:[1+base,1+base+0.03],f:[f,f]};
}
SH.forEach(s=>{s.cp=camPath(s.cam||{});
  if(s.img){const [iw,ih]=s.img, bh=s.box[1]; s.s0=Math.max(W/iw,bh/ih);
    s.fg.style.width=(iw*s.s0).toFixed(1)+'px'; s.fg.style.height=(ih*s.s0).toFixed(1)+'px';}});

function shotAlpha(s,t){
  const end=s.b+(s.next&&s.next.enter==='dissolve'?0.4:0);
  if(t<s.a||t>=end) return 0;
  if(s.enter==='dissolve'&&s.a>0) return eio((t-s.a)/0.4);
  return 1;
}
function scenes(t){
  SH.forEach(s=>{
    const o=shotAlpha(s,t); s.el.style.opacity=o.toFixed(3); s.el.style.visibility=o>0?'visible':'hidden';
    if(o<=0) return;
    const x0=clamp((t-s.a)/Math.max(0.5,s.vis)), u=0.75*x0+0.25*eio(x0), cp=s.cp;   // mostly linear: never parks at the ends
    const z=cp.z[0]+(cp.z[1]-cp.z[0])*u, fx=cp.f[0][0]+(cp.f[1][0]-cp.f[0][0])*u, fy=cp.f[0][1]+(cp.f[1][1]-cp.f[0][1])*u;
    if(s.img){
      const [iw,ih]=s.img, bh=s.box[1], dw=iw*s.s0*z, dh=ih*s.s0*z;
      const x=clamp(W/2-fx*dw,W-dw,0), y=clamp(bh/2-fy*dh,bh-dh,0);
      s.fg.style.transform=`translate(${x.toFixed(2)}px,${y.toFixed(2)}px) scale(${z.toFixed(5)})`;
      if(s.bgEl) s.bgEl.style.transform=`scale(${(1.08+0.05*u).toFixed(4)})`;
    } else if(s.pl){
      s.pl.style.transform=`translateX(${(-700+((t*300+s.a*137)%2100)).toFixed(1)}px)`;
    }
  });
}
// soft film grain: seeded per frame, a function of the frame number only
const gc=$('grain'), gx=gc.getContext('2d'), gimg=gx.createImageData(270,480);
function grain(t){
  let seed=(Math.round(t*FPS)+1)*2654435761>>>0;
  const r=()=>{seed=(seed+0x6D2B79F5)>>>0;let x=seed;x=Math.imul(x^x>>>15,x|1);x^=x+Math.imul(x^x>>>7,x|61);return((x^x>>>14)>>>0)/4294967296;};
  const d=gimg.data; for(let i=0;i<d.length;i+=4){const v=96+r()*64; d[i]=d[i+1]=d[i+2]=v; d[i+3]=255;}
  gx.putImageData(gimg,0,0);
  const f=Math.round(t*FPS); $('flick').style.opacity=(0.012+0.012*Math.abs(Math.sin(f*1.7)*Math.cos(f*0.61))).toFixed(4);
}
function flash(t){
  let o=0; SH.forEach(s=>{ if(s.enter==='flash'){const u=t-s.a; if(u>=0&&u<0.35) o=Math.max(o,0.32*(1-eo(u/0.35)));} });
  $('flash').style.opacity=o.toFixed(3);
}
const CAPS=D.caps.map((c,i)=>({a:c[0],b:c[1],el:$('cap-'+i)}));
CAPS.forEach((c,i)=>{const n=CAPS[i+1]; c.off=n&&n.a-c.b<0.35?n.a:Math.min(c.b+0.2,DUR);});
function captions(t){
  CAPS.forEach((c,i)=>{ let o=0;
    if(t>=c.a&&t<c.off){ o=(c.a===0)?1:eo((t-c.a)/0.08); }
    c.el.style.opacity=o.toFixed(3); });
}
function fitCaps(){   // never more than 2 lines: shrink the font in 2 px steps (layout only, not time)
  CAPS.forEach(c=>{let fs=60; c.el.style.fontSize=fs+'px';
    while((c.el.getBoundingClientRect().height>fs*1.42*2+4||c.el.scrollWidth>c.el.clientWidth+1)&&fs>44){fs-=2;c.el.style.fontSize=fs+'px';}});
}
function tags(t){
  SH.forEach(s=>{ if(!s.tagEl) return; const u=t-s.a, e=s.b-t;
    const o=(u<0||e<=0)?0:Math.min(eo((u-0.25)/0.5),eo(e/0.35)); s.tagEl.style.opacity=clamp(o).toFixed(3);
    s.tagEl.firstChild.style.transform=`scaleX(${eo((u-0.25)/0.7).toFixed(3)})`; });
}
function black(t){ $('black').style.opacity=clamp((t-D.vo)/(DUR-D.vo-0.05)).toFixed(3); }
function render(t){ scenes(t); grain(t); flash(t); captions(t); tags(t); black(t); }
const proxy={_t:0}; Object.defineProperty(proxy,'t',{get(){return this._t;},set(v){this._t=v;render(v);}});
const tl=gsap.timeline({paused:true});
tl.to(proxy,{t:DUR,duration:DUR,ease:'none'},0);
fitCaps(); render(0);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{fitCaps();render(proxy._t);});
window.__timelines=window.__timelines||{}; window.__timelines["main"]=tl;
})();
</script>
</body>
</html>
