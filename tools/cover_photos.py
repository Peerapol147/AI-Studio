#!/usr/bin/env python3
"""Photos for the cover (v3.8, ผู้ใช้ 2026-11-30: "ปกโคตรจะกากเลยปกติอะ ใช้ภาพต่างๆ มาตัดต่อ ทำสี ลูกเล่นให้โดดเด่น").

A cover is a photo composite: 1 real hero (person/animal/object, background removed) + 1-2 real background photos,
blended and colour-graded by templates/brainrot-v3/cover.html. This tool finds the photos, records their licence and
AI check, and cuts the hero out. Every photo the cover uses must be in <project>/covers/photos.json
(tools/cover_check.py ERRORs otherwise).

  python3 tools/cover_photos.py search pixabay "camel desert" [--n 12] [--orientation vertical]
  python3 tools/cover_photos.py search smithsonian "camel"           (CC0 open access only)
  python3 tools/cover_photos.py search wikimedia "camel desert"      (CC0/PD/CC BY/CC BY-SA only; fails fast on 429)
  python3 tools/cover_photos.py get <project> <role> pixabay:5778750 [--note "..."]
        role = hero | bg | bg2 | zoom ...  -> covers/photos/<role>.jpg + an entry in covers/photos.json
  python3 tools/cover_photos.py cutout <project> <role> [--model birefnet-general-lite]  -> covers/photos/<role>-cut.png (rembg)
        --key: plain one-colour backdrop (studio white/black, flat art): flood-fill key, keeps white parts inside
        the outline that rembg would remove with a white backdrop
        every cut-out is defringed (tools/cutout_edge.py): edge colour from the subject, not the old backdrop
  python3 tools/cover_photos.py defringe <project> <role>   defringe a cut-out made before that
  python3 tools/cover_photos.py credits <project>                       -> lines for upload.md / assets/credits
  python3 tools/cover_photos.py restore <project>     re-download + re-cut every photo in photos.json (covers/photos/
        is not in git: a new session/checkout runs this before cover_shot.js / cover_check.py)
Network calls take the same lock as tools/footage_search.py (FOOTAGE_LOCK): searches never run in parallel with a
footage search or another photo search (parallel = 429 from every source).

AI check: Pixabay API "isAiGenerated" + tags/description words (the photo page itself is behind Cloudflare: 403 for
scripts, so the API flag is the label the page shows). An AI image is refused. Smithsonian/Wikimedia: refused if the
title/description says it is AI generated. Licences outside the allowed list are refused.
Small originals: Pixabay API gives at most 1280 px on the long side. cover_check.py reports how much each photo is
blown up on the cover (WARN > 2x, ERROR > 3x "แตก"); tools/cover_photos.py prints the size so you can pick early.
Keys: PIXABAY_API_KEY from env or .env (never in the repo); api.si.edu key is added by the proxy.
"""
import argparse, json, os, pathlib, re, subprocess, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
GET = ROOT / 'tools' / 'get.sh'
AI_WORDS = re.compile(r'\b(ai[- ]?generated|ai[- ]?art|generative ai|midjourney|stable diffusion|dall-?e|'
                      r'ai image|artificial intelligence generated)\b', re.I)
WIKI_OK = re.compile(r'^(cc0|public domain|pd\b|pd-|cc by(-sa)? [0-9.]+|cc by(-sa)?$)', re.I)
UA = 'ai-studio-cover-tool/1.0'
# rembg model: birefnet-general-lite kept fur, white shirts on white and a camel's saddle whole where u2net and
# isnet-general-use cut holes (tested on the v3.8 sample covers); downloads ~200 MB once
MODEL = 'birefnet-general-lite'


def _key():
    k = os.environ.get('PIXABAY_API_KEY')
    if not k and (ROOT / '.env').exists():
        m = re.search(r'^PIXABAY_API_KEY=(.+)$', (ROOT / '.env').read_text(), re.M)
        k = m and m.group(1).strip().strip('"\'')
    if not k:
        sys.exit('PIXABAY_API_KEY missing (env or .env, never commit it)')
    return k


