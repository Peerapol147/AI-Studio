const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,html,out,cuesf]=process.argv;const cues=JSON.parse(fs.readFileSync(cuesf));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.addInitScript(c=>{window.CUES=c},cues);
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const N=Math.ceil(cues.end*30);fs.mkdirSync(out,{recursive:true});
for(let i=0;i<N;i++){await p.evaluate(t=>window.setT(t),i/30);await p.screenshot({path:`${out}/${String(i).padStart(5,'0')}.png`,omitBackground:true});}
await b.close();console.log(N)})();
