// วาดทุกฉากของ canvas จากเวลา t เท่านั้น (deterministic) — ข้อมูลฟิสิกส์จาก SIM (tools/sim.py)
const CV = document.getElementById("cv"), C = CV.getContext("2d");
const DY = 960;                       // ระดับดาดฟ้าสะพานบนจอ
const COL = { bg: "#0b1d36", grid: "rgba(120,170,255,0.09)", noodle: "#ffcf3a", noodleHi: "#fff1b0", pasta: "#f1d58a",
  red: "#ff3b2f", orange: "#ff8a1f", bank: "#5b6b80", bankTop: "#8796ab", water: "rgba(40,120,170,0.55)", white: "#eaf2ff" };
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => 1 - Math.pow(1 - clamp(k, 0, 1), 3);
const backOut = k => { k = clamp(k, 0, 1); const s = 2.2; return 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2); };
function hash(i) { const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); }
function stressColor(r) {
  r = clamp(r, 0, 1.3);
  const stops = [[0, [255, 207, 58]], [0.6, [255, 190, 40]], [0.85, [255, 138, 31]], [1.0, [255, 59, 47]]];
  let a = stops[0], b = stops[stops.length - 1];
  for (let i = 0; i < stops.length - 1; i++) if (r >= stops[i][0] && r <= stops[i + 1][0]) { a = stops[i]; b = stops[i + 1]; }
  const k = b[0] === a[0] ? 1 : clamp((r - a[0]) / (b[0] - a[0]), 0, 1);
  return `rgb(${a[1].map((v, i) => Math.round(lerp(v, b[1][i], k))).join(",")})`;
}
function txt(s, x, y, size, color, opts = {}) {
  C.save(); C.font = `${opts.w || 900} ${size}px Kanit`; C.textAlign = opts.align || "center"; C.textBaseline = "middle";
  if (opts.stroke !== false) { C.lineWidth = opts.lw || size * 0.16; C.strokeStyle = "#000"; C.lineJoin = "round"; C.strokeText(s, x, y); }
  C.fillStyle = color; C.fillText(s, x, y); C.restore();
}
function bg(t) {
  C.fillStyle = COL.bg; C.fillRect(0, 0, 1080, 1920);
  C.strokeStyle = COL.grid; C.lineWidth = 2; const off = (t * 12) % 60;
  for (let x = -60 + off; x < 1140; x += 60) { C.beginPath(); C.moveTo(x, 0); C.lineTo(x, 1920); C.stroke(); }
  for (let y = 0; y < 1920; y += 60) { C.beginPath(); C.moveTo(0, y); C.lineTo(1080, y); C.stroke(); }
}
// ---------- props ----------
function drawPack(x, y, w, rot, a = 1) {
  const h = w * 0.72;
  C.save(); C.globalAlpha *= a; C.translate(x, y); C.rotate(rot);
  C.fillStyle = "#ffcf3a"; C.strokeStyle = "#c8231a"; C.lineWidth = Math.max(2, w * 0.06);
  C.beginPath(); C.roundRect(-w / 2, -h / 2, w, h, w * 0.12); C.fill(); C.stroke();
  C.fillStyle = "#d92b1c"; C.fillRect(-w / 2 + w * 0.06, -h * 0.16, w * 0.88, h * 0.34);
  if (w >= 40) { C.font = `900 ${Math.round(w * 0.24)}px Kanit`; C.fillStyle = "#ffe27a"; C.textAlign = "center"; C.textBaseline = "middle"; C.fillText("มาม่า", 0, 0); }
  C.restore();
}
function drawPerson(x, y, ang, s = 1, col = COL.white) {
  C.save(); C.translate(x, y); C.rotate(ang); C.scale(s, s);
  C.fillStyle = col; C.strokeStyle = "#0b1d36"; C.lineWidth = 3;
  C.beginPath(); C.arc(0, -62, 11, 0, Math.PI * 2); C.fill(); C.stroke();
  C.beginPath(); C.roundRect(-10, -50, 20, 30, 7); C.fill(); C.stroke();
  C.fillRect(-9, -22, 7, 22); C.fillRect(2, -22, 7, 22);
  C.restore();
}
const CARCOL = ["#4fc3f7", "#ef5350", "#ffffff", "#9ccc65", "#ffa726", "#ab47bc", "#90a4ae", "#ffee58"];
function drawCar(x, y, ang, col, s = 1) {
  C.save(); C.translate(x, y); C.rotate(ang); C.scale(s, s);
  C.fillStyle = col; C.strokeStyle = "#0b1d36"; C.lineWidth = 3;
  C.beginPath(); C.moveTo(-46, -8); C.lineTo(-44, -22); C.lineTo(-26, -24); C.lineTo(-14, -38); C.lineTo(18, -38); C.lineTo(30, -24); C.lineTo(46, -20); C.lineTo(47, -8); C.closePath(); C.fill(); C.stroke();
  C.fillStyle = "#bfe3ff"; C.beginPath(); C.moveTo(-10, -34); C.lineTo(14, -34); C.lineTo(24, -24); C.lineTo(-20, -24); C.closePath(); C.fill();
  C.fillStyle = "#111"; for (const wx of [-28, 28]) { C.beginPath(); C.arc(wx, -6, 8, 0, Math.PI * 2); C.fill(); }
  C.restore();
}
function drawBus(x, y, ang) {   // x,y = ล้อหลัง
  C.save(); C.translate(x, y); C.rotate(ang); C.translate(90, 0);
  C.fillStyle = "#d8322a"; C.strokeStyle = "#0b1d36"; C.lineWidth = 4;
  C.beginPath(); C.roundRect(-128, -84, 256, 76, 12); C.fill(); C.stroke();
  C.fillStyle = "#f3e6c4"; C.fillRect(-124, -40, 248, 14);
  C.fillStyle = "#cfeaff"; for (let i = 0; i < 6; i++) C.fillRect(-112 + i * 38, -74, 30, 28);
  C.fillStyle = "#cfeaff"; C.fillRect(104, -74, 18, 44);
  C.fillStyle = "#111"; for (const wx of [-90, 90]) { C.beginPath(); C.arc(wx, -6, 13, 0, Math.PI * 2); C.fill(); }
  C.restore();
}
// ---------- scenery ----------
function canal(t, big) {
  const top = DY + 6, wy = DY + SIM.water, bed = DY + SIM.bed + 30;
  // water (โปร่งให้เห็นคลองจริงข้างหลัง)
  C.fillStyle = "rgba(18,58,92,0.55)"; C.fillRect(SIM.X0 - 10, wy, SIM.X1 - SIM.X0 + 20, bed - wy);
  // banks
  for (const [x0, x1, s] of [[-20, SIM.X0 + 4, 1], [SIM.X1 - 4, 1100, -1]]) {   // ตอม่อคอนกรีตริมคลอง
    const g = C.createLinearGradient(0, top, 0, wy + 60); g.addColorStop(0, "rgba(150,160,175,0.95)"); g.addColorStop(1, "rgba(90,100,115,0.0)");
    C.fillStyle = g; C.beginPath(); const xe = s > 0 ? x1 : x0;
    C.moveTo(x0, top); C.lineTo(x1, top); C.lineTo(xe + s * 30, wy + 60); C.lineTo(s > 0 ? x0 : x1, wy + 60); C.closePath(); C.fill();
    C.fillStyle = COL.bankTop; C.fillRect(x0, top - 6, x1 - x0, 14);
    C.strokeStyle = "rgba(255,255,255,0.18)"; C.lineWidth = 2; for (let k = 1; k < 4; k++) { C.beginPath(); C.moveTo(x0, top + k * 70); C.lineTo(x1, top + k * 70); C.stroke(); }
  }
  if (big) {   // บ้านริมคลองตัวเล็ก ให้เห็นว่าสะพานใหญ่
    for (let i = 0; i < 7; i++) {
      const side = i < 4 ? 0 : 1, hx = side ? SIM.X1 + 10 + (i - 4) * 34 : 6 + i * 26, hw = 22, hh = 18 + 10 * hash(i);
      C.fillStyle = ["#e57373", "#ffb74d", "#81c784", "#64b5f6"][i % 4]; C.fillRect(hx, top - 6 - hh, hw, hh);
      C.fillStyle = "#3e2723"; C.beginPath(); C.moveTo(hx - 3, top - 6 - hh); C.lineTo(hx + hw / 2, top - 16 - hh); C.lineTo(hx + hw + 3, top - 6 - hh); C.fill();
    }
    for (let i = 0; i < 3; i++) drawPerson(30 + i * 22, top - 6, 0, 0.22);
  }
}
function waterTop(t) {
  const wy = DY + SIM.water, bed = DY + SIM.bed + 30;
  C.fillStyle = COL.water; C.fillRect(SIM.X0 - 6, wy, SIM.X1 - SIM.X0 + 12, bed - wy);
  C.strokeStyle = "rgba(180,225,255,0.55)"; C.lineWidth = 3;
  for (let k = 0; k < 3; k++) { C.beginPath();
    for (let x = SIM.X0; x <= SIM.X1; x += 12) { const y = wy + 4 + k * 26 + 4 * Math.sin(x / 40 + t * 3 + k); x === SIM.X0 ? C.moveTo(x, y) : C.lineTo(x, y); }
    C.stroke(); }
}
// ---------- bridge ----------
function member(a, b, r, w, style, alpha = 1, seed = 0) {
  C.save(); C.globalAlpha *= alpha; C.lineCap = "round";
  const col = style === "pasta" ? (r > 0.05 ? stressColor(r) : COL.pasta) : stressColor(r);
  if (r > 0.85) { C.shadowColor = "rgba(255,50,40,0.9)"; C.shadowBlur = 24 * clamp((r - 0.85) / 0.2, 0, 1); }
  C.strokeStyle = col; C.lineWidth = w; C.beginPath(); C.moveTo(a[0], a[1]); C.lineTo(b[0], b[1]); C.stroke();
  C.shadowBlur = 0;
  if (style !== "pasta") {        // ลายเส้นบะหมี่หยิก
    const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L;
    C.strokeStyle = "rgba(255,248,210,0.85)"; C.lineWidth = Math.max(1.5, w * 0.18);
    for (let s = 0; s < (w > 10 ? 3 : 1); s++) {
      C.beginPath(); const amp = w * 0.28, ph = seed * 1.7 + s * 2.1, off = (s - 1) * w * 0.22;
      for (let d = 0; d <= L; d += 4) { const o = off + amp * Math.sin(d / 9 + ph); const x = a[0] + dx * d / L + nx * o, y = a[1] + dy * d / L + ny * o; d === 0 ? C.moveTo(x, y) : C.lineTo(x, y); }
      C.stroke();
    }
  }
  C.restore();
}
function bridge(nodes, rs, dead, w, style, reveal = 99, ox = 540, oy = DY, sc = 1) {
  const P = nodes.map(p => [ox + (p[0] - 540) * sc, oy + p[1] * sc]);
  SIM.mem.forEach((m, i) => {
    if (dead && dead.includes(i)) return;
    const k = clamp(reveal - i * 0.035, 0, 1); if (k <= 0) return;
    const a = P[m[0]], b = P[m[1]]; const bb = [lerp(a[0], b[0], ease(k)), lerp(a[1], b[1], ease(k))];
    member(a, bb, rs ? rs[i] : 0, w * sc, style, 1, i);
  });
  return P;
}
function crumbs(list) {
  for (const c of list) {
    C.save(); C.globalAlpha = c[4]; C.translate(c[0], DY + c[1]); C.rotate(c[2]);
    C.strokeStyle = COL.noodle; C.lineWidth = 5; C.lineCap = "round"; C.beginPath(); C.moveTo(-c[3] / 2, 0); C.lineTo(c[3] / 2, 0); C.stroke(); C.restore();
  }
}
function gauge(r, y = 700, label = "แรงในเส้นที่หนักที่สุด") {
  const x = 140, w = 800, h = 34;
  txt(label, 540, y - 38, 36, "#cfe0ff", { w: 700, lw: 6 });
  C.fillStyle = "rgba(0,0,0,0.5)"; C.beginPath(); C.roundRect(x, y, w, h, 17); C.fill();
  const k = clamp(r, 0, 1.15) / 1.15;
  C.fillStyle = stressColor(r); C.beginPath(); C.roundRect(x, y, Math.max(h, w * k), h, 17); C.fill();
  const lim = x + w / 1.15; C.strokeStyle = "#fff"; C.lineWidth = 4; C.setLineDash([8, 6]); C.beginPath(); C.moveTo(lim, y - 8); C.lineTo(lim, y + h + 8); C.stroke(); C.setLineDash([]);
  txt("พิกัด", lim, y + h + 30, 28, "#fff", { w: 700, lw: 5 });
}
// ---------- scenes ----------
function sceneHook(t, end) {
  const k = end ? 0 : t;
  C.save(); const z = 1 + 0.025 * Math.min(k, 5); C.translate(540, DY); C.scale(z, z); C.translate(-540, -DY);
  canal(t, false);
  const sag = 8 + 4 * Math.sin(t * 2.2);
  const nodes = SIM.nodes.map((p, i) => [p[0] + SIM.u_center[i][0] * sag, p[1] + SIM.u_center[i][1] * sag]);
  bridge(nodes, SIM.mem.map(() => 0.25 + 0.1 * Math.sin(t * 2.2)), null, 16, "noodle");
  // packs ลอยรอบสะพาน
  for (let i = 0; i < 9; i++) {   // ลอยอยู่ แล้วพุ่งลงไปเป็นเนื้อสะพาน (1.9-3.3 วิ)
    const x0 = 160 + i * 95, y0 = DY - 260 - 40 * hash(i) + 12 * Math.sin(t * 2 + i);
    const d = end ? 0 : ease((t - 1.9 - i * 0.12) / 0.45);
    if (d >= 1) continue;
    const tx = SIM.nodes[SIM.mem[i * 3 % SIM.mem.length][0]][0], ty = DY + SIM.nodes[SIM.mem[i * 3 % SIM.mem.length][0]][1];
    drawPack(lerp(x0, tx, d), lerp(y0, ty, d), 70 * (1 - 0.6 * d), 0.3 * Math.sin(t * 1.5 + i * 1.3) + d * 4);
  }
  if (!end && t > 1.9 && t < 3.6) { const fl = clamp(1 - Math.abs(t - 2.8) / 0.8, 0, 1); C.save(); C.globalAlpha = 0.35 * fl; bridge(nodes, SIM.mem.map(() => 0.0), null, 30, "noodle"); C.restore(); }
  const px = 520;
  drawPerson(px, DY + nodes[4][1] * 0 + SIM.u_center[4][1] * sag, 0, 1.3);
  txt("?", 560, DY - 150 + 6 * Math.sin(t * 5), 110, "#ffcf3a");
  waterTop(t);
  C.restore();
}
function sceneContest(t, p, a0) {
  const tc = t;
  // โต๊ะทดสอบ + สะพานพาสต้าเส้นตรง (เส้นบาง)
  C.fillStyle = "#3a2a1c"; C.fillRect(60, DY + 140, 960, 30);
  C.fillStyle = "#8d6e63"; C.fillRect(SIM.X0 - 70, DY + 4, 80, 136); C.fillRect(SIM.X1 - 10, DY + 4, 80, 136);
  const kl = ease((tc - p.t_load) / (p.t_num + 1.0 - p.t_load));
  const sag = 26 * kl;
  const nodes = SIM.nodes.map((q, i) => [q[0] + SIM.u_center[i][0] * sag, q[1] + SIM.u_center[i][1] * sag]);
  const reveal = (t - a0) * 2.2 + 0.3;
  const P = bridge(nodes, SIM.mem.map((m, i) => kl * (0.55 + 0.4 * Math.abs(SIM.sign[i]))), null, 7, "pasta", reveal);
  if (tc >= p.t_w) {
    const a = ease((tc - p.t_w) / 0.3); C.save(); C.globalAlpha = a;
    txt("หนัก 982 กรัม", 540, DY - 250, 64, "#ffcf3a"); C.restore();
  }
  if (tc >= p.t_load) {   // ถังน้ำหนักห้อยกลางสะพาน
    const mid = P[4], dy = lerp(-200, 0, ease((tc - p.t_load) / 0.35));
    const bx = mid[0], by = mid[1] + 170 + dy;
    C.strokeStyle = "#cfd8dc"; C.lineWidth = 4; C.beginPath(); C.moveTo(mid[0], mid[1]); C.lineTo(bx, by - 70); C.stroke();
    C.fillStyle = "#546e7a"; C.strokeStyle = "#cfd8dc"; C.beginPath(); C.roundRect(bx - 120, by - 70, 240, 150, 18); C.fill(); C.stroke();
    const kg = 443.58 * ease((tc - p.t_load) / (p.t_num + 0.9 - p.t_load));
    txt(`${kg.toFixed(kg > 440 ? 2 : 0)} กก.`, bx, by + 5, 58, kg > 443 ? "#ff6b5f" : "#fff");
  }
  if (tc >= p.t_num + 0.4) txt("= 452 เท่าของตัวเอง", 540, DY - 160, 54, "#fff", { w: 900 });
}
const SLOW = 0.6, SLOWK = 0.25;       // หลังเส้นขาด 0.6 วิแรก เล่นช้า 4 เท่า (สโลว์โมชัน)
function simTime(local, failT) {
  if (failT === null || local <= failT) return local;
  const x = local - failT;
  return x < SLOW ? failT + x * SLOWK : failT + SLOW * SLOWK + (x - SLOW);
}
function sceneSim(t, p) {
  const sc = SIM.scenes[p.scene], n = sc.frames.length;
  const local = t - p.t0, failT = sc.fail_frame === null ? null : sc.fail_frame / SIM.fps;
  const st = simTime(local, failT);
  const fi = clamp(Math.floor(st * SIM.fps), 0, n - 1), f = sc.frames[fi];
  const failed = failT !== null && local >= failT, since = failed ? local - failT : -1;
  const rmax0 = failed ? 1.3 : f.rmax;
  // ---- กล้อง: ซูมเข้าเส้นที่แดงสุด -> ค้างตอนขาด (สโลว์) -> ถอยออกให้เห็นทั้งสะพานพัง ----
  let wi = 0, wr = -1; f.r.forEach((r, i) => { if (!f.dead.includes(i) && r > wr) { wr = r; wi = i; } });
  if (failed) wi = sc.worst;
  const m0 = SIM.mem[wi], fp = failed ? sc.frames[sc.fail_frame].p : f.p;
  const fx = (fp[m0[0]][0] + fp[m0[1]][0]) / 2, fy = DY + (fp[m0[0]][1] + fp[m0[1]][1]) / 2;
  let zk = clamp((rmax0 - 0.72) / 0.25, 0, 1);
  if (failed) zk = since < SLOW ? 1 : 1 - ease((since - SLOW) / 0.7);
  if (p.hud_end && t > p.hud_end) zk = 0;
  const z = 1 + 0.32 * ease(zk), cx = lerp(540, clamp(fx, 400, 680), ease(zk)), cy = lerp(DY - 40, fy, ease(zk));
  const pz = p.hud_end && t > p.hud_end ? 1 + 0.12 * ease((t - p.hud_end) / 2.0) : 1;
  const sh = failed && since < 0.9 ? 22 * Math.sin(since * 70) * (1 - since / 0.9) : (rmax0 > 0.9 && !failed ? 2.5 * Math.sin(local * 60) : 0);
  C.save(); C.translate(sh, sh * 0.6);
  C.translate(540, DY - 40); C.scale(z * pz, z * pz); C.translate(-cx, -cy);
  canal(t, !!p.big);
  const P = f.p.map(q => [q[0], DY + q[1]]);
  SIM.mem.forEach((m, i) => { if (!f.dead.includes(i)) member(P[m[0]], P[m[1]], f.r[i], p.big ? 22 : 14, "noodle", 1, i); });
  // ประกายตรงจุดที่เส้นขาด
  for (const [bf, bm] of (sc.breaks || [])) {
    const age = st - bf / SIM.fps; if (age < 0 || age > 0.35) continue;
    const q = sc.frames[bf].p, mm = SIM.mem[bm], bx = (q[mm[0]][0] + q[mm[1]][0]) / 2, by = DY + (q[mm[0]][1] + q[mm[1]][1]) / 2;
    C.save(); C.globalAlpha = 1 - age / 0.35; C.strokeStyle = "#fff6c0"; C.lineWidth = 5; C.lineCap = "round";
    for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2 + bm, r1 = 10 + 200 * age, r2 = r1 + 50 * (1 - age / 0.35);
      C.beginPath(); C.moveTo(bx + Math.cos(a) * r1, by + Math.sin(a) * r1); C.lineTo(bx + Math.cos(a) * r2, by + Math.sin(a) * r2); C.stroke(); }
    C.restore();
  }
  crumbs(f.c);
  for (const r of f.rid) {
    const [x, y, ang, kind] = r; const sy = DY + y;
    if (kind === "person") drawPerson(x, sy, ang, 1.15);
    else if (kind.startsWith("car")) { const row = +kind.slice(3); const k = Math.round((x - SIM.X0) / 105);
      drawCar(x + Math.sin(ang) * row * 40, sy - row * 40 * Math.cos(ang), ang, CARCOL[(k + row * 3) % 8], 1.0); }
    else if (kind === "bus") { if (!failed && local > 0 && r[0] < SIM.X1) { C.save(); C.globalAlpha = 0.35; C.strokeStyle = "#fff"; C.lineWidth = 4;
        for (let k = 0; k < 3; k++) { C.beginPath(); C.moveTo(x - 60 - k * 30, sy - 30 - k * 20); C.lineTo(x - 140 - k * 30, sy - 30 - k * 20); C.stroke(); } C.restore(); }
      drawBus(x, sy, ang); }
  }
  waterTop(t);
  // น้ำกระเด็น
  for (const [sf, sx, pw] of (sc.splash || [])) {
    const age = st - sf / SIM.fps; if (age < 0 || age > 1.2) continue;
    const wy = DY + SIM.water;
    C.save(); C.fillStyle = "rgba(210,240,255,0.9)";
    for (let k = 0; k < 16; k++) { const h = hash(sf * 31 + k), vx = (h - 0.5) * 520 * pw, vy = -(380 + 520 * hash(k + sx)) * pw;
      const x = sx + vx * age, y = wy + vy * age + 1300 * age * age; if (y > wy + 10) continue;
      C.globalAlpha = 1 - age / 1.2; C.beginPath(); C.arc(x, y, 7 + 6 * hash(k * 3 + sf), 0, Math.PI * 2); C.fill(); }
    C.globalAlpha = Math.max(0, 0.8 - age); C.strokeStyle = "#e6f6ff"; C.lineWidth = 5;
    C.beginPath(); C.ellipse(sx, wy + 6, 30 + 220 * age * pw, 10 + 30 * age, 0, 0, Math.PI * 2); C.stroke();
    C.restore();
  }
  C.restore();
  // แฟลชขาว + ขอบแดงตอนใกล้พิกัด
  if (failed && since < 0.3) { C.fillStyle = `rgba(255,255,255,${0.75 * (1 - since / 0.3)})`; C.fillRect(0, 0, 1080, 1920); }
  if (!failed && rmax0 > 0.85) { const a = 0.35 * clamp((rmax0 - 0.85) / 0.15, 0, 1) * (0.7 + 0.3 * Math.sin(local * 14));
    const g = C.createRadialGradient(540, 960, 500, 540, 960, 1150); g.addColorStop(0, "rgba(255,0,0,0)"); g.addColorStop(1, `rgba(255,30,20,${a})`); C.fillStyle = g; C.fillRect(0, 0, 1080, 1920); }
  if (failed && since < SLOW) txt("สโลว์", 980, 250, 34, "#fff", { w: 700, lw: 6, align: "right" });
  const rmax = rmax0;
  if (p.hud_end && t > p.hud_end) return;
  gauge(rmax, 575);
  if (p.scene === "people") {
    const nP = f.rid.length; txt(`คนบนสะพาน ${nP} คน  ≈ ${Math.round(nP * 58.786)} กก.`, 540, 690, 52, nP >= 8 ? "#ff6b5f" : "#fff");
  } else if (p.scene === "cars") {
    const shown = Math.min(43, f.rid.length);
    txt(`รถเก๋ง ${shown} คัน ≈ ${shown} ตัน`, 540, 690, 56, "#fff");
    if (fi >= n - 22) txt("ยังไหว ✓", 540, 455, 90, "#7CFF8A");
  } else if (p.scene === "buses") {
    const nb = f.rid.filter(r => r[3] === "bus" && r[0] + 200 > SIM.X0).length;
    txt(`รถเมล์บนสะพาน ${nb} คัน ≈ ${nb * 18} ตัน`, 540, 690, 56, nb >= 3 ? "#ff6b5f" : "#fff");
  }
  if (failed && since < 1.1) {
    C.save(); C.translate(540 + 8 * Math.sin(since * 50), 1200); C.rotate(-0.08); const s = backOut(since / 0.2) * (1 + 0.1 * Math.sin(since * 30)); C.scale(s, s);
    txt("พัง!", 0, 0, 190, "#ff3b2f", { lw: 28 }); C.restore();
  }
}
function sceneGrow(t, a, b) {
  const k = ease((t - a) / 0.9);
  // สะพานเดิม (เล็ก) เป็นเงา + สะพานที่โตขึ้น
  C.save(); C.globalAlpha = 0.55; bridge(SIM.nodes, null, null, 14, "noodle", 99, 200, DY - 230, 0.1); C.restore(); txt("เดิม", 200, DY - 180, 40, "#cfe0ff", { w: 700, lw: 6 });
  const sc = lerp(0.1, 1, k);
  bridge(SIM.nodes, SIM.mem.map(() => 0.2), null, 22 / Math.max(sc, 0.1) * sc, "noodle", 99, 540, DY, sc);
  const s = backOut((t - a) / 0.35); C.save(); C.translate(540, 560); C.scale(s, s); txt("× 10", 0, 0, 200, "#ffcf3a", { lw: 28 }); C.restore();
  txt("ยาว × กว้าง × สูง", 540, 720, 56, "#fff");
}
function isoCube(cx, cy, size, n, fill) {   // ลูกบาศก์ n×n×n แบบ isometric, fill = 0..1 (เติมทีละชั้น)
  const s = size / n, ax = [Math.cos(Math.PI / 6), Math.sin(Math.PI / 6)];
  const pt = (x, y, z) => [cx + (x - y) * ax[0] * s, cy + (x + y) * ax[1] * s - z * s];
  const layers = Math.ceil(fill * n);
  for (let z = 0; z < layers; z++) {
    const top = pt(0, 0, z + 1), r = pt(n, 0, z + 1), b = pt(n, n, z + 1), l = pt(0, n, z + 1);
    // faces
    C.fillStyle = "#e0a91f"; C.beginPath(); C.moveTo(...pt(n, 0, z)); C.lineTo(...pt(n, n, z)); C.lineTo(...b); C.lineTo(...r); C.fill();
    C.fillStyle = "#c98f12"; C.beginPath(); C.moveTo(...pt(0, n, z)); C.lineTo(...pt(n, n, z)); C.lineTo(...b); C.lineTo(...l); C.fill();
    C.fillStyle = "#ffcf3a"; C.beginPath(); C.moveTo(...top); C.lineTo(...r); C.lineTo(...b); C.lineTo(...l); C.fill();
  }
  C.strokeStyle = "rgba(11,29,54,0.55)"; C.lineWidth = 1.5;
  if (layers > 0) for (let i = 0; i <= n; i++) {
    let a = pt(i, 0, layers), b = pt(i, n, layers); C.beginPath(); C.moveTo(...a); C.lineTo(...b); C.stroke();
    a = pt(0, i, layers); b = pt(n, i, layers); C.beginPath(); C.moveTo(...a); C.lineTo(...b); C.stroke();
  }
}
function sceneCube(t, a) {
  const k = ease((t - a - 0.15) / 0.9);
  isoCube(170, 900, 40, 1, 1); txt("เดิม", 170, 980, 44, "#fff");
  isoCube(600, 900, 300, 10, k);
  txt("น้ำหนัก", 540, 370, 70, "#fff"); txt(`× ${Math.round(lerp(1, 1000, k)).toLocaleString("en-US")}`, 540, 480, 130, "#ffcf3a", { lw: 22 });
  txt("ยาว 10 × กว้าง 10 × สูง 10", 540, 1260, 48, "#cfe0ff", { w: 700 });
}
function sceneSection(t, a) {
  const k = ease((t - a - 0.1) / 0.8);
  txt("ความทน (ขึ้นกับความอ้วนของเส้น)", 540, 380, 46, "#cfe0ff", { w: 700 });
  txt(`× ${Math.round(lerp(1, 100, k))}`, 540, 490, 130, "#ff8a1f", { lw: 22 });
  // หน้าตัดเส้นเดียว
  C.fillStyle = "#ffcf3a"; C.beginPath(); C.arc(190, 900, 22, 0, Math.PI * 2); C.fill(); txt("เดิม", 190, 970, 44, "#fff");
  const n = Math.round(k * 100);
  for (let i = 0; i < 100; i++) {
    const gx = i % 10, gy = Math.floor(i / 10); const x = 460 + gx * 48, y = 680 + gy * 48;
    C.fillStyle = i < n ? "#ffcf3a" : "rgba(255,207,58,0.12)"; C.beginPath(); C.arc(x, y, 21, 0, Math.PI * 2); C.fill();
  }
  txt("เส้นอ้วนขึ้น 10 × 10 = 100 เท่า", 676, 1200, 46, "#fff");
}
function sceneBig(t, a, b, p) {
  const tc = t - a;
  canal(t, true);
  const reveal = tc * 14 / 1.8;
  bridge(SIM.nodes, SIM.mem.map(() => 0.15), null, 22, "noodle", reveal);
  // มาม่าร่วงลงมาประกอบ
  for (let i = 0; i < 40; i++) {
    const t0 = (i * 0.045) % 1.8, life = tc - t0; if (life < 0 || life > 0.7) continue;
    const x = 150 + 780 * hash(i + 3), y = lerp(-80, DY - 60 - 120 * hash(i + 9), ease(life / 0.6));
    drawPack(x, y, 54, (hash(i) - 0.5) * 2 + life * 3, 1 - clamp((life - 0.55) / 0.15, 0, 1));
  }
  waterTop(t);
  const cnt = Math.round(lerp(18, 17855, ease(tc / 1.6)));
  txt(`${cnt.toLocaleString("en-US")} ห่อ`, 540, 560, 120, "#ffcf3a", { lw: 20 });
  txt("(เกือบ 2 หมื่น)", 540, 670, 50, "#fff", { w: 700 });
  if (t >= p.t_cap) {
    const s = backOut((t - p.t_cap) / 0.3); C.save(); C.translate(540, 800); C.scale(s, s);
    C.fillStyle = "#1b5e20"; C.strokeStyle = "#7CFF8A"; C.lineWidth = 6; C.beginPath(); C.roundRect(-330, -60, 660, 120, 30); C.fill(); C.stroke();
    txt("รับได้ราว 43 ตัน", 0, 0, 70, "#fff"); C.restore();
  }
}
function sceneMore(t, a) {
  const tc = t - a;
  // กองมาม่าสูงขึ้นเรื่อยๆ
  for (let i = 0; i < 60; i++) {
    const t0 = i * 0.025; if (tc < t0) continue;
    const col = i % 10, row = Math.floor(i / 10);
    const y = 1240 - row * 50 - lerp(300, 0, ease((tc - t0) / 0.25));
    drawPack(130 + col * 92 + (row % 2) * 30, y, 80, (hash(i) - 0.5) * 0.4);
  }
  txt("ตัวเลขในคลิป = สมมติเส้นแข็งเท่าพาสต้า", 540, 400, 40, "#cfe0ff", { w: 700, lw: 6 });
  txt("สะพานจำลอง ≈ 18 ห่อ", 540, 490, 70, "#ffcf3a", { lw: 12 });
  txt("ใหญ่ 10 เท่า ≈ 2 หมื่นห่อ", 540, 580, 70, "#ffcf3a", { lw: 12 });
  const s = 1 + 0.08 * Math.sin(tc * 9);
  C.save(); C.translate(540, 700); C.scale(s, s); txt("ของจริงน่าจะมากกว่านี้?", 0, 0, 70, "#ff6b5f", { lw: 12 }); C.restore();
  // ลูกศรขึ้น
  C.fillStyle = "#ff6b5f"; const ay = 840 - 20 * Math.abs(Math.sin(tc * 4));
  C.beginPath(); C.moveTo(540, ay - 60); C.lineTo(600, ay); C.lineTo(565, ay); C.lineTo(565, ay + 60); C.lineTo(515, ay + 60); C.lineTo(515, ay); C.lineTo(480, ay); C.closePath(); C.fill();
}
function sceneEnd(t, a) {
  sceneHook(t - a + 1.4, false);
  const s = backOut((t - a) / 0.35); C.save(); C.translate(540, 330); C.scale(s, s);
  txt("เพื่อนๆ เดาไว้กี่ห่อ?", 0, 0, 92, "#ffcf3a", { lw: 16 }); C.restore();
  if (t - a > 0.9) {
    const k = ease((t - a - 0.9) / 0.3); C.save(); C.globalAlpha = k;
    C.fillStyle = "#fff"; C.beginPath(); C.roundRect(190, 420, 700, 120, 40); C.fill();
    C.beginPath(); C.moveTo(300, 536); C.lineTo(270, 590); C.lineTo(350, 536); C.fill();
    C.font = "900 58px Kanit"; C.fillStyle = "#0b1d36"; C.textAlign = "center"; C.textBaseline = "middle"; C.fillText("พิมพ์ตัวเลขมาเลย", 540, 480);
    C.restore();
  }
}
const BACKDROP = { contest: 0.62, grow: 0.42, section: 0.7, hook: 0.5, sim: 0.5, big: 0.5, end: 0.5 };
function render(t) {
  let cur = null;
  for (const c of TLD.can) if (t >= c[1] && t < c[2]) cur = c;
  if (!cur) cur = TLD.can[TLD.can.length - 1];
  const [mode, a, b, p] = cur;
  if (BACKDROP[mode] !== undefined) { C.clearRect(0, 0, 1080, 1920); C.fillStyle = `rgba(11,29,54,${BACKDROP[mode]})`; C.fillRect(0, 0, 1080, 1920); } else bg(t);
  if (mode === "hook") sceneHook(t);
  else if (mode === "contest") sceneContest(t, p, a);
  else if (mode === "sim") sceneSim(t, p);
  else if (mode === "grow") sceneGrow(t, a, b);
  else if (mode === "cube") sceneCube(t, a);
  else if (mode === "section") sceneSection(t, a);
  else if (mode === "big") sceneBig(t, a, b, p);
  else if (mode === "more") sceneMore(t, a);
  else if (mode === "end") sceneEnd(t, a);
}
