/* organs-spare ("อวัยวะไหนตัดทิ้งได้ แล้วยังอยู่ได้", sequel of palmaris): episode graphics for the brainrot-v3 template.
   Everything is a pure function of t (seek-safe). Colours come only from the look's CSS variables (episode.css).
   Every shot is a real Pixabay picture (plates from prep_assets.py); overlays are written in SOURCE pixels of the
   footage file and mapped onto the plate with window.PLATES (episode/plates.js), so rings sit on the organ.
   No camera moves here: the hook push-in (template) is the only zoom of the clip; overlays only pop / pulse / draw.
   Word times: assets/audio/words.json; shot starts: assets/audio/shots-th.json. */
(function(){
const NS='http://www.w3.org/2000/svg';
const $=id=>document.getElementById(id);
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,u)=>a+(b-a)*u;
const eo=x=>{x=clamp(x);return 1-Math.pow(1-x,3)}, eio=x=>{x=clamp(x);return x*x*x*(x*(6*x-15)+10)};
const S=(tau,w,z)=>{if(tau<=0)return 0; if(z<1){const wd=w*Math.sqrt(1-z*z);
  return 1-Math.exp(-z*w*tau)*(Math.cos(wd*tau)+z*w/wd*Math.sin(wd*tau));} return 1-Math.exp(-w*tau)*(1+w*tau);};
const sp=(t,at,w=16,z=0.62)=>S(t-at,w,z);
const bump=(t,at,k=6)=>t>=at?Math.exp(-(t-at)*k):0;
const f1=v=>v.toFixed(1), f3=v=>v.toFixed(3);
const PL=window.PLATES||{};
const pt=(id,x,y)=>{const m=PL[id]; return {x:m.ox+m.s*x,y:m.oy+m.s*y};};   // source pixel -> plate pixel
const sc=id=>PL[id].s;
function el(parent,tag,attrs,style){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);
  if(style)e.setAttribute('style',style); parent.appendChild(e); return e;}
function div(parent,cls,html,style){const e=document.createElement('div'); e.className=cls; e.innerHTML=html; if(style)e.setAttribute('style',style); parent.appendChild(e); return e;}
const INK='stroke:var(--ink);fill:none;stroke-linecap:round;stroke-linejoin:round';
const ACC='stroke:var(--accent);fill:none;stroke-linecap:round;stroke-linejoin:round';
const CHECK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>';

/* overlay layer inside the shot's push layer (#kb-<id>): moves with the plate */
function fr(id){const kb=$('kb-'+id); if(!kb) return null; const s=div(kb,'ov','','');
  const svg=el(s,'svg',{class:'gsvg',viewBox:'0 0 1080 1920',width:1080,height:1920});
  const defs=el(svg,'defs',{}); const g=el(defs,'radialGradient',{id:'gl-'+id});
  el(g,'stop',{offset:'0'},'stop-color:var(--accent);stop-opacity:.85'); el(g,'stop',{offset:'.55'},'stop-color:var(--accent);stop-opacity:.35');
  el(g,'stop',{offset:'1'},'stop-color:var(--accent);stop-opacity:0');
  return {s,svg,kb,glowId:'gl-'+id};}
function label(parent,txt,cls,x,y,size){return div(parent,'lab '+cls,txt,`left:${x}px;top:${y}px;font-size:${size||64}px`);}
const popIn=(e,t,at,out=99,rot=0)=>{const a=sp(t,at,20,0.55), o=1-clamp((t-out)/0.12); e.style.opacity=f3(clamp(a*3)*o);
  e.style.transform=`translate(-50%,-50%) rotate(${rot}deg) scale(${f3(0.6+0.4*a)})`;};
function ovalEl(svg,rx,ry,w=13,col='var(--accent)'){const g=el(svg,'g',{}); const d=`M0,${-ry} A${rx},${ry} 0 1 1 0,${ry} A${rx},${ry} 0 1 1 0,${-ry}`;
  const a=el(g,'path',{d,pathLength:1},INK+`;stroke-width:${w*2};stroke-dasharray:1 1`), b=el(g,'path',{d,pathLength:1},`stroke:${col};fill:none;stroke-linecap:round;stroke-width:${w};stroke-dasharray:1 1`);
  return {g,a,b,set(x,y,u,s=1,rot=0){g.setAttribute('transform',`translate(${f1(x)} ${f1(y)}) rotate(${f1(rot)}) scale(${f3(s)})`); g.style.opacity=u>0.001?'1':'0'; [a,b].forEach(c=>c.style.strokeDashoffset=f3(1-clamp(u)));}};}
