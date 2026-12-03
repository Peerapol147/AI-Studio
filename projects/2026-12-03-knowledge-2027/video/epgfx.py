#!/usr/bin/env python3
"""Episode graphics for "5 เรื่องปี 2027" (run AFTER build_index.py; it rewrites index.html in place).

  python -X utf8 build_index.py && python -X utf8 epgfx.py

Adds, timed from ../assets/audio/shots-th.json + words.json (never hand-typed seconds):
  - rank chip (top right) + certainty badge (top left) for the whole section of each item,
  - source line "ที่มา: ..." (bottom, small) for the whole section (per-shot override),
  - one on-screen line per shot (the shotlist column "ข้อความ/ตัวเลขบนจอ"), pink = emphasis stamp,
  - the graphic slots (#g-<id>): dates card, group F table, deadline card, 2027 -> 2114 timeline, 2024 vs 2027 bars,
    5-tile recap.
Every number/name here is from research.md (see script.md table "ป้ายบนจอต่อข้อ"). Colours = the user's caption spec:
black #000, white #fff, yellow #ffe600 (highlight), pink #ff2e63 (emphasis stamps). Everything sits inside the middle
80 % of the frame (x 108-972, y 192-1728). Pop-in = 6-frame scale overshoot, same as the captions.
"""
import html, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
AUD = HERE.parent / 'assets' / 'audio'
SH = json.loads((AUD / 'shots-th.json').read_text(encoding='utf-8'))
SHOTS = SH['shots']
DUR = SH['duration']
IDX = {s['id']: i for i, s in enumerate(SHOTS)}
A = {s['id']: s['start'] for s in SHOTS}
B = {s['id']: (SHOTS[i + 1]['start'] if i + 1 < len(SHOTS) else DUR) for i, s in enumerate(SHOTS)}

_w = [w for w in json.loads((AUD / 'words.json').read_text(encoding='utf-8'))['words'] if w.get('type', 'word') == 'word']
_ch = [(c, w['start']) for w in _w for c in re.sub(r'\s', '', w['text'].lower())]
_flat = ''.join(c for c, _ in _ch)


def word(phrase, after=0.0):
    """start time of the first letter of phrase (as words.json spells it) at or after `after` seconds"""
    p = re.sub(r'\s', '', phrase.lower())
    i = 0
    while True:
        i = _flat.find(p, i)
        if i < 0:
            raise SystemExit(f'epgfx: {phrase!r} not in words.json after {after}')
        if _ch[i][1] >= after - 1e-6:
            return round(_ch[i][1], 3)
        i += 1


E = html.escape
items = []   # (a, b, cls, inner_html, style)


def add(a, b, cls, inner, style=''):
    items.append((round(a, 3), round(b, 3), cls, inner, style))


# ---- sections: rank chip, certainty badge, source line ----
SECT = [('r5', 'r4', '#5 เอเชียนคัพ', 'อาจเลื่อน', 'pink', 'ที่มา: AFC'),
        ('r4', 'r3', '#4 Artemis III', 'อาจเลื่อน', 'pink', 'ที่มา: NASA'),
        ('r3', 'r2', '#3 YouTube', 'ยืนยันแล้ว', 'white', 'ที่มา: YouTube Help'),
        ('r2', 'r1', '#2 สุริยุปราคา', 'ยืนยันแล้ว', 'white', 'ที่มา: NASA'),
        ('r1', 'cta', '#1 ร้อนสุด?', 'คาดการณ์', 'yellow', 'ที่มา: NOAA, Met Office')]
# per-shot overrides of the badge / source (the rumour must never read as fact)
BADGE = {'ac_group': ('ยืนยันแล้ว', 'white'), 'art_crew': ('ยืนยันแล้ว', 'white'),
         'ypp_rumor': ('ข่าวลือ · ยังไม่ยืนยัน', 'pink'), 'ypp_no': ('ไม่พบในหน้าทางการ', 'pink'),
         'heat_25': ('ค่าวัดจริง', 'white'), 'heat_noaa': ('ค่าวัดจริง', 'white'), 'heat_warm': ('ค่าวัดจริง', 'white')}
