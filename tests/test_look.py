"""tools/look.py: pick avoids the channel's last 3 looks; check refuses repeats (local projects/ and ep branches)."""
import json, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOL = ROOT / 'tools' / 'look.py'
BASE = {'template': 'brainrot-v3', 'palette': 'sunrise-coral', 'font': 'prompt', 'caption': 'box', 'opening': 'pov',
        'cover': 'card', 'transition': 'slide', 'music_mood': 'lofi', 'voice': 'liam', 'music_file': 'music-a.mp3',
        'tts_model': 'eleven_v3', 'atempo': 1.2, 'pause_max': 0.2, 'pause_db': -35, 'vo_lufs': -18}


def repo(tmp_path, git=False):
    r = tmp_path / 'repo'
    (r / 'templates' / 'looks').mkdir(parents=True)
    shutil.copy(ROOT / 'templates' / 'looks' / 'looks.json', r / 'templates' / 'looks' / 'looks.json')
    (r / 'projects').mkdir()
    if git:
        g(r, 'init', '-q', '-b', 'main')
    return r


def g(r, *a):
    subprocess.run(['git', '-C', str(r), '-c', 'user.email=t@t', '-c', 'user.name=t', *a], check=True, capture_output=True)


def ep(r, pid, look=None, html=None):
    d = r / 'projects' / pid
    d.mkdir(parents=True)
    (d / 'brief.md').write_text('x')
    if look is not None:
        (d / 'look.json').write_text(json.dumps(look))
    if html:
        (d / 'video').mkdir()
        (d / 'video' / 'index.html').write_text(html)
    return d


def run(*a):
    return subprocess.run([sys.executable, str(TOOL), *map(str, a)], capture_output=True, text=True)


def test_pick_avoids_last_three_and_passes_check(tmp_path):
    r = repo(tmp_path)
    ep(r, '2026-11-20-knowledge-a', {**BASE, 'palette': 'night-violet', 'opening': 'question'})
    ep(r, '2026-11-21-knowledge-b', {**BASE, 'palette': 'sunrise-coral', 'opening': 'pov', 'music_file': 'music-b.mp3'})
    ep(r, '2026-11-21-knowledge-c', {**BASE, 'palette': 'mint-paper', 'opening': 'number', 'music_file': 'music-c.mp3'})
    new = r / 'projects' / '2026-11-22-knowledge-new'
    res = run('pick', new, '--write', '--no-git')
    assert res.returncode == 0, res.stderr
    look = json.loads((new / 'look.json').read_text())
    assert look['palette'] not in ('night-violet', 'sunrise-coral', 'mint-paper')
    assert look['opening'] == 'midstory'                     # the only opening not used in the last 3
    assert run('pick', new, '--write', '--no-git').returncode != 0   # never overwrites
    res = run('check', new, '--no-git')
    assert res.returncode == 0 and 'look: OK' in res.stdout and 'music_file not set' in res.stdout
    assert run('check', new, '--final', '--no-git').returncode == 1  # final needs the music track
    look['music_file'] = 'music-new.mp3'
    look['cover_text'] = 'แมวกลัวน้ำจริงไหม?'
    (new / 'look.json').write_text(json.dumps(look))
    assert run('check', new, '--final', '--no-git').returncode == 0


def test_same_palette_or_opening_as_previous_fails(tmp_path):
    r = repo(tmp_path)
    ep(r, '2026-11-21-knowledge-b', BASE)
    new = ep(r, '2026-11-22-knowledge-new', {**BASE, 'opening': 'number', 'music_file': 'm2.mp3'})
    res = run('check', new, '--no-git')
    assert res.returncode == 1 and 'palette' in res.stdout and 'ERROR' in res.stdout
    (new / 'look.json').write_text(json.dumps({**BASE, 'palette': 'ocean-teal', 'music_file': 'm2.mp3'}))
    res = run('check', new, '--no-git')
    assert res.returncode == 1 and "opening 'pov'" in res.stdout


def test_legacy_episode_counts_as_v2_look_and_music_from_html(tmp_path):
    r = repo(tmp_path)
    ep(r, '2026-11-21-knowledge-old', None, html='<audio src="assets/music-jamendo-b386828e.mp3"></audio>')
    new = ep(r, '2026-11-22-knowledge-new', {**BASE, 'palette': 'night-violet', 'music_file': 'music-jamendo-b386828e.mp3'})
    res = run('check', new, '--no-git')
    assert res.returncode == 1
    assert 'brainrot-v2 look' in res.stdout and "palette 'night-violet'" in res.stdout and 'music_file' in res.stdout


