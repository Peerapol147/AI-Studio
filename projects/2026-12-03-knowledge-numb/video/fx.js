/* ---- Motion v3.8 (fx.js), inlined into the main IIFE by build_index.py: uses D, DUR, SC, CAPT, clamp, lerp, eo, eio,
   S, $, f2 from the template. Every value is a function of t only (seek-safe, any frame renders on its own).
   D.fx = look.json "fx" {text, hit, impact, cut, ramp, beat}; D.events = episode.json "fx"; D.impacts = strong words;
   D.cutfx = an accent per hard cut; D.beats = tools/beats.py grid on the clip clock (or null). */
const FXD=D.fx||{}, EV=D.events||[], IMP=D.impacts||[], CUTFX=D.cutfx||[];
const ei=x=>{x=clamp(x);return x*x*x;};
const hash=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v);};
// speed ramp: 55 % of the push in the first 30 % of the shot, slow middle, accelerate into the next cut
function rampU(u){ if(u<0.3) return 0.55*eo(u/0.3); if(u<0.8) return 0.55+0.15*(u-0.3)/0.5; return 0.7+0.3*ei((u-0.8)/0.2); }
// per shot: parallax layers of a still, split-screen halves
function shotFx(s,t,uu){
  if(s.plx){ const bg=$('pb-'+s.id), fg=$('pf-'+s.id), sg=(SC.indexOf(s)%2?1:-1), d=uu;
    bg.style.transform=`translate(${f2(-30*sg*d)}px,${f2(12*d)}px) scale(${(1.06+0.02*d).toFixed(4)})`;
    fg.style.transform=`translate(${f2(38*sg*d)}px,${f2(-16*d)}px) scale(${(1.06+0.09*d).toFixed(4)})`; }
  if(s.split){ const u=t-s.a;
    for(let k=0;k<2;k++){ const h=$(`half-${s.id}-${k}`); if(!h) continue;
      const a=SC.indexOf(s)===0?1:S(u-0.09*k,20,0.78);
      h.style.transform=`translateX(${f2((k?1:-1)*1080*(1-a))}px)`;
      h.firstElementChild.style.transform=`scale(${(1.03+0.07*uu).toFixed(4)}) translateY(${f2((k?-1:1)*14*uu)}px)`; } }
}
// beat pulse / edge glow on the music grid (tools/beats.py)
function beatPulse(t){
  const B=D.beats; if(!B) return 0; let p=0, e=0;
  if(FXD.beat==='pulse'){ for(const b of B.beats){const u=t-b; if(u>=0&&u<0.35) p+=0.007*Math.exp(-u*10);}
                          for(const b of B.down){const u=t-b; if(u>=0&&u<0.4) p+=0.012*Math.exp(-u*9);} }
  if(FXD.beat==='edge'){ for(const b of B.down){const u=t-b; if(u>=0&&u<0.5) e=Math.max(e,Math.exp(-u*7));}
                         for(const b of B.beats){const u=t-b; if(u>=0&&u<0.25) e=Math.max(e,0.45*Math.exp(-u*12));} }
  $('edge').style.opacity=f2(0.6*e); return p;
}
// camera layer: shake / glitch impacts, cut accents, focus zoom
function camFx(t){
  let tx=0,ty=0,rot=0,sc=1,blur=0,rgb=0,bars=0,ox=540,oy=768;
  const shake=(u,amp)=>{const a=Math.exp(-u*9); tx+=amp*a*Math.sin(u*72); ty+=0.65*amp*a*Math.cos(u*61); rot+=0.05*amp*a*Math.sin(u*55);};
  const glitch=(u,len)=>{ if(u>=len) return; const v=1-u/len; rgb=Math.max(rgb,v); bars=Math.max(bars,v); tx+=34*v*(hash(Math.floor(t*30),3)-0.5)*2; };
  for(const m of IMP){ const u=t-m.t; if(u<0||u>0.7) continue; if(m.kind==='shake') shake(u,24); if(m.kind==='glitch') glitch(u,0.18); }
  for(const e of EV){ const u=t-e.t; if(u<0||u>e.dur) continue;
    if(e.do==='shake') shake(u,e.amp||28); if(e.do==='glitch') glitch(u,e.dur);
    if(e.do==='focus'){ const z=e.zoom||1.32, inn=S(u,9,0.95), out=u>e.dur-0.3?eo((u-(e.dur-0.3))/0.3):0;
      sc*=1+(z-1)*inn*(1-out); ox=(e.x??0.5)*1080; oy=(e.y??0.4)*1920; } }
  for(const c of CUTFX){ const u=t-c.t; if(u<0||u>0.35) continue;
    if(c.kind==='kick') sc*=1+0.12*(1-S(u,26,0.9));
    if(c.kind==='blur'&&u<0.16) blur=Math.max(blur,16*(1-eo(u/0.16)));
    if(c.kind==='glitch') glitch(u,0.1);
    if(c.kind==='whip'&&u<0.18){ tx+=190*(1-eo(u/0.18)); blur=Math.max(blur,12*(1-eo(u/0.18))); } }
  const cam=$('cam'); cam.style.transformOrigin=`${f2(ox)}px ${f2(oy)}px`;
  cam.style.transform=`translate(${f2(tx)}px,${f2(ty)}px) rotate(${rot.toFixed(3)}deg) scale(${sc.toFixed(4)})`;
  const f=[]; if(blur>0.3) f.push(`blur(${f2(blur)}px)`); if(rgb>0.02) f.push('url(#rgbx)');
  cam.style.filter=f.length?f.join(' '):'none';
  $('rgbR').setAttribute('dx',f2(16*rgb)); $('rgbG').setAttribute('dx',f2(-16*rgb));
  const g=$('gbars'); g.style.opacity=bars>0.02?'1':'0';
  if(bars>0.02) [...g.children].forEach((b,i)=>{const r=hash(Math.floor(t*30),i+1); b.style.top=f2(r*1820)+'px';
    b.style.height=f2(16+70*hash(i+7,Math.floor(t*30)))+'px'; b.style.opacity=f2(0.9*bars);});
}
// overlays: focus dim + ring, counters, stickers
const fmt=(v,e)=>{const dec=Math.max(...[e.to,e.from||0].map(x=>(String(x).split('.')[1]||'').length));
  return v.toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec,useGrouping:e.group!==false});};
