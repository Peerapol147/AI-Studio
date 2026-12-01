"""templates/brainrot-v3/build_index.py: one template, two looks from look.json; refuses a missing look/beat."""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIX = ROOT / 'tests' / 'fixtures' / 'v3'
V3 = ROOT / 'templates' / 'brainrot-v3'
LOOK_A = {'palette': 'sunrise-coral', 'font': 'prompt', 'caption': 'box', 'opening': 'pov', 'transition': 'slide',
          'music_mood': 'lofi', 'voice': 'liam', 'music_file': 'music-a.mp3'}
LOOK_B = {'palette': 'ocean-teal', 'font': 'noto', 'caption': 'pop', 'opening': 'number', 'transition': 'flash',
          'music_mood': 'cinematic', 'voice': 'liam', 'music_file': None}


def project(tmp_path, look, shots=None, episode=None):
    proj = tmp_path / 'projects' / '2026-11-22-knowledge-x'
    video = proj / 'video'
    video.mkdir(parents=True)
    for f in ('build_index.py', 'index.html.tpl'):
        shutil.copy(V3 / f, video / f)
    ep = json.loads((FIX / 'episode.json').read_text())
    ep.update(episode or {})
    (video / 'episode.json').write_text(json.dumps(ep, ensure_ascii=False))
    (proj / 'assets' / 'audio').mkdir(parents=True)
    shutil.copy(FIX / 'words.json', proj / 'assets' / 'audio' / 'words.json')
    (proj / 'shots.json').write_text(shots if shots is not None else (FIX / 'shots.json').read_text())
    if look is not None:
        (proj / 'look.json').write_text(json.dumps(look))
    r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'shot_times.py'), str(proj), 'th'], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return proj, video


def build(video):
    env = {**os.environ, 'AI_STUDIO_ROOT': str(ROOT)}
    return subprocess.run([sys.executable, 'build_index.py'], cwd=video, capture_output=True, text=True, env=env)


def test_two_looks_differ(tmp_path):
    pages = []
    for name, look in (('a', LOOK_A), ('b', LOOK_B)):
        proj, video = project(tmp_path / name, look, episode={'kicker': '86%'} if look['opening'] == 'number' else None)
        r = build(video)
        assert r.returncode == 0, r.stderr
        pages.append((video / 'index.html').read_text())
    a, b = pages
    for p in pages:
        assert '%%' not in p and p.count('class="clip cap"') == 11 and p.count('<video ') == 6
    assert 'cap-box op-pov' in a and "--accent:#FFD23F" in a and "--font:'Prompt'" in a and 'music-a.mp3' in a
    assert 'cap-pop op-number' in b and "--accent:#5CF2E3" in b and "--font:'Noto Sans Thai'" in b
    assert re.search(r'class="kick num" style="font-size:\d+px">86%<', b) and 'no music_file' in b
    assert '"transition": "slide"' in a and '"transition": "flash"' in b
    # loop shot replays the hook plate and ends on the hook in-point (1.0 s) = frame 0
    loop = re.search(r'<video id="v-loop"[^>]*data-start="([\d.]+)"[^>]*data-media-start="([-\d.]+)"', a)
    assert loop and abs(float(loop.group(2)) - (1.0 - (8.0 - float(loop.group(1))))) < 1e-6
    assert 'id="g-share"' in a                                  # graphic slot for the editor


def test_missing_look_and_bad_axis_refused(tmp_path):
    proj, video = project(tmp_path / 'a', None)
    r = build(video)
    assert r.returncode != 0 and 'tools/look.py pick' in r.stderr
    (proj / 'look.json').write_text(json.dumps({**LOOK_A, 'caption': 'comic'}))
    r = build(video)
    assert r.returncode != 0 and "caption='comic'" in r.stderr


def test_shot_without_beat_and_number_without_kicker_refused(tmp_path):
    shots = json.loads((FIX / 'shots.json').read_text())
    del shots['shots'][2]['beat']
    proj, video = project(tmp_path / 'a', LOOK_A, shots=json.dumps(shots, ensure_ascii=False))
    r = build(video)
    assert r.returncode != 0 and 'shot explain: beat None' in r.stderr
    proj, video = project(tmp_path / 'b', LOOK_B, episode={'kicker': None})
    r = build(video)
    assert r.returncode != 0 and 'kicker' in r.stderr


