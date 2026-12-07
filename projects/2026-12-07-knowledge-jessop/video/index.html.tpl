<!doctype html>
<html lang="th">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<!-- GENERATED from index.html.tpl + shots.json by build.py: edit those, not index.html -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<link rel="stylesheet" href="fonts/fonts.css" />
<style>
:root{--ink:#fff;--ground:#07080a;--navy:#0b1622;--warm:#f0a24a;--paper:#e9e2d3;--font-cap:'Prompt',sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--ground)}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--ground);font-family:var(--font-cap)}
#scenes{position:absolute;inset:0;overflow:hidden;z-index:0;isolation:isolate}
.shot{position:absolute;inset:0;opacity:0;overflow:hidden;background:var(--ground)}
.shot .bg{position:absolute;inset:-40px;overflow:hidden}
.shot .bg img,.shot .bg video{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;opacity:.6}
.shot .full{position:absolute;inset:0;overflow:hidden}
.shot .full .fullm{position:absolute;left:0;top:0;transform-origin:0 0;max-width:none;object-fit:fill}
.shot .box{position:absolute;left:0;width:1080px;overflow:hidden;
  -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 5%,#000 95%,transparent 100%);
          mask-image:linear-gradient(to bottom,transparent 0,#000 5%,#000 95%,transparent 100%)}
.shot .box .fg,.panel .fg{position:absolute;left:0;top:0;transform-origin:0 0;max-width:none;object-fit:fill}
/* hook: the portrait over the sinking ship, a soft oval that melts into the night below */
.k-hook .full .fullm{opacity:.9}
.shot .hookbox{-webkit-mask-image:radial-gradient(62% 56% at 50% 38%,#000 45%,transparent 100%);
               mask-image:radial-gradient(62% 56% at 50% 38%,#000 45%,transparent 100%)}
/* tri: three panels stacked */
.panel{position:absolute;left:40px;width:1000px;height:310px;overflow:hidden;opacity:0;outline:1px solid rgba(255,255,255,.14)}
.panel::after{content:'';position:absolute;left:0;right:0;bottom:0;height:110px;background:linear-gradient(180deg,transparent,rgba(0,0,0,.7))}
.plab{position:absolute;z-index:1;left:24px;bottom:18px;font:400 28px/1 var(--font-cap);letter-spacing:.22em;color:#fff;
  text-shadow:0 0 2px rgba(0,0,0,.9),0 2px 12px rgba(0,0,0,.8)}
/* map */
.mapclip{position:absolute;left:0;top:150px;width:1080px;height:1300px;overflow:hidden;
  -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 8%,#000 80%,transparent 100%);mask-image:linear-gradient(to bottom,transparent 0,#000 8%,#000 80%,transparent 100%)}
.mapwrap{position:absolute;left:0;top:0;width:1080px;height:1300px;transform-origin:0 0}
.map .sea{fill:#0b1622;fill-opacity:.74}
.map .grid{fill:none;stroke:#8fb0c8;stroke-opacity:.16;stroke-width:1.5}
.map .land{fill:#d8cdb6;fill-opacity:.9;stroke:#f3e9d2;stroke-opacity:.5;stroke-width:1.5}
.map .mlab{font:700 44px/1 var(--font-cap);letter-spacing:.3em;fill:#fff;paint-order:stroke;stroke:#0b1622;stroke-width:8px}
.map .mtime{font:700 52px/1 var(--font-cap);fill:var(--warm);paint-order:stroke;stroke:#0b1622;stroke-width:8px}
.map .pdot{fill:var(--warm);stroke:#fff;stroke-width:3}
.map .pulse{fill:none;stroke:var(--warm);stroke-width:4}
.map .route{fill:none;stroke:#fff;stroke-width:5;stroke-dasharray:.04 .03;stroke-linecap:round}
/* diagram */
.diag{position:absolute;inset:0}
.diag .hull{fill:#1a1e25;stroke:#3a4150;stroke-width:2}
.diag .hullred{fill:#7c2a22;opacity:.85}
.diag .shaft{stroke:#2a2f38;stroke-width:16}
.diag .blades path{fill:#b48a4a;stroke:#e1c38a;stroke-width:2}
.diag .ghost{opacity:.28}
.diag .hub{fill:#6b5430;stroke:#e1c38a;stroke-width:2}
.diag .surf{fill:none;stroke:#cfe3f2;stroke-opacity:.75;stroke-width:3}
.diag .cur{fill:none;stroke:#bfe2ff;stroke-opacity:.55;stroke-width:4;stroke-dasharray:.05 .045;stroke-linecap:round}
.diag .lboat path{fill:var(--paper);stroke:#7a6a50;stroke-width:2}
.diag .lboat .lbrim{stroke:#5a4a34;stroke-width:5;fill:none}
.diag .frag{fill:var(--paper);stroke:#7a6a50;stroke-width:1.5;opacity:0}
.diag .spl{fill:#e8f4ff;opacity:0}
/* placeholder */
.ph-bg{position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 43%,#1a1c20 0%,#0b0c0e 60%,#060708 100%)}
.box.ph{background:linear-gradient(180deg,#191b1f,#101114);outline:1px solid rgba(255,255,255,.06)}
.ph-light{position:absolute;top:-20%;left:0;width:60%;height:140%;
  background:linear-gradient(100deg,transparent 0%,rgba(255,240,220,.05) 45%,rgba(255,240,220,.08) 50%,rgba(255,240,220,.05) 55%,transparent 100%)}
.wait{position:absolute;right:80px;top:250px;font:400 28px/1.3 var(--font-cap);color:rgba(255,255,255,.6)}
/* overlays */
#ovl{position:absolute;inset:0;pointer-events:none}
.fxsvg{position:absolute;left:0;top:0;opacity:0}
.ring-a{fill:none;stroke:var(--warm);stroke-width:6}
.ring-b{fill:none;stroke:#fff;stroke-opacity:.7;stroke-width:3;stroke-dasharray:14 18}
.flowl{fill:none;stroke:#fff;stroke-opacity:.8;stroke-width:6;stroke-linecap:round;stroke-dasharray:.06 .05}
.crk path{fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-dasharray:1 1;filter:drop-shadow(0 0 3px rgba(0,0,0,.9))}
.bub{fill:none;stroke:#dff2ff;stroke-opacity:.55;stroke-width:2}
.counter,.boats{position:absolute;left:0;right:0;top:268px;text-align:center;opacity:0}
.cnum{font:700 124px/1 var(--font-cap);color:#fff;letter-spacing:.01em;font-variant-numeric:tabular-nums;
  text-shadow:0 0 2px rgba(0,0,0,.8),0 4px 30px rgba(0,0,0,.65)}
.cunit{margin-top:10px;font:400 32px/1 var(--font-cap);letter-spacing:.24em;color:rgba(255,255,255,.88);text-shadow:0 2px 12px rgba(0,0,0,.8)}
.boats{top:190px}
.boats .bnum{font-size:96px}
.bgrid{margin:18px auto 0;width:720px;display:grid;grid-template-columns:repeat(12,1fr);gap:10px 8px}
.bgrid i{display:block;height:20px;background:var(--paper);border-radius:2px 2px 12px 12px;opacity:0;
  box-shadow:0 2px 8px rgba(0,0,0,.6)}
/* film look */
#vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(110% 80% at 50% 45%,transparent 55%,rgba(0,0,0,.55) 100%)}
#grain{position:absolute;left:0;top:0;width:1080px;height:1920px;mix-blend-mode:overlay;opacity:.15;pointer-events:none}
#flick{position:absolute;inset:0;background:#fff4e0;opacity:0;pointer-events:none}
#leak{position:absolute;inset:-12%;opacity:0;pointer-events:none;mix-blend-mode:screen}
#leak i{position:absolute;inset:-20%;display:block}
#leak .la{background:radial-gradient(ellipse 52% 110% at 12% 58%,rgb(255 241 197 / 92%),transparent 45%),radial-gradient(ellipse 72% 120% at 24% 54%,rgb(255 126 57 / 78%),transparent 66%)}
#leak .lb{background:radial-gradient(ellipse 58% 105% at 80% 34%,rgb(255 79 61 / 60%),rgb(255 44 92 / 20%) 48%,transparent 76%)}
#topshade{position:absolute;left:0;right:0;top:0;height:520px;pointer-events:none;background:linear-gradient(180deg,rgba(0,0,0,.5),rgba(0,0,0,0))}
#capshade{position:absolute;left:0;right:0;top:1040px;bottom:0;pointer-events:none;
  background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.45) 26%,rgba(0,0,0,.45) 55%,rgba(0,0,0,.2) 100%)}
#flash{position:absolute;inset:0;background:#fffaf0;opacity:0;pointer-events:none}
#dark{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}
/* captions: one whole phrase at a time, centred on y=1240 (65 %), max 2 lines (bottom <= 70 %), 90 px margins */
#caps{position:absolute;left:90px;right:90px;top:1240px;height:0}
.cap{position:absolute;left:0;right:0;top:0;transform:translateY(-50%);opacity:0;text-align:center;
  font:700 60px/1.42 var(--font-cap);color:var(--ink);text-wrap:balance;
  text-shadow:0 0 2px rgba(0,0,0,.85),0 2px 6px rgba(0,0,0,.7),0 4px 22px rgba(0,0,0,.55)}
.cap .ph1{display:inline-block;white-space:nowrap}
.tag{position:absolute;left:84px;top:256px;opacity:0;display:flex;align-items:center;gap:18px;
  font:400 30px/1 var(--font-cap);letter-spacing:.24em;color:rgba(255,255,255,.9);
  text-shadow:0 0 2px rgba(0,0,0,.8),0 1px 10px rgba(0,0,0,.8),0 0 28px rgba(0,0,0,.6)}
.tag i{display:block;width:44px;height:2px;background:rgba(255,255,255,.75);transform-origin:0 50%}
#black{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%%DUR%%" data-width="1080" data-height="1920" data-fps="30">
<div id="scenes" data-layout-allow-overflow data-layout-allow-overlap>
%%SCENES%%
</div>
<div id="ovl" data-layout-allow-overflow data-layout-allow-overlap>
%%OVL%%
</div>
<canvas id="grain" width="270" height="480"></canvas>
<div id="flick"></div>
<div id="leak"><i class="la"></i><i class="lb"></i></div>
<div id="vig"></div>
<div id="flash"></div>
<div id="dark"></div>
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
const D=%%DATA%%, DUR=D.dur, FPS=30, W=1080, H=1920;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const eio=x=>{x=clamp(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2};
const eo=x=>{x=clamp(x);return 1-Math.pow(1-x,3)};
const ei=x=>{x=clamp(x);return x*x*x};
const $=id=>document.getElementById(id);
const hash=n=>{let x=(n*2654435761)>>>0;x=Math.imul(x^x>>>15,x|1);x^=x+Math.imul(x^x>>>7,x|61);return((x^x>>>14)>>>0)/4294967296;};
const SH=D.shots;
SH.forEach((s,i)=>{s.el=$('sh-'+s.id); s.fg=$('fg-'+s.id); s.pl=$('pl-'+s.id); s.bgEl=$('bg-'+s.id); s.full=$('bgv-'+s.id);
  s.tagEl=s.tag?$('tag-'+s.id):null; s.next=SH[i+1]; s.el.style.zIndex=String(i+1);
  s.fx.forEach(e=>{e.el=$('fx-'+e.id); e.s=s;});});
const ALLFX=[].concat(...SH.map(s=>s.fx));

// camera: zoom z0->z1 and focus point f0->f1 (fraction of the picture at the frame centre), almost linear
function camPath(c){
  const m=c.move||'push', a=c.amt==null?0.06:c.amt, f=c.focus||[0.5,0.5], tr=c.travel==null?0.08:c.travel, b=c.from||0;
  if(m==='push')return {z:[1+b,1+b+a],f:[f,f]};
  if(m==='pull')return {z:[1+b+a,1+b],f:[f,f]};
  if(m==='pan-r')return {z:[1+b+a,1+b+a],f:[[f[0]-tr,f[1]],[f[0]+tr,f[1]]]};
  if(m==='pan-l')return {z:[1+b+a,1+b+a],f:[[f[0]+tr,f[1]],[f[0]-tr,f[1]]]};
  if(m==='rise')return {z:[1+b+a,1+b+a+0.04],f:[[f[0],f[1]+tr],[f[0],f[1]-tr]]};
  if(m==='sink')return {z:[1+b+a,1+b+a+0.04],f:[[f[0],f[1]-tr],[f[0],f[1]+tr]]};
  return {z:[1+b,1+b+0.03],f:[f,f]};
}
function sizeEl(el,iw,ih,bw,bh){const s0=Math.max(bw/iw,bh/ih); el.style.width=(iw*s0).toFixed(1)+'px'; el.style.height=(ih*s0).toFixed(1)+'px'; return s0;}
function place(el,iw,ih,s0,bw,bh,z,fx,fy){
  const dw=iw*s0*z, dh=ih*s0*z, x=clamp(bw/2-fx*dw,bw-dw,0), y=clamp(bh/2-fy*dh,bh-dh,0);
  el.style.transform=`translate(${x.toFixed(2)}px,${y.toFixed(2)}px) scale(${z.toFixed(5)})`; return {x,y,dw,dh};
}
SH.forEach(s=>{s.cp=camPath(s.cam||{});
  if(s.img&&s.fg) s.s0=sizeEl(s.fg,s.img[0],s.img[1],W,s.box[1]);
  if(s.bgimg&&s.full) s.fs0=sizeEl(s.full,s.bgimg[0],s.bgimg[1],W,H);
  if(s.panels) s.panels.forEach((p,k)=>{p.el=$('pn-'+s.id+'-'+k); p.img_el=$('pi-'+s.id+'-'+k); p.el.style.top=(160+k*325)+'px';
    p.s0=sizeEl(p.img_el,p.img[0],p.img[1],1000,310);});
  if(s.kind==='map'){s.mw=$('mw-'+s.id); s.pin=$('pin-'+s.id); s.rt=$('rt-'+s.id);}
  if(s.kind==='diagram') initDiag(s);
});
function shotAlpha(s,t){
  const end=s.b+(s.next&&s.next.enter==='dissolve'?0.4:0);
  if(t<s.a||t>=end) return 0;
  if(s.enter==='dissolve'&&s.a>0) return eio((t-s.a)/0.4);
  return 1;
}
function scenes(t){
  SH.forEach(s=>{
    const o=shotAlpha(s,t); s.el.style.opacity=o.toFixed(3); s.el.style.visibility=o>0?'visible':'hidden';
    s.on=o>0; if(!s.on) return;
    const lt=t-s.a, x0=clamp(lt/Math.max(0.5,s.vis)), u=0.75*x0+0.25*eio(x0), cp=s.cp;
    const z=cp.z[0]+(cp.z[1]-cp.z[0])*u, fx=cp.f[0][0]+(cp.f[1][0]-cp.f[0][0])*u, fy=cp.f[0][1]+(cp.f[1][1]-cp.f[0][1])*u;
    if(s.full) place(s.full,s.bgimg[0],s.bgimg[1],s.fs0,W,H,1.04+0.06*u,0.5,0.5);
    if(s.img&&s.fg){ s.geo=place(s.fg,s.img[0],s.img[1],s.s0,W,s.box[1],z,fx,fy);
      if(s.bgEl) s.bgEl.style.transform=`scale(${(1.08+0.05*u).toFixed(4)})`; }
    else if(s.pl) s.pl.style.transform=`translateX(${(-700+((t*300+s.a*137)%2100)).toFixed(1)}px)`;
    if(s.panels) s.panels.forEach((p,k)=>{const v=eo((lt-0.12*k)/0.35);
      p.el.style.opacity=v.toFixed(3); p.el.style.transform=`translateX(${(70*(1-v)*(k%2?-1:1)).toFixed(1)}px)`;
      place(p.img_el,p.img[0],p.img[1],p.s0,1000,310,1.08+0.08*u,p.focus[0],p.focus[1]);});
    if(s.kind==='map') mapState(s,lt,u);
    if(s.kind==='diagram') diagState(s,lt);
  });
}
// map: slow push toward the Kea channel; "mark" = pulsing pin + time, "beach" = route drawn toward Kea
function mapState(s,lt,u){
  const P=s.map.pts, w=P.wreck, k=P.kea, cx=(w[0]+k[0])/2, cy=(w[1]+k[1])/2+150;
  const z=s.map.phase==='mark'?1.05+0.2*u:1.9+0.25*u;
  const tx=clamp(540-cx*z,1080-1080*z,0), ty=clamp(560-cy*z,1300-1300*z,0);
  s.mw.style.transform=`translate(${tx.toFixed(1)}px,${ty.toFixed(1)}px) scale(${z.toFixed(4)})`;
  const pr=(lt*1.4)%1; const pc=s.pin.firstChild; pc.setAttribute('r',(10+38*pr).toFixed(1)); pc.style.opacity=(1-pr).toFixed(3);
  if(s.rt){const d=eio((lt-0.25)/1.6); s.rt.style.strokeDashoffset='0'; s.rt.style.opacity=d>0?1:0;
    const arr=[]; for(let L=0;L<d-1e-4;L+=0.07) arr.push(Math.min(0.04,d-L).toFixed(4),'0.03'); arr.push('0','2'); s.rt.style.strokeDasharray=arr.join(' ');
    try{const L=s.rt.getTotalLength(), p=s.rt.getPointAtLength(L*d); s.pin.setAttribute('transform',`translate(${p.x.toFixed(1)},${p.y.toFixed(1)})`);}catch(e){}
  }
}
// diagram
function initDiag(s){
  const id=s.id; s.dg={bl:$('bl-'+id),g1:$('bg1-'+id),sf:$('sf-'+id),lb1:$('lb1-'+id),lb2:$('lb2-'+id),
    cur:[0,1,2,3,4,5].map(j=>$('cu-'+id+'-'+j)),fr:[...Array(22).keys()].map(j=>$('fr-'+id+'-'+j)),sp:[...Array(26).keys()].map(j=>$('sp-'+id+'-'+j))};
  const HX=640,HY=640;
  s.dg.cur.forEach((c,j)=>{const y0=520+j*42, x0=-30-j*12; c.setAttribute('d',`M${x0},${y0} C${220+j*20},${y0+(j%2?30:-10)} ${430},${HY+(j-2.5)*36} ${HX-40},${HY+(j-2.5)*10}`);});
}
function diagState(s,lt){
  const g=s.dg, HX=640, HY=640, T=s.a+lt;
  const spin=(s.phase==='crush'?560:420)*T; g.bl.setAttribute('transform',`rotate(${(spin%360).toFixed(1)})`); g.g1.setAttribute('transform',`rotate(${((spin-16)%360).toFixed(1)})`);
  let d='M-20,622'; for(let x=0;x<=1100;x+=40) d+=` L${x},${(622+6*Math.sin(x/70+T*2.2)).toFixed(1)}`; g.sf.setAttribute('d',d);
  g.cur.forEach((c,j)=>{c.style.strokeDashoffset=(-((T*0.9+j*0.13)%1)).toFixed(3);});
  const bob=(x,ph)=>622+5*Math.sin(T*3+ph)-(x>520?(x-520)*0.15:0);
  if(s.phase==='pull'){
    const v=ei(lt/s.vis*0.9+0.05);
    const x1=40+430*v, x2=250+320*v;
    g.lb1.setAttribute('transform',`translate(${x1.toFixed(1)},${(bob(x1,0)+v*18).toFixed(1)}) rotate(${(v*14).toFixed(1)}) scale(1.5)`);
    g.lb2.setAttribute('transform',`translate(${x2.toFixed(1)},${(bob(x2,1.3)+v*22).toFixed(1)}) rotate(${(v*18).toFixed(1)}) scale(1.5)`);
    g.fr.forEach(f=>f.style.opacity=0); g.sp.forEach(f=>f.style.opacity=0);
  } else {
    const TI=0.42; const v=ei(lt/TI);
    const x1=470+(HX-470)*v, x2=570+(HX-570)*v;
    const on=lt<TI;
    g.lb1.style.opacity=on?1:0; g.lb2.style.opacity=on?1:0;
    g.lb1.setAttribute('transform',`translate(${x1.toFixed(1)},${(640-22+22*v).toFixed(1)}) rotate(${(14+50*v).toFixed(1)}) scale(1.5)`);
    g.lb2.setAttribute('transform',`translate(${x2.toFixed(1)},${(644-26+26*v).toFixed(1)}) rotate(${(18-60*v).toFixed(1)}) scale(1.5)`);
    const q=lt-TI;
    g.fr.forEach((f,j)=>{ if(q<0){f.style.opacity=0;return;}
      const ang=hash(j+11)*Math.PI*2, sp=260+420*hash(j+40), x=HX+Math.cos(ang)*sp*q, y=HY+Math.sin(ang)*sp*q+260*q*q;
      f.setAttribute('transform',`translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${(q*720*(hash(j+3)-.5)).toFixed(1)}) scale(${(1.2+1.6*hash(j+7)).toFixed(2)})`);
      f.style.opacity=clamp(1-q/0.9).toFixed(3);});
    g.sp.forEach((f,j)=>{ if(q<0){f.style.opacity=0;return;}
      const ang=-Math.PI*(0.1+0.8*hash(j+90)), sp=300+500*hash(j+60), x=HX+Math.cos(ang)*sp*q, y=HY+Math.sin(ang)*sp*q+700*q*q;
      f.setAttribute('cx',x.toFixed(1)); f.setAttribute('cy',y.toFixed(1)); f.setAttribute('r',(3+6*hash(j+5)).toFixed(1));
      f.style.opacity=clamp(0.9-q/0.6).toFixed(3);});
  }
}
// overlays tied to the picture: image fraction -> screen
function imgPt(s,ix,iy){ if(!s.geo) return [540,830]; return [s.geo.x+ix*s.geo.dw, s.box[0]+s.geo.y+iy*s.geo.dh]; }
function fmt(e,v){ if(e.fmt==='hm'){const m=Math.round(v);return Math.floor(m/60)+':'+String(m%60).padStart(2,'0');}
  if(e.fmt==='year') return String(Math.round(v));
  return (e.prefix||'')+Math.round(v).toLocaleString('en-US'); }
function overlays(t){
  ALLFX.forEach(e=>{ const s=e.s, lt=t-e.at, end=s.b-t; if(!e.el) return;
    if(!s.on||t<e.at){ e.el.style.opacity=0; return; }
    const o=Math.min(eo(lt/0.25),clamp(end/0.25));
    if(e.do==='counter'){ e.el.style.opacity=o.toFixed(3); e.el.style.transform=`translateY(${(18*(1-eo(lt/0.35))).toFixed(1)}px)`;
      e.el.firstChild.textContent=fmt(e,e.from+(e.to-e.from)*eo(lt/(e.dur||1)));}
    else if(e.do==='boats'){ e.el.style.opacity=o.toFixed(3); const n=e.n||48, k=Math.floor(clamp(lt/(e.dur||1.2))*n+0.0001);
      e.el.firstChild.textContent=String(Math.max(0,Math.min(n,k)));
      for(let j=0;j<n;j++){const it=$('bt-'+e.id+'-'+j), v=clamp((lt-(e.dur||1.2)*j/n)/0.12); it.style.opacity=v.toFixed(2); it.style.transform=`translateY(${(8*(1-v)).toFixed(1)}px)`;}}
    else if(e.do==='ring'){ const [x,y]=imgPt(s,e.ix,e.iy), r=(e.r||110)*(1+0.04*Math.sin(lt*6)); e.el.style.opacity=o.toFixed(3);
      const [a,b]=e.el.children; [a,b].forEach(c=>{c.setAttribute('cx',x.toFixed(1));c.setAttribute('cy',y.toFixed(1));});
      a.setAttribute('r',r.toFixed(1)); b.setAttribute('r',(r+22).toFixed(1)); a.setAttribute('pathLength','1');
      a.style.strokeDasharray='1 1'; a.style.strokeDashoffset=(1-eo(lt/0.5)).toFixed(3);
      b.setAttribute('transform',`rotate(${(lt*160).toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)})`);}
    else if(e.do==='flow'){ const [x,y]=imgPt(s,e.ix,e.iy); e.el.style.opacity=(o*0.95).toFixed(3);
      [...e.el.children].forEach((p,j)=>{const ang=Math.PI*(0.7+0.15*j), R=520-30*j, sx=x+Math.cos(ang)*R, sy=y+Math.sin(ang)*R*0.7;
        p.setAttribute('d',`M${sx.toFixed(0)},${sy.toFixed(0)} Q${(x+(sx-x)*0.3+60).toFixed(0)},${(sy+(y-sy)*0.15).toFixed(0)} ${(x-20).toFixed(0)},${(y+(j-2)*8).toFixed(0)}`);
        p.style.strokeDashoffset=(-((lt*1.1+j*0.2)%1)).toFixed(3);});}
    else if(e.do==='crack'){ const [x,y]=imgPt(s,e.ix,e.iy); e.el.style.opacity=o.toFixed(3);
      const g=e.el.firstChild; g.setAttribute('transform',`translate(${x.toFixed(1)},${y.toFixed(1)}) scale(1.6)`);
      [...g.children].forEach((p,j)=>{p.style.strokeDashoffset=(1-eo((lt-0.12*j)/0.5)).toFixed(3);});}
    else if(e.do==='bubbles'){ e.el.style.opacity=o.toFixed(3);
      [...e.el.children].forEach((c,j)=>{const sp=120+260*hash(j+3), ph=hash(j+9), x=60+960*hash(j+21)+18*Math.sin(t*2+j);
        const y=1180-((t*sp+ph*900)%900); c.setAttribute('cx',x.toFixed(1)); c.setAttribute('cy',y.toFixed(1)); c.setAttribute('r',(3+11*hash(j+1)).toFixed(1));});}
  });
}
// camera shake on picture + overlays (never captions)
function shake(t){
  let dx=0,dy=0,rot=0;
  ALLFX.forEach(e=>{ if(e.do!=='shake') return; const q=t-e.at, d=e.dur||0.4; if(q<0||q>d) return;
    const a=(e.amp||14)*Math.pow(1-q/d,2); dx+=a*Math.sin(q*71+1.3); dy+=a*0.8*Math.sin(q*57+0.4); rot+=a*0.03*Math.sin(q*43);});
  const tr=`translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px) rotate(${rot.toFixed(2)}deg) scale(${(dx||dy)?1.04:1})`;
  $('scenes').style.transform=tr; $('ovl').style.transform=tr;
}
// soft film grain: seeded per frame
const gc=$('grain'), gx=gc.getContext('2d'), gimg=gx.createImageData(270,480);
function grain(t){
  let seed=(Math.round(t*FPS)+1)*2654435761>>>0;
  const r=()=>{seed=(seed+0x6D2B79F5)>>>0;let x=seed;x=Math.imul(x^x>>>15,x|1);x^=x+Math.imul(x^x>>>7,x|61);return((x^x>>>14)>>>0)/4294967296;};
  const d=gimg.data; for(let i=0;i<d.length;i+=4){const v=96+r()*64; d[i]=d[i+1]=d[i+2]=v; d[i+3]=255;}
  gx.putImageData(gimg,0,0);
  const f=Math.round(t*FPS); $('flick').style.opacity=(0.012+0.012*Math.abs(Math.sin(f*1.7)*Math.cos(f*0.61))).toFixed(4);
}
function lights(t){
  let fl=0, warm=false, dk=0, lk=0;
  SH.forEach(s=>{ const u=t-s.a;
    if(s.enter==='flash'&&u>=0&&u<0.45) fl=Math.max(fl,0.6*(1-eo(u/0.45)));
    if(s.enter==='burn'&&u>=-0.25&&u<0.9) lk=Math.max(lk,Math.sin(Math.PI*clamp((u+0.25)/1.15)));});
  ALLFX.forEach(e=>{ const q=t-e.at;
    if(e.do==='flash'&&q>=0&&q<(e.dur||0.35)){const v=(e.o||0.4)*(1-eo(q/(e.dur||0.35))); if(v>fl){fl=v; warm=!!e.warm;}}
    if(e.do==='dark'&&q>=0&&q<(e.dur||0.3)) dk=Math.max(dk,0.92*(1-eio(q/(e.dur||0.3))));});
  const F=$('flash'); F.style.opacity=fl.toFixed(3); F.style.background=warm?'#ffd9a8':'#fffaf0';
  $('dark').style.opacity=dk.toFixed(3);
  const L=$('leak'); L.style.opacity=(lk*0.85).toFixed(3); L.style.transform=`translateX(${(-80+160*lk).toFixed(1)}px)`;
}
const CAPS=D.caps.map((c,i)=>({a:c[0],b:c[1],el:$('cap-'+i)}));
CAPS.forEach((c,i)=>{const n=CAPS[i+1]; c.off=n&&n.a-c.b<0.35?n.a:Math.min(c.b+0.2,DUR);});
function captions(t){
  CAPS.forEach(c=>{ let o=0; if(t>=c.a&&t<c.off) o=(c.a===0)?1:eo((t-c.a)/0.08); c.el.style.opacity=o.toFixed(3); });
}
function fitCaps(){
  CAPS.forEach(c=>{let fs=60; c.el.style.fontSize=fs+'px';
    while((c.el.getBoundingClientRect().height>fs*1.42*2+4||c.el.scrollWidth>c.el.clientWidth+1)&&fs>44){fs-=2;c.el.style.fontSize=fs+'px';}});
}
function tags(t){
  SH.forEach(s=>{ if(!s.tagEl) return; const u=t-s.a, e=s.b-t;
    const o=(u<0||e<=0)?0:Math.min(eo((u-0.2)/0.4),eo(e/0.3)); s.tagEl.style.opacity=clamp(o).toFixed(3);
    s.tagEl.firstChild.style.transform=`scaleX(${eo((u-0.2)/0.6).toFixed(3)})`; });
}
function black(t){ $('black').style.opacity=clamp((t-D.vo)/(DUR-D.vo-0.05)).toFixed(3); }
function render(t){ scenes(t); overlays(t); shake(t); grain(t); lights(t); captions(t); tags(t); black(t); }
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
