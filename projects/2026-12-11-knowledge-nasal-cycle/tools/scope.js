// กราฟลม 2 ช่อง (ซ้าย/ขวา) แบบจอออสซิลโลสโคป — ดัดแปลงแนวคิดจาก registry block "oscilloscope-trace"
// (ลำแสงกวาดซ้ายไปขวา หางเรืองแสงจางลงตามเวลา) ให้เป็นแนวตั้ง 2 ช่อง; ทุกอย่างคำนวณจากเวลาใน timeline (deterministic)
const COL = { l: "#5dffb0", r: "#ff8a65", s: "#e8f4ff", grid: "rgba(93,255,176,0.10)", grid2: "rgba(93,255,176,0.22)" };
function envL(h, amp) { return 0.5 + amp * Math.sin(2 * Math.PI * h / 3.2 + 0.4); }
function envR(h, amp) { return 1 - envL(h, amp); }
function grid(ctx) {
  ctx.clearRect(0, 0, 1000, 1000);
  ctx.lineWidth = 2;
  for (let i = 0; i <= 10; i++) {
    ctx.strokeStyle = i === 5 ? COL.grid2 : COL.grid;
    ctx.beginPath(); ctx.moveTo(i * 100, 0); ctx.lineTo(i * 100, 1000); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, i * 100); ctx.lineTo(1000, i * 100); ctx.stroke();
  }
}
function glowLine(ctx, pts, color, width, headAlpha) {
  if (pts.length < 2) return;
  ctx.save();
  ctx.lineJoin = "round"; ctx.lineCap = "round";
  ctx.strokeStyle = color; ctx.shadowColor = color; ctx.shadowBlur = 24; ctx.lineWidth = width;
  // phosphor persistence: older part dimmer
  const n = pts.length, seg = 24;
  for (let k = 0; k < n - 1; k += seg) {
    const age = (n - k) / n;
    ctx.globalAlpha = Math.max(0.28, Math.exp(-age * 1.4));
    ctx.beginPath(); ctx.moveTo(pts[k][0], pts[k][1]);
    for (let j = k + 1; j <= Math.min(n - 1, k + seg); j++) ctx.lineTo(pts[j][0], pts[j][1]);
    ctx.stroke();
  }
  const h = pts[n - 1];
  ctx.globalAlpha = headAlpha; ctx.fillStyle = "#ffffff"; ctx.shadowBlur = 40;
  ctx.beginPath(); ctx.arc(h[0], h[1], width * 1.6, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
}
function drawScope(cv, mode, p, t) {
  const ctx = cv.getContext("2d"); grid(ctx);
  const X = Math.max(2, Math.floor(1000 * p));
  if (mode === "intro" || mode === "blank" || mode === "cycle") {
    // breathing waves per nostril; amplitude = how open that side is
    const rows = [["l", 280], ["r", 720]];
    for (const [side, y0] of rows) {
      const pts = [];
      for (let x = 0; x <= X; x += 3) {
        let a;
        if (mode === "intro") a = side === "l" ? 0.95 : 0.25;
        else if (mode === "blank") a = 0.6;
        else { const h = x / 1000 * 6; a = side === "l" ? envL(h, 0.42) : envR(h, 0.42); }
        const breath = Math.sin(2 * Math.PI * (x / 1000) * (mode === "cycle" ? 22 : 4.5) + t * 0.0);
        pts.push([x, y0 - breath * a * 170]);
      }
      glowLine(ctx, pts, COL[side], 7, 1);
    }
    ctx.save(); ctx.font = "700 44px 'Noto Sans Thai'"; ctx.globalAlpha = 0.9;
    ctx.fillStyle = COL.l; ctx.fillText("ซ้าย", 24, 70); ctx.fillStyle = COL.r; ctx.fillText("ขวา", 24, 510); ctx.restore();
  } else {
    // envelope view: how open each side is over hours (+ total, + cold)
    const amp = mode === "cold" ? 0.48 : 0.36;
    const y = v => 880 - v * 700;
    const L = [], R = [], Sx = [], Ln = [], Rn = [];
    for (let x = 0; x <= X; x += 3) {
      const h = x / 1000 * 8;
      L.push([x, y(envL(h, amp))]); R.push([x, y(envR(h, amp))]); Sx.push([x, y(0.5 * (envL(h, amp) + envR(h, amp)) + 0.32)]);
      Ln.push([x, y(envL(h, 0.30))]); Rn.push([x, y(envR(h, 0.30))]);
    }
    if (mode === "cold") {
      ctx.save(); ctx.setLineDash([14, 16]); ctx.globalAlpha = 0.35; ctx.lineWidth = 4;
      for (const [pts, c] of [[Ln, COL.l], [Rn, COL.r]]) { ctx.strokeStyle = c; ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.stroke(); }
      ctx.restore();
    }
    glowLine(ctx, L, COL.l, 8, 1); glowLine(ctx, R, COL.r, 8, 1);
    if (mode === "sum") glowLine(ctx, Sx, COL.s, 8, 1);
    ctx.save(); ctx.font = "700 40px 'Noto Sans Thai'"; ctx.fillStyle = "rgba(232,244,255,0.75)";
    ctx.fillText("โล่ง", 20, 140); ctx.fillText("ตัน", 20, 960); ctx.restore();
    if (mode === "cold" && p > 0.55) {
      ctx.save(); ctx.font = "800 46px 'Noto Sans Thai'"; ctx.fillStyle = "#ffffff"; ctx.globalAlpha = Math.min(1, (p - 0.55) * 6);
      ctx.fillText("เส้นประ = ปกติ", 560, 140); ctx.restore();
    }
  }
}
function scope(sid, mode, st, d) {
  const cv = document.getElementById(sid + "-cv"), xl = document.getElementById(sid + "-x");
  const o = { p: 0 };
  const sweep = (mode === "intro" || mode === "blank") ? Math.min(d, 2.2) : Math.max(1.0, d - 0.25);
  tl.fromTo(o, { p: 0.0 }, { p: 1, duration: sweep, ease: "none", onUpdate: () => {
    drawScope(cv, mode, o.p, 0);
    if (xl) {
      if (mode === "cycle") xl.textContent = "เวลาผ่านไป " + (o.p * 6).toFixed(1) + " ชม.";
      else if (mode === "sum" || mode === "cold") xl.textContent = "เวลาผ่านไป " + (o.p * 8).toFixed(1) + " ชม.";
      else xl.textContent = mode === "intro" ? "ลมเข้า 2 รูจมูกไม่เท่ากัน" : "";
    }
  } }, st);
  tl.fromTo("#" + sid + " .sc-cv", { scale: 0.96 }, { scale: 1.0, duration: d, ease: "none" }, st);
}
function nose(sid, mode, st, d) {
  const q = s => "#" + sid + s;
  tl.fromTo(q(" .air path"), { strokeDashoffset: 0 }, { strokeDashoffset: -60 * d * 4, duration: d, ease: "none" }, st);
  tl.fromTo(q(" .nsvg"), { x: -12 }, { x: 12, duration: d, ease: "none" }, st);
  const tag = document.getElementById(sid + "-tag");
  if (mode === "swell") {
    tl.set(q("-tag"), { textContent: "" }, st);
    tl.to(q("-tL ellipse"), { scaleX: 1.9, scaleY: 1.25, transformOrigin: "0% 50%", duration: 0.6, ease: "power2.out" }, T_SWELL);
    tl.to(q("-tL"), { fill: "#ff4d6d" }, T_SWELL);
    tl.to(q("-aL"), { opacity: 0.12, duration: 0.4 }, T_HARD);
    tl.set(q("-tag"), { textContent: "ข้างที่พอง → ลมผ่านยาก" }, T_HARD);
    tl.fromTo(q("-tag"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, T_HARD);
  } else if (mode === "alt") {
    const h = d / 2;
    tl.set(q("-tag"), { textContent: "ยังเป็นข้อสันนิษฐาน" }, st);
    tl.fromTo(q("-tag"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, st + 0.2);
    tl.fromTo(q("-tL ellipse"), { scaleX: 1.0, scaleY: 1, transformOrigin: "0% 50%" }, { scaleX: 1.8, scaleY: 1.2, duration: 0.6, ease: "power2.out" }, st + 0.3);
    tl.fromTo(q("-aL"), { opacity: 1 }, { opacity: 0.15, duration: 0.5 }, st + 0.4);
    tl.to(q("-tL ellipse"), { scaleX: 1.0, scaleY: 1, duration: 0.7, ease: "power2.inOut" }, st + h);
    tl.to(q("-aL"), { opacity: 1, duration: 0.5 }, st + h);
    tl.fromTo(q("-tR ellipse"), { scaleX: 1.0, scaleY: 1, transformOrigin: "100% 50%" }, { scaleX: 1.8, scaleY: 1.2, duration: 0.7, ease: "power2.inOut" }, st + h);
    tl.fromTo(q("-aR"), { opacity: 1 }, { opacity: 0.15, duration: 0.5 }, st + h + 0.1);
  }
}
