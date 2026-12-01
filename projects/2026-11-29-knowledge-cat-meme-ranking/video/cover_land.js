// 1280x720 renders of the same covers (look.json text/palette + photos.json), ?land=1
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const [html, out] = process.argv.slice(2);
const look = JSON.parse(fs.readFileSync(path.join(out, '..', 'look.json')));
const cat = JSON.parse(fs.readFileSync('process.env.LOOKS || path.join(__dirname, '../../../templates/looks/looks.json')'));
const pal = cat.palette[look.cover_palette], vars = {};
for (const k of ['bg','bg2','ink','accent','accent2']) if (pal[k]) vars['--'+k] = pal[k];
const db = JSON.parse(fs.readFileSync(path.join(out, 'photos.json'))).photos;
(async () => { const b = await chromium.launch();
 for (const cv of look.covers) {
  const photos = {}; for (const [s, r] of Object.entries(cv.photos)) { const e = db.find(p => p.role === r);
    photos[s] = { role: r, src: 'file://' + path.resolve(out, s === 'hero' ? e.cutout : e.file) }; }
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.addInitScript(c => { window.__COVER = c; }, { ...cv, vars, photos });
  await p.goto('file://' + path.resolve(html) + '?land=1'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({ path: path.join(out, `cover-${cv.id}-1280x720.jpg`), type: 'jpeg', quality: 90 }); }
 await b.close(); })();