def test_identical_visual_look_to_third_last_fails_other_channel_ignored(tmp_path):
    r = repo(tmp_path)
    ep(r, '2026-11-19-knowledge-a', BASE)
    ep(r, '2026-11-20-knowledge-b', {**BASE, 'palette': 'mono-yellow', 'opening': 'number', 'music_file': 'b.mp3'})
    ep(r, '2026-11-21-knowledge-c', {**BASE, 'palette': 'ocean-teal', 'opening': 'question', 'music_file': 'c.mp3'})
    ep(r, '2026-11-21-football-z', {**BASE, 'palette': 'retro-cream', 'opening': 'midstory'})
    new = ep(r, '2026-11-22-knowledge-new', {**BASE, 'music_file': 'n.mp3'})
    res = run('check', new, '--no-git')
    assert res.returncode == 1 and 'identical to 2026-11-19-knowledge-a' in res.stdout
    assert 'football' not in res.stdout


def test_episode_only_on_a_git_branch_is_compared(tmp_path):
    r = repo(tmp_path, git=True)
    (r / 'README').write_text('x'); g(r, 'add', '.'); g(r, 'commit', '-qm', 'base')
    g(r, 'checkout', '-qb', 'claude/ep-2026-11-21-b')
    ep(r, '2026-11-21-knowledge-b', {**BASE, 'palette': 'ocean-teal'})
    g(r, 'add', '.'); g(r, 'commit', '-qm', 'ep b')
    g(r, 'checkout', '-q', 'main')
    assert not (r / 'projects' / '2026-11-21-knowledge-b').exists()
    new = ep(r, '2026-11-22-knowledge-new', {**BASE, 'palette': 'ocean-teal', 'opening': 'number', 'music_file': 'z.mp3'})
    res = run('check', new)
    assert res.returncode == 1 and 'claude/ep-2026-11-21-b' in res.stdout and "palette 'ocean-teal'" in res.stdout
    assert run('check', new, '--no-git').returncode == 0     # without git history there is nothing to repeat


def test_unknown_value_fails_voice_id_matches_catalog_name(tmp_path):
    r = repo(tmp_path)
    ep(r, '2026-11-21-knowledge-b', {**BASE, 'voice': 'liam'})
    new = ep(r, '2026-11-22-knowledge-new', {**BASE, 'palette': 'neon', 'opening': 'number', 'voice': 'id:TX3LPaxmHKxFdv7VOQHJ',
                                              'music_file': 'q.mp3'})
    res = run('check', new, '--no-git')
    assert res.returncode == 1 and "palette: 'neon' not in" in res.stdout
    assert 'voice' not in res.stdout.split('compared with')[0] and 'ERROR voice' not in res.stdout  # id:TX3L... = Liam = the lock


def test_voice_comparison_still_works_where_not_locked(tmp_path):
    r = repo(tmp_path)
    ep(r, '2026-11-21-football-b', {**BASE, 'voice': 'george'})
    new = ep(r, '2026-11-22-football-new', {**BASE, 'palette': 'ocean-teal', 'opening': 'number',
                                            'voice': 'id:JBFqnCBsd6RMkjVDRZzb', 'music_file': 'q.mp3', 'cover_text': 'x'})
    res = run('check', new, '--no-git')
    assert res.returncode == 0 and 'WARN  voice' in res.stdout   # football has no lock: same voice twice = WARN


