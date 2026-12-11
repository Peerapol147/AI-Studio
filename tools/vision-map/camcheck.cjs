// Camera smoothness check: node tools/vision-map/camcheck.cjs <video_dir> [maxPxPerFrame=45]
// For every frame, takes the map point under the look-at spot and measures how far it moves on screen in 1/30 s,
// plus zoom speed (altitude change per frame). Prints the fastest moments; exit 1 if anything is above the limit.
const { chromium } = require("playwright"); const path = require("path");
(async () => {
  const dir = process.argv[2], lim = +(process.argv[3] || 45);
  const b = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto("file://" + path.resolve(dir, "index.html"));
  await p.waitForFunction(() => window.__vmReady === true, null, { timeout: 60000 });
  const r = await p.evaluate(() => {
    const D = window.VM_DATA, vm = window.__vm, out = [], dt = 1 / 30;
    for (let t = 0; t < D.duration - dt; t += dt) {
      const c = vm.cameraAt(t), c2 = vm.cameraAt(t + dt);
      const a = vm.project(t + dt, c.lat, c.lon), a0 = vm.project(t, c.lat, c.lon);
      const px = a && a0 ? Math.hypot(a.x - a0.x, a.y - a0.y) : 0;
      const zoom = Math.abs(Math.log(c2.alt / c.alt)) * 100; // % altitude change per frame
      out.push([+t.toFixed(2), +px.toFixed(1), +zoom.toFixed(2)]);
    }
    return out;
  });
  await b.close();
  const top = [...r].sort((x, y) => y[1] - x[1]).slice(0, 8);
  const ztop = [...r].sort((x, y) => y[2] - x[2]).slice(0, 5);
  console.log("fastest pan (t, px/frame):", top.map((x) => `${x[0]}s ${x[1]}`).join(" | "));
  console.log("fastest zoom (t, %alt/frame):", ztop.map((x) => `${x[0]}s ${x[2]}`).join(" | "));
  // jerk: big change of speed between consecutive frames
  let jerk = [];
  for (let i = 1; i < r.length; i++) jerk.push([r[i][0], Math.abs(r[i][1] - r[i - 1][1])]);
  jerk.sort((x, y) => y[1] - x[1]);
  console.log("largest speed jumps (t, px/frame):", jerk.slice(0, 5).map((x) => `${x[0]}s ${x[1].toFixed(1)}`).join(" | "));
  const bad = r.filter((x) => x[1] > lim || x[2] > 6);
  console.log(bad.length ? `WARN ${bad.length} frames above ${lim}px/frame or 6%alt/frame` : "OK camera within limits");
  process.exit(bad.length ? 1 : 0);
})();
