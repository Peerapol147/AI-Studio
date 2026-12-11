#!/usr/bin/env python3
"""ฟิสิกส์จำลองสะพานโครงถัก (precomputed) -> video/assets/sim.json
- ช่วงรับน้ำหนัก: แก้สมการโครงถัก 2 มิติ (stiffness method, numpy) ทุกเฟรม -> แรงในแต่ละเส้น + การแอ่น (ขยายให้ตาเห็น)
  สีแดง = แรงเทียบพิกัดของเส้นนั้น (ดึง: พิกัดคงที่, ดัน: พิกัดโก่งเดาะ ~ 1/L^2)
- เกินพิกัด (> 1) -> เส้นที่หนักสุดขาด -> จำลองการพังแบบ Position Based Dynamics (เส้นที่เหลือเป็นแท่งแข็ง,
  แรงโน้มถ่วง, เส้นที่ยืดเกินขาดต่อ, ตกน้ำมีแรงต้าน) + เศษเส้นกระเด็น (สุ่มแบบ seed คงที่)
พิกัดในหน่วยพิกเซลของเฉากว้าง 1080 (y ลง) ; ใช้: python3 tools/sim.py
"""
import json, math, os
import numpy as np

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30
X0, X1, YD, H, NP = 120.0, 960.0, 0.0, 150.0, 8   # deck y = 0 (ฉากเลื่อนเอง)
SPAN = X1 - X0
PW = SPAN / NP