function lineEl(svg,d,w=16,col='var(--accent)'){const g=el(svg,'g',{}); const i=el(g,'path',{d,pathLength:1},INK+`;stroke-width:${w+14};stroke-dasharray:1 1`), a=el(g,'path',{d,pathLength:1},`stroke:${col};fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-width:${w};stroke-dasharray:1 1`);
  return {g,set(u,o=1){[i,a].forEach(e=>e.style.strokeDashoffset=f3(1-clamp(u))); g.style.opacity=f3(u>0.001?o:0);},d(dd){i.setAttribute('d',dd);a.setAttribute('d',dd);}};}
function glowEl(k,r){const c=el(k.svg,'circle',{r,cx:0,cy:0,fill:`url(#${k.glowId})`},'mix-blend-mode:screen;opacity:0'); return {set(x,y,o,s=1){c.setAttribute('transform',`translate(${f1(x)} ${f1(y)}) scale(${f3(s)})`); c.style.opacity=f3(o);}};}
// arrow from a to b (quadratic, bend = sideways offset of the control point) drawn by u
function arrowEl(svg,w=12){const L=lineEl(svg,'M0,0',w), H=lineEl(svg,'M0,0',w);
  return {set(a,b,u,bend=0){const mx=(a.x+b.x)/2, my=(a.y+b.y)/2, dx=b.x-a.x, dy=b.y-a.y, n=Math.hypot(dx,dy)||1;
    const cx=mx-dy/n*bend, cy=my+dx/n*bend; L.d(`M${f1(a.x)},${f1(a.y)} Q${f1(cx)},${f1(cy)} ${f1(b.x)},${f1(b.y)}`); L.set(u);
    const tx=b.x-cx, ty=b.y-cy, tn=Math.hypot(tx,ty)||1, ux=tx/tn, uy=ty/tn, hl=34;
    H.d(`M${f1(b.x-ux*hl-uy*hl*0.7)},${f1(b.y-uy*hl+ux*hl*0.7)} L${f1(b.x)},${f1(b.y)} L${f1(b.x-ux*hl+uy*hl*0.7)},${f1(b.y-uy*hl-ux*hl*0.7)}`); H.set(u>=0.98?1:0);}};}
function cutImg(k,src,w,z){const d=div(k.s,'cut',`<img src="${src}" style="width:${w}px"/>`,''); if(z) d.style.zIndex=z; return d;}
const place=(e,x,y,s,r=0,o=1)=>{e.style.left=f1(x)+'px'; e.style.top=f1(y)+'px'; e.style.opacity=f3(o);
  e.style.transform=`translate(-50%,-50%) rotate(${f1(r)}deg) scale(${f3(s)})`;};
// warning triangle (brief: twist = red triangle-alert), drawn: fill --warn, ink border, ink "!"
function warnEl(svg){const g=el(svg,'g',{});
  el(g,'path',{d:'M0,-118 L132,104 L-132,104 Z'},'fill:var(--warn);stroke:var(--ink);stroke-width:20;stroke-linejoin:round');
  el(g,'path',{d:'M0,-40 L0,30'},'stroke:var(--text);stroke-width:26;stroke-linecap:round');
  el(g,'circle',{cx:0,cy:70,r:15},'fill:var(--text)');
  return {set(x,y,s,o=1,r=0){g.setAttribute('transform',`translate(${f1(x)} ${f1(y)}) rotate(${f1(r)}) scale(${f3(s)})`); g.style.opacity=f3(o);}};}
// small germ: spiky disc
function germEl(svg,r=34){const g=el(svg,'g',{}); let d='';
  for(let i=0;i<8;i++){const a=i*Math.PI/4; d+=`M${f1(Math.cos(a)*r*0.8)},${f1(Math.sin(a)*r*0.8)} L${f1(Math.cos(a)*r*1.35)},${f1(Math.sin(a)*r*1.35)} `;}
  el(g,'path',{d},'stroke:var(--ink);stroke-width:14;stroke-linecap:round'); el(g,'path',{d},'stroke:var(--warn);stroke-width:7;stroke-linecap:round');
  el(g,'circle',{r},'fill:var(--warn);stroke:var(--ink);stroke-width:8');
  return {set(x,y,s,o){g.setAttribute('transform',`translate(${f1(x)} ${f1(y)}) scale(${f3(s)})`); g.style.opacity=f3(o);}};}

