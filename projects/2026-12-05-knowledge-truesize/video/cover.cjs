// ปก (thumbnail) จากเฟรมจริงของคลิป + ข้อความปก: node cover.cjs <วินาที> <out.png> "<บรรทัด1>" "<คำในกล่องเอียง>"
// ซ่อนแคปชัน/ชิปของคลิป แล้ววางข้อความปก (Kanit 900) ทับ
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [t, out, l1, l2, l3] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('console', m => console.log('console', m.text())); p.on('pageerror', e => console.log('pageerr', e.message));
  await p.goto('file://' + path.join(__dirname, 'index.html'));
  await p.waitForTimeout(500);
  await p.evaluate(async () => { await document.fonts.ready; });
  await p.evaluate(({ t, l1, l2, l3 }) => {
    const tl = window.__timelines.main; tl.seek(parseFloat(t), false); window.__draw(parseFloat(t));
    document.querySelectorAll('.clip').forEach(e => {
      const s = parseFloat(e.dataset.start), d = parseFloat(e.dataset.duration);
      e.style.visibility = (t >= s && t < s + d) ? 'visible' : 'hidden';
    });
    document.querySelectorAll('.cap,.stamp,.chips,.src,.note,.tag,.band').forEach(e => e.style.visibility = 'hidden');
    const c = document.createElement('div');
    c.style.cssText = 'position:absolute;left:0;top:250px;width:1080px;text-align:center;font-family:Kanit;font-weight:900;';
    c.innerHTML = `<div style="font-size:150px;line-height:1.35;color:#fff;-webkit-text-stroke:20px #000;paint-order:stroke fill">${l1}</div>
      <div style="display:inline-block;margin-top:18px;transform:rotate(-5deg);background:#ffe600;color:#000;font-size:132px;line-height:1.3;padding:0 40px 10px;border-radius:22px;box-shadow:0 0 0 10px #000">${l2}</div>`;
    document.getElementById('root').appendChild(c);
      if (l3){ const d=document.createElement('div'); d.style.cssText='position:absolute;left:0;top:1150px;width:1080px;text-align:center;font-family:Kanit;font-weight:900;font-size:96px;line-height:1.35;color:#fff;-webkit-text-stroke:16px #000;paint-order:stroke fill'; d.innerHTML=l3; document.getElementById('root').appendChild(d); }
  }, { t: parseFloat(t), l1, l2, l3 });
  await p.waitForTimeout(300);
  await p.screenshot({ path: out });
  await b.close();
})();
