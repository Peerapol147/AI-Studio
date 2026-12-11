// Cover/thumbnail from the same globe engine: node tools/vision-map/cover.cjs <video_dir> <cover.json> <out.jpg>
// cover.json = {camera:{lat,lon,alt,tilt,heading,dy}, fx:{...}, elements:[...], t: 6}  (times are plain seconds)
const { chromium } = require("playwright"); const path = require("path"); const fs = require("fs");
(async () => {
  const [dir, cfgPath, out] = process.argv.slice(2);
  const cfg = JSON.parse(fs.readFileSync(cfgPath, "utf8"));
  const b = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on("pageerror", (e) => console.log("pageerror:", e.message));
  await p.goto("file://" + path.resolve(dir, "index.html"));
  await p.waitForFunction(() => window.__vmReady === true, null, { timeout: 60000 });
  await p.evaluate(async (cfg) => {
    const base = window.VM_DATA;
    const k = Object.assign({ t: 0 }, cfg.camera);
    const data = Object.assign({}, base, { camera: [k, Object.assign({}, k, { t: 100 })], fx: cfg.fx || base.fx,
      elements: cfg.elements || [], subtitles: [], credit: cfg.credit || base.credit, watermark: cfg.watermark || "" });
    const icons = {}; // reuse decoded icons by reloading
    await Promise.all(Object.entries(window.VM_ICONS).flatMap(([n, svg]) => ["#FFD23A", "#FFFFFF", "#FF4D4D"].map((c) =>
      VisionMap.loadIcon(svg, c).then((im) => { icons[n + "|" + c] = im; if (c === "#FFD23A") icons[n] = im; }))));
    const eng = await VisionMap.init({ data, geo: window.VM_GEO, glCanvas: document.getElementById("gl"), ovCanvas: document.getElementById("ov"),
      images: { day: document.getElementById("day"), night: document.getElementById("night") }, icons });
    eng.render(cfg.t || 6);
  }, cfg);
  const png = out.replace(/\.jpg$/, ".png");
  await p.screenshot({ path: png });
  await b.close();
  require("child_process").execFileSync("python3", ["-c", `from PIL import Image; Image.open('${png}').convert('RGB').save('${out}', quality=92)`]);
  fs.unlinkSync(png);
  console.log(out);
})();
