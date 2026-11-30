"""tools/cover_photos.py (v3.8 photo covers): source search + licence/AI check + photos.json + cut-out quality report.
No network: fetch() is replaced in-process; rembg is replaced by a fake that cuts an ellipse."""
import json, pathlib, sys, types

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
pytest.importorskip('PIL')
from PIL import Image, ImageDraw  # noqa: E402

sys.path.insert(0, str(ROOT / 'tools'))
import cover_photos as cp  # noqa: E402


def pix_hit(id_, ai=False, tags='camel, desert', desc='Resting camel', w=3024, h=4032):
    return {'id': id_, 'pageURL': f'https://pixabay.com/photos/x-{id_}/', 'tags': tags, 'description': desc,
            'heading': 'Camel photo', 'user': 'Alcantrez', 'isAiGenerated': ai, 'imageWidth': w, 'imageHeight': h,
            'largeImageURL': f'https://cdn.example/{id_}_1280.jpg', 'previewURL': 'p'}


@pytest.fixture
def net(monkeypatch, tmp_path):
    """Fake fetch: API URLs answer from `routes`, image URLs write a real JPEG."""
    routes = {}

    def fetch(url, out='-', headers=()):
        for k, v in routes.items():
            if k in url:
                return json.dumps(v).encode()
        im = Image.new('RGB', (853, 1280), (200, 120, 40))
        ImageDraw.Draw(im).ellipse([200, 300, 650, 1100], fill=(90, 50, 20))
        im.save(out, 'JPEG')
        return b''
    monkeypatch.setattr(cp, 'fetch', fetch)
    monkeypatch.setenv('PIXABAY_API_KEY', 'test-not-a-key')
    return routes


def test_ai_flag_words_and_source_label():
    assert cp.ai_flag('camel, desert') == 'ok'
    assert cp.ai_flag('camel, ai generated, desert') == 'ai'
    assert cp.ai_flag('made with Midjourney') == 'ai'
    assert cp.ai_flag('fine', flag=True) == 'ai'


def test_pixabay_hits_flag_ai_and_size(net):
    net['pixabay.com/api'] = {'hits': [pix_hit(1), pix_hit(2, ai=True), pix_hit(3, tags='robot, ai-generated')]}
    hits = cp.pixabay_hits(q='camel')
    assert [h['ai'] for h in hits] == ['ok', 'ai', 'ai']
    assert (hits[0]['w'], hits[0]['h']) == (960, 1280)            # API large image = 1280 px long side
    assert hits[0]['license'] == 'Pixabay Content License' and 'isAiGenerated=False' in hits[0]['ai_check']


def test_get_writes_photos_json_and_refuses_ai(net, tmp_path):
    p = tmp_path / 'projects' / '2026-11-30-knowledge-x'
    p.mkdir(parents=True)
    net['pixabay.com/api'] = {'hits': [pix_hit(5778750)]}
    assert cp.get(p, 'hero', 'pixabay:5778750') == 0
    data = json.loads((p / 'covers' / 'photos.json').read_text())
    e = data['photos'][0]
    assert e['role'] == 'hero' and e['file'] == 'photos/hero.jpg' and e['ai'] == 'ok'
    assert e['author'] == 'Alcantrez' and e['page'].endswith('x-5778750/') and (e['width'], e['height']) == (853, 1280)
    assert (p / 'covers' / 'photos' / 'hero.jpg').exists()
    cp.get(p, 'hero', 'pixabay:5778750', note='again')            # same role replaced, not duplicated
    assert len(json.loads((p / 'covers' / 'photos.json').read_text())['photos']) == 1
    net['pixabay.com/api'] = {'hits': [pix_hit(9, ai=True)]}
    with pytest.raises(SystemExit, match='AI generated'):
        cp.get(p, 'bg', 'pixabay:9')