def _lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def test_every_palette_keeps_text_readable():
    """Text drawn on a flat colour in the template (box/card captions and titles, accent chips) >= 4.5:1 (WCAG AA).
    Caught: mint-paper / retro-cream + box caption was white on white."""
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())
    bad = []
    for name, p in cat['palette'].items():
        pairs = {'box/card text on panel': (p['panel_text'], p['panel']),
                 'chip text (ink) on accent': (p['ink'], p['accent'])}
        for what, (fg, bg) in pairs.items():
            if contrast(fg, bg) < 4.5:
                bad.append(f'{name}: {what} {fg} on {bg} = {contrast(fg, bg):.2f}')
    assert not bad, bad
    tpl = (V3 / 'index.html.tpl').read_text()
    assert 'color:var(--paneltext)' in tpl and 'color:var(--text)}' not in tpl.split('.cap-box .cap>span{')[1].split('\n')[0]


def test_cover_layout_class(tmp_path):
    proj, video = project(tmp_path, {**LOOK_A, 'cover': 'tilt'})
    assert build(video).returncode == 0
    page = (video / 'index.html').read_text()
    assert 'op-pov cv-tilt' in page and '--paneltext:' in page


def _effective_title_colours(p, opening, cover):
    """(fg, bg) pairs a viewer sees for the frame-0 title in index.html.tpl, per opening x cover.
    Lines stroked with ink (stroke cover/default) are readable on any plate, so only flat-colour pairs are listed."""
    pairs = []
    if opening == 'midstory':
        pairs.append(('title line ink on accent plate', p['ink'], p['accent']))
        if cover == 'card':
            pairs.append(('highlight accent on ink', p['accent'], p['ink']))
    elif cover == 'card':
        pairs.append(('title line panel_text on panel', p['panel_text'], p['panel']))
        pairs.append(('highlight ink on accent', p['ink'], p['accent']))
    return pairs


def test_every_opening_cover_palette_title_readable():
    """Caught (review v3.1): midstory + card drew white panel_text on the yellow accent plate (1.3-1.4:1)."""
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())
    opts = lambda ax: [k for k in cat[ax] if not k.startswith('_')]
    bad = []
    for pal in opts('palette'):
        p = cat['palette'][pal]
        for op in opts('opening'):
            for cv in opts('cover'):
                for what, fg, bg in _effective_title_colours(p, op, cv):
                    if contrast(fg, bg) < 4.5:
                        bad.append(f'{pal}/{op}/{cv}: {what} = {contrast(fg, bg):.2f}')
    assert not bad, bad
    tpl = (V3 / 'index.html.tpl').read_text()
    # the template really applies those colours for midstory + card (rule after .cv-card, so it wins)
    assert '.op-midstory.cv-card #title .tl{color:var(--ink)}' in tpl
    assert tpl.index('.op-midstory.cv-card #title em') > tpl.index('.cv-card #title em')
    assert 'color:var(--accent);background:var(--ink)' in tpl.split('.op-midstory.cv-card #title em')[1].split('}')[0]


def test_cover_text_must_match_frame0_title(tmp_path):
    proj, video = project(tmp_path / 'a', {**LOOK_A, 'cover_text': 'ข้อความอื่น'})
    r = build(video)
    assert r.returncode != 0 and 'cover_text' in r.stderr
    proj, video = project(tmp_path / 'b', {**LOOK_A, 'cover_text': 'ตัวอย่าง หน้าตาใหม่?'})
    assert build(video).returncode == 0


def test_caption_shown_vs_transcribed_alias(tmp_path):
    """stomach-growl: scribe spelled โครกคราก as คร่ำคร่าก -> caption "shown|heard" shows the script word, times it by the transcript."""
    ep = json.loads((FIX / 'episode.json').read_text())
    caps = list(ep['caps'])
    caps[1] = 'สะกดตามบท|หน้าตาใหม่'
    proj, video = project(tmp_path / 'a', LOOK_A, episode={'caps': caps})
    r = build(video)
    assert r.returncode == 0, r.stderr
    page = (video / 'index.html').read_text()
    assert 'สะกดตามบท' in page and 'หน้าตาใหม่</span>' not in page and '|' not in re.findall(r'class="clip cap"[^>]*><span[^>]*>([^<]*)', page)[1]
    caps[1] = 'สะกดตามบท'                                   # without the alias it is not in words.json -> refused, hint shown
    proj, video = project(tmp_path / 'b', LOOK_A, episode={'caps': caps})
    r = build(video)
    assert r.returncode != 0 and 'shown|as transcribed' in r.stderr