SRC = {'ypp_no': 'เช็ก YouTube Help · 3 ธ.ค. 2026', 'ac_fifa': 'ที่มา: AFC (รอ FIFA อนุมัติ)', 'art_orion': 'ภาพ: NASA/SpaceX · ที่มา: NASA',
       'art_landers': 'ภาพ: NASA · ที่มา: NASA', 'art_spacex': 'ภาพ: NASA (SpaceX Starship HLS)',
       'art_blue': 'ภาพ: NASA (Blue Origin Blue Moon)', 'ecl_thai': 'ที่มา: timeanddate',
       'ecl_partial': 'ที่มา: timeanddate', 'ecl_evening': 'ที่มา: timeanddate', 'ecl_fly': 'ที่มา: timeanddate',
       'ecl_2009': 'ที่มา: NASA (Espenak)', 'heat_nino': 'ที่มา: NOAA', 'heat_noaa': 'ที่มา: NOAA',
       'heat_warm': 'ที่มา: NOAA 12 พ.ย. 2026', 'heat_25': 'ที่มา: NOAA 12 พ.ย. 2026', 'heat_met': 'ที่มา: Met Office',
       'heat_2027': 'ที่มา: Met Office', 'heat_record': 'ที่มา: Met Office', 'heat_2024': 'ที่มา: Met Office',
       'heat_forecast': 'ที่มา: Met Office', 'heat_fan': 'ที่มา: Met Office'}

for r0, r1, chip, badge, col, src in SECT:
    a, b = A[r0], A[r1]
    add(a, b, 'chip rank', E(chip))
    ids = [s['id'] for s in SHOTS[IDX[r0]:IDX[r1]]]
    # badge + source in runs of equal value so they pop only when they change
    for key, table, default, mk in (('badge', BADGE, (badge, col), lambda v: ('chip cert c-' + v[1], E(v[0]))),
                                    ('src', SRC, src, lambda v: ('src', E(v)))):
        run = None
        for sid in ids + [None]:
            v = table.get(sid, default) if sid else None
            if run and (v != run[0] or sid is None):
                cls, inner = mk(run[0])
                add(run[1], A[sid] if sid else b, cls, inner)
                run = None
            if sid and not run:
                run = (v, A[sid])

# ---- one on-screen line per shot (shotlist "ข้อความ/ตัวเลขบนจอ"); *x* = yellow, kind stamp = pink ----
SAY = {
    'tease': ('ข้อ *1* อาจโดนทุกคน', 'say'),
    'ac_saudi': ('ซาอุดีอาระเบีย', 'say'), 'ac_delay': ('เลื่อน!', 'stamp'),
    'ac_old': ('เดิม 7 ม.ค.–5 ก.พ. 2027', 'say'), 'ac_fifa': ('รอ FIFA อนุมัติ', 'stamp'),
    'ac_thai': ('ไทย', 'say'), 'ac_r16': ('ที่ 3 ดีๆ มีลุ้น *รอบ 16 ทีม*', 'say'),
    'art_name': ('ภารกิจ NASA', 'say'), 'art_moon': ('คนคิดว่า: *ลงดวงจันทร์?*', 'say'),
    'art_no': ('ไม่ใช่!', 'stamp'), 'art_crew': ('ลูกเรือ *4* คน', 'say'), 'art_orbit': ('บินวนรอบโลก', 'say'),
    'art_14': ('*~14 วัน* (ตามแผน)', 'say'), 'art_orion': ('ซ้อมต่อยาน *Orion*', 'say'),
    'art_spacex': ('SpaceX *Starship*', 'say'), 'art_blue': ('Blue Origin *Blue Moon*', 'say'),
    'art_iv': ('Artemis IV', 'say'), 'art_2028': ('*2028* = ลงจริง', 'say'),
    'art_delay': ('ยังไม่มีวันปล่อย = อาจเลื่อน', 'stamp'),
    'ypp_creator': ('สายทำช่อง', 'say'), 'ypp_feb': ('*1 ก.พ. 2027*', 'say'), 'ypp_money': ('หาเงินจากช่อง', 'say'),
    'ypp_studio': ('YouTube Studio', 'say'), 'ypp_accept': ('[ ยอมรับ ]', 'btn'),
    'ypp_rumor': ('ข่าวลือ: 8,000 ชม.?', 'stamp'), 'ypp_no': ('หน้าทางการ *ยังไม่มี*', 'say'),
    'ecl_dark': ('ฟ้ามืดกลางวัน', 'say'), 'ecl_egypt': ('อียิปต์', 'say'),
    'ecl_century': ('ยาวสุดในศตวรรษ', 'cross'), 'ecl_2009': ('2009: *6 นาที 39 วิ*', 'say'),
    'ecl_thai': ('ไทยไม่อยู่ในแนวเต็มดวง', 'say'), 'ecl_partial': ('เห็นแค่เสี้ยว', 'say'),
    'ecl_evening': ('กทม. สูงสุด *~18:26 น.*', 'say'), 'ecl_fly': ('บินไปดูเอง', 'say'),
    'heat_all': ('โดนทุกคน', 'stamp'), 'heat_nino': ('เอลนีโญแรงมาก', 'say'), 'heat_noaa': ('กลางแปซิฟิก', 'say'),
    'heat_25': ('*+2.5°C*', 'num'), 'heat_met': ('Met Office (อังกฤษ)', 'say'), 'heat_2027': ('*2027*', 'num'),
    'heat_record': ('ร้อนสุดเท่าที่เคยวัด?', 'say'), 'heat_forecast': ('คาดการณ์ ≠ เกิดจริง', 'stamp'),
    'heat_fan': ('ตุนพัดลม', 'say'), 'cta_type': ('ข้อไหนอยากเห็นสุด?', 'say'), 'loop': ('พิมพ์เลขมา!', 'stamp'),
}