def fetch(url, out='-', headers=()):
    """tools/get.sh (fail fast: 403/429/5xx -> exit 75, switch source, never wait)."""
    args = ['bash', str(GET), url, str(out), '-A', UA]
    for h in headers:
        args += ['-H', h]
    r = subprocess.run(args, capture_output=True, env={**os.environ, 'GET_MAX_TIME': '60'})
    if r.returncode:
        raise RuntimeError(r.stderr.decode(errors='replace').strip() or f'get.sh exit {r.returncode}')
    return r.stdout


def ai_flag(*texts, flag=None):
    """'ai' when the source labels it AI or the words say so, else 'ok'."""
    if flag:
        return 'ai'
    return 'ai' if any(AI_WORDS.search(t or '') for t in texts) else 'ok'


# ---- sources: each returns dicts {source, id, page, title, author, license, ai, ai_check, w, h, url, preview}
def pixabay_hits(q=None, id_=None, n=12, orientation='all'):
    p = {'key': _key(), 'image_type': 'photo', 'safesearch': 'true'}
    if id_:
        p['id'] = id_
    else:
        p.update(q=q, per_page=max(3, min(n, 200)), orientation=orientation)
    d = json.loads(fetch('https://pixabay.com/api/?' + urllib.parse.urlencode(p)))
    out = []
    for h in d.get('hits', []):
        ai = ai_flag(h.get('tags'), h.get('description'), h.get('name'), flag=h.get('isAiGenerated'))
        big = h.get('largeImageURL') or h.get('webformatURL')
        w, hh = h.get('imageWidth', 0), h.get('imageHeight', 0)
        s = 1280 / max(w, hh, 1)                                   # largeImageURL = 1280 px on the long side
        out.append({'source': 'pixabay', 'id': str(h['id']), 'page': h.get('pageURL'), 'title': h.get('heading') or h.get('tags'),
                    'author': h.get('user'), 'license': 'Pixabay Content License', 'ai': ai,
                    'ai_check': f'Pixabay API isAiGenerated={bool(h.get("isAiGenerated"))}, tags/description checked',
                    'w': round(w * min(1, s)), 'h': round(hh * min(1, s)), 'url': big, 'preview': h.get('previewURL'),
                    'tags': h.get('tags', '')})
    return out


def smithsonian_hits(q=None, id_=None, n=12, **_):
    if id_:
        d = json.loads(fetch(f'https://api.si.edu/openaccess/api/v1.0/content/{urllib.parse.quote(id_)}?api_key=PROXY'))
        rows = [d.get('response')]
    else:
        p = {'q': f'{q} AND online_media_type:"Images"', 'rows': max(3, min(n * 2, 100)), 'api_key': 'PROXY'}
        rows = json.loads(fetch('https://api.si.edu/openaccess/api/v1.0/search?' + urllib.parse.urlencode(p)))['response']['rows']
    out = []
    for r in rows or []:
        c = r.get('content', {})
        dn = c.get('descriptiveNonRepeating', {})
        media = [m for m in (dn.get('online_media') or {}).get('media', []) if m.get('type') == 'Images']
        for m in media[:1]:
            if (m.get('usage') or {}).get('access') != 'CC0':
                continue
            names = [x.get('content') for x in (c.get('freetext') or {}).get('name', [])]
            url = next((r2.get('content') for r2 in m.get('resources', []) if 'High-resolution JPEG' in (r2.get('label') or '')),
                       m.get('content'))
            out.append({'source': 'smithsonian', 'id': r.get('id'), 'page': dn.get('record_link') or dn.get('guid'),
                        'title': r.get('title'), 'author': ', '.join(filter(None, names)) or dn.get('data_source'),
                        'license': 'CC0 (Smithsonian Open Access)', 'ai': ai_flag(r.get('title')),
                        'ai_check': 'Smithsonian collection object (title checked)', 'w': 0, 'h': 0,
                        'url': url, 'preview': m.get('thumbnail'), 'tags': ''})
    return out[:n]