def test_knowledge_voice_locked_to_liam(tmp_path):
    """User 2026-11-26 (palmaris feedback 9): same voice and pace every episode; 2026-11-29 "เสียง Liam ทุกคลิป"
    (was George) -> Liam TX3LPaxmHKxFdv7VOQHJ, eleven_v3, -18 LUFS; 2026-11-30 "พูดเร็วๆ หน่อย" (dev v3.8):
    pauses capped at 0.2 s (-35 dB) + atempo 1.2 (was 1.1)."""
    r = repo(tmp_path)
    ep(r, '2026-11-20-knowledge-a', {**BASE, 'palette': 'night-violet', 'opening': 'question', 'voice': 'liam'})
    ep(r, '2026-11-21-knowledge-b', {**BASE, 'palette': 'mint-paper', 'opening': 'number', 'voice': 'liam',
                                     'music_file': 'b.mp3'})
    new = r / 'projects' / '2026-11-22-knowledge-new'
    assert run('pick', new, '--write', '--no-git').returncode == 0
    look = json.loads((new / 'look.json').read_text())
    assert look['voice'] == 'liam' and look['tts_model'] == 'eleven_v3' and look['atempo'] == 1.2 and look['vo_lufs'] == -18
    assert look['pause_max'] == 0.2 and look['pause_db'] == -35
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())
    assert cat['voice']['liam']['id'] == 'TX3LPaxmHKxFdv7VOQHJ'
    assert look['palette'] not in ('night-violet', 'mint-paper') and look['opening'] not in ('question', 'number')
    look.update(music_file='n.mp3', cover_text='ร่างกายมีอะไหล่สำรอง')
    (new / 'look.json').write_text(json.dumps(look))
    res = run('check', new, '--final', '--no-git')
    assert res.returncode == 0, res.stdout
    assert 'WARN  voice' not in res.stdout                    # same voice as last time is the rule, not a repeat
    del look['atempo']
    (new / 'look.json').write_text(json.dumps(look))
    assert 'WARN  atempo not set' in run('check', new, '--no-git').stdout
    assert run('check', new, '--final', '--no-git').returncode == 1
    look['atempo'] = 1.2
    for bad in ({'voice': 'george'}, {'voice': 'id:JBFqnCBsd6RMkjVDRZzb'}, {'tts_model': 'eleven_v4'}, {'atempo': 1.1}, {'pause_max': 0.5}):
        (new / 'look.json').write_text(json.dumps({**look, **bad}))
        res = run('check', new, '--no-git')
        k = next(iter(bad))
        assert res.returncode == 1 and f'ERROR {k}:' in res.stdout and 'locked' in res.stdout, res.stdout
    # the other "no repeat" rules still hold with the voice locked
    (new / 'look.json').write_text(json.dumps({**look, 'palette': 'mint-paper'}))
    assert run('check', new, '--no-git').returncode == 1


def test_pick_rotates_voice_on_unlocked_channel(tmp_path):
    r = repo(tmp_path)
    ep(r, '2026-11-21-football-b', {**BASE, 'voice': 'george'})
    new = r / 'projects' / '2026-11-22-football-new'
    assert run('pick', new, '--write', '--no-git').returncode == 0
    look = json.loads((new / 'look.json').read_text())
    assert look['voice'] == 'liam' and 'tts_model' not in look


def test_cover_text_repeat_or_similar_fails(tmp_path):
    r = repo(tmp_path)
    old = ep(r, '2026-11-20-knowledge-knuckle', None)
    (old / 'thumbnail.md').write_text('# ปก\n- ข้อความ (≤4 คำ): **"กร๊อบ = ข้อเสื่อม?"** ตัวใหญ่\n')
    ep(r, '2026-11-21-knowledge-b', {**BASE, 'palette': 'ocean-teal', 'opening': 'number', 'cover_text': 'ตดในอวกาศ'})
    look = {**BASE, 'palette': 'mono-yellow', 'opening': 'question', 'music_file': 'n.mp3'}
    new = ep(r, '2026-11-22-knowledge-knee', {**look, 'cover_text': 'กร๊อบ = ข้อเสื่อม?'})
    res = run('check', new, '--no-git')
    assert res.returncode == 1 and 'too close to 2026-11-20-knowledge-knuckle' in res.stdout and 'similarity 1.00' in res.stdout
    (new / 'look.json').write_text(json.dumps({**look, 'cover_text': 'เข่ากร๊อบ = ข้อเสื่อม?'}))
    assert run('check', new, '--no-git').returncode == 1         # one word added is still the same cover
    (new / 'look.json').write_text(json.dumps({**look, 'cover_text': 'เข่าลั่นตอนลุก อันตรายไหม?'}))
    assert run('check', new, '--no-git').returncode == 0


def test_music_from_credits_json_and_future_episodes_ignored(tmp_path):
    r = repo(tmp_path)
    old = ep(r, '2026-11-21-knowledge-lore', None)
    (old / 'assets' / 'credits').mkdir(parents=True)
    (old / 'assets' / 'credits' / 'music.json').write_text('{"audio/music-jamendo-a573d9da.mp3": "Dark Space"}')
    ep(r, '2026-11-25-knowledge-future', {**BASE, 'palette': 'ocean-teal'})
    new = ep(r, '2026-11-22-knowledge-new', {**BASE, 'music_file': 'music-jamendo-a573d9da.mp3', 'cover_text': 'x'})
    res = run('check', new, '--no-git')
    assert res.returncode == 1 and 'music_file music-jamendo-a573d9da.mp3 = previous episode 2026-11-21-knowledge-lore' in res.stdout
    assert 'future' not in res.stdout


