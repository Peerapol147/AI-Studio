"""tools/beats.py (dev v3.8, user 2026-11-30 "ใช้เพลงค่อนข้างสนุก"): tempo / energy / drop check + beat grid."""
import json, pathlib, subprocess, sys

import pytest

np = pytest.importorskip('numpy')
sf = pytest.importorskip('soundfile')
pytest.importorskip('librosa')
ROOT = pathlib.Path(__file__).resolve().parents[1]
SR = 22050


def track(bpm, secs, drop_at=None, quiet=0.15):
    t = np.arange(int(SR * secs)) / SR
    y = 0.05 * np.sin(2 * np.pi * 330 * t)
    n = int(0.06 * SR); k = np.arange(n)
    kick = np.sin(2 * np.pi * 70 * k / SR) * np.exp(-k / (0.012 * SR))
    hat = np.random.default_rng(1).normal(0, 1, n) * np.exp(-k / (0.004 * SR))
    for i, b in enumerate(np.arange(0, secs - 0.1, 60 / bpm)):
        loud = 1.0 if drop_at is None or b >= drop_at else quiet
        j = int(b * SR)
        y[j:j + n] += loud * (0.8 * kick + (0.3 * hat if i % 2 else 0))
    return y.astype('float32')


def run(f, *a):
    return subprocess.run([sys.executable, str(ROOT / 'tools' / 'beats.py'), str(f), *a], capture_output=True, text=True)


def test_upbeat_track_with_drop_ok(tmp_path):
    f = tmp_path / 'music-up.wav'
    sf.write(f, track(124, 40, drop_at=8.0), SR)
    r = run(f, '--dur', '25')
    assert r.returncode == 0, r.stderr
    b = json.loads((tmp_path / 'beats.json').read_text())
    assert 118 <= b['bpm'] <= 130, b['bpm']
    assert abs(b['drop'] - 8.0) < 1.0 and b['music_start'] + 25 <= b['length']
    assert b['verdict'] == 'OK' and 'music: OK' in r.stdout and b['file'] == 'music-up.wav'
    assert len(b['downbeats']) >= len(b['beats']) // 4 - 1


def test_slow_flat_track_warns(tmp_path):
    f = tmp_path / 'music-slow.wav'
    sf.write(f, track(78, 40, quiet=1.0) * 0.3, SR)
    r = run(f, '--out', str(tmp_path / 'b.json'))
    b = json.loads((tmp_path / 'b.json').read_text())
    assert b['verdict'] == 'WARN' and any('tempo' in n for n in b['notes']), b
    assert 'music: WARN' in r.stdout