def em(s):
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', E(s))


for sid, (txt, kind) in SAY.items():
    a = A[sid] + (0.05 if kind != 'stamp' else 0.12)
    add(a, B[sid], 'say k-' + kind, em(txt))

# 6:23 counter on the totality close-up: counts 0:00 -> 6:23 while "หกนาที 23 วินาที" is spoken
t623 = word('หกนาที', A['ecl_623'] - 2)
add(A['ecl_623'] + 0.02, B['ecl_623'], 'say k-num ctr623', '<b id="c623">0 นาที 00 วิ</b>')

# rank cards (big) on each r# shot
for rid, n, name in (('r5', 5, 'เอเชียนคัพ 2027'), ('r4', 4, 'Artemis III'), ('r3', 3, 'YouTube YPP'),
                     ('r2', 2, 'สุริยุปราคา 2 ส.ค. 2027'), ('r1', 1, '2027 อาจร้อนสุด')):
    add(A[rid] + 0.03, B[rid], 'rankcard', f'<div class="rk-n">#{n}</div><div class="rk-t">{E(name)}</div>')

# ---- graphic slots ----
G = {}
w23, w21 = word('23ธันวา', A['ac_dates'] - 0.5), word('21มกรา', A['ac_end'] - 0.5)
G['ac_dates'] = ('assets/gbg_dates.jpg', f'''
<div class="gcard">
 <div class="g-row old"><span class="g-k">เดิม</span><span class="g-v">7 ม.ค.–5 ก.พ. 2027</span><i class="strike" data-t="{A['ac_dates']:.3f}"></i></div>
 <div class="g-row new gp" data-t="{w23:.3f}"><span class="g-k">ใหม่</span><span class="g-v"><em>23 ธ.ค. 2027</em></span></div>
</div>''')
G['ac_end'] = ('assets/gbg_dates.jpg', f'''
<div class="gcard">
 <div class="g-row"><span class="g-k">เริ่ม</span><span class="g-v"><em>23 ธ.ค. 2027</em></span></div>
 <div class="g-arrow gp" data-t="{A['ac_end']:.3f}">↓</div>
 <div class="g-row gp" data-t="{w21:.3f}"><span class="g-k">จบ</span><span class="g-v"><em>21 ม.ค. 2028</em></span></div>
</div>''')
rows = [('Japan', 'ญี่ปุ่น', word('ญี่ปุ่น', A['ac_thai'])), ('Qatar', 'กาตาร์', word('กาตาร์', A['ac_thai'])),
        ('Thailand', 'ไทย', A['ac_group']), ('Indonesia', 'อินโดนีเซีย', word('อินโดนีเซีย', A['ac_thai']))]
G['ac_group'] = ('assets/gbg_group.jpg', '<div class="gcard grp"><div class="g-h">กลุ่ม F</div>' + ''.join(
    f'<div class="g-row gp{" me" if c == "Thailand" else ""}" data-t="{max(t, A["ac_group"]):.3f}"><img class="flag" src="assets/flag-{c}.png" alt=""/>'
    f'<span class="g-v">{n}</span></div>' for c, n, t in rows) + '</div>')