def test_title_size_from_width_not_letter_count():
    """1.9 x 880/n overflowed (stomach-growl). Template CSS keeps Thai stacked marks clear of the line above."""
    tpl = (V3 / 'index.html.tpl').read_text()
    lh = float(re.search(r'#title \.tl\{[^}]*line-height:([\d.]+)', tpl).group(1))
    assert lh >= 1.35
    assert '#title .tl em{display:inline-block;line-height:1.12;padding-top:.38em;padding-bottom:.24em}' in tpl
    src = (V3 / 'build_index.py').read_text()
    assert '880 / max(1, n) * 1.9' not in src and 'def line_ems' in src


def test_title_min_size_every_look_and_refuse_too_long(tmp_path):
    """review v3.3: number + card squeezed the question to 31 px. Two-line Thai titles must stay >= 72 px in every
    opening x cover; a title that cannot fit is refused with advice, never shrunk silently."""
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())
    opts = lambda ax: [k for k in cat[ax] if not k.startswith('_')]
    i = 0
    for op in opts('opening'):
        for cv in opts('cover'):
            i += 1
            proj, video = project(tmp_path / f'p{i}', {**LOOK_A, 'opening': op, 'cover': cv},
                                  episode={'title': ['*ท้องร้อง*', 'ทั้งที่เพิ่งกินข้าว?'], 'kicker': '70%' if op == 'number' else 'ถ้าเป็นคุณ: ก'})
            r = build(video)
            assert r.returncode == 0, (op, cv, r.stderr)
            sizes = [int(x) for x in re.findall(r'class="tl" style="font-size:(\d+)px"', (video / 'index.html').read_text())]
            assert min(sizes) >= 72, (op, cv, sizes)
    proj, video = project(tmp_path / 'long', {**LOOK_A, 'opening': 'number', 'cover': 'card'},
                          episode={'title': ['ทั้งที่เพิ่งกินข้าวเสร็จไปเมื่อกี้', 'ทำไมท้องยังร้องโครกครากดังลั่น', 'ทั้งห้องประชุมได้ยินหมด?'], 'kicker': '70%'})
    r = build(video)
    assert r.returncode != 0 and 'min 60 px' in r.stderr and 'shorten' in r.stderr


def test_caption_alias_malformed_refused(tmp_path):
    for bad in ('หน้าตาใหม่|', '|หน้าตาใหม่', 'a|b|c'):
        ep = json.loads((FIX / 'episode.json').read_text())
        caps = list(ep['caps']); caps[1] = bad
        proj, video = project(tmp_path / str(abs(hash(bad))), LOOK_A, episode={'caps': caps})
        r = build(video)
        assert r.returncode != 0 and 'exactly "shown|as transcribed"' in r.stderr, (bad, r.stderr)


def test_frame0_title_every_opening_cover_itch_regression(tmp_path):
    """itch 2026-11-27: pov + tilt + sarabun built a 3-line title at 65 px, left-aligned top (editor had to hand-fix 116 px
    centred). Every opening x cover must build the itch title >= 60 px (3 lines; 72 for 2) and pov/tilt now >= 80 px;
    no opening may left-align the title. Browser check of the size on screen + centring: tests/test_title_fit_v3.py."""
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())
    opts = lambda ax: [k for k in cat[ax] if not k.startswith('_')]
    itch = ['เวลาเกาแก้คัน', 'เรากำลังทำให้', 'ตัวเอง*เจ็บ*นะ']
    got, i = {}, 0
    for op in opts('opening'):
        for cv in opts('cover'):
            i += 1
            proj, video = project(tmp_path / f'p{i}', {**LOOK_A, 'font': 'sarabun', 'opening': op, 'cover': cv},
                                  episode={'title': itch, 'kicker': '70%' if op == 'number' else 'ถ้าเป็นคุณ: โดนยุงกัด'})
            r = build(video)
            assert r.returncode == 0, (op, cv, r.stderr)
            got[op, cv] = [int(x) for x in re.findall(r'class="tl" style="font-size:(\d+)px"', (video / 'index.html').read_text())]
            assert len(got[op, cv]) == 3 and min(got[op, cv]) >= 60, (op, cv, got[op, cv])
    assert min(got['pov', 'tilt']) >= 80, got['pov', 'tilt']          # was 65
    tpl = (V3 / 'index.html.tpl').read_text()
    assert 'align-items:flex-start' not in tpl and 'text-align:left' not in tpl


