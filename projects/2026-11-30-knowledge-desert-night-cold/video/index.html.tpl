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
.kick.pov{font-size:64px;color:var(--ink);background:var(--accent);padding:10px 28px;border-radius:999px;margin-bottom:10px}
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
/* ---- EPISODE CSS ---- */
.gl{position:absolute;font-weight:var(--tw);color:var(--text);text-align:center;white-space:nowrap;-webkit-text-stroke:10px var(--ink);paint-order:stroke fill;line-height:1.3}
.chip{position:absolute;left:50%;transform:translateX(-50%);padding:12px 40px 18px;border-radius:999px;background:linear-gradient(135deg,var(--panel),var(--bg2));border:4px solid var(--accent);box-shadow:0 0 40px color-mix(in srgb,var(--accent) 45%,transparent),0 14px 30px rgba(0,0,0,.45);color:var(--paneltext);font-weight:var(--tw);font-size:60px;white-space:nowrap;line-height:1.3}
.chip em{font-style:normal;color:var(--accent)}
.big{position:absolute;left:0;width:1080px;text-align:center;font-weight:var(--tw);color:var(--accent);-webkit-text-stroke:22px var(--ink);paint-order:stroke fill;line-height:1.1}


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
const XF=0.12;
// entry of shot s = s.k from build_index.py cut_kind(): the look's transition inside hook/twist and wherever the beat
// changes, a HARD cut inside one beat (v3.7, brainrot-v2 feel; was a 0.1 s crossfade), a 0.1 s match into the loop seam
SC.forEach((s,i)=>{s.next=SC[i+1]; s.el=$('sh-'+s.id); s.kb=$('kb-'+s.id); s.el.style.zIndex=String(i+1);});
function sceneState(s,t){
  if(t<s.a) return null;
  const nx=s.next, end=nx?nx.a:DUR+1, u=t-s.a; let o=1,tx=0,ty=0,sc=1;
  if(s.k==='whip') tx=1080*(1-eo(u/XF)); else if(s.k==='slide') ty=1920*(1-eo(u/0.16));
  else if(s.k==='zoom'){o=eio(u/0.1); sc=1+0.3*(1-S(u,18,0.9));} else if(s.k==='match') o=eio(u/0.1);
  if(nx){ if(nx.k==='flash'||nx.k==='cut'){ if(t>=end) return null; }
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
    // push fast off the cut (2.2x mean), ease out but keep >= 40 % speed to the next cut; drift (sin/cos) never stops
    const c=s.cam, k=lerp(c.k0,c.k1,0.4*uu+0.6*eo(uu)), rr=lerp(c.r0,c.r1,uu), dx=c.dr*Math.sin(t*1.7+s.a), dy=0.8*c.dr*Math.cos(t*1.3+s.a)-c.pan*(uu-0.5);
    s.kb.style.transform=`translate(${f2(dx)}px,${f2(dy)}px) rotate(${rr.toFixed(3)}deg) scale(${k.toFixed(5)})`;
  });
  $('flash').style.opacity=f2(clamp(fl));
  // zoom punch on key words (brainrot v2): damped scale kick of the picture layer only (title/captions stay put)
  let p=0; D.punch.forEach(a=>{const u=t-a; if(u>=0&&u<0.8) p+=D.punchFeel.amp*Math.exp(-u*D.punchFeel.decay)*(1+Math.cos(u*13))/2;});  // >= 0: never shrinks below the frame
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
  const tr=`translateY(${f2(22*(1-a))}px) scale(${(0.78+0.22*a).toFixed(4)})`;
  capEls[i].style.transform=BOX?`translateX(-50%) ${tr}`:tr;
}
// EPISODE MOTION: editor adds functions of t for the episode graphics and calls them in render()
// ---- EPISODE GRAPHICS (desert night): every slot is a closed-form function of local time u = t - shot.a ----
const SH={}; SC.forEach(s=>SH[s.id]=s);
const dune=(k)=>`<defs><linearGradient id="gs${k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--accent)" stop-opacity=".6"/><stop offset="1" stop-color="var(--accent2)" stop-opacity=".25"/></linearGradient></defs>
<path d="M0 1390 C 180 1330 330 1310 520 1360 C 700 1410 880 1330 1080 1370 L1080 1920 L0 1920Z" fill="url(#gs${k})"/>
<path d="M0 1390 C 180 1330 330 1310 520 1360 C 700 1410 880 1330 1080 1370" stroke="var(--accent)" stroke-width="7" fill="none" stroke-linecap="round"/>`;
const XS=[170,350,540,730,910];
const arrows=(k,wavy)=>XS.map((x,i)=>`<g id="${k}-a${i}" transform="translate(${x},1330)"><path d="${wavy?'M0 0 C 30 -50 -30 -100 0 -150 C 30 -200 -30 -250 0 -300':'M0 0 L0 -260'}" stroke="var(--accent)" stroke-width="16" fill="none" stroke-linecap="round" stroke-dasharray="${wavy?'46 30':'none'}"/><path d="M-38 ${wavy?-262:-222} L0 ${wavy?-310:-270} L38 ${wavy?-262:-222}" stroke="var(--accent)" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`).join('');
const moon=`<circle cx="860" cy="470" r="64" fill="var(--text)" opacity=".92"/><circle cx="888" cy="452" r="58" fill="var(--bg)"/>`;
const cloud=(cx,cy,o)=>`<g opacity="${o}" fill="var(--panel)" stroke="var(--text)" stroke-width="8"><circle cx="${cx-120}" cy="${cy}" r="70"/><circle cx="${cx-30}" cy="${cy-50}" r="90"/><circle cx="${cx+80}" cy="${cy-10}" r="76"/><circle cx="${cx+160}" cy="${cy+16}" r="56"/><rect x="${cx-180}" y="${cy+10}" width="400" height="66" rx="33" stroke="none"/></g>`;
const G={
 dv:()=>`<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#0B1026 url(assets/dv.jpg) center/100% 100% no-repeat"></div><div id="dv-c" style="position:absolute;left:110px;top:290px;width:860px;padding:50px 20px 60px;border-radius:50px;background:var(--panel);box-shadow:0 0 0 9px var(--ink),0 0 0 18px var(--accent);text-align:center;color:var(--paneltext)"><div style="font-size:110px;font-weight:var(--tw);line-height:1.2">Death Valley</div><div style="font-size:60px;font-weight:var(--cw);opacity:.9;margin-top:10px">สหรัฐอเมริกา</div></div><div class="chip" style="top:1560px;font-size:40px">ภาพ: แผนที่ NASA คืนหนึ่ง ก.ค. 2022</div>`,
 dvyr:()=>`<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#0B1026 url(assets/dv.jpg) center/100% 100% no-repeat"></div><div id="dy-c" style="position:absolute;left:110px;top:290px;width:860px;padding:50px 20px 60px;border-radius:50px;background:var(--panel);box-shadow:0 0 0 9px var(--ink),0 0 0 18px var(--accent);text-align:center;color:var(--paneltext)"><div style="font-size:80px;font-weight:var(--tw);line-height:1.2">ฤดูร้อน <span style="color:var(--accent)">2024</span></div><div style="display:flex;gap:26px;justify-content:center;margin-top:36px">${['มิ.ย.','ก.ค.','ส.ค.'].map(m=>`<div style="font-size:60px;font-weight:var(--cw);padding:6px 36px 14px;border-radius:24px;background:var(--accent);color:var(--ink)">${m}</div>`).join('')}</div></div><div class="chip" style="top:1560px;font-size:40px">ภาพ: แผนที่ NASA คืนหนึ่ง ก.ค. 2022</div>`,
 dvnum:()=>`<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#0B1026 url(assets/dv.jpg) center/100% 100% no-repeat"></div><div class="big" id="dn-n" style="top:250px;font-size:300px">92°F</div><div class="chip" style="top:640px">ต่ำสุดกลางคืน<em>เฉลี่ย</em>ทั้งฤดู</div><div class="chip" style="top:1560px;font-size:40px">ภาพ: แผนที่ NASA คืนหนึ่ง ก.ค. 2022</div>`
};
Object.keys(G).forEach(k=>{const e=$('g-'+k); if(e) e.innerHTML=G[k]();});
const loc=id=>SH[id]?t-SH[id].a:-1;
function arrowsAnim(k,u,fade){XS.forEach((x,i)=>{const el=$(k+'-a'+i); if(!el) return; const p=((u*0.8+i*0.21)%1+1)%1;
  el.setAttribute('transform',`translate(${x},${1330-p*380})`); el.style.opacity=(fade*Math.sin(Math.PI*Math.min(1,p*1.05))).toFixed(3);});}
