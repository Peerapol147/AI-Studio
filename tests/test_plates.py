"""tools/plates.py (dev v3.8 r3): plates cut from footage as written in video/plates.json; reuse > 2 = WARN."""
import json, pathlib, shutil, subprocess, sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


@pytest.mark.skipif(not shutil.which('ffmpeg'), reason='ffmpeg not installed')
def test_plates_cut_and_reuse_warn(tmp_path):
    p = tmp_path / 'proj'
    (p / 'assets' / 'footage').mkdir(parents=True)
    (p / 'video').mkdir()
    v = p / 'assets' / 'footage' / 'a.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=size=640x360:rate=30:duration=4',
                    '-pix_fmt', 'yuv420p', str(v)], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=red:s=400x300', '-frames:v', '1',
                    str(p / 'assets' / 'footage' / 'b.jpg')], check=True)
    plates = {'one': {'src': 'assets/footage/a.mp4', 'ss': 0.5, 'dur': 1.0},
              'two': {'src': 'assets/footage/a.mp4', 'ss': 2.0, 'dur': 1.0, 'size': 'half'},
              'three': {'src': 'assets/footage/a.mp4', 'ss': 3.5, 'dur': 1.0},
              'pic': {'src': 'assets/footage/b.jpg'}}
    (p / 'video' / 'plates.json').write_text(json.dumps({'plates': plates}))
    r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'plates.py'), str(p)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    a = p / 'video' / 'assets'
    assert (a / 'one.mp4').exists() and (a / 'pic.jpg').exists()
    wh = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                  '-of', 'csv=p=0', str(a / 'two.mp4')]).decode().strip()
    assert wh == '1080,960'
    assert 'feeds 3 plates' in r.stdout and 'cannot fill' in r.stdout          # 3.5 + 1.0 > 4 s
    assert '| one | assets/footage/a.mp4 | 0.5 | 1.0 | full | one.mp4 |' in r.stdout