def test_camera_speed_follows_real_shot_length(tmp_path):
    """dev v3.7 (user: "motion เมื่อก่อนสวยและเรียงจังหวะดีกว่านี้"): v3 moved only hook/twist; every other shot crept an
    8 % smootherstep push that stood still at both ends. Now every shot gets camera() from its real length: shorter =
    faster push, push never below 40 % of its mean speed before the next cut, drift on every shot, hook/twist stronger."""
    proj, video = project(tmp_path / 'a', LOOK_A)
    r = build(video)
    assert r.returncode == 0, r.stderr
    page = (video / 'index.html').read_text()
    data = json.loads(re.search(r'const D=(\{.*?\}), DUR=', page).group(1))
    moving = [s for s in data['sc'] if not s['still']]
    assert moving
    for s in moving:
        c, d = s['cam'], s['b'] - s['a']
        assert c['k0'] >= 1.04 and c['dr'] >= 10 and abs(c['pan']) >= 20 and abs(c['r0']) >= 0.6 and c['r0'] == -c['r1']   # edge-safe, drifts
        speed = (c['k1'] - c['k0']) / d
        assert speed >= 0.02, (s['id'], d, speed)                  # >= 2 %/s mean push on a <= 4 s shot
        assert 0.4 * speed * 1080 / 30 > 0.2                        # slowest moment still moves > 0.2 px/frame at the edge
    # the rule itself: shorter shot = faster, longer = more push but slower; fast beats stronger
    src = (V3 / 'build_index.py').read_text()
    ns = {'FAST': ('hook', 'twist')}
    exec(re.search(r'(def camera\(.*?\n)(?=\n\ndef )', src, re.S).group(1), ns)
    cam = ns['camera']
    sp = lambda d, beat='explain': (cam(d, beat, 1)['k1'] - cam(d, beat, 1)['k0']) / d
    assert sp(0.8) > sp(1.5) > sp(3.0) > sp(5.0) > 0.02
    assert cam(5.0, 'explain', 1)['k1'] - cam(5.0, 'explain', 1)['k0'] > cam(1.0, 'explain', 1)['k1'] - cam(1.0, 'explain', 1)['k0']
    assert sp(1.5, 'twist') > sp(1.5, 'explain') and cam(1, 'hook', 0)['dr'] > cam(1, 'setup', 0)['dr']
    assert cam(1, 'setup', 0)['r0'] == -cam(1, 'setup', 1)['r0']     # tilt direction alternates shot to shot
    tpl = (V3 / 'index.html.tpl').read_text()
    assert 'lerp(1.0,1.08,eio(uu))' not in tpl and 'const c=s.cam' in tpl
    assert sp(1.0) >= 0.095 and sp(2.0) >= 0.06 and all(cam(d, b, 0)['k1'] <= 1.22 for d in (1, 3, 9) for b in ('hook', 'setup'))


