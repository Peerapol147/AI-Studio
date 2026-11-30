"""tools/cover_check.py: cover A/B separate from frame 0 (palmaris feedback 7-8): <= 2 lines, no repeated word,
no overlap / edge, readable at 200 px, not like an earlier cover; tools/cover_shot.js measures templates/brainrot-v3/cover.html.
v3.8 (2026-11-30): the cover is a photo composite: a cut-out hero photo from covers/photos.json, graded, not flat/bright."""
import json, pathlib, random, shutil, subprocess, sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOL = ROOT / 'tools' / 'cover_check.py'
PIL = pytest.importorskip('PIL')
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

sys.path.insert(0, str(ROOT / 'tools'))
import cover_check  # noqa: E402

GOOD = [{'id': 'a', 'lines': ['ร่างกายเรา', 'มี*อะไหล่*!?'], 'layout': 'hero', 'photos': {'hero': 'hero', 'bg': 'bg'},
         'draft': ['ร่างกายของเรา', 'มีอะไหล่สำรอง'], 'edge_checked': True},
        {'id': 'b', 'lines': ['หมอ*ตัด*เส้นนี้', 'ไปใช้ได้!?'], 'layout': 'zoom', 'photos': {'hero': 'heroB', 'bg': 'bg'},
         'draft': ['แพทย์ตัดเส้นเอ็นนี้', 'ไปใช้งานได้'], 'edge_checked': True}]


