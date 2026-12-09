#!/usr/bin/env python3
"""organs-spare mix (brief 2026-12-09, replaces the v3.8 16 LU / duck defaults for this clip):
  voice at 0 dB; music bed (look.json music_file) on all clip long, NO ducking, set so its stem is MUSIC_LU under the
  voice stem (both measured with ebur128 over the clip); SFX from cues-th.json; master = one linear gain to -14 LUFS
  plus a light peak catcher (alimiter, 1 ms attack) so true peak <= -1.5 dBTP; AAC 256k mux, video stream copied.

  python3 sound/mix.py <silent.mp4> <out.mp4>
Prints the stem and master numbers (written into editor-notes.md by hand)."""
import json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
VID = HERE.parent
SFX = VID.parents[2] / '.claude' / 'skills' / 'sound-effects' / 'sfx'
VO, MUSIC = VID / 'assets' / 'vo-th.mp3', VID / 'assets' / 'music-el-organs.mp3'
MUSIC_LU, TARGET, TP_MAX = 19.5, -14.0, -1.5
import tempfile
TMP = pathlib.Path(tempfile.mkdtemp(prefix='organs-mix-'))


def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


def meas(f):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    s = out[out.rindex('Summary:'):]
    g = lambda k: float(re.search(k + r':\s+(-?[\d.]+)', s).group(1))
    return {'I': g('I'), 'LRA': g('LRA'), 'TP': g('Peak')}


silent, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(silent)]))
ff('-i', str(VO), '-af', f'aresample=48000,apad,atrim=0:{dur}', '-ac', '2', str(TMP / 'vo.wav'))
ff('-stream_loop', '-1', '-i', str(MUSIC), '-af', f'aresample=48000,atrim=0:{dur},afade=t=in:d=0.05', '-ac', '2', str(TMP / 'm0.wav'))
v, m0 = meas(TMP / 'vo.wav'), meas(TMP / 'm0.wav')
mg = v['I'] - MUSIC_LU - m0['I']
ff('-i', str(TMP / 'm0.wav'), '-af', f'volume={mg:.2f}dB', str(TMP / 'music.wav'))
mu = meas(TMP / 'music.wav')
cues = json.loads((HERE / 'cues-th.json').read_text())['cues']
ins, fl = ['-i', str(TMP / 'vo.wav'), '-i', str(TMP / 'music.wav')], []
for i, c in enumerate(cues):
    ins += ['-i', str(SFX / c['sfx'])]
    ms = int(round(c['t'] * 1000))
    fl.append(f'[{i + 2}:a]aresample=48000,aformat=channel_layouts=stereo,volume={c["gain"]}dB,adelay={ms}|{ms}[s{i}]')
mix = ''.join(f'[s{i}]' for i in range(len(cues)))
fl.append(f'[0:a][1:a]{mix}amix=inputs={2 + len(cues)}:normalize=0:duration=first,atrim=0:{dur}[mx]')
ff(*ins, '-filter_complex', ';'.join(fl), '-map', '[mx]', str(TMP / 'pre.wav'))
pre = meas(TMP / 'pre.wav')
gain = TARGET - pre['I']
for it in range(4):
    ff('-i', str(TMP / 'pre.wav'), '-af', f'volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.79:attack=1:release=60:level=false:asc=1,aresample=48000',
       str(TMP / 'master.wav'))
    ff('-i', str(silent), '-i', str(TMP / 'master.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
       '-ar', '48000', '-shortest', str(out))
    mm = meas(out)
    if abs(mm['I'] - TARGET) <= 0.1 and mm['TP'] <= TP_MAX:
        break
    gain += TARGET - mm['I']
print(json.dumps({'voice_stem': v, 'music_raw': m0, 'music_gain_db': round(mg, 2), 'music_stem': mu,
                  'music_under_voice_LU': round(v['I'] - mu['I'], 2), 'premaster': pre, 'master_gain_db': round(gain, 2),
                  'mp4': mm}, indent=1))