def test_hard_cuts_inside_a_beat_and_zoom_punch_on_key_words(tmp_path):
    """planning room v3.7 #18 (brainrot-v2 feel): inside one beat = hard cut (was a 0.1 s crossfade); beat change and
    hook/twist = the look's transition (look.py still rotates it); loop seam = match. Zoom punch on highlighted
    captions after the hook, >= 1.5 s apart; episode.json "punch": "off" turns it off."""
    shots = json.loads((FIX / 'shots.json').read_text())
    # two explain shots in a row -> the second one must enter with a hard cut
    ex = next(i for i, s in enumerate(shots['shots']) if s['beat'] == 'explain')
    shots['shots'][ex + 1]['beat'] = 'explain'
    proj, video = project(tmp_path / 'a', LOOK_A, shots=json.dumps(shots, ensure_ascii=False))
    r = build(video)
    assert r.returncode == 0, r.stderr
    page = (video / 'index.html').read_text()
    data = json.loads(re.search(r'const D=(\{.*?\}), DUR=', page).group(1))
    sc = data['sc']
    assert sc[0]['k'] == 'none' and sc[-1]['k'] == 'match'
    trans = []
    for prev, s in zip(sc, sc[1:-1]):
        if s['beat'] in ('hook', 'twist') or s['beat'] != prev['beat']:
            assert s['k'] not in ('cut', 'none', 'match'), (s['id'], s['k'])
            trans.append(s['k'])
        else:
            assert s['k'] == 'cut', (s['id'], s['k'])
    # v3.8 (user "รวมโมชั่นหลายๆแบบในคลิปเดียว"): the look's transition + 2 others rotate inside one clip
    assert 'slide' in trans and len(set(trans)) >= 2, trans
    assert any(s['k'] == 'cut' for s in sc)
    caps = json.loads((FIX / 'episode.json').read_text())['caps']
    assert any('*' in c for c in caps)
    p = [i['t'] for i in data['impacts']]          # dev v3.8: punch / shake / glitch mixed, >= 1.2 s apart
    assert p and all(b - a >= 1.2 for a, b in zip(p, p[1:])) and all(t >= data['hookEnd'] for t in p)
    assert not any(0 <= t - s['a'] < 0.3 for t in p for s in sc[1:])    # review Y5: never on top of a cut/transition
    sys_src = (V3 / 'build_index.py').read_text()
    ns = {'EP': {}, 'hashlib': __import__('hashlib')}
    exec(re.search(r'(PUNCH_GAP = .*?\n)(?=\n\ndef is_video)', sys_src, re.S).group(1), ns)
    assert ns['punches'](['*a*', '*b*', '*c*'], [2.0, 4.1, 6.0], 10.0, 1.0, cuts=[4.0, 8.0]) == [2.0, 6.0]
    many = ns['punches']([f'*w{i}*' for i in range(20)], [2.0 + 1.6 * i for i in range(20)], 60.0, 1.0)
    assert len(many) == 12 and many[0] == 2.0 and many[-1] == 2.0 + 1.6 * 19      # <= 12 a clip (v3.8), spread over it
    pf = data['punchFeel']
    assert 0.06 <= pf['amp'] <= 0.1 and 6 <= pf['decay'] <= 9 and 'D.punchFeel.amp' in (V3 / 'index.html.tpl').read_text()
    tpl = (V3 / 'index.html.tpl').read_text()
    assert "nx.k==='cut'" in tpl and 'const kind=' not in tpl and '(1+Math.cos(u*13))/2' in tpl
    proj, video = project(tmp_path / 'b', LOOK_A, episode={'punch': 'off'})
    assert build(video).returncode == 0
    page = (video / 'index.html').read_text()
    assert '"punch": []' in page and '"impacts": []' in page


def test_motion_v38_library(tmp_path):
    """dev v3.8 (user 2026-11-30 "ใส่ Motion ให้หลากหลาย มีลูกเล่นเยอะๆ"): word-by-word captions, fx events from
    episode.json (focus / counter / sticker / shake), split screen, 2.5D parallax on every still, fx set from look.json."""
    look = {**LOOK_A, 'transition': 'iris', 'caption': 'stroke',
            'fx': {'text': 'typewriter', 'hit': 'slam', 'impact': 'glitch', 'cut': ['kick', 'whip'], 'ramp': 'on', 'beat': 'edge', 'sticker': 'tag'}}
    ep = {'plates': {**json.loads((FIX / 'episode.json').read_text())['plates'],
                     'share': {'split': ['assets/b-v.mp4', 'assets/still.jpg'], 'labels': ['หนู', 'คน']},
                     'explain': {'src': 'assets/still.jpg', 'parallax': [0.5, 0.4, 0.3]}},
          'fx': [{'at': 'ช่วงอธิบาย', 'do': 'focus', 'x': 0.5, 'y': 0.4, 'r': 200},
                 {'at': '*ค้างภาพ*', 'do': 'counter', 'to': 33, 'suffix': '°C', 'label': 'ร้อนกว่ากรุงเทพ'},
                 {'at': 'หักมุม', 'do': 'sticker', 'icon': 'flame'}, {'at': 6.5, 'do': 'shake'}]}
    caps = json.loads((FIX / 'episode.json').read_text())['caps']
    ep['caps'] = [c if c != '*เฉลย*ตรงนี้' else '*เฉลย*ตรงนี้|เฉลยตรงนี้' for c in caps]     # shown|heard keeps its highlight
    proj, video = project(tmp_path / 'a', look, episode=ep)
    r = build(video)
    assert r.returncode == 0, r.stderr
    page = (video / 'index.html').read_text()
    data = json.loads(re.search(r'const D=(\{.*?\}), DUR=', page).group(1))
    assert data['fx']['text'][0] == 'typewriter' and 2 <= len(set(data['fx']['text'])) <= 3 and data['fx']['impact'] == 'glitch'
    assert data['fx']['hit'][0] != data['fx']['text'][0]
    assert len({tuple(x) for x in data['capStyle']}) >= 2          # word motion changes from shot to shot in one clip
    assert [e['do'] for e in data['events']] == ['focus', 'counter', 'sticker', 'shake']
    assert all(a['t'] <= b['t'] for a, b in zip(data['events'], data['events'][1:]))
    assert 'class="stk sty-tag"' in page
    assert 'class="fring"' in page and 'id="cn1"' in page and '#ic-flame' in page and 'id="ic-flame"' in page
    assert 'id="half-share-0"' in page and 'id="half-share-1"' in page and '>หนู<' in page
    assert 'id="pf-explain"' in page and 'mask-image:radial-gradient' in page
    # every caption word is its own box with its spoken time; highlighted words are "hit"
    assert page.count('class="w') > 11 and 'class="w hit"' in page
    assert 'function capWords' in page and 'url(#rgbx)' in page and "s.k==='iris'" in page
    assert 'fx: 4 events' in r.stdout
    assert '<em>เฉลย</em>ตรงนี้' in page and '*เฉลย*' not in page.split('id="caps"')[1].split('</div>\n</div>')[0]
    # a bad fx slot / unknown event / missing caption is refused
    for bad_look, bad_ep, msg in ((dict(look, fx={**look['fx'], 'text': 'wobble'}), ep, 'fx.text'),
                                  (look, {**ep, 'fx': [{'at': 'ช่วงอธิบาย', 'do': 'explode'}]}, '"do" must be'),
                                  (look, {**ep, 'fx': [{'at': 'ไม่มีคำนี้', 'do': 'focus'}]}, 'no caption'),
                                  (look, {**ep, 'fx': [{'at': 'หักมุม', 'do': 'counter'}]}, 'needs a number')):
        proj, video = project(tmp_path / f'b{len(msg)}{msg[:3]}', bad_look, episode=bad_ep)
        r = build(video)
        assert r.returncode != 0 and msg in r.stderr, r.stderr