let t=0;

// ---- persistent heat diagram (one scene that morphs across shots ground -> ir -> hold -> nowater, and again at escape) ----
const DIA=document.createElement('div'); DIA.id='dia'; DIA.style.cssText='position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:30;pointer-events:none;opacity:0;overflow:hidden';
$('stage').appendChild(DIA);
const NR=14, NX=[...Array(NR)].map((_,i)=>90+i*(900/(NR-1))+((i%2)?14:-14));
const STARS=[...Array(46)].map((_,i)=>[(i*197+53)%1080,(i*331+97)%760+40,1.6+(i%3)*0.9,i*0.7]);
DIA.innerHTML=`<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<defs>
<linearGradient id="dsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg)"/><stop offset=".7" stop-color="var(--bg2)" stop-opacity=".85"/><stop offset="1" stop-color="var(--bg)"/></linearGradient>
<linearGradient id="dsand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--accent)" stop-opacity=".75"/><stop offset=".5" stop-color="var(--accent2)" stop-opacity=".35"/><stop offset="1" stop-color="var(--bg)" stop-opacity=".9"/></linearGradient>
<linearGradient id="dray" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="var(--accent)" stop-opacity="0"/><stop offset=".25" stop-color="var(--accent)"/><stop offset="1" stop-color="var(--text)"/></linearGradient>
<linearGradient id="dblg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--text)" stop-opacity=".55"/><stop offset="1" stop-color="var(--text)" stop-opacity=".08"/></linearGradient>
<filter id="dglow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="dsoft"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<rect width="1080" height="1920" fill="url(#dsky)"/>
<g id="dstars">${STARS.map((s,i)=>`<circle id="ds${i}" cx="${s[0]}" cy="${s[1]}" r="${s[2]}" fill="var(--text)"/>`).join('')}</g>
<g id="dmoon"><circle cx="900" cy="470" r="70" fill="var(--text)" opacity=".95" filter="url(#dglow)"/><circle cx="930" cy="450" r="64" fill="var(--bg)"/></g>
<path d="M0 1290 C 160 1210 300 1190 470 1250 C 640 1310 800 1220 1080 1270 L1080 1920 L0 1920Z" fill="var(--bg2)" opacity=".9"/>
<g id="dbl" opacity="0"><path id="dblp" d="M-40 860 C 120 760 220 940 380 840 C 540 740 640 940 800 840 C 920 770 1020 880 1120 820 L1120 1010 C 1000 1060 900 960 780 1020 C 620 1100 520 980 380 1030 C 240 1080 120 990 -40 1040Z" fill="url(#dblg)" stroke="var(--text)" stroke-opacity=".7" stroke-width="5" stroke-linejoin="round"/>
<path d="M0 930 C 140 860 240 1000 400 920 S 700 860 820 930 S 1000 900 1080 880" fill="none" stroke="var(--text)" stroke-opacity=".6" stroke-width="4" stroke-dasharray="22 18" stroke-linecap="round"/>
<g id="dvap">${[...Array(9)].map((_,i)=>`<circle id="dv${i}" cx="${150+i*100}" cy="${880+(i%3)*50}" r="${10+(i%3)*5}" fill="var(--text)" opacity=".8"/>`).join('')}</g></g>
<path d="M0 1340 C 180 1290 340 1270 520 1320 C 720 1375 880 1290 1080 1330 L1080 1920 L0 1920Z" fill="url(#dsand)"/>
<path d="M0 1340 C 180 1290 340 1270 520 1320 C 720 1375 880 1290 1080 1330" fill="none" stroke="var(--accent)" stroke-width="8" stroke-linecap="round" filter="url(#dglow)"/>
<g id="drays" filter="url(#dglow)">${NX.map((x,i)=>`<path id="dr${i}" d="M${x} 1330V1330" stroke="url(#dray)" stroke-width="11" fill="none" stroke-linecap="round"/>`).join('')}</g>
<g id="drefl">${[0,1,2,3,4,5,6].map(i=>`<path id="df${i}" d="M0 0" stroke="var(--accent2)" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}</g>
</svg><div class="chip" id="dchip" style="top:430px;opacity:0"></div>`;
const WIN=(a,b)=>{const A=SH[a],B=SH[b]; return A&&B?[A.a,B.a]:null;};
const W1=WIN('blanket','clouds'), W2=WIN('ground','clear'), W3=WIN('escape','notall');
let lastChip='';
function chipSet(h){ if(h!==lastChip){ $('dchip').innerHTML=h; lastChip=h; } }
function dia(tt){
  const w=[W1,W2,W3].find(x=>x&&tt>=x[0]&&tt<x[1]);
  if(!w){ DIA.style.opacity='0'; return; }
  DIA.style.opacity=f2(clamp((tt-w[0])/0.1));
  STARS.forEach((s,i)=>{$('ds'+i).style.opacity=f2(0.35+0.55*Math.abs(Math.sin(tt*1.3+s[3])));});
  let T=0, ceil=330, chip='', wave=0, speed=0.55, rays=1, reflO=0, vapO=0;
  const phase=W1&&w===W1?'blanket':(tt<SH.hold.a?(tt<SH.ir.a?'ground':'ir'):(tt<SH.nowater.a?'hold':'nowater'));
  if(w===W3){ T=0.1; ceil=280; chip='ความร้อน<em>หนีขึ้นฟ้า</em>'; wave=1; speed=0.9; }
  else if(phase==='blanket'){ const u=tt-SH.blanket.a; rays=0; T=0.95-0.62*eio((u-1.1)/0.9); $('dbl').style.transform=`translateY(${f2(-520*(1-S(u,15,0.65)))}px)`; vapO=T; }
  else if(phase==='ground'){ chip='พื้นปล่อย<em>ความร้อน</em>'; ceil=420; }
  else if(phase==='ir'){ chip='<em>รังสีอินฟราเรด</em>'; ceil=420; wave=eo((tt-SH.ir.a)/0.4); }
  else if(phase==='hold'){ const u=tt-SH.hold.a; T=0.95*eo(u/0.35); ceil=lerp(420,960,eo(u/0.35)); wave=1; chip='ไอน้ำ + เมฆ = <em>ผ้าห่ม</em>'; reflO=eo(u/0.5); vapO=T; }
  else { const u=tt-SH.nowater.a; T=lerp(0.95,0.1,eio(u/0.55)); ceil=lerp(960,330,eio(u/0.6)); wave=1; chip='ไอน้ำ<em>แทบไม่มี</em>'; reflO=T/0.95; vapO=T; }
  if(phase!=='blanket'||w===W3) $('dbl').style.transform='translateY(0px)';
  $('dbl').style.opacity=f2(w===W3||phase!=='ground'&&phase!=='ir'?clamp(T*1.1):0);
  $('dblp').style.opacity=f2(0.35+T*0.65);
  for(let i=0;i<9;i++) $('dv'+i).style.opacity=f2(clamp(vapO)*(0.5+0.4*Math.sin(tt*2+i)));
  NX.forEach((x,i)=>{
    const el=$('dr'+i); if(!rays){ el.setAttribute('d','M0 0'); el.style.opacity='0'; return; }
    const p=((tt*speed+i*0.137)%1+1)%1, head=1330-p*(1330-ceil), len=Math.min(230,1330-head), tail=head+len;
    let d=`M${x+(wave?9*Math.sin(tail*0.03+tt*4+i):0)} ${tail}`;
    for(let k=1;k<=6;k++){const y=tail-len*k/6; d+=` L${(x+(wave?9*Math.sin(y*0.03+tt*4+i):0)).toFixed(1)} ${y.toFixed(1)}`;}
    el.setAttribute('d',d); el.style.opacity=f2(clamp(Math.sin(Math.PI*Math.min(1,p*1.08))*1.2));
  });
  for(let i=0;i<7;i++){ const el=$('df'+i); const q=((tt*0.8+i*0.19)%1+1)%1, x=130+i*136, y=ceil+30+q*230;
    if(reflO<0.02){ el.setAttribute('d','M0 0'); continue; }
    el.setAttribute('d',`M${x} ${y} V${y+70} M${x-20} ${y+48} L${x} ${y+74} L${x+20} ${y+48}`); el.style.opacity=f2(reflO*Math.sin(Math.PI*q)); }
  $('dmoon').style.opacity=phase==='blanket'&&w!==W3?'0':'1';
  chipSet(chip); $('dchip').style.opacity=chip?f2(clamp((tt-w[0])/0.12)):'0';
}
function episode(tt){ t=tt; dia(tt);
  let u;
  u=loc('dv'); if(u>=0){ const a=S(u,18,0.6); $('dv-c').style.transform=`scale(${(0.8+0.2*a).toFixed(4)})`; $('dv-c').style.opacity=f2(clamp(u/0.12)); }
  u=loc('dvyr'); if(u>=0){ const a=S(u,18,0.6); $('dy-c').style.transform=`scale(${(0.8+0.2*a).toFixed(4)})`; $('dy-c').style.opacity=f2(clamp(u/0.12)); }
  u=loc('dvnum'); if(u>=0){ const a=S(u,16,0.55); $('dn-n').style.transform=`scale(${(0.5+0.5*a).toFixed(4)})`; $('dn-n').style.opacity=f2(clamp(u/0.1)); }
}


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