def noise(w, h, seed=1, dark=True, flat=False):
    """A photo-like picture (colour detail everywhere, survives the 200 px shrink) or one flat fill (clip-art)."""
    if flat:
        return Image.new('RGB', (w, h), (230, 120, 40))
    rnd = random.Random(seed)
    sw, sh = max(2, w // 10), max(2, h // 10)
    small = Image.new('RGB', (sw, sh))
    def px():                    # mostly shadows, some highlights: a graded photo's spread of light and colour
        lo, hi = (150, 256) if (not dark or rnd.random() < .2) else (0, 90)
        return tuple(rnd.randrange(lo, hi) if rnd.random() < .7 else rnd.randrange(0, 60) for _ in range(3))
    small.putdata([px() for _ in range(sw * sh)])
    return small.resize((w, h), Image.BICUBIC)


def photos_json(d, hero_flat=False, ai='ok', extra=()):
    """covers/photos.json + photos/hero-cut.png (a round cut-out) + photos/bg.jpg."""
    pdir = d / 'covers' / 'photos'
    pdir.mkdir(parents=True, exist_ok=True)
    cut = noise(500, 700, 3, dark=False, flat=hero_flat).convert('RGBA')
    a = Image.new('L', cut.size, 0)
    ImageDraw.Draw(a).ellipse([20, 20, 480, 690], fill=255)
    cut.putalpha(a)
    cut.save(pdir / 'hero-cut.png')
    noise(600, 900, 4).save(pdir / 'bg.jpg')
    base = {'source': 'pixabay', 'license': 'Pixabay Content License', 'page': 'https://pixabay.com/photos/x-1/',
            'author': 'someone', 'ai': ai, 'ai_check': 'Pixabay API isAiGenerated=False'}
    cut.save(pdir / 'heroB-cut.png')
    ph = [{**base, 'role': 'hero', 'id': '1', 'file': 'photos/hero.jpg', 'cutout': 'photos/hero-cut.png', 'defringe': True},
          {**base, 'role': 'heroB', 'id': '2', 'file': 'photos/heroB.jpg', 'cutout': 'photos/heroB-cut.png', 'defringe': True},
          {**base, 'role': 'bg', 'file': 'photos/bg.jpg'}, *extra]
    (d / 'covers' / 'photos.json').write_text(json.dumps({'photos': ph}))


def HERO(d, scale=1.6, src=None, role='hero'):
    return {'kind': 'hero', 'text': '', 'role': role, 'x': 100, 'y': 700, 'w': 900, 'h': 1150, 'font_px': 16,
            'overflow': False, 'src': src or f'file://{d}/covers/photos/{role}-cut.png', 'natural_w': 500,
            'natural_h': 700, 'scale': scale, 'loaded': True}


def BG(d, scale=1.4, role='bg'):
    return {'kind': 'photo', 'text': '', 'role': role, 'x': 0, 'y': 0, 'w': 1080, 'h': 1920, 'font_px': 16,
            'overflow': False, 'src': f'file://{d}/covers/photos/{role}.jpg', 'natural_w': 600, 'natural_h': 900,
            'scale': scale, 'loaded': True}


def repo(tmp_path):
    r = tmp_path / 'repo'
    (r / 'templates' / 'looks').mkdir(parents=True)
    shutil.copy(ROOT / 'templates' / 'looks' / 'looks.json', r / 'templates' / 'looks' / 'looks.json')
    (r / 'channels' / 'knowledge').mkdir(parents=True)
    return r


def ep(r, pid, look):
    d = r / 'projects' / pid
    d.mkdir(parents=True)
    (d / 'look.json').write_text(json.dumps(look, ensure_ascii=False))
    return d


def shot(d, vid, items, light=True, photo=False):
    """A fake cover-<id>.jpg + .json: dark text boxes on a light field (or grey on grey when light=False);
    photo=True: on a dark, colourful, detailed photo-like field (what a v3.8 composite measures like)."""
    (d / 'covers').mkdir(exist_ok=True)
    im = noise(1080, 1920, 7) if photo else Image.new('RGB', (1080, 1920), (240, 240, 240) if light else (120, 120, 120))
    dr = ImageDraw.Draw(im)
    for i in items:
        if i['kind'] == 'text':
            if photo:
                dr.rectangle([i['x'], i['y'], i['x'] + i['w'], i['y'] + i['h']], fill=(255, 210, 31))
            for k in range(0, int(i['w']), 40):                # stripes = letters
                dr.rectangle([i['x'] + k, i['y'], i['x'] + k + 18, i['y'] + i['h']], fill=(10, 10, 10) if light else (128, 128, 128))
    im.save(d / 'covers' / f'cover-{vid}.jpg')
    (d / 'covers' / f'cover-{vid}.json').write_text(json.dumps({'w': 1080, 'h': 1920, 'items': items}))


def T(text, x, y, w=700, h=160, fs=170):
    return {'kind': 'text', 'text': text, 'x': x, 'y': y, 'w': w, 'h': h, 'font_px': fs, 'overflow': False}


def run(*a):
    return subprocess.run([sys.executable, str(TOOL), *map(str, a)], capture_output=True, text=True)


def test_repeated_word():
    assert cover_check.repeated(['ร่างกายมี', 'ร่างกายสำรอง']) == 'ร่างกาย'
    assert cover_check.repeated(['เส้นนี้', 'ตัดเส้นนี้ได้']) == 'เส้นนี้'
    assert cover_check.repeated(['why why', 'not']) == 'why'
    for ok in (['หมอตัดเส้นนี้', 'ไปใช้ได้!?'], ['ร่างกายเรา', 'มีอะไหล่!?'], ['ร้องไห้ในอวกาศ', 'น้ำตาไปไหน?']):
        assert cover_check.repeated(ok) is None, ok


def good_ep(r, pid='2026-11-27-knowledge-x', covers=GOOD, **kw):
    d = ep(r, pid, {'cover_text': 'ร่างกายมีอะไหล่สำรอง', 'covers': covers})
    photos_json(d, **{k: v for k, v in kw.items() if k in ('hero_flat', 'ai', 'extra')})
    for c in covers:
        shot(d, c['id'], [T(c['lines'][0].replace('*', ''), 190, 290), T(c['lines'][1].replace('*', ''), 190, 510),
                          HERO(d, kw.get('hero_scale', 1.6), role=c['photos']['hero']), BG(d, kw.get('bg_scale', 1.4))],
             photo=True)
    return d


def test_good_ab_passes_and_writes_200px_and_compare(tmp_path):
    r = repo(tmp_path)
    d = good_ep(r)
    res = run(d, '--final', '--no-git')
    assert res.returncode == 0, res.stdout
    assert (d / 'covers' / 'cover-a-200.png').exists() and (d / 'covers' / 'compare.png').exists()
    assert Image.open(d / 'covers' / 'cover-a-200.png').width == 200


def test_text_rules(tmp_path):
    r = repo(tmp_path)
    bad = [{'id': 'a', 'lines': ['ข้อมือ', 'มีเส้นนี้', 'ไหม?']}, {'id': 'b', 'lines': ['ข้อมือ', 'มีเส้นนี้', 'ไหม?']}]
    d = ep(r, '2026-11-27-knowledge-x', {'covers': bad})
    res = run(d, '--no-git')
    assert res.returncode == 1 and '3 lines (max 2' in res.stdout and 'say the same thing' in res.stdout
    assert 'WARN  cover a: cover-a.jpg' in res.stdout                 # images not made yet: WARN until --final
    assert 'missing' in run(d, '--final', '--no-git').stdout
    (d / 'look.json').write_text(json.dumps({'covers': GOOD[:1]}))
    assert 'need 2 variants' in run(d, '--no-git').stdout


def test_similar_to_earlier_episode_cover_or_frame0(tmp_path):
    r = repo(tmp_path)
    ep(r, '2026-11-20-knowledge-old', {'cover_text': 'กร๊อบ = ข้อเสื่อม?',
                                       'covers': [{'id': 'a', 'lines': ['หมอตัดเส้นนี้', 'ไปใช้ได้!?']}]})
    d = ep(r, '2026-11-27-knowledge-x', {'covers': [{'id': 'a', 'lines': ['กร๊อบ =', 'ข้อเสื่อม?']},
                                                     {'id': 'b', 'lines': ['หมอตัดเส้นนี้', 'ไปใช้ได้!?']}]})
    res = run(d, '--no-git')
    assert res.returncode == 1
    assert "cover a 'กร๊อบ = ข้อเสื่อม?' too close to 2026-11-20-knowledge-old" in res.stdout
    assert 'cover b' in res.stdout and 'too close' in res.stdout


def test_layout_overlap_edge_small_and_low_contrast(tmp_path):
    r = repo(tmp_path)
    d = ep(r, '2026-11-27-knowledge-x', {'covers': GOOD})
    shot(d, 'a', [T('l1', 190, 290), T('l2', 190, 400), {'kind': 'badge', 'text': 'ลองทำตาม', 'x': 10, 'y': 140, 'w': 300, 'h': 70}])
    shot(d, 'b', [T('tiny', 190, 290, fs=40), T('l2', 190, 600)], light=False)
    out = run(d, '--no-git').stdout
    assert "cover a: the image says 'l1 / l2' but look.json covers says 'ร่างกายเรา / มี*อะไหล่*!?'" in out
    assert "text 'l1' overlaps text 'l2'" in out
    assert "badge 'ลองทำตาม' touches/leaves the edge" in out
    assert "text 'tiny' is 7.4 px at 200 px wide" in out
    assert "cover b: text 'l2' has low contrast" in out


def test_flat_bright_washed_out_cover_without_a_photo_fails(tmp_path):
    """The covers the user called "กาก": text on a plain field, no real photo (2026-11-30)."""
    r = repo(tmp_path)
    d = ep(r, '2026-11-27-knowledge-x', {'covers': GOOD})
    for c in GOOD:
        shot(d, c['id'], [T(c['lines'][0].replace('*', ''), 190, 290), T(c['lines'][1].replace('*', ''), 190, 510)])
    out = run(d, '--no-git').stdout
    assert 'cover a: no hero photo' in out
    assert 'is flat at 200 px' in out and 'พื้นเรียบ' in out
    assert 'colourfulness' in out
    assert 'too bright (mean luma' in out


def test_image_stats_tell_flat_from_photo():
    flat = Image.new('RGB', (200, 356), (40, 20, 60))
    c, mean, col, fl = cover_check.image_stats(flat)
    assert fl == 1.0 and col < cover_check.MIN_COLORFUL and c == 0
    c, mean, col, fl = cover_check.image_stats(noise(200, 356, 2))
    assert fl < cover_check.MAX_FLAT and col > cover_check.MIN_COLORFUL and mean < cover_check.MAX_MEAN


def test_hero_must_be_a_real_cut_out_photo(tmp_path):
    r = repo(tmp_path)
    d = good_ep(r, hero_flat=True)                           # a flat orange shape = clip-art
    assert 'looks like flat clip-art' in run(d, '--no-git').stdout
    d2 = good_ep(repo(tmp_path / 'b'))
    geo = json.loads((d2 / 'covers' / 'cover-a.json').read_text())
    geo['items'][2]['src'] = f'file://{d2}/covers/photos/hero.jpg'         # the uncut photo
    (d2 / 'covers' / 'cover-a.json').write_text(json.dumps(geo))
    assert 'hero hero is not a cut-out' in run(d2, '--no-git').stdout


def test_hero_too_small_and_upscale(tmp_path):
    out = run(good_ep(repo(tmp_path), hero_scale=0.4), '--no-git').stdout
    assert 'hero hero covers' in out and 'make the subject big' in out
    res = run(good_ep(repo(tmp_path / 'b'), bg_scale=2.4), '--no-git')
    assert res.returncode == 0 and 'WARN  cover a: bg is blown up 2.4x' in res.stdout
    out = run(good_ep(repo(tmp_path / 'c'), bg_scale=3.5), '--no-git').stdout
    assert 'bg is blown up 3.5x' in out and 'แตก' in out


def test_photo_licence_and_ai_label(tmp_path):
    out = run(good_ep(repo(tmp_path), ai='ai'), '--no-git').stdout
    assert 'labelled AI generated' in out
    d = good_ep(repo(tmp_path / 'b'))
    (d / 'covers' / 'photos.json').unlink()
    out = run(d, '--no-git').stdout
    assert 'photo bg is not in covers/photos.json' in out and 'photo hero is not in covers/photos.json' in out


def test_ab_same_hero_fails_even_with_another_layout(tmp_path):
    same = [dict(GOOD[0]), dict(GOOD[1], photos={'hero': 'hero', 'bg': 'bg'})]   # zoom vs hero, one person
    out = run(good_ep(repo(tmp_path), covers=same), '--no-git').stdout
    assert 'A and B use the same hero photo' in out


def test_spoken_thai_pass(tmp_path):
    formal = [dict(GOOD[0], lines=['ร่างกายเรา', 'มีอะไหล่หรือไม่']), {k: v for k, v in GOOD[1].items() if k != 'draft'}]
    d = good_ep(repo(tmp_path), covers=formal)
    out = run(d, '--no-git').stdout
    assert "written word หรือไม่" in out
    assert 'WARN  cover b: no "draft"' in out
    assert 'ERROR cover b: no "draft"' in run(d, '--final', '--no-git').stdout


def test_art_score_tells_clip_art_from_photo(tmp_path):
    """v3.8 review: gradient/striped clip-art passed the flat-tile test; cartoon art must not count as a photo."""
    m = Image.new('L', (600, 800), 0)
    ImageDraw.Draw(m).ellipse([20, 20, 580, 780], fill=255)
    grad = Image.new('RGBA', (600, 800))
    d = ImageDraw.Draw(grad)
    for y in range(800):
        d.line([(0, y), (600, y)], fill=(255, int(200 * y / 800), 40, 255))
    grad.putalpha(m); grad.save(tmp_path / 'grad.png')
    stripes = Image.new('RGBA', (600, 800), (240, 220, 40, 255))
    d = ImageDraw.Draw(stripes)
    for x in range(0, 600, 30):
        d.rectangle([x, 0, x + 14, 800], fill=(30, 160, 60, 255))
    stripes.putalpha(m); stripes.save(tmp_path / 'stripes.png')
    photo = noise(600, 800, 5, dark=False).convert('RGBA'); photo.putalpha(m); photo.save(tmp_path / 'photo.png')
    assert not cover_check.hero_is_photo(tmp_path / 'grad.png')
    assert not cover_check.hero_is_photo(tmp_path / 'stripes.png')
    assert cover_check.art_score(tmp_path / 'stripes.png') > cover_check.ART_SCORE
    assert cover_check.hero_is_photo(tmp_path / 'photo.png')


def test_hero_cut_out_must_be_defringed(tmp_path):
    """Review round 2: a white/grey ring from the studio backdrop (brush-rinse B) -> every hero cut-out is defringed."""
    d = good_ep(repo(tmp_path))
    pj = json.loads((d / 'covers' / 'photos.json').read_text())
    pj['photos'][0].pop('defringe', None)
    (d / 'covers' / 'photos.json').write_text(json.dumps(pj))
    out = run(d, '--no-git').stdout
    assert 'hero hero cut-out was not defringed' in out and 'cover_photos.py cutout' in out


def test_backdrop_ring_on_a_defringed_hero_is_a_warning(tmp_path):
    d = good_ep(repo(tmp_path))
    pdir = d / 'covers' / 'photos'
    orig = Image.new('RGB', (500, 700), (250, 250, 250))
    m = Image.new('L', (500, 700), 0)
    ImageDraw.Draw(m).ellipse([20, 20, 480, 690], fill=255)
    orig.paste(noise(500, 700, 8), (0, 0), m)
    orig.save(pdir / 'hero.jpg')
    soft = m.filter(ImageFilter.GaussianBlur(3))                     # a soft edge that kept the white backdrop
    cut = orig.convert('RGBA'); cut.putalpha(soft); cut.save(pdir / 'hero-cut.png')
    pj = json.loads((d / 'covers' / 'photos.json').read_text())
    pj['photos'][0]['cut_box'] = [0, 0, 500, 700]
    (d / 'covers' / 'photos.json').write_text(json.dumps(pj))
    res = run(d, '--no-git')
    assert res.returncode == 0 and 'WARN  cover a: hero hero soft edge leans toward the old backdrop' in res.stdout


def test_edge_sheet_must_be_looked_at(tmp_path):
    """Review round 3: rembg can keep a solid backdrop/glow band no pixel test separates from rim light -> a zoom
    sheet of the outline from the rendered cover, and --final needs edge_checked."""
    covers = [dict(GOOD[0]), {k: v for k, v in GOOD[1].items() if k != 'edge_checked'}]
    d = good_ep(repo(tmp_path), covers=covers)
    res = run(d, '--no-git')
    assert res.returncode == 0 and 'WARN  cover b: open covers/edge-b.png' in res.stdout
    sheet = Image.open(d / 'covers' / 'edge-a.png')
    assert sheet.width == 3 * 370 + 10 and sheet.height >= 370
    res = run(d, '--final', '--no-git')
    assert res.returncode == 1 and 'ERROR cover b: open covers/edge-b.png' in res.stdout and 'cover a: open' not in res.stdout


def test_formal_words_by_word_not_substring():
    assert cover_check.formal_words('ท่านอนแบบนี้ปวดหลัง?') == []          # ท่า+นอน, not ท่าน
    assert cover_check.formal_words('ท่านคิดว่าไง') == ['ท่าน']
    assert cover_check.formal_words('ร่างกายมีอะไหล่หรือไม่') == ['หรือไม่']


def test_missing_cut_out_on_disk_is_an_error_not_a_crash(tmp_path):
    """covers/photos/ is not in git: a fresh checkout must get a clear message, not a traceback (v3.8 review)."""
    d = good_ep(repo(tmp_path))
    (d / 'covers' / 'photos' / 'hero-cut.png').unlink()
    res = run(d, '--no-git')
    assert res.returncode == 1 and 'Traceback' not in res.stderr
    assert 'is not on disk' in res.stdout and 'cover_photos.py restore' in res.stdout


def test_ctr_log(tmp_path):
    r = repo(tmp_path)
    d = ep(r, '2026-11-27-knowledge-x', {'covers': GOOD})
    assert run('log', d, '--variant', 'b', '--ctr', '12.5', '--impressions', '900').returncode == 0
    t = (r / 'channels' / 'knowledge' / 'cover-ctr.md').read_text()
    assert '| 2026-11-27-knowledge-x | b | หมอ*ตัด*เส้นนี้ / ไปใช้ได้!? | 12.5 | 900 |' in t


def _node_ok():
    if not shutil.which('node'):
        return False
    return subprocess.run(['node', '-e', "require('playwright')"], capture_output=True).returncode == 0


LAYOUTS = {'a': ('split', {'hero': 'hero', 'bg': 'bg', 'bg2': 'bg2'}), 'b': ('hero', {'hero': 'hero', 'bg': 'bg'}),
           'c': ('zoom', {'hero': 'hero', 'bg': 'bg', 'zoom': 'bg2'}), 'd': ('versus', {'hero': 'hero', 'bg': 'bg', 'bg2': 'bg2'})}


def _template_ep(tmp_path, covers):
    r = repo(tmp_path)
    d = ep(r, '2026-11-27-knowledge-x', {'palette': 'night-violet', 'font': 'noto', 'covers': covers})
    photos_json(d, extra=[{'role': 'bg2', 'file': 'photos/bg2.jpg', 'source': 'smithsonian', 'license': 'CC0',
                           'page': 'https://si.edu/x', 'author': 'x', 'ai': 'ok', 'ai_check': 'title checked'}])
    noise(700, 1000, 9).save(d / 'covers' / 'photos' / 'bg2.jpg')
    shutil.copytree(ROOT / 'templates' / 'brainrot-v3', d / 'video', ignore=shutil.ignore_patterns('vendor', 'node_modules'))
    return d


def _shoot(d, ids):
    return subprocess.run(['node', str(ROOT / 'tools' / 'cover_shot.js'), str(d / 'video' / 'cover.html'), str(d / 'covers'), ids],
                          capture_output=True, text=True, timeout=180)


@pytest.mark.skipif(not _node_ok(), reason='node + playwright not installed')
def test_template_four_layouts_photo_composite(tmp_path):
    lines = {'a': ['ความร้อน', 'หนีไปไหน?'], 'b': ['ขนลุกซู่', 'เป็น*สัญญาณ*อะไร?'], 'c': ['แปรงฟันเสร็จ', '*อย่าเพิ่ง*บ้วนน้ำ'],
             'd': ['ก่อนกับหลัง', 'ต่างกันตรงไหน?']}
    covers = [{'id': k, 'layout': lay, 'photos': ph, 'lines': lines[k], 'badge': 'รู้ไหม?', 'draft': lines[k],
               'tags': [{'text': 'ตอนดึก', 'tone': 'cold'}, {'text': 'ตอนบ่าย', 'tone': 'hot'}]} for k, (lay, ph) in LAYOUTS.items()]
    d = _template_ep(tmp_path, covers)
    res = _shoot(d, 'a,b,c,d')
    assert res.returncode == 0, res.stderr
    for k, (lay, ph) in LAYOUTS.items():
        geo = json.loads((d / 'covers' / f'cover-{k}.json').read_text())
        kinds = [i['kind'] for i in geo['items']]
        assert [i['text'] for i in geo['items'] if i['kind'] == 'text'] == [l.replace('*', '') for l in lines[k]]
        assert kinds.count('hero') == 1 and 'badge' in kinds, (k, kinds)
        hero = next(i for i in geo['items'] if i['kind'] == 'hero')
        assert hero['loaded'] and hero['src'].endswith('photos/hero-cut.png') and hero['natural_w'] == 500
        assert {i['role'] for i in geo['items'] if i['kind'] == 'photo'} == {r for s, r in ph.items() if s != 'hero'}, k
        assert kinds.count('tag') >= 1
        im = Image.open(d / 'covers' / f'cover-{k}.jpg')
        assert im.size == (1080, 1920)
    res = run(d, '--final', '--no-git')
    assert 'no hero photo' not in res.stdout and 'not in covers/photos.json' not in res.stdout, res.stdout
    assert 'did not load' not in res.stdout
    assert 'page error' not in res.stdout
    # a subject cut by the photo's left frame is pinned to the cover's left edge (no straight line inside the picture)
    pj = json.loads((d / 'covers' / 'photos.json').read_text())
    pj['photos'][0].update(touch=['left'], cut_box=[0, 0, 500, 700])
    (d / 'covers' / 'photos.json').write_text(json.dumps(pj))
    assert _shoot(d, 'b').returncode == 0
    hero = next(i for i in json.loads((d / 'covers' / 'cover-b.json').read_text())['items'] if i['kind'] == 'hero')
    assert abs(hero['x']) < 1 and hero['w'] < 1080
    pj['photos'][0]['touch'] = ['left', 'right', 'bottom']             # both sides: feathered, bottom on the edge
    (d / 'covers' / 'photos.json').write_text(json.dumps(pj))
    assert _shoot(d, 'b').returncode == 0
    hero = next(i for i in json.loads((d / 'covers' / 'cover-b.json').read_text())['items'] if i['kind'] == 'hero')
    assert abs(hero['y'] + hero['h'] - 1920) < 1


@pytest.mark.skipif(not _node_ok(), reason='node + playwright not installed')
def test_versus_two_subjects_and_top_cut(tmp_path):
    covers = [dict(GOOD[0], layout='versus', photos={'hero': 'hero', 'hero2': 'hero', 'bg': 'bg', 'bg2': 'bg2'},
                   tags=[{'text': 'ร่างคน', 'tone': 'hot'}, {'text': 'ร่างคริสตัล', 'tone': 'cold'}]), GOOD[1]]
    d = _template_ep(tmp_path, covers)
    pj = json.loads((d / 'covers' / 'photos.json').read_text())
    pj['photos'][0].update(touch=['top'], cut_box=[0, 0, 500, 700])
    (d / 'covers' / 'photos.json').write_text(json.dumps(pj))
    res = _shoot(d, 'a')
    assert res.returncode == 0, res.stderr
    heroes = [i for i in json.loads((d / 'covers' / 'cover-a.json').read_text())['items'] if i['kind'] == 'hero']
    assert len(heroes) == 2 and heroes[0]['x'] < heroes[1]['x']           # one subject per side


@pytest.mark.skipif(not _node_ok(), reason='node + playwright not installed')
def test_template_text_from_look_json_and_restale(tmp_path):
    d = _template_ep(tmp_path, GOOD)
    res = _shoot(d, 'a,b')
    assert res.returncode == 0, res.stderr
    geo = json.loads((d / 'covers' / 'cover-a.json').read_text())
    lines = [i for i in geo['items'] if i['kind'] == 'text']
    assert [i['text'] for i in lines] == ['ร่างกายเรา', 'มีอะไหล่!?']
    assert lines[0]['y'] + lines[0]['h'] <= lines[1]['y'] + 5           # ink boxes, not the tall Thai line boxes
    assert geo['look']['palette'] == 'night-violet'
    out = run(d, '--final', '--no-git').stdout
    assert 'overlaps' not in out and 'touches/leaves the edge' not in out, out
    # look.json text changed but the image not re-shot -> ERROR (review 2026-11-26)
    lk = json.loads((d / 'look.json').read_text())
    lk['covers'][1]['lines'] = ['เส้นเอ็นสำรอง', 'ในข้อมือ!?']
    (d / 'look.json').write_text(json.dumps(lk, ensure_ascii=False))
    res = run(d, '--no-git')
    assert res.returncode == 1 and 'cover b: the image says' in res.stdout
    # look.json cover_palette (dark covers on a light look, caffeine-ranking 2026-11-27) wins over palette
    lk['covers'][1]['lines'] = ['หมอตัดเส้นนี้', 'ไปใช้ได้!?']
    lk['cover_palette'] = 'night-violet'
    (d / 'look.json').write_text(json.dumps(lk, ensure_ascii=False))
    res = subprocess.run(['node', str(ROOT / 'tools' / 'cover_shot.js'), str(d / 'video' / 'cover.html'), str(d / 'covers'), 'a'],
                         capture_output=True, text=True, timeout=120)
    assert res.returncode == 0, res.stderr
    lk_a = json.loads((d / 'covers' / 'cover-a.json').read_text())['look']
    assert lk_a['palette'] == 'night-violet'
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())['palette']['night-violet']
    assert lk_a['vars']['--bg2'] == cat['bg2'] and lk_a['vars']['--bg'] == cat['bg']   # mixed into the grade (v3.8)