def test_density_warns_on_empty_long_shot(tmp_path):
    """A long shot / a still with nothing but the camera = WARN (desert 2026-11-30: one diagram held 7.5 s)."""
    ep = {'punch': 'off', 'fx': []}
    proj, video = project(tmp_path / 'a', LOOK_A, episode=ep)
    r = build(video)
    assert r.returncode == 0
    assert 'is a still with no fx event' in r.stderr and 'fx events in' in r.stderr


def test_v38_r3_variety_rules(tmp_path):
    """review v3.8-B: box captions never typewriter (empty box), strong words move unlike the rest, a year counter does not
    roll through fake years, framed shots <= 3 / >= 3 apart / never the same picture twice, sticker spots rotate."""
    plates = json.loads((FIX / 'episode.json').read_text())['plates']
    plates = {k: (v if v != 'assets/b-v.mp4' or k == 'setup' else 'assets/c-v.mp4') for k, v in plates.items()}
    ep = {'plates': plates,
          'fx': [{'at': 'ช่วงอธิบาย', 'do': 'counter', 'to': 2020, 'label': 'ปี'},          # no "from" = would roll from 0
                 {'at': '*ค้างภาพ*', 'do': 'sticker', 'icon': 'flame'}, {'at': 'หักมุม', 'do': 'sticker', 'icon': 'star'}]}
    look = {**LOOK_A, 'caption': 'box', 'fx': {'text': ['typewriter', 'slam'], 'hit': ['slam'], 'impact': 'shake',
            'cut': ['kick'], 'ramp': 'off', 'beat': 'pulse', 'sticker': ['badge', 'tag'], 'camera': 'mixed', 'frame': 'polaroid'}}
    proj, video = project(tmp_path / 'a', look, episode=ep)
    r = build(video)
    assert r.returncode == 0, r.stderr
    page = (video / 'index.html').read_text()
    data = json.loads(re.search(r'const D=(\{.*?\}), DUR=', page).group(1))
    assert 'typewriter' not in data['fx']['text'] and data['fx']['hit'][0] != data['fx']['text'][0]
    ctr = next(e for e in data['events'] if e['do'] == 'counter')
    assert ctr['from'] == 2020 and 'looks like a year' in r.stderr
    fr = [s for s in data['sc'] if s['framed']]
    assert 1 <= len(fr) <= 3
    idx = [i for i, s in enumerate(data['sc']) if s['framed']]
    assert all(b - a >= 3 for a, b in zip(idx, idx[1:]))
    spots = re.findall(r'class="stk sty-\w+" id="fx\d" style="left:(\d+)px;top:(\d+)px"', page)
    assert len(spots) == 2 and spots[0] != spots[1]                       # default sticker spots rotate