def test_no_ep_branches_warns_and_final_fails(tmp_path):
    r = repo(tmp_path, git=True)
    new = ep(r, '2026-11-22-knowledge-new', {**BASE, 'cover_text': 'x'})
    res = run('check', new)
    assert res.returncode == 0 and 'WARN  git knows no claude/ep-* branch' in res.stdout
    res = run('check', new, '--final')
    assert res.returncode == 1 and 'ERROR git knows no claude/ep-* branch' in res.stdout


def _thumb(d, line):
    (d / 'thumbnail.md').write_text(f'# ปก\n{line}\n')


def test_cover_repeat_caught_across_all_episodes_and_quoted_format(tmp_path):
    """The real case: knee-crack (11-20) reused the knuckle-crack (11-18) cover ~10 episodes later, and the
    knuckle-crack thumbnail.md writes the text in plain quotes (TH "...") not **bold**."""
    r = repo(tmp_path)
    old = ep(r, '2026-11-18-knowledge-knuckle-crack')
    _thumb(old, '- ข้อความ ≤4 คำ: TH "กร๊อบ = ข้อเสื่อม?" | EN "CRACK = ARTHRITIS?"')
    pals = ['night-violet', 'mint-paper', 'mono-yellow', 'ocean-teal']
    for i in range(4):                                   # 4 newer episodes push the knuckle one out of the last 3
        ep(r, f'2026-11-19-knowledge-filler{i}', {**BASE, 'palette': pals[i], 'cover_text': f'เรื่องที่ {i} ไม่ซ้ำกันเลย',
                                                   'music_file': f'f{i}.mp3'})
    new = ep(r, '2026-11-20-knowledge-knee-crack', {**BASE, 'palette': 'sunrise-coral', 'opening': 'number',
                                                    'cover_text': 'กร๊อบ = ข้อเสื่อม?', 'music_file': 'n.mp3'})
    res = run('check', new, '--no-git')
    assert res.returncode == 1 and '2026-11-18-knowledge-knuckle-crack' in res.stdout and 'cover_text' in res.stdout


def test_cover_text_reader_formats():
    sys.path.insert(0, str(ROOT / 'tools'))
    import look
    assert look._cover_from_thumb('- ข้อความ ≤4 คำ: TH "หาว = ขาดออกซิเจน?" | EN "YAWN"') == 'หาว = ขาดออกซิเจน?'
    assert look._cover_from_thumb('- ข้อความ (≤4 คำ): **แมวกลัวน้ำ?** ตัวใหญ่ + ป้าย "รู้ไหม?"') == 'แมวกลัวน้ำ?'
    assert look._cover_from_thumb('- ข้อความ ≤4 คำ: **"ผีอำ = ผีจริง?"** (ตัวใหญ่)') == 'ผีอำ = ผีจริง?'
    assert look._cover_from_thumb('ข้อยกเว้นจาก skill: skill ห้ามข้อความปกซ้ำชื่อคลิป') is None


def test_music_reused_within_last_three_warns(tmp_path):
    r = repo(tmp_path)
    ep(r, '2026-11-20-knowledge-a', {**BASE, 'palette': 'mint-paper', 'opening': 'question', 'music_file': 'same.mp3'})
    ep(r, '2026-11-21-knowledge-b', {**BASE, 'palette': 'ocean-teal', 'opening': 'number', 'music_file': 'other.mp3'})
    new = ep(r, '2026-11-22-knowledge-new', {**BASE, 'palette': 'night-violet', 'opening': 'pov',
                                             'music_file': 'same.mp3', 'cover_text': 'ใหม่หมด'})
    res = run('check', new, '--no-git')
    assert 'WARN  music_file same.mp3 also used in 2026-11-20-knowledge-a' in res.stdout