function overlays(t){
  EV.forEach((e,i)=>{ const el=$('fx'+i); if(!el) return; const u=t-e.t, on=u>=0&&u<e.dur;
    if(e.do==='focus'){ const r=$('fr'+i); if(!on){el.style.opacity='0'; r.style.opacity='0'; return;}
      const out=u>e.dur-0.25?clamp((u-(e.dur-0.25))/0.25):0;
      el.style.opacity=f2(eo(u/0.35)*(1-out)); r.style.opacity=f2(clamp(u/0.08)*(1-out));
      r.firstElementChild.style.strokeDashoffset=f2(100*(1-eo(u/0.45)));
      r.style.transform=`rotate(${f2(-90+40*u)}deg)`; r.style.transformOrigin=`${f2((e.x??0.5)*1080)}px ${f2((e.y??0.4)*1920)}px`; return; }
    if(!on){ el.style.opacity='0'; return; }
    const out=u>e.dur-0.2?clamp((u-(e.dur-0.2))/0.2):0;
    if(e.do==='counter'){ const cd=Math.min(0.9,e.dur*0.45), a=S(u,16,0.5), land=u>=cd?0.1*Math.exp(-(u-cd)*9):0;
      el.style.opacity=f2(clamp(u/0.06)*(1-out));
      el.style.transform=`translateY(${f2(-50*(1-a)-30*out)}px) scale(${(0.55+0.45*a+land).toFixed(4)}) rotate(${f2(-4*(1-a))}deg)`;
      $('cn'+i).textContent=fmt(lerp(e.from||0,e.to,eo(u/cd)),e); }
    if(e.do==='stamp'){ const p=u/0.2, k=p>=1?1:0.55+0.45*backOut(p,2.4), r=(e.rot??-7)+(p<1?6*(1-p):0);
      el.style.opacity=f2(clamp(u/0.04)*(1-out));
      el.style.transform=`translate(-50%,-50%) scale(${(k*(e.scale||1)*(1-0.4*out)).toFixed(4)}) rotate(${f2(r)}deg)`; }
    if(e.do==='sticker'){ const a=S(u,17,0.38), rot=(e.rot??-9)*(1-a)+4*Math.sin(u*4.5)*Math.exp(-u*0.8);
      el.style.opacity=f2(clamp(u/0.05)*(1-out));
      el.style.transform=`translateY(${f2(10*Math.sin(u*3.6))}px) scale(${(a*(1-0.7*out)).toFixed(4)}) rotate(${f2(rot)}deg)`; } });
}
// kinetic captions: each word enters on its own spoken time with the look's text motion (hit words: fx.hit)
// numb: a copy of every caption line carries the black outline behind all the fills (see index.html.tpl captions())
CAPT.forEach((_,i)=>{ const sp=$('c'+i).querySelector('span'); const ol=sp.cloneNode(true); ol.classList.add('ol'); ol.setAttribute('aria-hidden','true'); sp.after(ol); });
const capWordEls=CAPT.map((_,i)=>{ const twins=[...$('c'+i).querySelector('span.ol').querySelectorAll('.w')];
  return [...$('c'+i).querySelector('span:not(.ol)').querySelectorAll('.w')].map((el,k)=>({el,tw:twins[k],t:+el.dataset.t,hit:el.classList.contains('hit')})); });