def test_sticker_face_overlap_logic():
    """planning room 2026-12-01 ("พิมพ์มาเลย" sticker on the girl's face, demo r3 26.5 s): sticker box vs face boxes.
    Face detection itself (OpenCV Haar, strict) was checked on the demo cta plate: face 506-1003 x 515-1012 px."""
    src = (V3 / 'build_index.py').read_text()
    ns = {}
    exec(re.search(r'(def stk_box\(x, y\):.*?def hits_face\(box, faces\):\n[^\n]*\n)', src, re.S).group(1), ns)
    face = [(506 - 75, 515 - 75, 1003 + 75, 1012 + 75)]
    assert ns['hits_face'](ns['stk_box'](0.76 * 1080, 0.27 * 1920), face)        # top-right spot is on her face
    assert not ns['hits_face'](ns['stk_box'](0.22 * 1080, 0.44 * 1920), [(506, 515, 1003, 1012)])
    assert 'def faces_at' in src and 'moved off a face' in src


def test_transitions_by_meaning_and_zoom_in_every_clip(tmp_path):
    """user 2026-12-01: "ใส่ transition ในบางจังหวะที่เหมาะสม เช่น ซูม" -> episode.json "enter" sets a shot's entrance
    by meaning, zoom is in every clip's rotation, a zoom-through leaves the old shot rushing in; bad kinds refused."""
    shots = json.loads((FIX / 'shots.json').read_text())
    ex = next(i for i, s in enumerate(shots['shots']) if s['beat'] == 'explain')
    shots['shots'][ex + 1]['beat'] = 'explain'
    sj = json.dumps(shots, ensure_ascii=False)
    look = {**LOOK_A, 'transition': 'wipe'}
    proj, video = project(tmp_path / 'a', look, shots=sj, episode={'enter': {'twist': 'flash', 'cta': 'whip'}})
    r = build(video)
    assert r.returncode == 0, r.stderr
    page = (video / 'index.html').read_text()
    sc = json.loads(re.search(r'const D=(\{.*?\}), DUR=', page).group(1))['sc']
    k = {s['id']: s['k'] for s in sc}
    assert k['twist'] == 'flash' and k['cta'] == 'whip' and 'transitions:' in r.stdout
    tpl_rot = [s['k'] for s in sc[1:-1] if s['id'] not in ('twist', 'cta')]
    assert 'wipe' in tpl_rot or 'zoom' in tpl_rot
    assert "nx.k==='zoom'){ sc=1+0.8" in page                              # zoom-through on the outgoing shot
    src = (V3 / 'build_index.py').read_text()
    assert "(['zoom'] if LOOK['transition'] != 'zoom' else [])" in src     # zoom always in the rotation
    proj, video = project(tmp_path / 'b', look, shots=sj, episode={'enter': {'twist': 'explode'}})
    r = build(video)
    assert r.returncode != 0 and 'enter twist' in r.stderr


def test_enter_typos_hook_and_zoom_spacing(tmp_path):
    """review round 4: a typo in "enter" stops the build, enter on hook/loop = WARN (ignored), automatic zooms keep
    >= 3 s from any zoom and >= 2 shots from a director's enter; zooms last ~0.3 s."""
    proj, video = project(tmp_path / 'a', LOOK_A, episode={'enter': {'twsit': 'flash'}})
    r = build(video)
    assert r.returncode != 0 and "no shot 'twsit'" in r.stderr
    proj, video = project(tmp_path / 'b', LOOK_A, episode={'enter': {'hook': 'zoom', 'reveal': 'zoom'}})
    r = build(video)
    assert r.returncode == 0 and 'enter hook' in r.stderr and 'ignored' in r.stderr
    page = (video / 'index.html').read_text()
    sc = json.loads(re.search(r'const D=(\{.*?\}), DUR=', page).group(1))['sc']
    assert sc[0]['k'] == 'none' and next(s for s in sc if s['id'] == 'reveal')['k'] == 'zoom'
    zooms = [s['a'] for s in sc if s['k'] == 'zoom']
    assert all(b - a >= 3.0 for a, b in zip(zooms, zooms[1:])), zooms
    ri = next(i for i, s in enumerate(sc) if s['id'] == 'reveal')
    assert all(sc[j]['k'] != 'zoom' for j in (ri - 1, ri + 1) if 0 < j < len(sc) - 1)
    assert 'ZXF=0.3' in page


