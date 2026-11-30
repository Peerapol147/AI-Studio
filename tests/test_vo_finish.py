"""tools/vo_finish.sh: locked knowledge voice pace (atempo 1.2 + pause cap, dev v3.8) + loudness -18 LUFS (palmaris feedback 4 and 9)."""
import pathlib, re, shutil, subprocess

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)]))


def test_atempo_and_normalize(tmp_path):
    if not shutil.which('ffmpeg'):
        pytest.skip('ffmpeg not installed')
    raw = tmp_path / 'raw.mp3'
    # quiet "voice" like the palmaris raw take (~-24 LUFS): a tone with gaps
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                    'aevalsrc=0.05*sin(2*PI*220*t)*(0.6+0.4*sin(2*PI*3*t))*lt(mod(t\\,1)\\,0.8):d=5:s=44100',
                    str(raw)], check=True)
    out = tmp_path / 'vo-th.mp3'
    r = subprocess.run(['bash', str(ROOT / 'tools' / 'vo_finish.sh'), str(raw), str(out)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    lufs = float(re.search(r'([-\d.]+) LUFS integrated', r.stdout).group(1))
    assert abs(lufs - -18) <= 1.0, r.stdout
    assert abs(_dur(out) - _dur(raw) / 1.2) < 0.1


def test_values_from_look_json(tmp_path):
    if not shutil.which('ffmpeg'):
        pytest.skip('ffmpeg not installed')
    raw = tmp_path / 'raw.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'sine=f=300:d=4', '-af', 'volume=-20dB', str(raw)], check=True)
    lk = tmp_path / 'look.json'
    lk.write_text('{"atempo": 1.25, "vo_lufs": -20}')
    r = subprocess.run(['bash', str(ROOT / 'tools' / 'vo_finish.sh'), str(raw), str(tmp_path / 'o.mp3'), str(lk)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert 'target -20 LUFS, atempo 1.25' in r.stdout
    assert abs(_dur(tmp_path / 'o.mp3') - 4 / 1.25) < 0.1


def test_pause_cap_from_look_json(tmp_path):
    """dev v3.8 (user 2026-11-30 "พูดเร็วๆ หน่อย"): pauses longer than pause_max shrink, the speech itself stays."""
    if not shutil.which('ffmpeg'):
        pytest.skip('ffmpeg not installed')
    raw = tmp_path / 'raw.mp3'
    # 5 x (0.6 s tone + 0.8 s silence) = 7 s, of which 4 s are pauses
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                    'aevalsrc=0.2*sin(2*PI*220*t)*lt(mod(t\\,1.4)\\,0.6):d=7:s=44100', str(raw)], check=True)
    lk = tmp_path / 'look.json'
    lk.write_text('{"atempo": 1.0, "vo_lufs": -18, "pause_max": 0.2, "pause_db": -35}')
    r = subprocess.run(['bash', str(ROOT / 'tools' / 'vo_finish.sh'), str(raw), str(tmp_path / 'o.mp3'), str(lk)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert 'pause cap 0.2' in r.stdout
    d = _dur(tmp_path / 'o.mp3')
    assert 3.0 < d < 5.0, d                   # 3 s of tone kept, pauses cut to ~0.1-0.3 s each