const UP=[];
let DUR=25.8;

/* ---------- hook 0-1.58 + loop 25.08-end: abdomen picture (1463369), the three organs glow; spleen is not in this
   picture -> small spleen cutout (9333958) under the ribs on the person's LEFT = right of the screen.
   loop runs the same function on tt = t - DUR so the last frame = frame 0 (pulses are 1 - cos, zero at tt = 0). */
const HK={app:[465,925], gb:[497,445], spl:[915,372]};
function hookOv(id,phase){const k=fr(id); if(!k) return;
  const P=n=>pt('hook',HK[n][0],HK[n][1]);
  const sp1=cutImg(k,'assets/spleen-cut.png',150,1);
  const G={app:glowEl(k,120),gb:glowEl(k,120),spl:glowEl(k,140)};
  const R={app:ovalEl(k.svg,62,82,11),gb:ovalEl(k.svg,74,66,11),spl:ovalEl(k.svg,98,92,11)};
  UP.push(t=>{const tt=phase(t), c=n=>1-Math.cos((tt+n*0.53)*Math.PI*2/1.6);
    const a=P('app'), g=P('gb'), s=P('spl');
    place(sp1,s.x,s.y+6,1,-24);
    G.app.set(a.x,a.y,0.55+0.2*c(0)/2,1+0.04*c(0)); G.gb.set(g.x,g.y,0.55+0.2*c(1)/2,1+0.04*c(1)); G.spl.set(s.x,s.y,0.5+0.2*c(2)/2,1+0.04*c(2));
    R.app.set(a.x,a.y-8,1,1+0.03*c(0),18); R.gb.set(g.x,g.y,1,1+0.03*c(1)); R.spl.set(s.x,s.y+4,1,1+0.03*c(2),-20);});}

/* ---------- guess / which / reveal / score: the three real organs as cards (appendix 40607, spleen 9333958,
   liver + gallbladder 6694036) */
const CARDS=[['assets/app-cut.jpg','ไส้ติ่ง'],['assets/spleen-cut.png','ม้าม'],['assets/liver-cut.png','ถุงน้ำดี']];
const CX=[222,540,858];
function cardRow(id){const slot=$('g-'+id); if(!slot) return null; div(slot,'gbg','',''); const row=div(slot,'row','','');
  const cs=CARDS.map(([src,nm],i)=>{const c=div(row,'card',`<img src="${src}" alt=""/><div class="nm">${nm}</div><div class="q">?</div><div class="ok">${CHECK}</div>`,`left:${CX[i]}px`);
    return {c,q:c.querySelector('.q'),ok:c.querySelector('.ok')};});
  const head=div(row,'head','','');
  return {slot,row,cs,head};}
const cardT=(c,o,s,r=0,y=0)=>{c.style.opacity=f3(o); c.style.transform=`translateY(${f1(y)}px) rotate(${f1(r)}deg) scale(${f3(s)})`;};
const headT=(h,t,at)=>{const a=sp(t,at,18,0.6); h.style.opacity=f3(clamp(a*3)); h.style.transform=`scale(${f3(0.7+0.3*a)})`;};

(function(){const R=cardRow('guess'); if(!R) return; R.head.innerHTML='ลองทาย<em>เร็วๆ!</em>';
  UP.push(t=>{headT(R.head,t,2.74);
    R.cs.forEach((c,i)=>{const a=sp(t,2.80+i*0.1,17,0.55); cardT(c.c,clamp(a*3),0.5+0.5*a,[-4,2,4][i]*(1-a)+[-2,1,2][i],0);
      c.q.style.transform=`translateY(${f1(-8*Math.abs(Math.sin((t-2.8)*5+i)))}px)`;});});})();

(function(){const R=cardRow('which'); if(!R) return; R.head.innerHTML='อันไหน<em>ตัดได้?</em>';
  UP.push(t=>{headT(R.head,t,5.46);
    R.cs.forEach((c,i)=>{cardT(c.c,1,1,[-2,1,2][i]+1.5*Math.sin(t*7+i*2),0);
      const on=Math.floor((t-5.42)/0.15+i)%2===0; c.q.style.opacity=on?'1':'0.25';
      c.q.style.transform=`scale(${on?1.12:0.95})`;});});})();

