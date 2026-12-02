/* doc-kit v2 — motion สารคดีคลิปยาว 16:9 (docs/formula-long-v2.md หมวด B)
 * ทุกฟังก์ชันเขียนลง GSAP timeline ที่ paused (HyperFrames seek ได้ทุกเฟรม) และ "ล้มทันที" ถ้าผิดกติกา
 *   - easing: sine.inOut / power2.inOut (กล้อง/กราฟ) · power2.out (เข้า) · power2.in (ออก) — ห้าม back/elastic/bounce/expo/circ/power4/steps
 *   - กล้อง (Ken Burns): ≤ 8% ต่อ 10 วิ (scale และ pan) · ช็อตนิ่งได้ (ไม่ต้องเรียก kenBurns)
 *   - ทรานซิชัน: cut / dissolve ≤0.8 วิ · dip (ดำ) เฉพาะเปลี่ยนบท — ใส่ data-transition บน .shot ให้ตัวตรวจนับ
 *   - ทุก tween ใส่ data-group ผ่าน `group` เพื่อให้ตัวตรวจนับ "เคลื่อนพร้อมกัน ≤2"
 */
(function () {
  const OK_EASE = /^(none|linear|sine\.(in|out|inOut)|power[12]\.(in|out|inOut)|power3\.inOut)$/;
  const CAM_MAX = 0.08; // สัดส่วนต่อ 10 วิ
  const W = 1920;

  function ease(e) {
    if (!OK_EASE.test(e)) throw new Error("doc-kit: ease ต้องห้าม/ไม่อยู่ในรายการ: " + e);
    return e;
  }

  const DK = {
    EASE: { camera: "sine.inOut", graph: "power2.inOut", enter: "power2.out", exit: "power2.in", fade: "sine.inOut" },

    /** Ken Burns ช้านุ่ม: scale from→to และเลื่อน x/y (px) ตลอด dur วิ บน wrapper ภายในช็อต */
    kenBurns(tl, sel, t, dur, o = {}) {
      const from = o.from ?? 1.0, to = o.to ?? 1.04, x = o.x ?? 0, y = o.y ?? 0;
      const rs = Math.abs(to - from) / dur * 10, rp = Math.hypot(x, y) / W / dur * 10;
      if (rs > CAM_MAX + 1e-9 || rp > CAM_MAX + 1e-9)
        throw new Error(`doc-kit kenBurns ${sel}: เร็วเกิน (${(rs * 100).toFixed(1)}%/${(rp * 100).toFixed(1)}% ต่อ 10 วิ > 8%)`);
      tl.fromTo(sel, { scale: from, x: 0, y: 0 }, { scale: to, x, y, duration: dur, ease: ease(o.ease || DK.EASE.camera),
        data: { role: "camera", group: "camera" } }, t);
    },

    /** ข้อความ/กราฟิกออก (ก่อน dissolve ให้ข้อความช็อตเก่าออกก่อน ไม่ซ้อนกับของช็อตใหม่) */
    out(tl, sel, t, d = 0.3, g = "out") {
      tl.to(sel, { opacity: 0, duration: d, ease: ease("power2.in"), data: { group: g } }, t);
    },

    /** cross-dissolve สั้น: ช็อตใหม่ (inSel) ทับช็อตเก่า d วิ — ข้อความบนช็อตเก่าต้องออกก่อน (DK.out) */
    dissolve(tl, inSel, t, d = 0.6) {
      if (d > 0.8) throw new Error("doc-kit dissolve: ยาวเกิน 0.8 วิ");
      tl.fromTo(inSel, { opacity: 0 }, { opacity: 1, duration: d, ease: ease(DK.EASE.fade), data: { role: "transition", group: "transition" } }, t);
    },

    /** dip ผ่านดำ: เฉพาะจุดเปลี่ยนบท (ลูกเล่นเดียวที่อนุญาต) */
    dip(tl, blackSel, t, d = 0.5, hold = 0.2) {
      tl.fromTo(blackSel, { opacity: 0 }, { opacity: 1, duration: d, ease: ease("power2.in"), data: { role: "transition", group: "transition" } }, t)
        .to(blackSel, { opacity: 0, duration: d, ease: ease("power2.out"), data: { role: "transition", group: "transition" } }, t + d + hold);
    },

    /** ป้ายล่าง (โครงจาก registry lt-kicker-name: kicker / ชื่อ / เส้นฐาน) — easing สารคดี ไม่มี back.out */
    lowerThird(tl, root, t, hold, g = "lt") {
      const q = (s) => root + " " + s;
      tl.fromTo(q(".lt-kicker"), { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: ease("power2.inOut"), data: { group: g } }, t)
        .fromTo(q(".lt-name"), { opacity: 0, filter: "blur(6px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.45, ease: ease("power2.out"), data: { group: g } }, t + 0.25)
        .fromTo(q(".lt-base"), { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: ease("power2.inOut"), data: { group: g } }, t + 0.3)
        .to(root, { opacity: 0, duration: 0.3, ease: ease("power2.in"), data: { group: g } }, t + hold);
    },

    /** ตัวเลขวิ่ง (แนวคิดจาก registry count-up) — นับแบบ power2.inOut แล้วนิ่ง */
    countUp(tl, sel, t, d, from, to, fmt = (v) => Math.round(v).toLocaleString("th-TH"), g = "num", box = null) {
      // box = กล่องที่มีตัวเลข+หน่วย+คำอธิบาย → ขึ้นพร้อมกัน (หน่วยไม่ขึ้นก่อนตัวเลข: ห้องตรวจ Z3)
      const o = { v: from };
      const el = () => document.querySelector(sel);
      tl.fromTo(box || sel, { opacity: 0 }, { opacity: 1, duration: 0.35, ease: ease("power2.out"), data: { group: g } }, t - 0.35);
      tl.fromTo(o, { v: from }, { v: to, duration: d, ease: ease("power2.inOut"), data: { group: g, target: sel },
        onUpdate: () => { const e = el(); if (e) e.textContent = fmt(o.v); } }, t);
    },

    /** เส้นเวลาแบบสารคดี: เส้นวาดตัวเอง แล้วจุดปีขึ้นทีละจุด ตัวชี้เลื่อนไปจุดสุดท้าย */
    timeline(tl, root, t, o = {}) {
      const ticks = document.querySelectorAll(root + " .tick");
      const d = o.draw || 1.6, gap = o.gap || 0.9;
      tl.fromTo(root + " .tl-line", { scaleX: 0 }, { scaleX: 1, duration: d, ease: ease("power2.inOut"), data: { group: "graph" } }, t);
      ticks.forEach((el, i) => {
        tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: ease("power2.out"), data: { group: "graph" } }, t + 0.3 + i * gap);
      });
      if (o.marker) {
        const xs = Array.from(ticks).map((el) => parseFloat(el.style.left));
        tl.fromTo(root + " .tl-marker", { x: xs[0] }, { x: xs[xs.length - 1], duration: 0.3 + (ticks.length - 1) * gap, ease: ease("sine.inOut"),
          data: { group: "graph" } }, t + 0.3);
      }
    },

    /** คำพูดอ้างอิง: บรรทัดขึ้นทีละบรรทัด (opacity+เบลอเล็กน้อย ไม่เลื่อน) แล้วแหล่งที่มา */
    quote(tl, root, t, hold, g = "quote") {
      const lines = document.querySelectorAll(root + " .q-line");
      lines.forEach((el, i) => tl.fromTo(el, { opacity: 0, filter: "blur(4px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.6,
        ease: ease("power2.out"), data: { group: g } }, t + i * 0.45));
      tl.fromTo(root + " .q-src", { opacity: 0 }, { opacity: 1, duration: 0.5, ease: ease("power2.out"), data: { group: g } }, t + lines.length * 0.45 + 0.2);
      tl.to(root, { opacity: 0, duration: 0.35, ease: ease("power2.in"), data: { group: g } }, t + hold);
    },

    /** ชื่อบท: เข้าแล้วนิ่ง (ไม่ลอย/ไม่ขยับหลังลง) */
    chapter(tl, root, t, hold) {
      tl.fromTo(root + " .ch-k", { opacity: 0 }, { opacity: 1, duration: 0.4, ease: ease("power2.out"), data: { group: "title" } }, t)
        .fromTo(root + " .ch-t", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.5, ease: ease("power2.out"), data: { group: "title" } }, t + 0.2)
        .to(root, { opacity: 0, duration: 0.3, ease: ease("power2.in"), data: { group: "title" } }, t + hold);
    },
  };
  window.DK = DK;
})();
