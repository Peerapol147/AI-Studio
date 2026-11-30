"""tools/speed_ramp.sh (dev v3.8): fast-slow-fast ramp on a real plate, continuous time, 30 fps."""
import pathlib, shutil, subprocess

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_ramp_changes_length(tmp_path):
    if not shutil.which('ffmpeg'):
        pytest.skip('ffmpeg not installed')
    src = tmp_path / 'in.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=size=320x240:rate=30:duration=4',
                    '-pix_fmt', 'yuv420p', str(src)], check=True)
    out = tmp_path / 'out.mp4'
    r = subprocess.run(['bash', str(ROOT / 'tools' / 'speed_ramp.sh'), str(src), str(out), '2.0', '0.5'], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(out)]))
    # 1 s / 2 + 1.8 s / 0.5 + 1.2 s / 2 = 4.7 s (slow middle makes it longer than the 4 s source)
    assert 4.2 < d < 5.2, d
