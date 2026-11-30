"""tools/fx_cues.py (dev v3.8): every trick of a brainrot-v3 build gets a sound cue."""
import json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_cues_from_build(tmp_path):
    data = {'sc': [{'id': 'a', 'a': 0, 'k': 'none'}, {'id': 'b', 'a': 1.0, 'k': 'wipe'}, {'id': 'c', 'a': 2.0, 'k': 'cut'}],
            'cutfx': [{'t': 2.0, 'kind': 'glitch'}], 'impacts': [{'t': 3.0, 'kind': 'shake'}, {'t': 3.05, 'kind': 'punch'}],
            'events': [{'t': 4.0, 'do': 'sticker', 'icon': 'flame'}, {'t': 5.0, 'do': 'focus'}]}
    idx = tmp_path / 'index.html'
    idx.write_text('<script>const D=' + json.dumps(data) + ', DUR=D.dur;</script>')
    r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'fx_cues.py'), str(idx)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    c = json.loads((tmp_path / 'sound' / 'cues-th.json').read_text())
    assert [(x['t'], x['type']) for x in c] == [(1.0, 'movement'), (2.0, 'error_or_tech'), (3.0, 'reveal'),
                                                (4.0, 'appear'), (5.0, 'hover_or_small_ui')]   # 3.05 dropped (< 0.15 s)
    assert all(x['gain'] <= -16 for x in c)