G['ypp_deadline'] = ('assets/gbg_deadline.jpg', f'''
<div class="gcard">
 <div class="g-row"><span class="g-v">กด <b class="btn">ยอมรับ</b> ก่อน</span></div>
 <div class="g-row gp" data-t="{A['ypp_deadline']:.3f}"><span class="g-v"><em>31 ม.ค. 2027</em></span></div>
 <div class="g-row gp small" data-t="{A['ypp_deadline'] + 0.45:.3f}"><span class="g-v">มีผล 1 ก.พ. 2027</span></div>
</div>''')
w2114 = word('2114', A['ecl_2114'] - 0.5)
G['ecl_2114'] = ('assets/gbg_2114.jpg', f'''
<div class="gcard tl">
 <div class="g-h">ครั้งหน้าที่นานกว่า</div>
 <div class="tl-bar"><i class="tl-fill" data-a="{A['ecl_2114']:.3f}" data-b="{w2114:.3f}"></i></div>
 <div class="tl-ends"><span>2027</span><span class="gp" data-t="{w2114:.3f}"><em>2114</em></span></div>
</div>''')
G['heat_2024'] = ('assets/gbg_2024.jpg', f'''
<div class="gcard bars">
 <div class="bar b24"><i class="bf" data-a="{A['heat_2024']:.3f}" data-h="190"></i><span class="bl">2024<br/><small>ร้อนสุดตอนนี้</small></span></div>
 <div class="bar b27"><i class="bf dash" data-a="{word('2024', A['heat_2024'] - 0.5):.3f}" data-h="240"></i><span class="bl"><em>2027</em><br/><small>คาดว่าแซง?</small></span></div>
 <div class="g-note">คาดการณ์ · ไม่มีตัวเลข</div>
</div>''')
tiles = [(1, 'ร้อน'), (2, 'คราส'), (3, 'YouTube'), (4, 'Artemis'), (5, 'เอเชียนคัพ')]
G['cta'] = ('assets/tile2.jpg', '<div class="tiles">' + ''.join(
    f'<div class="tile gp" data-t="{A["cta"] + 0.06 * k:.3f}"><img src="assets/tile{n}.jpg" alt=""/><b>{n}</b><span>{E(t)}</span></div>'
    for k, (n, t) in enumerate(tiles)) + '</div>')