(function(){const R=cardRow('reveal'); if(!R) return; R.head.innerHTML='เฉลย';
  const head2=div(R.row,'head','<em>ได้หมด!</em>','');
  const AT=[7.10,7.24,7.40];
  UP.push(t=>{headT(R.head,t,6.38); if(t>=7.10) R.head.style.opacity='0'; headT(head2,t,7.10);
    R.cs.forEach((c,i)=>{const a=sp(t,AT[i],20,0.5); cardT(c.c,1,1+0.06*bump(t,AT[i],7),[-2,1,2][i],0);
      c.q.style.opacity=t<AT[i]?'1':'0'; c.ok.style.opacity=f3(clamp(a*3)); c.ok.style.transform=`scale(${f3(lerp(1.8,1,clamp(a)))})`;
      c.c.classList.toggle('lit',t>=AT[i]);});});})();

(function(){const R=cardRow('score'); if(!R) return;
  const cnt=div(R.row,'cnt','<div class="n">?</div><div class="n">0</div><div class="n">1</div><div class="n">2</div><div class="n">3</div>','');
  const ns=[...cnt.querySelectorAll('.n')];
  const NT=[23.36,24.42,24.55,24.66,24.76];        // ? / ศูนย์ 24.42 ... สาม 24.76 (count runs up to 3)
  UP.push(t=>{const a0=sp(t,23.40,16,0.6); cnt.style.opacity=f3(clamp(a0*3)); cnt.style.transform=`scale(${f3(0.7+0.3*a0)})`;
    let j=0; NT.forEach((at,i)=>{if(t>=at) j=i;});
    ns.forEach((n,i)=>{const a=sp(t,NT[i],22,0.5); n.style.opacity=i===j?'1':'0'; n.style.transform=`scale(${f3(i===j?0.6+0.4*a:1)})`;});
    R.cs.forEach((c,i)=>{const at=NT[i+2]; const a=sp(t,at,20,0.5); cardT(c.c,1,1+0.06*bump(t,at,7),[-2,1,2][i]+1.2*Math.sin(t*5+i),0);
      c.q.style.opacity=t<at?'1':'0'; c.ok.style.opacity=f3(clamp(a*3)); c.ok.style.transform=`scale(${f3(lerp(1.8,1,clamp(a)))})`;
      c.c.classList.toggle('lit',t>=at);});});})();

/* ---------- q_app 3.66 / app 9.44 / noneed 10.52: appendix in the line drawing (40607, English labels painted out) */
(function(){const k=fr('q_app'); if(!k) return; const p=pt('q_app',388,925); const O=ovalEl(k.svg,92,120,12);
  const L=label(k.s,'ไส้ติ่ง','acc',p.x+170,p.y-250,72); const A=arrowEl(k.svg,11);
  UP.push(t=>{O.set(p.x,p.y,eo((t-3.70)/0.3),1+0.03*Math.sin(t*8),-25); popIn(L,t,3.74,99,-3);
    A.set({x:p.x+110,y:p.y-195},{x:p.x+62,y:p.y-118},eo((t-3.84)/0.2),-14);});})();
(function(){const k=fr('app'); if(!k) return; const p=pt('app',388,925); const O=ovalEl(k.svg,120,170,13);
  const L=label(k.s,'ไส้ติ่ง','acc',540,360,80);
  UP.push(t=>{O.set(p.x,p.y,eo((t-9.50)/0.32),1+0.03*Math.sin(t*8),-25); popIn(L,t,9.54,99,-2);});})();
(function(){const k=fr('noneed'); if(!k) return; const p=pt('noneed',388,925); const O=ovalEl(k.svg,70,92,11,'var(--paper)');
  const X=lineEl(k.svg,`M${p.x-60},${p.y-60} L${p.x+60},${p.y+60} M${p.x+60},${p.y-60} L${p.x-60},${p.y+60}`,14,'var(--warn)');
  const L=label(k.s,'ไม่ต้องใช้','neu',p.x+40,p.y-300,74); const A=arrowEl(k.svg,11);
  UP.push(t=>{O.set(p.x,p.y,1,1,-25); X.set(eo((t-10.66)/0.25)); popIn(L,t,10.60,99,-3);
    A.set({x:p.x+20,y:p.y-240},{x:p.x+6,y:p.y-110},eo((t-10.70)/0.2),10);});})();