def wikimedia_hits(q=None, id_=None, n=12, **_):
    p = {'action': 'query', 'format': 'json', 'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata', 'iiurlwidth': 2000}
    if id_:
        p['titles'] = id_ if id_.startswith('File:') else 'File:' + id_
    else:
        p.update(generator='search', gsrsearch=f'{q} filetype:bitmap', gsrnamespace=6, gsrlimit=max(3, min(n, 50)))
    d = json.loads(fetch('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)))
    out = []
    for pg in (d.get('query') or {}).get('pages', {}).values():
        ii = (pg.get('imageinfo') or [{}])[0]
        md = ii.get('extmetadata') or {}
        lic = re.sub('<[^>]+>', '', (md.get('LicenseShortName') or {}).get('value', ''))
        if not WIKI_OK.search(lic.strip()):
            continue
        desc = re.sub('<[^>]+>', '', (md.get('ImageDescription') or {}).get('value', ''))
        art = re.sub('<[^>]+>', '', (md.get('Artist') or {}).get('value', '')).strip()
        out.append({'source': 'wikimedia', 'id': pg.get('title'), 'page': ii.get('descriptionurl'), 'title': pg.get('title'),
                    'author': art, 'license': lic, 'ai': ai_flag(pg.get('title'), desc),
                    'ai_check': 'Wikimedia title/description checked', 'w': ii.get('thumbwidth') or ii.get('width'),
                    'h': ii.get('thumbheight') or ii.get('height'), 'url': ii.get('thumburl') or ii.get('url'),
                    'preview': ii.get('thumburl'), 'tags': ''})
    return out


SOURCES = {'pixabay': pixabay_hits, 'smithsonian': smithsonian_hits, 'wikimedia': wikimedia_hits}


def one_at_a_time():
    """The footage search lock (tools/footage_search.py): one network search at a time across both tools."""
    sys.path.insert(0, str(ROOT / 'tools'))
    import footage_search
    return footage_search.one_at_a_time()


def search(src, q, n=12, orientation='all'):
    try:
        with one_at_a_time():
            hits = SOURCES[src](q=q, n=n, orientation=orientation)
    except RuntimeError as e:
        print(f'{src}: {e}', file=sys.stderr)
        return 75
    for h in hits:
        flag = 'AI-REFUSED' if h['ai'] == 'ai' else 'ok'
        print(f'{h["source"]}:{h["id"]}  {h["w"]}x{h["h"]}  [{flag}]  {h["license"]}  by {h["author"]}\n'
              f'    {h["title"]}\n    {h["page"]}\n    preview {h["preview"]}')
    if not hits:
        print('no results (try English words, fewer words, another source)')
    return 0


def _photos(project):
    f = project / 'covers' / 'photos.json'
    return f, (json.loads(f.read_text()) if f.exists() else {'photos': []})


def local_hit(project, rel):
    """local:assets/footage/<file>: a photo the footage step already downloaded and credited (Wikimedia 429 on the
    cover step, tongue-roll 2026-12-02). Licence/author/page from <project>/assets/credits/footage.json (the line
    "- <file>: <author> (<licence>) <page>"); refused when the file has no credit line or a licence outside the list."""
    rel, _, at = rel.partition('@')                  # local:assets/footage/x.mp4@3.5 = the frame at 3.5 s
    f = project / rel
    cred = project / 'assets' / 'credits' / 'footage.json'
    if not f.exists() or not cred.exists():
        sys.exit(f'local:{rel}: file or {cred} missing')
    line = json.loads(cred.read_text()).get(rel.removeprefix('assets/'), '')
    m = re.match(r'-\s*\S+:\s*(.*?)\s*\(([^)]+)\)\s*(\S+)?', line)
    if not m:
        sys.exit(f'local:{rel}: no credit line in {cred}')
    author, lic, page = m.group(1), m.group(2), m.group(3) or ''
    if not (WIKI_OK.search(lic.strip()) or 'pixabay content license' in lic.lower()):
        sys.exit(f'local:{rel}: licence {lic!r} not allowed')
    return {'source': 'local', 'id': rel, 'page': page, 'title': f.name, 'author': author, 'license': lic,
            'ai': ai_flag(f.name, line), 'ai_check': 'footage step credit line checked (title/description words)',
            'path': f, 'at': at}


def get(project, role, ref, note=''):
    src, _, id_ = ref.partition(':')
    if src == 'local' and id_:
        h = local_hit(project, id_)
        if h['ai'] == 'ai':
            sys.exit(f'{ref}: labelled AI generated')
        d = project / 'covers' / 'photos'
        d.mkdir(parents=True, exist_ok=True)
        out = d / f'{role}.jpg'
        from PIL import Image
        if h['at']:                                     # a video: one frame, full size
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', h['at'], '-i', str(h['path']), '-frames:v', '1',
                            '-q:v', '2', str(out)], check=True)
            src_im = out
        else:
            src_im = h['path']
        with Image.open(src_im) as im:
            im.convert('RGB').save(out, quality=95)
            w, hh = im.size
        f, data = _photos(project)
        data['photos'] = [p for p in data['photos'] if p.get('role') != role]
        data['photos'].append({'role': role, 'file': f'photos/{role}.jpg', 'source': 'local', 'id': id_,
                               'page': h['page'], 'title': h['title'], 'author': h['author'], 'license': h['license'],
                               'ai': h['ai'], 'ai_check': h['ai_check'], 'width': w, 'height': hh, 'note': note})
        f.write_text(json.dumps(data, ensure_ascii=False, indent=1))
        print(f'{out} {w}x{hh} {h["license"]} by {h["author"]} (local copy){"  (small)" if max(w, hh) < 1280 else ""}')
        return 0
    if src not in SOURCES or not id_:
        sys.exit(f'use <source>:<id> with source in {list(SOURCES)} or local:assets/footage/<file>')
    with one_at_a_time():
        hits = SOURCES[src](id_=id_)
    if not hits:
        sys.exit(f'{ref}: not found, or licence/media not usable (only free licences, CC0 for Smithsonian)')
    h = hits[0]
    if h['ai'] == 'ai':
        sys.exit(f'{ref}: labelled AI generated ({h["ai_check"]}): pick a real photo')
    d = project / 'covers' / 'photos'
    d.mkdir(parents=True, exist_ok=True)
    out = d / f'{role}.jpg'
    with one_at_a_time():
        fetch(h['url'], out)
    from PIL import Image
    with Image.open(out) as im:
        w, hh = im.size
        if im.mode not in ('RGB', 'L'):
            im.convert('RGB').save(out, quality=95)
    f, data = _photos(project)
    data['photos'] = [p for p in data['photos'] if p.get('role') != role]
    data['photos'].append({'role': role, 'file': f'photos/{role}.jpg', 'source': h['source'], 'id': h['id'],
                           'page': h['page'], 'title': h['title'], 'author': h['author'], 'license': h['license'],
                           'ai': h['ai'], 'ai_check': h['ai_check'], 'width': w, 'height': hh, 'note': note})
    f.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    small = '  (small: will be blown up on a 1080x1920 cover, see cover_check)' if max(w, hh) < 1280 else ''
    print(f'{out} {w}x{hh} {h["license"]} by {h["author"]}{small}')
    return 0