def geometry():
    nodes, mem = [], []
    for i in range(NP + 1):
        nodes.append([X0 + i * PW, YD])            # bottom 0..8
    for i in range(1, NP):
        nodes.append([X0 + i * PW, YD - H])        # top 9..15 (i=1..7)
    top = lambda i: NP + i                          # i in 1..7
    for i in range(NP):
        mem.append((i, i + 1))                      # bottom chord
    for i in range(1, NP - 1):
        mem.append((top(i), top(i + 1)))            # top chord
    mem.append((0, top(1))); mem.append((NP, top(NP - 1)))   # end posts
    for i in range(1, NP):
        mem.append((i, top(i)))                     # verticals
    for i in range(1, NP // 2):                     # Pratt diagonals toward center (tension)
        mem.append((top(i), i + 1))
    for i in range(NP // 2 + 1, NP):
        mem.append((top(i), i - 1))
    return np.array(nodes, float), mem


NODES, MEM = geometry()
NN, NM = len(NODES), len(MEM)
L0 = np.array([np.linalg.norm(NODES[b] - NODES[a]) for a, b in MEM])


def solve(loads):
    """loads: list of (x, w) on deck (w = น้ำหนัก หน่วยใดก็ได้) -> (u[NN,2], force[NM]) EA=1"""
    K = np.zeros((2 * NN, 2 * NN)); f = np.zeros(2 * NN)
    for m, (a, b) in enumerate(MEM):
        d = NODES[b] - NODES[a]; L = np.linalg.norm(d); c, s = d / L
        k = np.array([[c * c, c * s], [c * s, s * s]]) / L
        for i, j, sg in ((a, a, 1), (b, b, 1), (a, b, -1), (b, a, -1)):
            K[2 * i:2 * i + 2, 2 * j:2 * j + 2] += sg * k
    for x, w in loads:                               # lever rule onto bottom nodes (y down = +)
        t = min(max((x - X0) / PW, 0), NP - 1e-9); i = int(t); fr = t - i
        f[2 * i + 1] += w * (1 - fr); f[2 * (i + 1) + 1] += w * fr
    fixed = [0, 1, 2 * NP + 1]                       # pin left, roller right
    free = [d for d in range(2 * NN) if d not in fixed]
    u = np.zeros(2 * NN)
    u[free] = np.linalg.solve(K[np.ix_(free, free)], f[free])
    u = u.reshape(NN, 2)
    F = np.zeros(NM)
    for m, (a, b) in enumerate(MEM):
        d = NODES[b] - NODES[a]; L = np.linalg.norm(d)
        F[m] = (d / L) @ (u[b] - u[a]) / L           # + = tension
    return u, F


def ratios(F, scale):
    """แรง/พิกัด: ดึง cap = scale, ดัน cap = scale * (PW/L)^2 (เส้นยาวโก่งง่าย)"""
    cap_c = scale * (PW / L0) ** 2 * 0.85
    return np.where(F >= 0, F / scale, -F / cap_c)


def calib_scale(loads, target):
    _, F = solve(loads)
    r1 = ratios(F, 1.0)
    return r1.max() / target


def peak_r(events, dur, scale=1.0):
    """ค่าแรงสูงสุดตลอดเส้นทางที่คน/รถเดินเข้า (ไม่ใช่แค่ตอนหยุด)"""
    m = 0.0
    for fi in range(int(round(dur * FPS))):
        t = fi / FPS; loads = []
        for e in events:
            if t < e["t_in"]: continue
            p = min(1.0, (t - e["t_in"]) / e.get("walk", 0.6)); p = p if e.get("lin") else 1 - (1 - p) ** 3
            x = e["x_from"] + (e["x_to"] - e["x_from"]) * p
            if X0 <= x <= X1: loads.append((x, e["w"]))
        if loads:
            _, F = solve(loads); m = max(m, float(ratios(F, scale).max()))
    return m


def r_of(loads, scale):
    u, F = solve(loads)
    return u, F, ratios(F, scale)


# ---------------- collapse (PBD) ----------------
WATER, BED = 330.0, 520.0     # ระดับน้ำ/ท้องคลอง ใต้ดาดฟ้า (หน่วยพิกเซลฉาก)


def rnd(seed):
    x = math.sin(seed * 12.9898 + 78.233) * 43758.5453
    return x - math.floor(x)


def collapse(pos0, broken0, riders, n_frames, seed=1, strain_break=0.035, roller_slide=True):
    """pos0: ตำแหน่งที่แสดงตอนขาด; riders: [(seg_index(bottom), frac, weight)] เกาะดาดฟ้า"""
    pos = pos0.copy(); prev = pos.copy()
    rest = np.array([np.linalg.norm(pos[b] - pos[a]) for a, b in MEM])
    alive = np.ones(NM, bool); alive[list(broken0)] = False
    mass = np.full(NN, 1.0)
    for seg, fr, w in riders:
        mass[seg] += w * (1 - fr); mass[seg + 1] += w * fr
    inv = 1.0 / mass
    pin = {0: NODES[0] + 0, NP: None}
    dt = 1.0 / FPS; sub = 10; h = dt / sub; g = 2600.0
    frames = []; brk_events = [(m, 0) for m in broken0]
    crumbs = []
    def spawn(m, fi):
        a, b = MEM[m]; c = (pos[a] + pos[b]) / 2
        for k in range(12):
            s = seed * 100 + m * 17 + k
            ang = rnd(s) * 2 * math.pi; sp = 250 + 500 * rnd(s + 0.5)
            crumbs.append(dict(x=c[0], y=c[1], vx=math.cos(ang) * sp, vy=math.sin(ang) * sp - 300, t0=fi,
                               rot=rnd(s + 0.7) * 6, len=10 + 14 * rnd(s + 0.9)))
    for m in broken0: spawn(m, 0)
    stubs = {}; wet = np.zeros(NN, bool); splashes = []
    for fi in range(n_frames):
        for _ in range(sub):
            vel = (pos - prev); prev = pos.copy()
            under = pos[:, 1] > WATER
            damp = np.where(under, 0.90, 0.999)[:, None]
            pos = pos + vel * damp
            gy = np.where(under, g * 0.25, g)
            pos[:, 1] += gy * h * h
            for _it in range(6):
                for m in range(NM):
                    if not alive[m]: continue
                    a, b = MEM[m]; d = pos[b] - pos[a]; L = np.linalg.norm(d) + 1e-9
                    wsum = inv[a] + inv[b]; corr = (L - rest[m]) / L / wsum
                    pos[a] += d * corr * inv[a]; pos[b] -= d * corr * inv[b]
                pos[0] = NODES[0]
                # right support: roller on bank top until it slides past the bank edge
                if pos[NP, 0] > X1 - 40 or not roller_slide:
                    pos[NP, 1] = min(pos[NP, 1], NODES[NP, 1])
                    if not roller_slide: pos[NP] = NODES[NP]
                pos[:, 1] = np.minimum(pos[:, 1], BED)
            # break overstretched / crushed members
            for m in range(NM):
                if not alive[m]: continue
                a, b = MEM[m]; L = np.linalg.norm(pos[b] - pos[a])
                if abs(L - rest[m]) / rest[m] > strain_break:
                    alive[m] = False; brk_events.append((m, fi)); spawn(m, fi)
        for n_ in range(NN):     # จุดที่ตกถึงน้ำครั้งแรก -> น้ำกระเด็น
            if not wet[n_] and pos[n_, 1] > WATER:
                wet[n_] = True; vy = (pos[n_, 1] - prev[n_, 1]) * FPS * sub
                splashes.append([fi, round(float(pos[n_, 0]), 1), round(min(1.0, max(0.3, vy / 900)), 2)])
        # crumbs
        cr = []
        for c in crumbs:
            t = (fi - c["t0"]) / FPS
            if t < 0: continue
            x = c["x"] + c["vx"] * t; y = c["y"] + c["vy"] * t + 0.5 * g * t * t
            if y > WATER: y = WATER + min((y - WATER) * 0.15, 40)
            alpha = max(0.0, 1 - t / 1.6)
            if alpha > 0: cr.append([round(x, 1), round(y, 1), round(c["rot"] + t * 8, 2), round(c["len"], 1), round(alpha, 2)])
        frames.append(dict(p=np.round(pos, 1).tolist(), dead=[int(m) for m in np.where(~alive)[0]], c=cr))
    return frames, brk_events, splashes


def rider_xy(pos, x_rest):
    """ตำแหน่ง/มุมของคน-รถบนดาดฟ้าจากตำแหน่ง node ปัจจุบัน (x_rest = ตำแหน่งตามแนวสะพานตอนนิ่ง)"""
    t = min(max((x_rest - X0) / PW, 0), NP - 1e-9); i = int(t); fr = t - i
    a, b = np.array(pos[i]), np.array(pos[i + 1])
    p = a + (b - a) * fr; ang = math.atan2(b[1] - a[1], b[0] - a[0])
    return [round(float(p[0]), 1), round(float(p[1]), 1), round(ang, 3)], i, fr


def scenario(name, events, dur, cap_scale, vis_k, kind, seed):
    """events: list of dict(t_in, x_from, x_to, w, kind) -> คน/รถเข้ามา (เดินจาก x_from ไป x_to ใน 0.6 วิ)
    คืน frames: ช่วงนิ่ง (แอ่นตามแรง) แล้วพังถ้าเกิน 1"""
    frames = []; nF = int(round(dur * FPS)); fail_at = None
    for fi in range(nF):
        t = fi / FPS; loads = []; rid = []
        for e in events:
            if t < e["t_in"]: continue
            p = min(1.0, (t - e["t_in"]) / e.get("walk", 0.6)); p = p if e.get("lin") else 1 - (1 - p) ** 3
            x = e["x_from"] + (e["x_to"] - e["x_from"]) * p
            rid.append((x, e))
            if X0 <= x <= X1: loads.append((x, e["w"]))
        u, F, r = r_of(loads, cap_scale) if loads else (np.zeros((NN, 2)), np.zeros(NM), np.zeros(NM))
        if r.max() > 1.0 and fail_at is None:
            fail_at = fi; worst = int(np.argmax(r))
            pos_fail = NODES + u * vis_k
            riders = []
            for x, e in rid:
                if X0 <= x <= X1:
                    tt = (x - X0) / PW; i = min(int(tt), NP - 1); riders.append((i, tt - i, e["w"] / cap_scale * 60))
            col, ev, spl = collapse(pos_fail, [worst], riders, nF - fi, seed=seed)
            splash = [[s[0] + fi, s[1], s[2]] for s in spl]; breaks = [[e[1] + fi, e[0]] for e in ev]
            for k, cf in enumerate(col):
                rr = []
                for x, e in rid:
                    xy, _, _ = rider_xy(cf["p"], x) if X0 <= x <= X1 else ([round(x, 1), 0.0, 0.0], 0, 0)
                    rr.append(xy + [e["kind"]])
                frames.append(dict(p=cf["p"], r=[1.3 if m in cf["dead"] else round(float(min(1.3, r[m])), 2) for m in range(NM)],
                                   dead=cf["dead"], c=cf["c"], rid=rr, rmax=1.3))
            break
        pos = NODES + u * vis_k
        rr = []
        for x, e in rid:
            if X0 <= x <= X1: xy, _, _ = rider_xy(pos, x)
            else: xy = [round(x, 1), 0.0, 0.0]
            rr.append(xy + [e["kind"]])
        frames.append(dict(p=np.round(pos, 1).tolist(), r=np.round(np.minimum(r, 1.3), 2).tolist(), dead=[], c=[], rid=rr,
                           rmax=round(float(r.max()), 3)))
    out_ = dict(name=name, frames=frames, fail_frame=fail_at, kind=kind)
    if fail_at is not None: out_.update(splash=splash, breaks=breaks, worst=worst)
    return out_


BUS3_FROM = 1100.0
BUS3_T = 1.63


def main():
    out = dict(fps=FPS, nodes=NODES.round(1).tolist(), mem=MEM, L0=L0.round(1).tolist(), X0=X0, X1=X1, H=H,
               water=WATER, bed=BED, scenes={})
    # tension/compression signs under uniform load (ฉากอธิบาย ดึง/ดัน)
    _, Fu = solve([(X0 + PW * (i + 0.5), 1.0) for i in range(NP)])
    uc, _ = solve([(X0 + SPAN / 2, 1.0)])
    out["u_center"] = (uc / np.abs(uc[:, 1]).max()).round(4).tolist()      # รูปแอ่นตอนแขวนน้ำหนักกลางสะพาน (ปรับให้สูงสุด = 1)
    out["sign"] = [1 if f > 1e-9 else (-1 if f < -1e-9 else 0) for f in Fu]

    def sag_k(loads, sc, px):
        u, F = solve(loads); r = ratios(F, sc).max()
        return px / np.abs(u[:, 1]).max() / r            # ratio 1 -> แอ่น px พิกเซล

    # --- people: 7 คน ไหว คนที่ 8 (ยืนกลางสะพาน) พัง --- (ฉากเริ่ม 15.60 ในคลิป)
    xs = [X0 + SPAN * (k + 0.5) / 7 for k in range(7)]
    order = [3, 2, 4, 1, 5, 0, 6]
    xp = [xs[order[j]] + (35 if order[j] == 3 else 0) for j in range(7)] + [X0 + SPAN / 2 - 35]
    ppl = [dict(t_in=0.15 + 0.15 * j, x_from=xp[j], x_to=xp[j], w=1.0, kind="person", walk=0.3) for j in range(7)]
    ppl.append(dict(t_in=1.45, x_from=xp[7], x_to=xp[7], w=1.0, kind="person", walk=0.3))
    scale = peak_r(ppl, 4.0) / (8 * 58.786 / 443.58)   # คนที่ 8: 470.3/443.58 = 1.06
    print("people: peak 7 ->", round(peak_r(ppl[:7], 4.0, scale), 3), " 8 ->", round(peak_r(ppl, 4.0, scale), 3))
    out["scenes"]["people"] = scenario("people", ppl, 4.6, scale, vis_k=sag_k([(x, 1.0) for x in xp], scale, 30), kind="person", seed=3)

    # --- cars: 43 คัน ไหว (ratio ~0.95) --- (ฉากเริ่ม 28.60)
    cars = []; slots = []
    for row in range(6):
        for c in range(8):
            if len(slots) < 43: slots.append((X0 + PW * (c + 0.5), row))
    cl = [(x, 1.0) for x, _ in slots]
    scale_c = calib_scale(cl, 0.95)
    for j, (x, row) in enumerate(slots):
        cars.append(dict(t_in=0.25 + 0.03 * j, x_from=x, x_to=x, w=1.0, kind=f"car{row}", walk=0.12))
    out["scenes"]["cars"] = scenario("cars", cars, 2.5, scale_c, vis_k=sag_k(cl, scale_c, 30), kind="car", seed=5)

    # --- buses: 2 คันไหว คันที่ 3 พัง (18 ตัน/คัน, พิกัด 43.4 ตัน) ---
    bl = 260.0; bx = [X0 + 20 + bl / 2 + k * (bl + 20) for k in range(3)]
    order_b = [1, 0, 2]
    buses = [dict(t_in=[0.0, 0.9, BUS3_T][j], x_from=bx[order_b[j]] - [900, 900, BUS3_FROM][j], x_to=bx[order_b[j]], w=1.0, kind="bus", walk=[0.9, 0.9, 6.0][j], lin=(j == 2)) for j in range(3)]
    def bus_events():
        ev = []
        for b in buses:
            for dx in (-90, 90):
                e = dict(b); e["x_from"] = b["x_from"] + dx; e["x_to"] = b["x_to"] + dx; e["w"] = 0.5
                e["kind"] = "bus" if dx < 0 else "busaxle"; ev.append(e)
        return ev
    ev = bus_events()
    scale_b = peak_r(ev[:4], 6.8) / (36000 / 43376)        # 2 คัน = 36/43.4 ของพิกัด
    print("buses: 2 ->", round(peak_r(ev[:4], 6.8, scale_b), 3), " 3 ->", round(peak_r(ev, 6.8, scale_b), 3))
    two = [(bx[order_b[k]] + dx, 0.5) for k in range(2) for dx in (-90, 90)]
    out["scenes"]["buses"] = scenario("buses", ev, 7.6, scale_b, vis_k=sag_k(two, scale_b, 30), kind="bus", seed=9)

    os.makedirs(f"{P}/video/assets", exist_ok=True)
    json.dump(out, open(f"{P}/video/assets/sim.json", "w"), separators=(",", ":"))
    for k, v in out["scenes"].items():
        print(k, "frames", len(v["frames"]), "fail at", v["fail_frame"], "rmax", max(f["rmax"] for f in v["frames"]))


if __name__ == "__main__":
    main()
