#!/usr/bin/env node
// ตัวตรวจ motion คลิปยาว 16:9 (docs/formula-long-v2.md หมวด B) — โหลด composition HyperFrames ใน Chromium
// แล้ววัดจาก timeline จริง (ไม่ใช่อ่านโค้ด): easing ทุก tween, ความเร็วกล้องทีละเฟรม, ทรานซิชัน/นาที, เคลื่อนพร้อมกัน
//
//   node tools/motion_lint_long.mjs <project_dir|index.html> [--json out.json]
// exit 0 = PASS ทุกข้อ, 1 = FAIL
//
// V1 easing: อนุญาต sine.* power1.* power2.* power3.inOut none/linear — ห้าม back/elastic/bounce/expo/circ/power4/steps/rough/slow/ฟังก์ชันเอง
// V2 ทุก element ที่มีภาพและมี tween (รวม .cam), ห้ามหมุนภาพ: เฉลี่ยต่อช็อต ≤8% ต่อ 10 วิ, ยอดทันที (เกลี่ย 0.3 วิ) ≤12.6% ต่อ 10 วิ (= sine.inOut ที่ 8%)
// V3 ทรานซิชัน: [data-transition] ที่ไม่ใช่ cut/dissolve ต้องอยู่ที่ data-chapter (บทละ 1) รวม ≤ จำนวนบท + 1/นาที; dissolve ≤0.8 วิ
// V4 เคลื่อนพร้อมกัน ≤2 กลุ่ม (กล้อง+ทรานซิชัน = 1 กลุ่ม "เฟรม", กราฟิกแต่ละ group = 1)
// V6 ข้อความ (มีตัวหนังสือ ไม่มีภาพ) เลื่อน >40 px = FAIL · V7 เจอ data-composition-src = FAIL (ไม่ได้ตรวจ)
// V5 มีช็อตนิ่ง (ไม่มีกล้อง) ≥1 ใน 6 ช็อต — WARN ถ้าทุกช็อตเคลื่อน (ไม่ FAIL)
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require("playwright")); } catch { ({ chromium } = require(path.join(process.env.NODE_PATH || "/opt/node22/lib/node_modules", "playwright"))); }

const arg = process.argv[2];
const file = fs.statSync(arg).isDirectory() ? path.join(arg, "index.html") : arg;
const FPS = 30;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
const errs = [];
page.on("pageerror", (e) => errs.push(String(e)));
await page.goto("file://" + path.resolve(file));
await page.waitForFunction(() => window.__timelines && Object.keys(window.__timelines).length > 0, null, { timeout: 30000 });

const data = await page.evaluate(({ FPS }) => {
  const root = document.querySelector("[data-composition-id]");
  const tl = window.__timelines[root.dataset.compositionId];
  const dur = parseFloat(root.dataset.duration);
  const abs = (t) => { let s = t.startTime(); let p = t.parent; while (p && p !== tl) { s = p.startTime() + s / p.timeScale(); p = p.parent; } return s; };
  const name = (e) => (typeof e === "function" ? (e.name && e.name !== "ease" ? "fn:" + e.name : "fn:custom") : String(e ?? "power1.out(default)"));
  const tid = (x) => (x && x.id ? "#" + x.id : x && x.nodeType ? x.className || x.tagName : "obj");
  const tweens = tl.getChildren(true, true, false).map((t) => ({
    start: +abs(t).toFixed(3), dur: +t.duration().toFixed(3), ease: name(t.vars.ease),
    targets: t.targets().map(tid), role: t.vars.data?.role || null, group: t.vars.data?.group || t.targets().map(tid).join(","),
    props: Object.keys(t.vars).filter((k) => !["ease", "duration", "data", "onUpdate", "startAt", "immediateRender", "overwrite", "delay"].includes(k)),
  }));
  const shots = [...document.querySelectorAll("[data-transition]")].map((e) => ({ id: e.id, start: parseFloat(e.dataset.start), dur: parseFloat(e.dataset.duration),
    transition: e.dataset.transition, chapter: e.dataset.chapter || null }));
  // วัด transform ของ "ทุก element ที่มี tween" + ทุก .cam (ห้องตรวจ Y1: ซูม <img> ข้างในตรงๆ ต้องโดนวัด)
  const els = new Set([...document.querySelectorAll(".cam")]);
  tl.getChildren(true, true, false).forEach((t) => t.targets().forEach((x) => { if (x && x.nodeType === 1) els.add(x); }));
  const kindOf = (el) => (el.matches("img,video,canvas") || el.querySelector("img,video,canvas") ? "image" : el.textContent.trim() ? "text" : "shape");
  const label = (el) => (el.id ? "#" + el.id : (el.parentElement && el.parentElement.id ? "#" + el.parentElement.id + " > " : "") + el.tagName.toLowerCase());
  const list = [...els].map((el, i) => ({ el, name: label(el) + (els.size > 0 ? "" : ""), kind: kindOf(el) }));
  const samples = {};
  list.forEach((o, i) => { if (samples[o.name]) o.name += "#" + i; samples[o.name] = { kind: o.kind, s: [] }; });
  for (let f = 0; f <= Math.round(dur * FPS); f++) {
    tl.seek(f / FPS, false);
    for (const o of list) {
      samples[o.name].s.push([+gsap.getProperty(o.el, "scale"), +gsap.getProperty(o.el, "x"), +gsap.getProperty(o.el, "y"), +gsap.getProperty(o.el, "rotation")]);
    }
  }
  const subcomps = [...document.querySelectorAll("[data-composition-src]")].map((e) => e.getAttribute("data-composition-src"));
  return { dur, tweens, shots, samples, subcomps };
}, { FPS });
await browser.close();