@pytest.mark.skipif(not _node_ok(), reason='node + playwright not installed')
def test_missing_photo_role_fails_the_shot(tmp_path):
    bad = [dict(GOOD[0], photos={'hero': 'nope'}), GOOD[1]]
    d = _template_ep(tmp_path, bad)
    res = _shoot(d, 'a')
    assert res.returncode != 0 and 'photo role nope' in res.stderr


@pytest.mark.skipif(not _node_ok(), reason='node + playwright not installed')
def test_template_default_is_a_placeholder_not_an_old_cover(tmp_path):
    html = (ROOT / 'templates' / 'brainrot-v3' / 'cover.html').read_text()
    assert 'อะไหล่' not in html and 'ตัดเส้นนี้' not in html            # no palmaris cover baked into the template
    assert 'ความร้อน' not in html.split('<script>')[1]                    # nor the desert one
    r = repo(tmp_path)
    d = ep(r, '2026-11-27-knowledge-x', {'palette': 'mint-paper'})        # no "covers" in look.json
    shutil.copytree(ROOT / 'templates' / 'brainrot-v3', d / 'video', ignore=shutil.ignore_patterns('vendor', 'node_modules'))
    res = subprocess.run(['node', str(ROOT / 'tools' / 'cover_shot.js'), str(d / 'video' / 'cover.html'), str(d / 'covers'), 'a'],
                         capture_output=True, text=True, timeout=120)
    assert res.returncode != 0 and 'no "covers" entry' in res.stderr