def key_cut(im, tol=48):
    """Plain studio/flat background: flood-fill from the border where the colour is close to the border's own
    colour. Keeps white parts that are enclosed by an outline (a white shirt or white body half on a white backdrop,
    which rembg removes together with the backdrop)."""
    from PIL import Image, ImageDraw
    w, h = im.size
    mark = im.copy()
    key = (255, 0, 254)
    border = [(x, 0) for x in range(0, w, 8)] + [(x, h - 1) for x in range(0, w, 8)] + \
             [(0, y) for y in range(0, h, 8)] + [(w - 1, y) for y in range(0, h, 8)]
    ref = im.getpixel(border[0])
    for p in border:
        c = mark.getpixel(p)
        if c != key and sum(abs(a - b) for a, b in zip(c, ref)) < tol * 3:
            ImageDraw.floodfill(mark, p, key, thresh=tol)
    a = Image.new('L', (w, h), 255)
    a.putdata([0 if c == key else 255 for c in (mark.get_flattened_data() if hasattr(mark, 'get_flattened_data') else mark.getdata())])
    out = im.convert('RGBA')
    out.putalpha(a)
    return out


def cutout(project, role, model=MODEL, key=False, shrink=0):
    """Background removal (rembg, or --key for a plain backdrop) -> photos/<role>-cut.png trimmed to the subject."""
    from PIL import Image, ImageFilter
    f, data = _photos(project)
    e = next((p for p in data['photos'] if p['role'] == role), None)
    if not e:
        sys.exit(f'no photo with role {role} in {f}: run get first')
    src = project / 'covers' / e['file']
    im = Image.open(src).convert('RGB')
    if key:
        cut, model = key_cut(im), 'key'
    else:
        try:
            import rembg
        except ImportError:
            sys.exit('pip install rembg  (downloads the model once, ~200 MB), or --key for a plain backdrop')
        cut = rembg.remove(im, session=rembg.new_session(model), post_process_mask=True)
    a = cut.split()[3]
    a = a.filter(ImageFilter.MinFilter(3 + 2 * shrink)).filter(ImageFilter.GaussianBlur(1.2))  # eat the old bg's halo
    # (--shrink N eats N px more: an opaque white/grey line the model kept, seen on covers/edge-<id>.png)
    cut.putalpha(a)
    box = a.point(lambda v: 255 if v > 24 else 0).getbbox()
    if not box:
        sys.exit(f'{src}: the model found no subject: pick a photo with one clear subject')
    cut = cut.crop(box)
    sys.path.insert(0, str(ROOT / 'tools'))
    import cutout_edge
    cut = cutout_edge.defringe(cut, im, box)              # no ring in the old backdrop's colour (review round 2)
    out = src.with_name(f'{role}-cut.png')
    cut.save(out)
    holes = hole_share(cut.split()[3])
    touch = edges_touched(a, box)
    cover = sum(1 for v in (lambda b: b.get_flattened_data() if hasattr(b, "get_flattened_data") else b.getdata())(cut.split()[3]) if v > 128) / (cut.width * cut.height)
    e.update(cutout=f'photos/{role}-cut.png', cut_model=model, cut_box=list(box), defringe=True, shrink=shrink)
    f.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    e['cut_holes'] = round(holes, 3)
    e['touch'] = touch
    if set(touch) - {'bottom'}:
        warn_t = (f'  WARN the subject is cut by the photo frame on {"/".join(touch)}: the template pins those sides '
                  f'to the cover edge; a cut on top (or left AND right) shows a straight line: prefer a photo with the whole subject')
    else:
        warn_t = ''
    f.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    warn = f'  WARN {holes:.0%} of the subject box is see-through holes: try --model isnet-general-use or another photo' \
        if holes > HOLES else ''
    print(f'{out} {cut.width}x{cut.height} subject fills {cover:.0%} of its box{warn}{warn_t}: open it and check the edge')
    return 0