const res = [];
const put = (code, ok, rule, got, warnOnly = false) => res.push({ code, result: ok ? "PASS" : warnOnly ? "WARN" : "FAIL", rule, got });
// V1
const OK = /^(none|linear|sine\.(in|out|inOut)|power[12]\.(in|out|inOut)|power3\.inOut|power1\.out\(default\))$/;
const bad = data.tweens.filter((t) => !OK.test(t.ease));
const byEase = {};
data.tweens.forEach((t) => (byEase[t.ease] = (byEase[t.ease] || 0) + 1));
put("V1", bad.length === 0, "easing สารคดี: sine/power1-2/power3.inOut เท่านั้น", { นับตาม_ease: byEase, ผิด: bad.slice(0, 8).map((t) => `${t.start}s ${t.targets} ${t.ease}`) });
// V2
const camRep = [];
let worstPeak = 0, worstAvg = 0;
const rotated = [], slid = [];
for (const [c, o] of Object.entries(data.samples)) {
  const s = o.s;
  if (o.kind === "text") {  // ข้อความ: ห้ามสไลด์เข้า/ลอย (B6) — เลื่อนเกิน 40 px จากตำแหน่งต้นหรือท้าย = FAIL
    const d = Math.min(Math.max(...s.map((v) => Math.hypot(v[1] - s[0][1], v[2] - s[0][2]))),
                       Math.max(...s.map((v) => Math.hypot(v[1] - s[s.length - 1][1], v[2] - s[s.length - 1][2]))));
    if (d > 40) slid.push(`${c}: ${Math.round(d)} px`);
    continue;
  }
  if (o.kind !== "image") continue;
  const rmax = Math.max(...s.map((v) => Math.abs(v[3])));
  if (rmax > 0.01) rotated.push(`${c}: ${rmax.toFixed(2)}°`);
  const rate = [];
  for (let i = 1; i < s.length; i++) {
    const ds = Math.abs(s[i][0] - s[i - 1][0]) / ((s[i][0] + s[i - 1][0]) / 2);
    const dp = Math.hypot(s[i][1] - s[i - 1][1], s[i][2] - s[i - 1][2]) / 1920;
    rate.push(Math.max(ds, dp) * FPS * 10); // สัดส่วนต่อ 10 วิ
  }
  const moving = rate.filter((r) => r > 1e-4);
  if (!moving.length) continue;
  const k = Math.round(0.3 * FPS);
  const sm = rate.map((_, i) => { const a = rate.slice(Math.max(0, i - k), i + 1); return a.reduce((x, y) => x + y, 0) / a.length; });
  const peak = Math.max(0, ...sm);
  const sc = s.map((v) => v[0]);
  const span = Math.max(...sc) / Math.min(...sc) - 1;
  const mvT = moving.length / FPS;
  const panSpan = Math.hypot(Math.max(...s.map((v) => v[1])) - Math.min(...s.map((v) => v[1])), Math.max(...s.map((v) => v[2])) - Math.min(...s.map((v) => v[2]))) / 1920;
  const avg2 = Math.max(span, panSpan) / mvT * 10;
  worstPeak = Math.max(worstPeak, peak);
  worstAvg = Math.max(worstAvg, avg2);
  camRep.push({ ภาพ: c, เคลื่อน_วิ: +mvT.toFixed(2), เฉลี่ย_ต่อ10วิ: +(avg2 * 100).toFixed(1) + "%", ยอด_ต่อ10วิ: +(peak * 100).toFixed(1) + "%" });
}
put("V2", worstAvg <= 0.08 + 1e-3 && worstPeak <= 0.126 && rotated.length === 0,
  "ทุกภาพที่มี tween (ไม่ใช่แค่ .cam): เฉลี่ย ≤8%/10 วิ · ยอดทันที ≤12.6%/10 วิ · ห้ามหมุนภาพ", { ภาพ: camRep, หมุน: rotated });
