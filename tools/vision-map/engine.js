/* Vision Map engine — satellite globe + data overlay, rendered as a pure function of time.
 * WebGL: NASA Blue Marble (day) + Black Marble-style night lights on a sphere, real perspective camera.
 * Canvas 2D overlay: borders, highlight outline, arcs (routes), pins, stat cards with count-up, subtitles.
 * Data: window.VM_DATA (made by tools/vision-map/build.py from the episode's map.json). All times in seconds.
 * Public API: VisionMap.init(opts) -> Promise<engine>; engine.render(t)
 */
(function () {
  "use strict";
  const D2R = Math.PI / 180;
  const W = 1080, H = 1920;

  // ---------- math ----------
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const lerp = (a, b, u) => a + (b - a) * u;
  const sstep = (a, b, x) => { const u = clamp((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u); };
  const easeOutCubic = (u) => 1 - Math.pow(1 - clamp(u, 0, 1), 3);
  const easeOutBack = (u) => { u = clamp(u, 0, 1); const c = 1.70158; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };
  const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const mul = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const norm = (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
  function v3(lat, lon) {
    const la = lat * D2R, lo = lon * D2R;
    return [Math.cos(la) * Math.cos(lo), Math.sin(la), Math.cos(la) * Math.sin(lo)];
  }
  function slerp(a, b, u) {
    const d = clamp(dot(a, b), -1, 1), om = Math.acos(d);
    if (om < 1e-6) return a;
    const s = Math.sin(om);
    return add(mul(a, Math.sin((1 - u) * om) / s), mul(b, Math.sin(u * om) / s));
  }

  // monotone cubic (Fritsch–Carlson): smooth, no overshoot, holds where keys are equal
  function monotone(xs, ys) {
    const n = xs.length;
    if (n === 1) return () => ys[0];
    const d = [], m = new Array(n);
    for (let i = 0; i < n - 1; i++) d.push((ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]));
    m[0] = 0; m[n - 1] = 0; // ease in/out at the ends
    for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : (d[i - 1] + d[i]) / 2;
    for (let i = 0; i < n - 1; i++) {
      if (d[i] === 0) { m[i] = 0; m[i + 1] = 0; continue; }
      const a = m[i] / d[i], b = m[i + 1] / d[i], s = a * a + b * b;
      if (s > 9) { const k = 3 / Math.sqrt(s); m[i] = k * a * d[i]; m[i + 1] = k * b * d[i]; }
    }
    return (x) => {
      if (x <= xs[0]) return ys[0];
      if (x >= xs[n - 1]) return ys[n - 1];
      let i = 0; while (x > xs[i + 1]) i++;
      const h = xs[i + 1] - xs[i], u = (x - xs[i]) / h;
      const h00 = 2 * u ** 3 - 3 * u ** 2 + 1, h10 = u ** 3 - 2 * u ** 2 + u, h01 = -2 * u ** 3 + 3 * u ** 2, h11 = u ** 3 - u ** 2;
      return h00 * ys[i] + h10 * h * m[i] + h01 * ys[i + 1] + h11 * h * m[i + 1];
    };
  }

  // envelope: 0 before tin, ramps in over din, holds, ramps out over dout ending at tout
  function env(t, tin, tout, din, dout) {
    if (tin == null) return 0;
    din = din == null ? 0.4 : din; dout = dout == null ? 0.35 : dout;
    const a = sstep(tin, tin + din, t);
    const b = tout == null ? 1 : 1 - sstep(tout - dout, tout, t);
    return Math.min(a, b);
  }

  // ---------- camera ----------
  function makeCamera(keys) {
    keys = keys.slice().sort((a, b) => a.t - b.t);
    // unwrap longitude so the camera takes the short way
    let prev = keys[0].lon;
    const lons = keys.map((k) => { let l = k.lon; while (l - prev > 180) l -= 360; while (l - prev < -180) l += 360; prev = l; return l; });
    const ts = keys.map((k) => k.t);
    const f = {
      lat: monotone(ts, keys.map((k) => k.lat)),
      lon: monotone(ts, lons),
      lalt: monotone(ts, keys.map((k) => Math.log(k.alt))),
      tilt: monotone(ts, keys.map((k) => k.tilt || 0)),
      head: monotone(ts, keys.map((k) => k.heading || 0)),
      dx: monotone(ts, keys.map((k) => k.dx || 0)),
      dy: monotone(ts, keys.map((k) => k.dy || 0)),
    };
    return (t) => ({ lat: f.lat(t), lon: f.lon(t), alt: Math.exp(f.lalt(t)), tilt: f.tilt(t), heading: f.head(t), dx: f.dx(t), dy: f.dy(t) });
  }

  function cameraBasis(c, vfov) {
    const P = v3(c.lat, c.lon), la = c.lat * D2R, lo = c.lon * D2R;
    const east = [-Math.sin(lo), 0, Math.cos(lo)];
    const north = [-Math.sin(la) * Math.cos(lo), Math.cos(la), -Math.sin(la) * Math.sin(lo)];
    const h = c.heading * D2R, tl = c.tilt * D2R;
    const fwdG = add(mul(north, Math.cos(h)), mul(east, Math.sin(h)));
    const right = add(mul(east, Math.cos(h)), mul(north, -Math.sin(h)));
    const C = add(P, mul(add(mul(P, Math.cos(tl)), mul(fwdG, -Math.sin(tl))), c.alt));
    const f = norm(sub(P, C));
    const u = norm(add(mul(fwdG, Math.cos(tl)), mul(P, Math.sin(tl))));
    const tanY = Math.tan((vfov * D2R) / 2), tanX = tanY * (W / H);
    // screen offset (dx, dy in px) shifts the look-at point off-centre (pins can sit above captions)
    return { C, f, r: right, u, tanX, tanY, fpx: H / 2 / tanY, ox: c.dx || 0, oy: c.dy || 0 };
  }

  function project(B, X) {
    const d = sub(X, B.C), z = dot(d, B.f);
    if (z <= 1e-4) return null;
    return { x: W / 2 + B.ox + (dot(d, B.r) / z) * B.fpx, y: H / 2 + B.oy - (dot(d, B.u) / z) * B.fpx, z };
  }
  // point on the unit sphere: visible if it faces the camera
  // visible = in front of the camera and not hidden behind the planet (works for points above the surface too)
  function facing(B, X) {
    const d = sub(X, B.C), L = Math.hypot(d[0], d[1], d[2]), u = mul(d, 1 / L);
    const b = dot(B.C, u), disc = b * b - (dot(B.C, B.C) - 1);
    if (disc <= 0) return true;
    const t1 = -b - Math.sqrt(disc);
    return !(t1 > 0 && t1 < L - 1e-3);
  }

  // ---------- WebGL globe ----------
  const VS = "attribute vec2 p; varying vec2 v; void main(){ v=p; gl_Position=vec4(p,0.,1.); }";
  const FS = `
#extension GL_EXT_shader_texture_lod : enable
precision highp float;
varying vec2 v;
uniform sampler2D day, night, mask;
uniform vec3 C, F, R, U;
uniform vec2 tanXY, off;
uniform float texW, pixAng, nightAmt, hiAmt, dimAmt, maskOn;
uniform vec4 spot; uniform vec3 spotCol; uniform float spotAmt, time;
uniform vec3 hiCol;
const float PI = 3.14159265;
float hash(vec3 p){ p = fract(p*0.3183099 + .1); p *= 17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
vec4 tex(sampler2D s, vec2 uv, float lod){
#ifdef GL_EXT_shader_texture_lod
  return texture2DLodEXT(s, uv, lod);
#else
  return texture2D(s, uv);
#endif
}
void main(){
  vec2 q = v - off;
  vec3 dir = normalize(F + q.x*tanXY.x*R + q.y*tanXY.y*U);
  float b = dot(C, dir);
  float c = dot(C, C) - 1.0;
  float disc = b*b - c;
  vec3 col;
  // closest approach of the ray to the planet centre (for the atmosphere halo)
  float tc = max(-b, 0.0);
  float rmin = length(C + dir*tc);
  if (disc > 0.0 && -b - sqrt(disc) > 0.0) {
    float th = -b - sqrt(disc);
    vec3 p = C + dir*th;
    float lat = asin(clamp(p.y, -1.0, 1.0));
    float lon = atan(p.z, p.x);
    vec2 uv = vec2(lon/(2.0*PI) + 0.5, 0.5 - lat/PI);
    float cosi = max(dot(-dir, p), 0.08);
    float foot = th*pixAng/cosi;               // ground footprint of one pixel (radians)
    float lod = max(0.0, log2(foot/(2.0*PI/texW)));
    vec3 d = tex(day, uv, lod).rgb;
    vec3 n = tex(night, uv, lod).rgb;
    // night: darken the day image, add the lights
    vec3 nightCol = d*0.10 + n*vec3(1.25, 1.05, 0.75)*1.3;
    col = mix(d, nightCol, nightAmt);
    // highlight country mask (texture in equirect space)
    float m = maskOn > 0.5 ? tex(mask, uv, 0.0).r : 0.0;
    col = mix(col, col*(1.0 - dimAmt), (1.0 - m)*dimAmt*0.9);
    col = mix(col, col*1.15 + hiCol*0.22, m*hiAmt);
    // soft spot (e.g. flood) around a point, with slow ripples
    float sd = acos(clamp(dot(p, normalize(spot.xyz)), -1.0, 1.0));
    float sp = (1.0 - smoothstep(spot.w*0.55, spot.w, sd)) * spotAmt;
    float rip = 0.5 + 0.5*sin(sd*900.0 - time*5.0);
    col = mix(col, spotCol*(0.75 + 0.25*rip) + col*0.25, sp*0.78);
    // limb: atmospheric tint
    float fres = pow(1.0 - cosi, 3.0);
    col = mix(col, vec3(0.35, 0.6, 1.0), fres*0.55);
  } else {
    // space: stars + halo
    vec3 sd = floor(dir*900.0);
    float s = hash(sd);
    col = vec3(0.004, 0.008, 0.02) + vec3(step(0.9975, s))*(0.35 + 0.65*hash(sd + 3.1));
    float g = exp(-max(rmin - 1.0, 0.0)*38.0);
    col += vec3(0.3, 0.55, 1.0)*g*0.85;
  }
  gl_FragColor = vec4(col, 1.0);
}`;

  function makeGL(canvas, imgs, maskCanvas) {
    const gl = canvas.getContext("webgl", { preserveDrawingBuffer: true, antialias: false });
    if (!gl) throw new Error("WebGL unavailable");
    gl.getExtension("EXT_shader_texture_lod");
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
    const pr = gl.createProgram();
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(pr));
    gl.useProgram(pr);
    const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(pr, "p"); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    const texture = (unit, src, mip) => {
      const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, src);
      if (mip) gl.generateMipmap(gl.TEXTURE_2D);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.REPEAT);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      return t;
    };
    texture(0, imgs.day, true); texture(1, imgs.night, true); texture(2, maskCanvas, false);
    const U = {}; ["day", "night", "mask", "C", "F", "R", "U", "tanXY", "off", "texW", "pixAng", "nightAmt", "hiAmt", "dimAmt", "maskOn", "spot", "spotCol", "spotAmt", "time", "hiCol"]
      .forEach((n) => (U[n] = gl.getUniformLocation(pr, n)));
    gl.uniform1i(U.day, 0); gl.uniform1i(U.night, 1); gl.uniform1i(U.mask, 2);
    gl.uniform1f(U.texW, imgs.day.naturalWidth || imgs.day.width);
    gl.viewport(0, 0, canvas.width, canvas.height);
    return (B, fx, t) => {
      gl.uniform3fv(U.C, B.C); gl.uniform3fv(U.F, B.f); gl.uniform3fv(U.R, B.r); gl.uniform3fv(U.U, B.u);
      gl.uniform2f(U.tanXY, B.tanX, B.tanY);
      gl.uniform2f(U.off, (2 * B.ox) / W, (-2 * B.oy) / H);
      gl.uniform1f(U.pixAng, (2 * B.tanY) / H);
      gl.uniform1f(U.nightAmt, fx.night); gl.uniform1f(U.hiAmt, fx.hi); gl.uniform1f(U.dimAmt, fx.dim);
      gl.uniform1f(U.maskOn, 1); gl.uniform3fv(U.hiCol, fx.hiCol);
      gl.uniform4fv(U.spot, fx.spot); gl.uniform3fv(U.spotCol, fx.spotCol); gl.uniform1f(U.spotAmt, fx.spotAmt);
      gl.uniform1f(U.time, t);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    };
  }

  // equirect mask of the highlighted country (red channel)
  function makeMask(rings) {
    const c = document.createElement("canvas"); c.width = 4096; c.height = 2048;
    const g = c.getContext("2d"); g.fillStyle = "#000"; g.fillRect(0, 0, c.width, c.height);
    g.fillStyle = "#fff";
    for (const ring of rings || []) {
      g.beginPath();
      ring.forEach(([lon, lat], i) => { const x = ((lon + 180) / 360) * c.width, y = ((90 - lat) / 180) * c.height; i ? g.lineTo(x, y) : g.moveTo(x, y); });
      g.closePath(); g.fill();
    }
    return c;
  }

  // ---------- overlay helpers ----------
  const FONT = '"Kanit", "Noto Sans Thai", sans-serif';
  function roundRect(g, x, y, w, h, r) {
    g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r);
    g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath();
  }
  function fitFont(g, text, weight, size, maxW) {
    g.font = `${weight} ${size}px ${FONT}`;
    const w = g.measureText(text).width;
    if (w > maxW) { size = Math.floor((size * maxW) / w); g.font = `${weight} ${size}px ${FONT}`; }
    return size;
  }
  function strokeText(g, text, x, y, fill, strokeW) {
    g.lineJoin = "round"; g.miterLimit = 2;
    if (strokeW) { g.strokeStyle = "rgba(0,0,0,0.92)"; g.lineWidth = strokeW; g.strokeText(text, x, y); }
    g.fillStyle = fill; g.fillText(text, x, y);
  }

  function arcPoints(a, b, lift, n) {
    const A = v3(a[0], a[1]), Bv = v3(b[0], b[1]);
    const ang = Math.acos(clamp(dot(A, Bv), -1, 1));
    const pts = [];
    for (let i = 0; i <= n; i++) {
      const u = i / n;
      pts.push(mul(slerp(A, Bv, u), 1 + Math.min(lift * ang, 0.16) * Math.sin(Math.PI * u)));
    }
    return pts;
  }

  // ---------- engine ----------
  async function init(opts) {
    const data = opts.data, geo = opts.geo || { borders: [], thailand: [] };
    const glDraw = makeGL(opts.glCanvas, opts.images, makeMask(geo.thailand));
    const g = opts.ovCanvas.getContext("2d");
    const cam = makeCamera(data.camera);
    const vfov = data.vfov || 46;
    const icons = opts.icons || {};
    const C = Object.assign({ yellow: "#FFD23A", red: "#FF4D4D", white: "#FFFFFF", cyan: "#7FE7FF" }, data.colors || {});
    const hiColRGB = [1.0, 0.82, 0.2];
    const arcs = (data.elements || []).filter((e) => e.type === "arcs").map((e) => ({
      e, lines: e.to.map((d) => arcPoints(e.from, Array.isArray(d) ? d : d.at, e.lift == null ? 0.12 : e.lift, 64)),
    }));
    const borderPts = geo.borders.map((line) => line.map(([lon, lat]) => v3(lat, lon)));
    const thPts = geo.thailand.map((ring) => ring.map(([lon, lat]) => v3(lat, lon)));

    // track value at time t from [{t, v}] keys (linear, smoothstepped)
    function track(keys, t, def) {
      if (!keys || !keys.length) return def;
      if (t <= keys[0].t) return keys[0].v;
      for (let i = 0; i < keys.length - 1; i++) {
        const a = keys[i], b = keys[i + 1];
        if (t <= b.t) { const u = sstep(a.t, b.t, t); return Array.isArray(a.v) ? a.v.map((x, k) => lerp(x, b.v[k], u)) : lerp(a.v, b.v, u); }
      }
      return keys[keys.length - 1].v;
    }

    function drawPolyline(B, pts, close) {
      let pen = false;
      for (let i = 0; i < pts.length + (close ? 1 : 0); i++) {
        const X = pts[i % pts.length];
        const s = facing(B, X) ? project(B, X) : null;
        if (!s) { pen = false; continue; }
        if (!pen) { g.moveTo(s.x, s.y); pen = true; } else g.lineTo(s.x, s.y);
      }
    }

    function drawArcs(B, t) {
      for (const { e, lines } of arcs) {
        const a = env(t, e.in, e.out, 0.01, 0.5);
        if (a <= 0) continue;
        lines.forEach((pts, i) => {
          const st = e.in + (e.stagger || 0.05) * i;
          const grow = easeOutCubic((t - st) / (e.draw || 1.0));
          if (grow <= 0) return;
          let col = e.color || C.yellow, alpha = a, head = grow, tail = 0;
          if (e.cut != null && t >= e.cut) {
            const ct = t - (e.cut + (e.cutStagger || 0.04) * i);
            if (ct > 0) {
              const fl = ct < 0.25 ? (Math.floor(ct * 24) % 2 ? 1 : 0.3) : 1; // flicker
              col = C.red; alpha *= fl;
              tail = easeOutCubic((ct - 0.15) / 0.9); // retract toward the origin
              head = grow * (1 - tail);
              tail = 0;
              alpha *= 1 - sstep(0.6, 1.3, ct) * 0.8;
            }
          }
          const n = Math.max(1, Math.floor(head * (pts.length - 1)));
          const seg = pts.slice(0, n + 1);
          g.save(); g.globalAlpha = alpha; g.lineCap = "round";
          // glow + core
          g.beginPath(); drawPolyline(B, seg); g.strokeStyle = col; g.globalAlpha = alpha * 0.25; g.lineWidth = 14; g.stroke();
          g.beginPath(); drawPolyline(B, seg); g.globalAlpha = alpha; g.lineWidth = 4.5; g.stroke();
          // travelling cargo dots while the route is alive
          if (!(e.cut != null && t >= e.cut) && grow >= 1) {
            for (let k = 0; k < 2; k++) {
              const u = ((t * (e.speed || 0.35) + i * 0.137 + k * 0.5) % 1);
              const X = pts[Math.floor(u * (pts.length - 1))];
              const s = facing(B, X) && project(B, X);
              if (s) { g.beginPath(); g.arc(s.x, s.y, 7, 0, 2 * Math.PI); g.fillStyle = "#fff"; g.fill(); }
            }
          }
          // destination dot
          if (head > 0.98) {
            const X = pts[pts.length - 1], s = facing(B, X) && project(B, X);
            if (s) { g.beginPath(); g.arc(s.x, s.y, 9, 0, 2 * Math.PI); g.fillStyle = col; g.fill(); }
          }
          g.restore();
        });
      }
    }

    function drawIcon(name, cx, cy, size, color) {
      const im = icons[name + "|" + color] || icons[name];
      if (im) g.drawImage(im, cx - size / 2, cy - size / 2, size, size);
    }

    function drawPin(B, e, t) {
      const a = env(t, e.in, e.out, 0.35, 0.3);
      if (a <= 0) return;
      const X = v3(e.lat, e.lon); if (!facing(B, X)) return;
      const s = project(B, X); if (!s) return;
      const k = easeOutBack((t - e.in) / 0.45);
      const col = e.color || C.yellow;
      g.save(); g.globalAlpha = a;
      // pulse ring
      const ph = ((t - e.in) % 1.4) / 1.4;
      g.beginPath(); g.arc(s.x, s.y, 14 + ph * 46, 0, 2 * Math.PI); g.strokeStyle = col; g.globalAlpha = a * (1 - ph) * 0.9; g.lineWidth = 4; g.stroke();
      g.globalAlpha = a;
      g.beginPath(); g.arc(s.x, s.y, 13 * k, 0, 2 * Math.PI); g.fillStyle = col; g.fill();
      g.beginPath(); g.arc(s.x, s.y, 13 * k, 0, 2 * Math.PI); g.strokeStyle = "#000"; g.lineWidth = 3; g.stroke();
      if (e.label) {
        const side = e.side || "right";
        const size = e.size || 40;
        g.font = `800 ${size}px ${FONT}`;
        const tw = g.measureText(e.label).width;
        const bw = tw + 36, bh = size * 1.45;
        let bx = side === "left" ? s.x - 30 - bw : side === "up" ? s.x - bw / 2 : s.x + 30;
        let by = side === "up" ? s.y - 40 - bh : s.y - bh / 2;
        bx = clamp(bx, 40, W - 40 - bw);
        g.translate(bx + bw / 2, by + bh / 2); g.scale(k, k); g.translate(-(bx + bw / 2), -(by + bh / 2));
        roundRect(g, bx, by, bw, bh, bh / 2); g.fillStyle = "rgba(6,12,24,0.78)"; g.fill();
        g.lineWidth = 3; g.strokeStyle = col; g.stroke();
        g.textAlign = "center"; g.textBaseline = "middle";
        g.fillStyle = "#fff"; g.fillText(e.label, bx + bw / 2, by + bh / 2 + 2);
      }
      g.restore();
    }

    function drawRegionOutline(B, t, amt) {
      if (amt <= 0) return;
      g.save(); g.lineJoin = "round";
      for (const ring of thPts) {
        g.beginPath(); drawPolyline(B, ring, true);
        g.strokeStyle = C.yellow; g.globalAlpha = 0.25 * amt; g.lineWidth = 16; g.stroke();
        g.globalAlpha = 0.95 * amt; g.lineWidth = 4; g.stroke();
      }
      g.restore();
    }

    function drawBorders(B, amt) {
      if (amt <= 0) return;
      g.save(); g.strokeStyle = "rgba(255,255,255,0.55)"; g.lineWidth = 1.6; g.globalAlpha = amt;
      g.beginPath(); for (const line of borderPts) drawPolyline(B, line); g.stroke();
      g.restore();
    }

    function fmt(v, dec) { return v.toFixed(dec || 0).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }

    // stat card: badge number + title row, icon, big yellow counter, caption, source
    function drawStat(B, e, t) {
      const a = env(t, e.in, e.out, 0.4, 0.35);
      if (a <= 0) return;
      const k = 0.86 + 0.14 * easeOutBack((t - e.in) / 0.5);
      const cx = W / 2, top = e.y || 250;
      const cw = e.w || 900, ch = e.h || 470;
      const x0 = cx - cw / 2;
      g.save(); g.globalAlpha = a;
      g.translate(cx, top + ch / 2); g.scale(k, k); g.translate(-cx, -(top + ch / 2));
      roundRect(g, x0, top, cw, ch, 36); g.fillStyle = "rgba(5,10,22,0.80)"; g.fill();
      g.lineWidth = 3; g.strokeStyle = "rgba(255,210,58,0.55)"; g.stroke();
      let y = top + 64;
      // title row
      g.textBaseline = "middle"; g.textAlign = "left";
      let tx = x0 + 44;
      if (e.badge != null) {
        g.beginPath(); g.arc(tx + 34, y, 34, 0, 2 * Math.PI); g.fillStyle = C.yellow; g.fill();
        g.fillStyle = "#111"; g.font = `900 44px ${FONT}`; g.textAlign = "center"; g.fillText(String(e.badge), tx + 34, y + 3);
        tx += 86; g.textAlign = "left";
      }
      if (e.title) { fitFont(g, e.title, 900, 52, cw - (tx - x0) - 150); strokeText(g, e.title, tx, y + 3, "#fff", 0); }
      if (e.icon) {
        const ic = 110, icx = x0 + cw - 44 - ic / 2, icy = y + 8;
        g.beginPath(); g.arc(icx, icy, ic / 2 + 6, 0, 2 * Math.PI); g.fillStyle = "rgba(255,210,58,0.16)"; g.fill();
        const bob = Math.sin((t - e.in) * 3) * 4;
        drawIcon(e.icon, icx, icy + bob, ic * 0.64, C.yellow);
      }
      // big number
      y += 160;
      let c0 = e.countAt != null ? e.countAt : e.in + 0.15, cd = e.countDur || 1.4;
      if (e.countEnd != null) { c0 = e.in + 0.25; cd = Math.max(0.6, e.countEnd - c0); }
      const u = easeOutCubic((t - c0) / cd);
      let num;
      if (e.text) num = e.text; else num = (e.prefix || "") + fmt((e.from || 0) + ((e.value || 0) - (e.from || 0)) * u, e.dec) + (e.suffix || "");
      g.textAlign = "center";
      const ns = fitFont(g, num, 900, e.numSize || 170, cw - 80);
      g.shadowColor = "rgba(255,200,40,0.55)"; g.shadowBlur = 30;
      strokeText(g, num, cx, y, C.yellow, 0);
      g.shadowBlur = 0;
      y += ns * 0.5 + 40;
      if (e.caption) { fitFont(g, e.caption, 700, 46, cw - 80); strokeText(g, e.caption, cx, y, "#fff", 0); y += 56; }
      if (e.source) { fitFont(g, e.source, 400, 30, cw - 80); g.fillStyle = "rgba(255,255,255,0.62)"; g.fillText(e.source, cx, y); }
      g.restore();
      // leader line from card to the map point
      if (e.lat != null) {
        const X = v3(e.lat, e.lon); const s = facing(B, X) && project(B, X);
        if (s) {
          g.save(); g.globalAlpha = a * 0.8; g.strokeStyle = C.yellow; g.lineWidth = 3; g.setLineDash([10, 10]);
          g.beginPath(); g.moveTo(cx, top + ch); g.lineTo(s.x, s.y - 18); g.stroke(); g.restore();
        }
      }
    }

    function drawBanner(e, t) {
      const a = env(t, e.in, e.out, e.din != null ? e.din : 0.3, 0.35);
      if (a <= 0) return;
      const k = 0.9 + 0.1 * easeOutBack((t - e.in) / 0.45);
      g.save(); g.globalAlpha = a; g.textAlign = "center"; g.textBaseline = "middle";
      const lines = e.lines || [e.text];
      const size = e.size || 84, y0 = e.y || 330;
      g.translate(W / 2, y0); g.scale(k, k); g.translate(-W / 2, -y0);
      lines.forEach((ln, i) => {
        const s = fitFont(g, ln, 900, size, W - 110);
        const col = (e.colors && e.colors[i]) || (i === (e.hiLine != null ? e.hiLine : -1) ? C.yellow : "#fff");
        strokeText(g, ln, W / 2, y0 + i * s * 1.22, col, Math.max(10, s * 0.16));
      });
      g.restore();
    }

    function drawChip(e, t) {
      const a = env(t, e.in, e.out, 0.3, 0.3);
      if (a <= 0) return;
      g.save(); g.globalAlpha = a; g.textBaseline = "middle"; g.textAlign = "center";
      g.font = `700 ${e.size || 34}px ${FONT}`;
      const tw = g.measureText(e.text).width, bw = tw + 44, bh = (e.size || 34) * 1.6;
      const x = e.x != null ? e.x : W / 2 - bw / 2, y = e.y || 1210;
      roundRect(g, x, y, bw, bh, bh / 2); g.fillStyle = e.bg || "rgba(255,77,77,0.92)"; g.fill();
      g.fillStyle = e.color || "#fff"; g.fillText(e.text, x + bw / 2, y + bh / 2 + 2);
      g.restore();
    }

    function drawSubtitle(t) {
      const subs = data.subtitles || [];
      const s = subs.find((x) => t >= x.t0 && t < x.t1);
      if (!s) return;
      const a = Math.min(sstep(s.t0, s.t0 + 0.08, t), 1);
      const pop = 0.94 + 0.06 * easeOutBack((t - s.t0) / 0.18);
      const y = data.subtitleY || 1390;
      g.save(); g.globalAlpha = a; g.textAlign = "center"; g.textBaseline = "middle";
      g.translate(W / 2, y); g.scale(pop, pop); g.translate(-W / 2, -y);
      const size = fitFont(g, s.text, 900, data.subtitleSize || 70, W - 120);
      // highlight words wrapped in *stars*
      const parts = s.text.split("*");
      if (parts.length > 1) {
        const plain = parts.join("");
        const total = g.measureText(plain).width;
        let x = W / 2 - total / 2;
        g.textAlign = "left";
        parts.forEach((p, i) => { if (!p) return; strokeText(g, p, x, y, i % 2 ? C.yellow : "#fff", size * 0.2); x += g.measureText(p).width; });
      } else strokeText(g, s.text, W / 2, y, "#fff", size * 0.2);
      g.restore();
    }

    function drawStatic(t) {
      // credit + watermark (small, soft backing)
      g.save(); g.font = `400 24px ${FONT}`; g.textBaseline = "middle";
      const cr = data.credit || "ภาพดาวเทียม: NASA";
      const cw = g.measureText(cr).width + 24;
      roundRect(g, 40, 70, cw, 38, 19); g.fillStyle = "rgba(0,0,0,0.42)"; g.fill();
      g.fillStyle = "rgba(255,255,255,0.8)"; g.textAlign = "left"; g.fillText(cr, 52, 90);
      if (data.watermark) {
        g.font = `800 30px ${FONT}`; g.textAlign = "right"; g.fillStyle = "rgba(255,255,255,0.55)";
        g.fillText(data.watermark, W - 44, 90);
      }
      g.restore();
    }

    function fxAt(t) {
      const fx = data.fx || {};
      const spot = fx.spot || {};
      const sv = spot.lat != null ? v3(spot.lat, spot.lon) : [1, 0, 0];
      return {
        night: track(fx.night, t, 0), hi: track(fx.highlight, t, 0), dim: track(fx.dim, t, 0),
        borders: track(fx.borders, t, 0.0), outline: track(fx.outline, t, 0),
        hiCol: hiColRGB,
        spot: [sv[0], sv[1], sv[2], (spot.radius || 1.5) * D2R], spotCol: spot.color || [0.35, 0.55, 0.75],
        spotAmt: track(spot.amt, t, 0),
      };
    }

    function render(t) {
      const c = cam(t);
      const B = cameraBasis(c, vfov);
      const fx = fxAt(t);
      glDraw(B, fx, t);
      g.clearRect(0, 0, W, H);
      // vignette for legibility at top and bottom
      const vg = g.createLinearGradient(0, 0, 0, H);
      vg.addColorStop(0, "rgba(0,0,0,0.45)"); vg.addColorStop(0.22, "rgba(0,0,0,0)");
      vg.addColorStop(0.62, "rgba(0,0,0,0)"); vg.addColorStop(1, "rgba(0,0,0,0.55)");
      g.fillStyle = vg; g.fillRect(0, 0, W, H);
      drawBorders(B, fx.borders);
      drawRegionOutline(B, t, fx.outline);
      drawArcs(B, t);
      const els = data.elements || [];
      for (const e of els) if (e.type === "pin") drawPin(B, e, t);
      for (const e of els) if (e.type === "stat") drawStat(B, e, t);
      for (const e of els) if (e.type === "banner") drawBanner(e, t);
      for (const e of els) if (e.type === "chip") drawChip(e, t);
      drawSubtitle(t);
      drawStatic(t);
    }
    return { render, cameraAt: cam, project: (t, lat, lon) => project(cameraBasis(cam(t), vfov), v3(lat, lon)) };
  }

  // load an SVG icon tinted to a colour (lucide uses currentColor)
  function loadIcon(svgText, color) {
    const s = svgText.replace(/currentColor/g, color).replace(/<!--[\s\S]*?-->/g, "");
    const im = new Image();
    im.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(s);
    return im.decode().then(() => im);
  }

  window.VisionMap = { init, loadIcon, v3, W, H };
})();