def test_cover_palette_dark_even_when_the_look_is_light(tmp_path):
    """caffeine-ranking 2026-11-27: the user liked the glowing map on a dark cover, pick had drawn mint-paper.
    pick on a light palette writes a dark cover_palette (not the previous episode's); --final refuses a light cover
    palette; the same cover palette as the previous episode is refused."""
    r = repo(tmp_path)
    ep(r, '2026-11-20-knowledge-a', {**BASE, 'palette': 'night-violet', 'opening': 'question', 'cover_palette': 'ocean-teal'})
    new = r / 'projects' / '2026-11-22-knowledge-new'
    assert run('pick', new, '--write', '--no-git', '--set', 'palette=mint-paper').returncode == 0
    look = json.loads((new / 'look.json').read_text())
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())
    assert look['palette'] == 'mint-paper' and look['cover_palette'] not in ('mint-paper', 'retro-cream', 'ocean-teal')
    look.update(music_file='music-new.mp3', cover_text='กาแฟแก้วไหนแรงสุด?')
    (new / 'look.json').write_text(json.dumps(look))
    assert run('check', new, '--final', '--no-git').returncode == 0
    del look['cover_palette']                                       # cover would be mint-paper = light
    (new / 'look.json').write_text(json.dumps(look))
    res = run('check', new, '--no-git')
    assert res.returncode == 0 and 'is light' in res.stdout
    res = run('check', new, '--final', '--no-git')
    assert res.returncode == 1 and 'cover palette \'mint-paper\' is light' in res.stdout and 'night-violet' in res.stdout
    look['cover_palette'] = 'ocean-teal'                            # = previous episode's cover palette
    (new / 'look.json').write_text(json.dumps(look))
    res = run('check', new, '--no-git')
    assert res.returncode == 1 and 'cover palette \'ocean-teal\' = previous episode' in res.stdout
    look['cover_palette'] = 'pink'
    (new / 'look.json').write_text(json.dumps(look))
    assert 'cover_palette \'pink\' not in' in run('check', new, '--no-git').stdout
    src = (ROOT / 'tools' / 'cover_shot.js').read_text()
    assert 'look.cover_palette || look.palette' in src


def test_pick_never_repeats_previous_cover_palette_and_passes_check(tmp_path):
    """review v3.7 Y1: pick on a dark palette copied it to cover_palette without checking the previous episode's cover
    (5/40 picks then failed check). Every palette x previous cover combination: pick -> check has no cover error."""
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())
    pals = [k for k in cat['palette'] if not k.startswith('_')]
    i = 0
    for pal in pals:
        for prev_cover in ('night-violet', 'ocean-teal', 'mono-yellow', 'sunrise-coral'):
            i += 1
            r = repo(tmp_path / f'r{i}')
            other = next(p for p in pals if p != pal)
            ep(r, '2026-11-20-knowledge-a', {**BASE, 'palette': other, 'opening': 'question', 'cover_palette': prev_cover})
            new = r / 'projects' / '2026-11-22-knowledge-new'
            assert run('pick', new, '--write', '--no-git', '--set', f'palette={pal}').returncode == 0
            look = json.loads((new / 'look.json').read_text())
            assert look['cover_palette'] != prev_cover, (pal, prev_cover, look['cover_palette'])
            res = run('check', new, '--no-git')
            assert 'cover palette' not in ''.join(l for l in res.stdout.splitlines() if l.startswith('ERROR')), res.stdout


def test_fx_set_rotates_per_episode(tmp_path):
    """dev v3.8 (user 2026-11-30 "Motion หลากหลาย ลูกเล่นเยอะๆ"): pick draws a motion set (text/hit/impact/cut/ramp/beat)
    from looks.json "fx", never the previous episode's value in a slot; check refuses unknown values and warns on a
    repeat of the whole set."""
    cat = json.loads((ROOT / 'templates' / 'looks' / 'looks.json').read_text())
    slots = [k for k in cat['fx'] if not k.startswith('_')]
    assert set(slots) == {'text', 'hit', 'impact', 'cut', 'ramp', 'beat', 'sticker', 'camera', 'frame'}
    assert {'pop', 'bounce', 'typewriter', 'slam', 'scalein'} <= set(cat['fx']['text'])
    assert {'wipe', 'iris'} <= set(cat['transition'])
    r = repo(tmp_path)
    prev_fx = {'text': 'pop', 'hit': 'slam', 'impact': 'shake', 'cut': ['kick', 'blur'], 'ramp': 'on', 'beat': 'pulse', 'sticker': 'badge', 'camera': 'push', 'frame': 'card'}
    ep(r, '2026-11-20-knowledge-a', {**BASE, 'palette': 'night-violet', 'opening': 'question', 'fx': prev_fx})
    seen = set()
    for i in range(6):
        new = r / 'projects' / f'2026-11-2{1 + i % 8}-knowledge-new{i}'
        assert run('pick', new, '--write', '--no-git').returncode == 0
        fx = json.loads((new / 'look.json').read_text())['fx']
        assert set(fx) == set(slots)
        for slot, v in fx.items():
            vals = v if isinstance(v, list) else [v]
            assert all(x in cat['fx'][slot] for x in vals), (slot, v)
            if slot != 'cut':
                assert v != prev_fx[slot], (slot, v)            # differs from the previous episode in every slot
        assert 2 <= len(fx['cut']) <= 3 and fx['cut'][0] != 'kick'
        seen.add(json.dumps(fx, sort_keys=True))
        shutil.rmtree(new)
    assert len(seen) >= 3                                       # projects get different sets
    new = r / 'projects' / '2026-11-22-knowledge-x'
    new.mkdir(parents=True)
    look = {**BASE, 'palette': 'ocean-teal', 'opening': 'number', 'music_file': 'n.mp3', 'cover_text': 'ใหม่เอี่ยม', 'fx': prev_fx}
    (new / 'look.json').write_text(json.dumps(look))
    res = run('check', new, '--no-git')
    # same fx + same caption/transition/cover as the previous episode: only the opening differs -> refused (v3.8)
    assert res.returncode == 1 and 'WARN  fx' in res.stdout and 'style differs from 2026-11-20-knowledge-a in only 1' in res.stdout, res.stdout
    (new / 'look.json').write_text(json.dumps({**look, 'fx': {**prev_fx, 'text': 'wobble'}}))
    res = run('check', new, '--no-git')
    assert res.returncode == 1 and 'ERROR fx.text' in res.stdout, res.stdout