put("V6", slid.length === 0, "ข้อความห้ามสไลด์/ลอยเกิน 40 px (เข้าด้วย opacity/เบลอ)", { เลื่อน: slid });
// V3
const fancy = data.shots.filter((s) => !["cut", "dissolve"].includes(s.transition));
const offChapter = fancy.filter((s) => !s.chapter);
const perMin = fancy.length / (data.dur / 60);
const chapters = new Set(data.shots.filter((s) => s.chapter).map((s) => s.chapter)).size;
const budget = chapters + Math.floor(data.dur / 60); // ลูกเล่นได้ที่จุดเปลี่ยนบทละ 1 + อีก ≤1/นาที
const longDis = data.tweens.filter((t) => t.role === "transition" && t.dur > 0.8);
put("V3", offChapter.length === 0 && fancy.length <= budget && longDis.length === 0,
  "ทรานซิชันลูกเล่นเฉพาะจุดเปลี่ยนบท (บทละ 1, รวม ≤ จำนวนบท + 1/นาที) · นอกนั้น cut/dissolve ≤0.8 วิ",
  { ทั้งหมด: Object.fromEntries(Object.entries(data.shots.reduce((a, s) => ((a[s.transition] = (a[s.transition] || 0) + 1), a), {}))),
    ลูกเล่นต่อนาที: +perMin.toFixed(2), ลูกเล่น: fancy.length, งบ: budget, dissolveยาวเกิน: longDis.length, นอกจุดเปลี่ยนบท: offChapter.map((s) => `${s.id}:${s.transition}`) });
// V4
let worst = { n: 0, t: 0, g: [] };
const over = [];
for (let f = 0; f <= Math.round(data.dur * FPS); f++) {
  const t = f / FPS;
  const g = new Set();
  for (const tw of data.tweens) {
    if (tw.dur <= 0 || t < tw.start || t >= tw.start + tw.dur) continue;
    g.add(tw.role === "camera" || tw.role === "transition" ? "เฟรม" : tw.group);
  }
  if (g.size > worst.n) worst = { n: g.size, t: +t.toFixed(2), g: [...g] };
  if (g.size > 2) over.push(+t.toFixed(2));
}
put("V4", worst.n <= 2, "เคลื่อนพร้อมกัน ≤2 กลุ่ม (กล้อง/ทรานซิชัน = 1)", { สูงสุด: worst, เฟรมที่เกิน: over.length, ตัวอย่าง: over.filter((_, i) => i % 15 === 0).slice(0, 8) });
// V5
const camShots = new Set(data.tweens.filter((t) => t.role === "camera").flatMap((t) => t.targets));
const still = data.shots.filter((s) => !camShots.has("#" + s.id + "cam"));
put("V5", still.length >= Math.ceil(data.shots.length / 6), "มีช็อตนิ่ง ≥1 ใน 6 (ไม่ใช่ทุกช็อตต้องเคลื่อน)", { ช็อตนิ่ง: still.map((s) => s.id), ทั้งหมด: data.shots.length }, true);
if (errs.length) put("V0", false, "หน้าไม่มี error", errs.slice(0, 5));
// ห้องตรวจ Y2: ตัวตรวจไม่โหลด sub-composition → เจอ = FAIL (ใช้ doc-kit ใน index.html แทน)
put("V7", data.subcomps.length === 0, "ไม่มี data-composition-src ที่ตัวตรวจมองไม่เห็น", { พบ: data.subcomps });

for (const r of res) console.log(`${r.code} ${r.result.padEnd(4)} ${r.rule}\n     ${JSON.stringify(r.got)}`);
const fail = res.some((r) => r.result === "FAIL");
console.log("ผล:", fail ? "ไม่ผ่าน" : "ผ่าน");
const ji = process.argv.indexOf("--json");
if (ji > 0) fs.writeFileSync(process.argv[ji + 1], JSON.stringify({ file, results: res, tweens: data.tweens.length }, null, 1));
process.exit(fail ? 1 : 0);