/* ---------- q_spl 4.36: the spleen (9333958) "ม้าม" 4.44 ring; q_gb 4.78: liver 6694036, ring on the GREEN gallbladder */
(function(){const k=fr('q_spl'); if(!k) return; const p=pt('q_spl',790,650); const O=ovalEl(k.svg,330,440,13);
  UP.push(t=>{O.set(p.x,p.y,eo((t-4.40)/0.25),1+0.02*Math.sin(t*9),-18);});})();
(function(){const k=fr('q_gb'); if(!k) return; const p=pt('q_gb',520,850); const O=ovalEl(k.svg,170,120,13);
  const L=label(k.s,'ถุงน้ำดี','acc',p.x+60,p.y-560,76); const A=arrowEl(k.svg,12);
  UP.push(t=>{O.set(p.x,p.y,eo((t-4.84)/0.28),1+0.03*Math.sin(t*9),-8); popIn(L,t,4.86,99,-3);
    A.set({x:p.x+40,y:p.y-500},{x:p.x+10,y:p.y-135},eo((t-4.96)/0.22),30);});})();

/* ---------- sick 7.78: the appendix in 1463369 (drawn dark red = the marked one) close; "ป่วย" 8.08, "พัง" 8.40,
   "ตัด" 8.86 a dashed cut line across its base, "ออก" 9.10 "ตัดออก" pill */
(function(){const k=fr('sick'); if(!k) return; const p=pt('sick',466,925), b=pt('sick',449,889);
  const O=ovalEl(k.svg,110,150,13,'var(--warn)'); const G=glowEl(k,210);
  const L1=label(k.s,'ป่วย','wrn',p.x+260,p.y-130,76), L2=label(k.s,'พัง','wrn',p.x+250,p.y+40,76);
  const CUT=lineEl(k.svg,`M${f1(b.x-150)},${f1(b.y+70)} L${f1(b.x+150)},${f1(b.y-70)}`,12,'var(--text)');
  const L3=label(k.s,'ตัดออก','acc',b.x-60,b.y-200,74);
  UP.push(t=>{O.set(p.x,p.y,eo((t-7.84)/0.3),1+0.05*Math.sin(t*10),-25); G.set(p.x,p.y,0.35+0.25*(0.5+0.5*Math.sin(t*9)),1);
    popIn(L1,t,8.06,99,-4); popIn(L2,t,8.40,99,3);
    CUT.set(eo((t-8.86)/0.3));
    popIn(L3,t,9.10,99,-3);});})();

/* ---------- safe 11.14: same abdomen, the appendix fades out ("ตัดไป" 11.22) -> dashed ghost + "ไม่อันตราย ✓" 11.72 */
(function(){const k=fr('safe'); if(!k) return; const p=pt('safe',466,925);
  const im=div(k.s,'layer','<img src="assets/safe2.jpg" style="width:1080px;height:1920px;display:block"/>','opacity:0');
  const O=ovalEl(k.svg,80,110,11); const gh=el(k.svg,'path',{d:`M${f1(p.x-22)},${f1(p.y-66)} L${f1(p.x+20)},${f1(p.y+62)}`},'stroke:var(--accent);stroke-width:10;stroke-linecap:round;stroke-dasharray:14 14;fill:none;opacity:0');
  const L=label(k.s,`ไม่อันตราย <span style="display:inline-block;width:.8em;height:.8em;vertical-align:-.08em">${CHECK}</span>`,'acc',540,560,78);
  UP.push(t=>{const f=eio((t-11.26)/0.45); im.style.opacity=f3(f); O.set(p.x,p.y,eo((t-11.18)/0.25),1,-20);
    gh.style.opacity=f3(f>0.6?clamp((f-0.6)*2.5):0); popIn(L,t,11.70,99,-3);});})();

/* ---------- gb 12.36: liver drawing 3332302, green gallbladder under it; ring "ถุงน้ำดี" 12.44; "ตัด" 12.86 dashed */
(function(){const k=fr('gb'); if(!k) return; const p=pt('gb',405,738); const O=ovalEl(k.svg,150,105,12);
  const L=label(k.s,'ถุงน้ำดี','acc',p.x+330,p.y-40,72);
  UP.push(t=>{O.set(p.x,p.y,eo((t-12.42)/0.3),1+0.03*Math.sin(t*8),-12);
    const cut=t>=12.86; O.b.style.strokeDasharray=cut?'.04 .03':'1 1'; if(cut){O.b.style.strokeDashoffset=f3(-(t-12.86)*0.3);}
    popIn(L,t,12.48,99,-3);});})();