def test_style_differs_from_last_three_in_3_ways(tmp_path):
    """User 2026-11-30 (covers): "มันซ้ำและไม่หลากหลาย … เปลี่ยนรูปเฉยๆ มันก็น่าเบื่อ" -> a new episode must differ from EACH of the
    last 3 in >= 3 style dimensions (caption, transition, opening, cover, fx text/hit/impact/sticker/cut); colour and font
    do not count. pick prefers values not used in the last 3, so a chain of picks always passes."""
    r = repo(tmp_path)
    days = ['2026-11-21', '2026-11-22', '2026-11-23', '2026-11-24', '2026-11-25', '2026-11-26']
    looks = []
    for i, day in enumerate(days):
        new = r / 'projects' / f'{day}-knowledge-ep{i}'
        assert run('pick', new, '--write', '--no-git').returncode == 0
        look = json.loads((new / 'look.json').read_text())
        look.update(music_file=f'm{i}.mp3', cover_text=['แมวกลัวน้ำ', 'ฟ้าผ่าซ้ำ', 'ปลาหมึกสามใจ', 'ฝันตกตึก', 'กาแฟกับนอน', 'นิ้วเหี่ยวในน้ำ'][i])
        (new / 'look.json').write_text(json.dumps(look))
        res = run('check', new, '--no-git')
        assert res.returncode == 0, res.stdout
        for old in looks[-3:]:
            dims = sum(1 for d in ('caption', 'transition', 'opening', 'cover') if look[d] != old[d]) + \
                sum(1 for k in ('text', 'hit', 'impact', 'sticker') if look['fx'][k] != old['fx'][k])
            assert dims >= 3, (look, old)
        looks.append(look)
    # a copy of the last look with only colours/font changed is refused
    last = r / 'projects' / '2026-11-27-knowledge-copy'
    last.mkdir(parents=True)
    copy = {**looks[-1], 'palette': 'mint-paper' if looks[-1]['palette'] != 'mint-paper' else 'ocean-teal',
            'font': 'kanit' if looks[-1]['font'] != 'kanit' else 'noto', 'music_file': 'z.mp3', 'cover_text': 'ใหม่หมดเลยจ้า'}
    (last / 'look.json').write_text(json.dumps(copy))
    res = run('check', last, '--no-git')
    assert res.returncode == 1 and 'in only 0 of 11 ways' in res.stdout and 'colour and font do not count' in res.stdout, res.stdout


def test_style_diff_compares_whole_sets():
    """review v3.8-B: stickers [badge, burst, tag] vs [burst, tag, badge] look the same to a viewer -> not a difference."""
    sys.path.insert(0, str(ROOT / 'tools'))
    import look
    a = {'fx': {'sticker': ['badge', 'burst', 'tag'], 'text': ['pop', 'slam'], 'cut': ['kick', 'blur']}}
    b = {'fx': {'sticker': ['burst', 'tag', 'badge'], 'text': ['pop', 'bounce'], 'cut': ['blur', 'kick']}}
    d = look.style_diff(a, b)
    assert 'fx.sticker' not in d and 'fx.cut' not in d and 'fx.text' in d
