#!/usr/bin/env python3
"""Story-v1 Short sound: voice as is + one steady music bed ~20 LU under the voice (no duck, no SFX),
then one static gain so the mix lands at -14 LUFS with true peak <= -1.5 dBTP.
usage: python3 mix.py <a|b> <silent.mp4> <out.mp4>
Measures with ffmpeg loudnorm print; voice gets a gentle 2:1 compressor, mix gets a static gain + transient peak limiter (no loudnorm processing).
"""
import json, os, re, subprocess, sys

KEY, SILENT, OUT = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
NAME = {'a': 'a-fire', 'b': 'b-alive'}[KEY]
VO = os.path.join(PROJ, 'assets', 'audio', f'{NAME}.mp3')
MUSIC = os.path.join(PROJ, 'assets', 'audio', 'music-jamendo-5dc042e4.mp3')  # zero-project, CC BY 3.0
MUSIC_IN = {'a': 8.0, 'b': 100.0}[KEY]   # in-points inside the steady part of the track
BED_LU = 20.0
TARGET, TP_MAX = -14.0, -1.5
DUR = float(json.load(open(os.path.join(PROJ, f'video-short-{KEY}', 'build.json')))['duration'])
TMP = os.path.join(PROJ, f'video-short-{KEY}', '.mix')
os.makedirs(TMP, exist_ok=True)


def meas(path, af=''):
    chain = (af + ',' if af else '') + 'loudnorm=I=-14:TP=-1.5:print_format=json'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', chain, '-f', 'null', '-'],
                       capture_output=True, text=True)
    j = json.loads(re.findall(r'\{[^{}]*\}', r.stderr)[-1])
    return float(j['input_i']), float(j['input_tp'])


def run(*a):
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *a], check=True)


vo_wav = os.path.join(TMP, 'vo.wav'); mu_wav = os.path.join(TMP, 'music.wav'); mix_wav = os.path.join(TMP, 'mix.wav')
# gentle voice compression (2:1 above -14 dBFS); the few transient peaks left are caught by a peak limiter below
run('-i', VO, '-af', f'acompressor=threshold=0.2:ratio=2:attack=5:release=100:knee=4,apad=whole_dur={DUR}', '-t', str(DUR), '-ar', '48000', '-ac', '2', vo_wav)
run('-ss', str(MUSIC_IN), '-i', MUSIC, '-t', str(DUR), '-af',
    f'afade=t=in:d=0.4,afade=t=out:st={DUR-1.8:.2f}:d=1.8', '-ar', '48000', '-ac', '2', mu_wav)
vo_i, _ = meas(vo_wav)
mu_i, _ = meas(mu_wav)
mu_gain = (vo_i - BED_LU) - mu_i
run('-i', vo_wav, '-i', mu_wav, '-filter_complex',
    f'[1:a]volume={mu_gain:.2f}dB[m];[0:a][m]amix=inputs=2:normalize=0:duration=first[o]', '-map', '[o]',
    '-c:a', 'pcm_f32le', mix_wav)
mix_i, mix_tp = meas(mix_wav)
g = TARGET - mix_i
lim_db = -2.3 - g   # sample-peak ceiling before the gain, 0.8 dB margin for inter-sample (true) peaks
af = f'alimiter=limit={10 ** (lim_db / 20):.4f}:attack=1:release=40:level=disabled:asc=1,volume={g:.2f}dB'
fin_wav = os.path.join(TMP, 'final.wav')
run('-i', mix_wav, '-af', af, '-c:a', 'pcm_f32le', fin_wav)
fi, ftp = meas(fin_wav)
assert ftp <= TP_MAX, (fi, ftp)
run('-i', SILENT, '-i', fin_wav, '-map', '0:v:0', '-map', '1:a:0',
    '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', '30',
    '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT)
print(json.dumps({'vo_lufs': vo_i, 'music_lufs_raw': mu_i, 'music_gain_db': round(mu_gain, 2),
                  'bed_under_voice_lu': BED_LU, 'mix_gain_db': round(g, 2), 'limiter_ceiling_db_before_gain': round(lim_db, 2), 'mix_tp_before': mix_tp, 'final_wav_lufs': fi, 'final_wav_tp': ftp}))