/* ---------- rice 13.28: real photo, "กินข้าว" 13.36 ring on the bowl, "ปกติ" 13.80 pill */
(function(){const k=fr('rice'); if(!k) return; const p=pt('rice',700,600); const O=ovalEl(k.svg,380,150,12);
  const L=label(k.s,`กินได้ปกติ <span style="display:inline-block;width:.8em;height:.8em;vertical-align:-.08em">${CHECK}</span>`,'acc',540,250,74);
  UP.push(t=>{O.set(p.x,p.y,eo((t-13.36)/0.35),1+0.02*Math.sin(t*8),-4); popIn(L,t,13.80,99,-2);
});})();

/* ---------- spleen 14.34: "ม้าม" 14.42 ring, "กำปั้น" 14.80 pill "≈ กำปั้น" + a fist-sized bracket */
(function(){const k=fr('spleen'); if(!k) return; const p=pt('spleen',790,650); const O=ovalEl(k.svg,250,330,12);
  const L=label(k.s,'≈ กำปั้น','acc',820,560,84);
  const br=lineEl(k.svg,`M${f1(p.x+290)},${f1(p.y-300)} L${f1(p.x+330)},${f1(p.y-300)} L${f1(p.x+330)},${f1(p.y+300)} L${f1(p.x+290)},${f1(p.y+300)}`,10);
  UP.push(t=>{O.set(p.x,p.y,eo((t-14.40)/0.3),1+0.02*Math.sin(t*8),-18); br.set(eo((t-14.80)/0.2)); popIn(L,t,14.80,99,-3);});})();

/* ---------- ribs 15.0: rib cage (2931058) as cream x-ray lines; "ใต้ซี่โครง" 15.08 the spleen slides in under the
   LEFT ribs of the person = right of the screen; "ซ้าย" 15.64 pill + arrow */
(function(){const k=fr('ribs'); if(!k) return; const p=pt('ribs',800,820);
  const s1=cutImg(k,'assets/spleen-cut.png',230,1); const G=glowEl(k,170);
  const L=label(k.s,'ซ้าย','acc',p.x-150,p.y-360,90); const A=arrowEl(k.svg,12);
  const L2=label(k.s,'ซี่โครง','neu',290,400,60);
  UP.push(t=>{const a=sp(t,15.08,11,0.75); place(s1,lerp(1300,p.x,clamp(a)),p.y,1,lerp(10,-22,clamp(a)),1);
    G.set(p.x,p.y,clamp((t-15.4)/0.3)*(0.45+0.15*Math.sin(t*7)),1); popIn(L2,t,15.12,99,-3);
    popIn(L,t,15.62,99,-4); A.set({x:p.x-130,y:p.y-290},{x:p.x-40,y:p.y-150},eo((t-15.72)/0.22),-20);});})();

/* ---------- liver 16.56: liver (6694036) glows; "รับงาน" 16.90 a small grey spleen hands its job over (arrow) */
(function(){const k=fr('liver'); if(!k) return; const p=pt('liver',690,620); const G=glowEl(k,460);
  const s1=cutImg(k,'assets/spleen-cut.png',170,1); s1.style.filter='grayscale(1) opacity(.7)';
  const A=arrowEl(k.svg,14); const L=label(k.s,'ตับรับงานแทน','acc',600,960,72);
  UP.push(t=>{G.set(p.x,p.y,eo((t-16.62)/0.3)*(0.42+0.12*Math.sin(t*6)),1);
    const a=sp(t,16.62,14,0.7); place(s1,170,330,0.7+0.3*clamp(a),-20,clamp(a*3));
    A.set({x:250,y:390},{x:p.x-150,y:p.y-110},eo((t-16.92)/0.3),-60); popIn(L,t,16.96,99,-2);});})();

/* ---------- twist 17.86 (slide): the spleen again + red warning triangle "แต่" 17.94, "ไม่ฟรี!" 18.60 */
(function(){const k=fr('twist'); if(!k) return; const W=warnEl(k.svg); const L=label(k.s,'ไม่ฟรี!','wrn',300,520,96);
  UP.push(t=>{const a=sp(t,17.96,15,0.45); W.set(810,500,(0.5+0.5*a)*(1+0.05*Math.sin((t-18)*9)),clamp(a*3),6*Math.sin(t*5));
    popIn(L,t,18.58,99,-6);});})();