CSS = '''
/* ---- EPISODE CSS (epgfx.py): user caption spec colours ---- */
#root{--accent:#FFE600;--accent2:#FF2E63;--stamp:#FF2E63}
.cap{top:1150px}
#epl{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:55;pointer-events:none}
#epl .it{position:absolute;opacity:0;white-space:nowrap;font-family:var(--font),sans-serif}
.chip{top:300px;font-weight:900;font-size:40px;line-height:1;padding:12px 22px 14px;border-radius:16px;box-shadow:0 0 0 5px #000,0 10px 24px rgba(0,0,0,.45)}
.chip.rank{right:170px;left:auto;background:#000;color:#fff;transform-origin:100% 0}
.chip.cert{left:116px;transform-origin:0 0}
.c-pink{background:#FF2E63;color:#fff}.c-white{background:#fff;color:#000}.c-yellow{background:#FFE600;color:#000}
.src{left:0;width:1080px;text-align:center;top:378px;font-weight:700;font-size:32px;color:#fff;-webkit-text-stroke:8px #000;paint-order:stroke fill;transform-origin:50% 50%}
.say{left:0;width:1080px;text-align:center;top:965px;font-weight:900;font-size:64px;line-height:1.2;color:#fff;-webkit-text-stroke:15px #000;paint-order:stroke fill;transform-origin:50% 50%}
.say em{font-style:normal;color:#FFE600}
.say.k-stamp{left:50%;width:auto;transform-origin:50% 50%;background:#FF2E63;color:#fff;-webkit-text-stroke:0;padding:8px 34px 16px;border-radius:18px;box-shadow:0 0 0 7px #000,0 16px 30px rgba(0,0,0,.5)}
.say.k-btn{left:50%;width:auto;background:#FFE600;color:#000;-webkit-text-stroke:0;padding:8px 40px 16px;border-radius:60px;box-shadow:0 0 0 7px #000}
.say.k-num{font-size:150px;-webkit-text-stroke:24px #000;top:880px}
.say.k-num em{color:#FFE600}
.say.k-cross{color:#fff}
.say.k-cross:after{content:'';position:absolute;left:12%;right:12%;top:52%;height:16px;background:#FF2E63;box-shadow:0 0 0 5px #000;transform:rotate(-4deg)}
.ctr623 b{font-weight:900;color:#FFE600;font-variant-numeric:tabular-nums;font-size:120px}
.rankcard{left:0;width:1080px;top:470px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 50%}
.rk-n{font-weight:900;font-size:300px;line-height:1;color:#FFE600;-webkit-text-stroke:30px #000;paint-order:stroke fill;text-shadow:0 18px 0 rgba(0,0,0,.45)}
.rk-t{margin-top:6px;font-weight:900;font-size:76px;color:#fff;background:#FF2E63;padding:6px 34px 16px;border-radius:20px;box-shadow:0 0 0 7px #000;transform:rotate(-3deg)}
/* graphic slots */
.gbg{position:absolute;left:-40px;top:-40px;width:1160px;height:2000px;object-fit:cover;filter:blur(16px) brightness(.55) saturate(1.2)}
.gcard{position:absolute;left:120px;width:840px;top:540px;background:rgba(0,0,0,.78);border-radius:40px;box-shadow:0 0 0 8px #fff,0 0 0 15px #000,0 30px 60px rgba(0,0,0,.6);
  padding:40px 40px 46px;display:flex;flex-direction:column;align-items:center;gap:22px;font-family:var(--font),sans-serif;color:#fff}
.g-h{font-weight:900;font-size:76px;color:#FFE600}
.g-row{position:relative;display:flex;align-items:center;gap:26px;font-weight:900;font-size:66px;white-space:nowrap}
.g-row.small{font-size:50px;color:#fff}
.g-k{font-size:44px;background:#fff;color:#000;padding:4px 18px 10px;border-radius:12px}
.g-row em,.tl-ends em,.bl em{font-style:normal;color:#FFE600}
.g-row.old{color:#ddd}
.strike{position:absolute;left:-8px;top:52%;height:14px;width:0;background:#FF2E63;box-shadow:0 0 0 4px #000;transform:rotate(-3deg)}
.g-arrow{font-size:90px;font-weight:900;color:#FF2E63;line-height:1}
.grp{top:520px;gap:8px;padding:16px 40px 22px}
.grp .g-h{font-size:60px}
.grp .g-row{font-size:54px}
.grp .flag{width:90px;height:60px}
.grp .g-row{width:700px;padding:3px 24px;border-radius:20px;background:rgba(255,255,255,.08)}
.grp .g-row.me{background:#FFE600;color:#000;box-shadow:0 0 0 6px #000}
.flag{width:120px;height:80px;object-fit:cover;border-radius:10px;box-shadow:0 0 0 4px #000}
.btn{display:inline-block;background:#FFE600;color:#000;padding:2px 26px 10px;border-radius:50px;box-shadow:0 0 0 5px #000}
.tl .tl-bar{position:relative;width:740px;height:34px;border-radius:20px;background:rgba(255,255,255,.2);box-shadow:0 0 0 5px #000}
.tl-fill{position:absolute;left:0;top:0;height:34px;width:0;border-radius:20px;background:linear-gradient(90deg,#FFE600,#FF2E63)}
.tl-ends{width:760px;display:flex;justify-content:space-between;font-weight:900;font-size:80px}
.bars{flex-direction:row;align-items:flex-end;justify-content:center;gap:90px;height:470px;top:520px;padding-top:90px;padding-bottom:150px}
.bar{position:relative;width:220px;height:240px;display:flex;align-items:flex-end;justify-content:center}
.bf{display:block;width:220px;height:0;border-radius:24px 24px 0 0;background:#fff;box-shadow:0 0 0 6px #000}
.bf.dash{background:repeating-linear-gradient(45deg,#FF2E63 0 26px,#ff6b8f 26px 52px)}
.bl{position:absolute;bottom:-140px;left:50%;transform:translateX(-50%);text-align:center;font-weight:900;font-size:60px;line-height:1.05;white-space:nowrap}
.bl small{font-size:34px;font-weight:700}
.g-note{position:absolute;top:20px;left:0;width:100%;text-align:center;font-size:34px;font-weight:700;color:#FFE600}
.tiles{position:absolute;left:120px;top:440px;width:840px;display:flex;flex-wrap:wrap;gap:24px;justify-content:center}
.tile{position:relative;width:230px;height:260px;border-radius:26px;overflow:hidden;box-shadow:0 0 0 6px #fff,0 0 0 11px #000}
.tile img{width:100%;height:100%;object-fit:cover}
.tile b{position:absolute;left:14px;top:4px;font-size:90px;font-weight:900;color:#FFE600;-webkit-text-stroke:12px #000;paint-order:stroke fill}
.tile span{position:absolute;left:0;bottom:14px;width:100%;text-align:center;font-weight:900;font-size:40px;color:#fff;-webkit-text-stroke:9px #000;paint-order:stroke fill}
.gp{opacity:0}
'''