// numb (user caption prompt): every word pops with a 6-frame (0.2 s @ 30 fps) scale overshoot, then holds at 1.0
const backOut=(p,c)=>{p=clamp(p)-1; return 1+(c+1)*p*p*p+c*p*p;};
function pop6(u,hit){ const p=u/0.2; if(p>=1) return {o:1,tf:'scale(1)'};
  const k=(hit?0.5:0.6)+(hit?0.5:0.4)*backOut(p,hit?2.6:2.2); return {o:1,tf:`scale(${k.toFixed(4)})`}; }
function wordMotion(mode,u){
  if(mode==='pop6'||mode==='pop6hit') return pop6(u,mode==='pop6hit');
  switch(mode){
    case 'pop': {const a=S(u,26,0.42); return {o:clamp(u/0.04),tf:`scale(${(0.88+0.12*a).toFixed(4)})`};}   // near full size, small overshoot
    case 'bounce': {const a=S(u,26,0.62); return {o:clamp(u/0.05),tf:`translateY(${f2(-22*(1-a))}px)`};}   // polish: a small drop that stays inside the caption box (was -110 px: words floated out of / under the box)
    case 'typewriter': {const p=clamp(u/0.16); return {o:p>0?1:0,clip:`inset(-60% ${f2(100*(1-p))}% -60% -8%)`};}
    case 'slam': {const k=1+0.3*Math.exp(-u*17); return {o:clamp(u/0.03),tf:`scale(${k.toFixed(4)}) translateY(${f2(8*Math.exp(-u*12)*Math.sin(u*60))}px)`};}
    case 'scalein': {const a=eo(u/0.2); return {o:clamp(u/0.06),tf:`scale(${(0.9+0.1*a).toFixed(4)})`,blur:6*(1-a)};}
  }
  return {o:1};
}
function capWords(i,t){
  capWordEls[i].forEach((w,k)=>{
    const u=t-(k===0?CAPT[i]:w.t)+0.03;
    // a word not spoken yet takes no room (box captions grew an empty tail: demo v3.8); the line grows word by word
    if(u<0){ w.el.style.display='none'; if(w.tw) w.tw.style.display='none'; return; }
    w.el.style.display='';
    const m=wordMotion(w.hit?'pop6hit':'pop6',u);   // numb: one motion for every word (caption prompt)   // style rotates per shot
    const wig=w.hit?` rotate(${f2(u<0.2?-4*(1-u/0.2):0)}deg)`:'';
    w.el.style.opacity=f2(m.o); w.el.style.transform=(m.tf||'')+wig;
    w.el.style.clipPath=m.clip||''; w.el.style.filter=m.blur>0.3?`blur(${f2(m.blur)}px)`:'';
    if(w.tw){ w.tw.style.display=''; w.tw.style.opacity=w.el.style.opacity; w.tw.style.transform=w.el.style.transform; }
  });
}
function fxRender(t){ camFx(t); overlays(t); }