/* ---------- wbc 19.06: neutrophil (7118470); germs drift in, "สู้" 19.48 they pop */
(function(){const k=fr('wbc'); if(!k) return; const c=pt('wbc',620,640);
  const gs=[[-520,-430],[540,-300],[-480,420],[520,470]].map(()=>germEl(k.svg,34));
  const L=label(k.s,'สู้เชื้อโรค','acc',540,300,84);
  const st=[[-520,-430],[540,-300],[-480,420],[520,470]];
  UP.push(t=>{st.forEach((d,i)=>{const u=clamp((t-19.06)/0.5), dd=lerp(1,0.62,eo(u)), q=clamp((t-19.46-i*0.04)/0.14);
      gs[i].set(c.x+d[0]*dd,c.y+d[1]*dd,(1-q)*(1+0.5*q)+0.0001,1-q);}); popIn(L,t,19.48,99,-3);});})();

/* ---------- blood 19.82 (v21617): "ในเลือด" pill */
(function(){const k=fr('blood'); if(!k) return; const L=label(k.s,'ในเลือด','neu',540,360,84);
  UP.push(t=>{popIn(L,t,19.90,99,-2);});})();

/* ---------- germ 20.42 (v83237 virus among red cells): "ไม่มีม้าม" 20.5 (spleen cutout crossed), "ติดเชื้อ" 21.06 ↑ */
(function(){const k=fr('germ'); if(!k) return; const s1=cutImg(k,'assets/spleen-cut.png',190,1);
  const X=lineEl(k.svg,'M150,310 L370,530 M370,310 L150,530',16,'var(--warn)');
  const L=label(k.s,'ไม่มีม้าม','neu',260,640,66); const L2=label(k.s,'ติดเชื้อง่าย ↑','wrn',560,1000,78);
  UP.push(t=>{const a=sp(t,20.48,16,0.6); place(s1,260,420,0.6+0.4*clamp(a),-18,clamp(a*3)); X.set(eo((t-20.62)/0.2));
    popIn(L,t,20.56,99,-3); popIn(L2,t,21.06,99,-3); if(t>21.2) L2.style.transform+=` translateY(${f1(-8*Math.abs(Math.sin((t-21.2)*6)))}px)`;});})();

/* ---------- vax 21.88 (v72551, needle into the upper arm): "ฉีดวัคซีน" 22.34 pill + arrow to the needle tip,
   "ก่อนผ่า" 22.80 second line */
(function(){const k=fr('vax'); if(!k) return; const L=label(k.s,'ฉีดวัคซีน','acc',420,420,84), L2=label(k.s,'ก่อนผ่าตัด','neu',470,560,66);
  const A=arrowEl(k.svg,13);
  UP.push(t=>{popIn(L,t,22.32,99,-3); popIn(L2,t,22.80,99,2); A.set({x:420,y:650},{x:470,y:1010},eo((t-22.40)/0.25),-40);});})();

/* ---------- hook + loop (defined last so they draw over nothing else) */
hookOv('hook',t=>t);
hookOv('loop',t=>t-DUR);

/* ---------- overlay layer (#epi): dark bed under the captions (white text never on white pictures) */
const epi=$('epi'); const bed=div(epi,'capbed','','');
window.EPI=function(t,h){ if(h&&h.DUR) DUR=h.DUR;
  bed.style.opacity=f3(clamp((t-0.08)/0.06)*(1-clamp((t-(DUR-0.2))/0.1)));   // frame 0 / last frame = clean cover
  for(const u of UP) u(t);
  // loop seam: the title's breathing runs on t - DUR after it springs back, so the last frame = frame 0 exactly
  if(t>=DUR-0.3){const ti=$('title'), m=/scale\(([\d.]+)\)/.exec(ti.style.transform||''), br=1+0.02*(1-Math.cos(t*Math.PI*2/1.6)), br2=1+0.02*(1-Math.cos((t-DUR)*Math.PI*2/1.6));
    if(m) ti.style.transform=`scale(${(parseFloat(m[1])/br*br2).toFixed(4)})`;}
};
})();