def test_one_label_system_thai_no_repeat_in_frame(tmp_path):
    """review round 4 (user "ฟอนต์บางช็อตไม่เข้า"): every label uses the one .lab style of the look's captions, Thai only,
    never repeats the caption on screen with it, stays inside the frame; box captions keep one box colour per line."""
    ok = {'fx': [{'at': 'ช่วงอธิบาย', 'do': 'sticker', 'icon': 'flame', 'label': 'ร้อนจี๋เลยนะ', 'x': 0.99, 'y': 0.3},
                 {'at': '*หักมุม*เร็ว', 'do': 'counter', 'to': 33, 'label': 'องศาตอนบ่าย'}]}
    proj, video = project(tmp_path / 'a', LOOK_A, episode=ok)
    r = build(video)
    assert r.returncode == 0, r.stderr
    page = (video / 'index.html').read_text()
    assert 'class="stk-lab lab"' in page and 'class="ctr-lab lab"' in page and 'class="kick pov lab acc"' in page
    x = int(re.search(r'class="stk sty-\w+" id="fx0" style="left:(\d+)px', page).group(1))
    assert x <= 1050 - 150                                    # x 0.99 pulled back inside the frame
    css = (V3 / 'fx.css').read_text() + (V3 / 'index.html.tpl').read_text()
    assert '.cap-box .lab{' in css and '.cap-box .cap em{color:var(--accent);background:none}' in css
    assert "scale(${(0.88+0.12*a)" in (V3 / 'fx.js').read_text()          # captions start near full size
    for bad, msg in (({'at': 'ช่วงอธิบาย', 'do': 'sticker', 'icon': 'flame', 'label': 'Cell'}, 'Thai only'),
                     ({'at': 'ช่วงอธิบาย', 'do': 'sticker', 'icon': 'flame', 'label': 'ช่วงอธิบาย'}, 'repeats the caption'),
                     ({'at': 'ช่วงอธิบาย', 'do': 'sticker', 'icon': 'flame', 'label': 'ยาวมาก' * 12}, 'shorten it')):
        proj, video = project(tmp_path / f'b{len(msg)}', LOOK_A, episode={'fx': [bad]})
        r = build(video)
        assert r.returncode != 0 and msg in r.stderr, r.stderr
    proj, video = project(tmp_path / 'c', LOOK_A, episode={'kicker': 'POV: ทดสอบ'})
    r = build(video)
    assert r.returncode != 0 and 'kicker' in r.stderr


def test_polish_abbreviations_units_bounce_zoom(tmp_path):
    """review round 5: one whitelist of science abbreviations (looks.json label_abbr) for labels, counter prefix/suffix;
    °F and Latin units refused; bounce stays in the caption box; zoom keeps the old shot rushing in (no fade)."""
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())
    assert 'DNA' in cat['label_abbr']['ok'] and 'km' not in cat['label_abbr']['ok']
    good = {'fx': [{'at': 'ช่วงอธิบาย', 'do': 'sticker', 'icon': 'dna', 'label': 'DNA ของลิง'},
                   {'at': '*หักมุม*เร็ว', 'do': 'counter', 'to': 33, 'suffix': '°C', 'label': 'องศาตอนบ่าย'}]}
    proj, video = project(tmp_path / 'a', LOOK_A, episode=good)
    r = build(video)
    assert r.returncode == 0, r.stderr
    for bad, msg in (({'at': 'ช่วงอธิบาย', 'do': 'counter', 'to': 92, 'suffix': '°F'}, "suffix '°F'"),
                     ({'at': 'ช่วงอธิบาย', 'do': 'counter', 'to': 5, 'suffix': ' km'}, "suffix ' km'"),
                     ({'at': 'ช่วงอธิบาย', 'do': 'sticker', 'icon': 'dna', 'label': 'Cell'}, "'Cell'")):
        proj, video = project(tmp_path / f'b{len(msg)}', LOOK_A, episode={'fx': [bad]})
        r = build(video)
        assert r.returncode != 0 and msg in r.stderr, r.stderr
    js = (V3 / 'fx.js').read_text()
    assert "translateY(${f2(-22*(1-a))}px)" in js and '-110*(1-a)' not in js
    tpl = (V3 / 'index.html.tpl').read_text()
    assert "nx.k==='zoom'){ sc=1+0.8*eio((t-end)/ZXF); }" in tpl and 'o=eio(u/0.24)' in tpl
    assert 'ถ้าเป็นคุณ:' in (V3 / 'build_index.py').read_text()
    assert '<div id="caps" data-motion-blur="off">' in tpl and '<div id="title" data-motion-blur="off">' in tpl