TOUCH = 0.04  # share of an edge row/column of the photo covered by the subject = the subject was cut by the frame


def edges_touched(alpha, box):
    """Sides of the ORIGINAL photo the subject runs into (straight cut edges): ['left', 'bottom', ...]."""
    w, h = alpha.size
    m = alpha.point(lambda v: 255 if v > 128 else 0)
    px = m.load()
    side = {'top': [px[x, 0] for x in range(w)], 'bottom': [px[x, h - 1] for x in range(w)],
            'left': [px[0, y] for y in range(h)], 'right': [px[w - 1, y] for y in range(h)]}
    return [k for k, v in side.items() if sum(1 for q in v if q) / len(v) > TOUCH]


HOLES = 0.02   # share of see-through pixels enclosed by the subject (u2net on a frame-filling cat face: ~0.1)


def hole_share(alpha):
    """Transparent pixels not reachable from the image border = holes punched into the subject."""
    from PIL import ImageDraw
    m = alpha.point(lambda v: 0 if v < 64 else 255).convert('L')
    w, h = m.size
    m = m.resize((max(1, w // 4), max(1, h // 4)))
    w, h = m.size
    pad = Image_new(w + 2, h + 2)
    pad.paste(m, (1, 1))
    ImageDraw.floodfill(pad, (0, 0), 128)
    px = pad.get_flattened_data() if hasattr(pad, 'get_flattened_data') else pad.getdata()
    return sum(1 for v in px if v == 0) / (w * h)


def Image_new(w, h):
    from PIL import Image
    return Image.new('L', (w, h), 0)


def defringe_cmd(project, role):
    """Defringe an existing cut-out in place (cut-outs made before v3.8 round 2)."""
    from PIL import Image
    sys.path.insert(0, str(ROOT / 'tools'))
    import cutout_edge
    f, data = _photos(project)
    e = next((p for p in data['photos'] if p['role'] == role and p.get('cutout')), None)
    if not e:
        sys.exit(f'no cut-out for role {role} in {f}')
    p = project / 'covers' / e['cutout']
    if e.get('defringe'):
        print(p, 'already defringed (re-cut with cutout to start from the raw cut)')
        return 0
    orig = project / 'covers' / e['file']
    cutout_edge.defringe(Image.open(p), Image.open(orig) if orig.exists() else None, e.get('cut_box')).save(p)
    e['defringe'] = True
    f.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print(p, 'defringed')
    return 0


def restore(project):
    """Rebuild covers/photos/ (not in git) from photos.json: same source:id, same cut-out model."""
    _, data = _photos(project)
    bad = 0
    for p in list(data['photos']):
        if (project / 'covers' / p['file']).exists() and (not p.get('cutout') or (project / 'covers' / p['cutout']).exists()):
            continue
        if p.get('source') not in SOURCES and p.get('source') != 'local':
            print(f'{p["role"]}: source {p.get("source")!r} cannot be fetched again: put the file back by hand', file=sys.stderr)
            bad = 1
            continue
        keep = {k: p[k] for k in ('note',) if k in p}
        get(project, p['role'], f'{p["source"]}:{p["id"]}', keep.get('note', ''))
        if p.get('cutout'):
            m = p.get('cut_model') or MODEL
            cutout(project, p['role'], MODEL if m == 'key' else m, key=(m == 'key'), shrink=p.get('shrink', 0))
    return bad


def credits(project):
    _, data = _photos(project)
    for p in data['photos']:
        edit = 'ตัดพื้นหลัง ปรับสี ตัดต่อรวมภาพ' if p.get('cutout') else 'ครอป ปรับสี ตัดต่อรวมภาพ'
        print(f'- ปก ({p["role"]}): {p["title"]} by {p["author"]} via {p["source"].title()} ({p["license"]}) '
              f'{p["page"]} [{edit}]')
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sp = ap.add_subparsers(dest='cmd', required=True)
    s = sp.add_parser('search'); s.add_argument('source', choices=list(SOURCES)); s.add_argument('query')
    s.add_argument('--n', type=int, default=12); s.add_argument('--orientation', default='all')
    g = sp.add_parser('get'); g.add_argument('project', type=pathlib.Path); g.add_argument('role'); g.add_argument('ref')
    g.add_argument('--note', default='')
    c = sp.add_parser('cutout'); c.add_argument('project', type=pathlib.Path); c.add_argument('role')
    c.add_argument('--model', default=MODEL)
    c.add_argument('--key', action='store_true', help='plain one-colour backdrop: flood-fill key instead of rembg')
    c.add_argument('--shrink', type=int, default=0, help='erode the edge N px more (a line of old backdrop kept)')
    k = sp.add_parser('credits'); k.add_argument('project', type=pathlib.Path)
    r = sp.add_parser('restore'); r.add_argument('project', type=pathlib.Path)
    df = sp.add_parser('defringe'); df.add_argument('project', type=pathlib.Path); df.add_argument('role')
    a = ap.parse_args(argv)
    if a.cmd == 'search':
        return search(a.source, a.query, a.n, a.orientation)
    if a.cmd == 'get':
        return get(a.project.resolve(), a.role, a.ref, a.note)
    if a.cmd == 'cutout':
        return cutout(a.project.resolve(), a.role, a.model, a.key, a.shrink)
    if a.cmd == 'defringe':
        return defringe_cmd(a.project.resolve(), a.role)
    if a.cmd == 'restore':
        return restore(a.project.resolve())
    return credits(a.project.resolve())


if __name__ == '__main__':
    sys.exit(main())