def test_wikimedia_keeps_free_licences_only(net):
    def page(title, lic):
        return {'title': title, 'imageinfo': [{'descriptionurl': 'u', 'url': 'x', 'thumburl': 'x', 'thumbwidth': 2000,
                                               'thumbheight': 1500, 'extmetadata': {'LicenseShortName': {'value': lic},
                                                                                    'Artist': {'value': '<a>Me</a>'}}}]}
    net['commons.wikimedia.org'] = {'query': {'pages': {'1': page('File:a.jpg', 'CC BY-SA 4.0'), '2': page('File:b.jpg', 'CC BY-NC 2.0'),
                                                        '3': page('File:c.jpg', 'Public domain'), '4': page('File:d.jpg', 'Fair use')}}}
    hits = cp.wikimedia_hits(q='camel')
    assert [h['id'] for h in hits] == ['File:a.jpg', 'File:c.jpg'] and hits[0]['author'] == 'Me'


def test_smithsonian_cc0_only(net):
    def row(i, access):
        return {'id': i, 'title': 'Camel', 'content': {'descriptiveNonRepeating': {'record_link': 'r', 'online_media': {'media': [
            {'type': 'Images', 'usage': {'access': access}, 'content': 'img', 'thumbnail': 't', 'resources': []}]}}}}
    net['api.si.edu'] = {'response': {'rows': [row('a', 'CC0'), row('b', 'Usage conditions apply')]}}
    hits = cp.smithsonian_hits(q='camel')
    assert [h['id'] for h in hits] == ['a'] and hits[0]['license'].startswith('CC0')


def test_edges_and_holes():
    a = Image.new('L', (100, 100), 0)
    ImageDraw.Draw(a).rectangle([0, 30, 70, 99], fill=255)       # runs into the left and bottom of the photo
    assert cp.edges_touched(a, (0, 30, 71, 100)) == ['bottom', 'left']
    ring = Image.new('L', (200, 200), 0)
    ImageDraw.Draw(ring).ellipse([20, 20, 180, 180], fill=255)
    assert cp.hole_share(ring) == 0
    ImageDraw.Draw(ring).ellipse([70, 70, 130, 130], fill=0)      # a hole punched into the subject
    assert cp.hole_share(ring) > cp.HOLES


def test_cutout_with_fake_model_records_touch_and_credits(net, tmp_path, monkeypatch, capsys):
    p = tmp_path / 'projects' / '2026-11-30-knowledge-x'
    p.mkdir(parents=True)
    net['pixabay.com/api'] = {'hits': [pix_hit(7)]}
    cp.get(p, 'hero', 'pixabay:7')

    def remove(im, session=None, post_process_mask=False):
        out = im.convert('RGBA')
        a = Image.new('L', im.size, 0)
        ImageDraw.Draw(a).ellipse([200, 300, 650, im.height + 200], fill=255)   # cut by the bottom of the photo
        out.putalpha(a)
        return out
    monkeypatch.setitem(sys.modules, 'rembg', types.SimpleNamespace(remove=remove, new_session=lambda m: m))
    assert cp.cutout(p, 'hero') == 0
    e = json.loads((p / 'covers' / 'photos.json').read_text())['photos'][0]
    assert e['cutout'] == 'photos/hero-cut.png' and e['cut_model'] == cp.MODEL and e['touch'] == ['bottom']
    assert e['defringe'] is True                                  # every cut-out is defringed
    cut = Image.open(p / 'covers' / 'photos' / 'hero-cut.png')
    assert cut.mode == 'RGBA' and cut.width < 853                 # trimmed to the subject
    capsys.readouterr()
    cp.credits(p)
    line = capsys.readouterr().out
    assert 'Alcantrez via Pixabay (Pixabay Content License)' in line and 'ตัดพื้นหลัง' in line


