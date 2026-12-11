// Quick frame check without a full render: node tools/vision-map/snap.cjs <video_dir> <out_dir> <t1> [t2 ...] [--scale 0.5]
const { chromium } = require("playwright");
const path = require("path"), fs = require("fs");
(async () => {
const args = process.argv.slice(2);
let scale = 0.5; const si = args.indexOf("--scale"); if (si >= 0) { scale = +args[si + 1]; args.splice(si, 2); }
const [dir, out, ...ts] = args;
fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"] });
const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: scale });
p.on("console", (m) => { if (m.type() === "error") console.log("console:", m.text()); });
p.on("pageerror", (e) => console.log("pageerror:", e.message));
await p.goto("file://" + path.resolve(dir, "index.html"));
await p.waitForFunction(() => window.__vmReady === true, null, { timeout: 60000 });
for (const t of ts) {
  await p.evaluate((t) => window.__vm.render(t), +t);
  const f = path.join(out, `t${(+t).toFixed(2).padStart(6, "0")}.png`);
  await p.screenshot({ path: f });
  console.log(f);
}
await b.close();
})();
