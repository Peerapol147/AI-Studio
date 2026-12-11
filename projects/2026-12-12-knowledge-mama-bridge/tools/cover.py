#!/usr/bin/env python3
"""ปก A/B (1080x1920) -> cover/cover-A.jpg, cover/cover-B.jpg  (วาดด้วย draw.js ชุดเดียวกับคลิป + ภาพจริง Pixabay)"""
import json, os, subprocess
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIM = open(f"{P}/video/assets/sim.json").read(); JS = open(f"{P}/tools/draw.js").read()
FONT = f"file://{P}/video/assets/fonts/"
css = """@font-face{font-family:Kanit;font-weight:900;src:url(FONTkanit-thai-900-normal.woff2);unicode-range:U+0E00-0E7F}
@font-face{font-family:Kanit;font-weight:900;src:url(FONTkanit-latin-900-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F,U+2190-21FF}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#0b1d36;font-family:Kanit}
#cv{position:absolute;inset:0}.t{position:absolute;left:0;right:0;text-align:center;font-weight:900;color:#fff;text-shadow:0 8px 0 #000}
.t span{display:inline-block;padding:4px 34px 18px;border-radius:26px}
.arrow{position:absolute;font-weight:900;color:#0b1d36;background:#ffcf3a;border-radius:20px;padding:4px 26px 14px;font-size:58px;border:5px solid #000}
img.ph{position:absolute;object-fit:cover}""".replace("FONT", FONT)
A = f"""<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>
<canvas id=cv width=1080 height=1920></canvas>
<div class=t style="top:150px;font-size:104px;line-height:1.15">ถ้าเอา<span style="color:#ffcf3a;padding:0">มาม่า</span><br>มาทำสะพาน</div>
<div class=t style="top:430px;font-size:92px"><span style="background:#d92b1c;border:6px solid #fff">รถเมล์ขึ้นได้กี่คัน?</span></div>
<div class=arrow style="left:600px;top:1380px">← เส้นมาม่าล้วน</div>
<script>{'const SIM=' + SIM + ';const TLD={can:[],dur:1};'}{JS}
document.fonts.load('900 60px Kanit').then(()=>{{bg(0);const sc=SIM.scenes.buses;const f=sc.frames[40];
C.save();C.translate(0,180);canal(0,true);const P=f.p.map(q=>[q[0],DY+q[1]]);SIM.mem.forEach((m,i)=>member(P[m[0]],P[m[1]],Math.min(f.r[i]*1.25,1.1),24,'noodle',1,i));
const f1=sc.frames[40];for(const r of f1.rid){{if(r[3]==='bus'&&r[0]>SIM.X0-40)drawBus(r[0],DY+r[1],r[2]);}}txt('?',760,DY-60,150,'#ffcf3a',{{lw:22}});waterTop(0);
for(let i=0;i<7;i++)drawPack(170+i*125,DY-290-30*hash(i),88,(hash(i+4)-0.5)*0.6);C.restore();
C.save();C.strokeStyle='#ffcf3a';C.lineWidth=10;C.lineCap='round';C.beginPath();C.moveTo(640,1400);C.quadraticCurveTo(520,1320,470,1175);C.stroke();C.restore();
document.title='ready';}});</script></body></html>"""
B = f"""<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>
<img class=ph src="file://{P}/cover/noodle.jpg" style="left:0;top:620px;width:1080px;height:720px">
<canvas id=cv width=1080 height=1920 style="position:absolute;inset:0"></canvas>
<div class=t style="top:120px;font-size:86px;line-height:1.2">สะพานเส้นพาสต้า<span style="color:#ffcf3a;padding:0">ไม่ถึงกิโล</span><br>รับได้ <span style="color:#ffcf3a;padding:0">443 กิโล</span></div>
<div class=t style="top:420px;font-size:92px"><span style="background:#d92b1c;border:6px solid #fff">แล้วมาม่าต้องกี่ห่อ?</span></div>
<div class=arrow style="left:200px;top:1500px">ก้อนแบบนี้ ต้องกี่ก้อน?</div>
<script>{'const SIM=' + SIM + ';const TLD={can:[],dur:1};'}{JS}
document.fonts.load('900 60px Kanit').then(()=>{{C.clearRect(0,0,1080,1920);const g=C.createLinearGradient(0,560,0,900);g.addColorStop(0,'#0b1d36');g.addColorStop(1,'rgba(11,29,54,0)');

const nodes=SIM.nodes.map((p,i)=>[p[0]+SIM.u_center[i][0]*20,p[1]+SIM.u_center[i][1]*20]);
bridge(nodes,SIM.mem.map(()=>0.2),null,20,'noodle',99,540,1830,0.9);C.fillStyle='#8796ab';C.fillRect(0,1836,150,90);C.fillRect(930,1836,150,90);
C.save();C.strokeStyle='#ffcf3a';C.lineWidth=10;C.lineCap='round';C.beginPath();C.moveTo(560,1500);C.quadraticCurveTo(600,1420,560,1250);C.stroke();C.restore();
document.title='ready';}});</script></body></html>"""
for k, h in (("A", A), ("B", B)):
    open(f"{P}/cover/cover-{k}.html", "w").write(h)
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of ['A','B']){await p.goto('file://%s/cover/cover-'+k+'.html');await p.waitForFunction(()=>document.title==='ready',null,{timeout:20000});
await p.screenshot({path:'%s/cover/cover-'+k+'.jpg',type:'jpeg',quality:92});}await b.close();})();""" % (P, P)
open("/tmp/claude-0/s/810235633181/scratchpad/cover.js", "w").write(js)
subprocess.run(["node", "/tmp/claude-0/s/810235633181/scratchpad/cover.js"], check=True)
print("ok")