def test_key_cut_keeps_white_inside_the_outline():
    """White subject parts on a white backdrop (rembg drops them with the backdrop): flood-fill only from the border."""
    im = Image.new('RGB', (200, 300), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([50, 50, 150, 250], fill=(255, 255, 255), outline=(20, 20, 20), width=4)   # white body, dark outline
    d.rectangle([54, 54, 99, 246], fill=(10, 10, 10))                                         # black half
    a = cp.key_cut(im).split()[3]
    assert a.getpixel((5, 5)) == 0 and a.getpixel((195, 295)) == 0                            # backdrop gone
    assert a.getpixel((120, 150)) == 255 and a.getpixel((70, 150)) == 255                     # white + black half kept


def test_network_waits_for_the_footage_search_lock(net, tmp_path, monkeypatch):
    """cover_photos and footage_search share one lock: parallel searches = 429 from every source."""
    import fcntl
    lock = tmp_path / 'search.lock'
    monkeypatch.setenv('FOOTAGE_LOCK', str(lock))
    monkeypatch.setenv('FOOTAGE_LOCK_WAIT', '0.3')
    net['pixabay.com/api'] = {'hits': [pix_hit(1)]}
    with open(lock, 'a+') as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)                           # another search is running
        with pytest.raises(SystemExit) as e:
            cp.search('pixabay', 'camel')
        assert e.value.code == 3
    assert cp.search('pixabay', 'camel') == 0                    # free again


def test_restore_rebuilds_photos_from_photos_json(net, tmp_path, monkeypatch):
    p = tmp_path / 'projects' / '2026-11-30-knowledge-x'
    p.mkdir(parents=True)
    net['pixabay.com/api'] = {'hits': [pix_hit(7)]}
    cp.get(p, 'hero', 'pixabay:7')
    cp.cutout(p, 'hero', key=True)
    import shutil
    shutil.rmtree(p / 'covers' / 'photos')                       # a fresh checkout: photos/ is not in git
    assert cp.restore(p) == 0
    e = json.loads((p / 'covers' / 'photos.json').read_text())['photos'][0]
    assert (p / 'covers' / 'photos' / 'hero.jpg').exists() and (p / 'covers' / 'photos' / 'hero-cut.png').exists()
    assert e['cut_model'] == 'key'


def fringed_cut():
    """A dark subject cut from a white studio backdrop with a soft (feathered) edge that kept the backdrop's white."""
    from PIL import ImageFilter
    orig = Image.new('RGB', (300, 300), (250, 250, 250))
    ImageDraw.Draw(orig).ellipse([40, 40, 260, 260], fill=(60, 40, 30))
    a = Image.new('L', (300, 300), 0)
    ImageDraw.Draw(a).ellipse([40, 40, 260, 260], fill=255)
    cut = orig.convert('RGBA')
    cut.putalpha(a.filter(ImageFilter.GaussianBlur(3)))
    return orig, cut


def test_defringe_removes_the_backdrop_ring():
    import cutout_edge as ce
    orig, cut = fringed_cut()
    before = ce.toward_bg(cut, orig, (0, 0, 300, 300))
    clean = ce.defringe(cut, orig, (0, 0, 300, 300))
    after = ce.toward_bg(clean, orig, (0, 0, 300, 300))
    assert before > ce.FRINGE and after < 10, (before, after)
    assert clean.split()[3].tobytes() == cut.split()[3].tobytes()          # alpha untouched
    r, g, b, a = clean.getpixel((150, 38))                                   # a feathered pixel outside the subject
    assert a > 0 and r < 120 and g < 100                                     # carries the subject colour, not white


def test_opaque_band_and_edge_points():
    import cutout_edge as ce
    orig = Image.new('RGB', (300, 300), (250, 250, 250))
    ImageDraw.Draw(orig).ellipse([40, 40, 260, 260], fill=(60, 40, 30))
    a = Image.new('L', (300, 300), 0)
    ImageDraw.Draw(a).ellipse([40, 40, 260, 260], fill=255)
    clean = orig.convert('RGBA'); clean.putalpha(a)
    band = orig.copy()
    ImageDraw.Draw(band).ellipse([40, 40, 260, 260], outline=(235, 230, 225), width=4)    # solid glow kept as subject
    band = band.convert('RGBA'); band.putalpha(a)
    assert ce.opaque_toward(clean, orig, (0, 0, 300, 300)) < 0.05
    assert ce.opaque_toward(band, orig, (0, 0, 300, 300)) > ce.OPAQUE_BAND
    pts = ce.edge_points(a)
    assert len(pts) == 6 and all(abs(((x - 150) ** 2 + (y - 150) ** 2) ** .5 - 110) < 4 for x, y in pts)
