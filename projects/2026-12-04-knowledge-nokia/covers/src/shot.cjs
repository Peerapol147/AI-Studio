// node shot.cjs → ../long-a.png ../long-b.png (1280x720) จาก cover-long.html
const path = require("path");
const { chromium } = require(path.join(process.env.NODE_PATH, "playwright"));
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  for (const v of ["a", "b"]) {
    await p.goto("file://" + path.resolve(__dirname, "cover-long.html") + "?v=" + v);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.resolve(__dirname, `../long-${v}.png`) });
  }
  await b.close();
})();