JS = '''
// EPISODE MOTION (epgfx.py): overlay items + graphic slots, all functions of t (seek-safe)
const EPI=[...document.querySelectorAll('#epl .it')].map(el=>({el,a:+el.dataset.a,b:+el.dataset.b}));
const GP=[...document.querySelectorAll('.gp')].map(el=>({el,t:+el.dataset.t}));
const STR=[...document.querySelectorAll('.strike')].map(el=>({el,t:+el.dataset.t}));
const TLF=[...document.querySelectorAll('.tl-fill')].map(el=>({el,a:+el.dataset.a,b:+el.dataset.b}));
const BF=[...document.querySelectorAll('.bf')].map(el=>({el,a:+el.dataset.a,h:+el.dataset.h}));
const C623=document.getElementById('c623'), T623=%%T623%%;
function pop6(u){const f=u*30; return f<4?0.55+0.57*eo(f/4):(f<6?1.12-0.12*eio((f-4)/2):1);}
function episode(t){
  EPI.forEach(o=>{const on=t>=o.a&&t<o.b; if(!on){o.el.style.opacity='0';return;}
    const u=t-o.a, out=clamp((o.b-t)/0.08), k=pop6(u);
    const base=o.el.classList.contains('k-stamp')||o.el.classList.contains('k-btn')?'translateX(-50%) rotate(-4deg) ':'';
    o.el.style.opacity=f2(Math.min(clamp(u/0.04),out)); o.el.style.transform=base+`scale(${k.toFixed(4)})`;});
  GP.forEach(o=>{const u=t-o.t; o.el.style.opacity=f2(clamp(u/0.04)); o.el.style.transform=`scale(${(u<0?0.55:pop6(u)).toFixed(4)})`;});
  STR.forEach(o=>{o.el.style.width=(106*eo((t-o.t-0.15)/0.3)).toFixed(1)+'%';});
  TLF.forEach(o=>{o.el.style.width=(100*eio((t-o.a)/Math.max(0.3,o.b-o.a))).toFixed(2)+'%';});
  BF.forEach(o=>{o.el.style.height=(o.h*eo((t-o.a)/0.6)).toFixed(1)+'px';});
  if(C623){const u=clamp((t-T623)/1.3), s=Math.round(383*eo(u)); C623.textContent=`${Math.floor(s/60)} นาที ${String(s%60).padStart(2,'0')} วิ`;}
}
'''

p = HERE / 'index.html'
page = p.read_text(encoding='utf-8')
if 'id="epl"' in page:
    raise SystemExit('epgfx: index.html already has episode graphics: rerun build_index.py first')
layer = '<div id="epl" data-motion-blur="off">\n' + '\n'.join(
    f'<div class="it {c}" data-a="{a}" data-b="{b}"{(" style=" + chr(34) + st + chr(34)) if st else ""}>{inner}</div>'
    for a, b, c, inner, st in sorted(items)) + '\n</div>\n'
page = page.replace('<div id="tshade"></div>', layer + '<div id="tshade"></div>', 1)
for sid, (bg, inner) in G.items():
    slot = f'<div class="gslot" id="g-{sid}"></div>'
    if slot not in page:
        raise SystemExit(f'epgfx: slot #g-{sid} missing (plate "graphic" in episode.json?)')
    page = page.replace(slot, f'<div class="gslot" id="g-{sid}"><img class="gbg" src="{bg}" alt=""/>{inner}</div>', 1)
page = page.replace('</style></head>', CSS + '</style></head>', 1)
assert 'function episode(t){}' in page
page = page.replace('function episode(t){}', JS.replace('%%T623%%', f'{t623:.3f}'), 1)
p.write_text(page, encoding='utf-8')
print(f'epgfx: {len(items)} overlay items, {len(G)} graphic slots; 6:23 counter from {t623:.2f} s')
