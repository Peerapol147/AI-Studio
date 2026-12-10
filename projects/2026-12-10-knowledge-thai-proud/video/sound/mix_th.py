#!/usr/bin/env python3
"""thai-proud sound pass (copied from thai-only) (planning room 2026-12-10, replaces sound_pass_vo defaults for this episode):
music (look.json music_file, from beats.json music_start) heard all clip long, set ~19.5 LU under the voice as measured,
NO duck, no leveler; SFX only on on-screen events (bundled CC0, skill sound-effects); master gained to -14 LUFS with one
light true-peak safety limiter (peaks only), AAC 256k; every number measured on the final MP4 (ffmpeg ebur128).
  python3 mix_th.py <silent-or-any video.mp4> <out.mp4>"""
import json, os, re, subprocess, sys, pathlib
import numpy as np, librosa, soundfile as sf
SR = 48000
HERE = pathlib.Path(__file__).resolve().parent; PROJ = HERE.parents[1]; ROOT = PROJ.parents[1]
SFX = ROOT / '.claude/skills/sound-effects/sfx'
VID, OUT = sys.argv[1], sys.argv[2]
MUSIC_LU = 19.5
CUES = [  # t (s), file, gain dB (relative to the file's own peak), what is on screen, [offset into the file (s)]
    (2.06, 'pop/kenney-interface-pluck-001.ogg', -16, 'hook: rank tiles 5 4 3 2 pop'),
    (3.74, 'pop/fs-824189-pop-in-sfx.ogg', -10, 'rank 5 tile pops'),
    (9.34, 'ding/kenney-interface-confirmation-001.ogg', -13, 'UNESCO list stamped "ครบ 4"'),
    (9.86, 'pop/fs-824189-pop-in-sfx.ogg', -10, 'rank 4 tile pops'),
    (11.84, 'pop/fs-447910-plop.ogg', -14, 'map pin "คลองเตย" drops'),
    (14.28, 'impact/kenney-impact-impactpunch-heavy-000.ogg', -12, '"2017" slams in'),
    (15.06, 'pop/fs-824189-pop-in-sfx.ogg', -10, 'rank 3 tile pops'),
    (18.18, 'ding/kenney-interface-confirmation-002.ogg', -13, 'age counter lands on 18'),
    (20.20, 'pop/fs-824189-pop-in-sfx.ogg', -10, 'rank 2 tile pops'),
    (22.84, 'ding/kenney-interface-confirmation-001.ogg', -13, 'counter lands on 2,000+'),
    (26.36, 'impact/kenney-impact-impactsoft-heavy-000.ogg', -12, 'big "1" + ??? box'),
    (26.36, 'riser/fs-685256-riser-sound-effect-short-wav.ogg', -16, 'riser into the reveal (ends 27.12)', 1.54),
    (27.12, 'impact/fs-222517-dramatic-hit.ogg', -12, 'reveal flash: name card นิปุณ'),
    (27.86, 'whoosh/fs810485.ogg', -16, 'gold medal spins in'),
    (29.60, 'pop/kenney-interface-drop-001.ogg', -15, 'first of 4 medals drops'),
    (29.90, 'ding/kenney-interface-glass-001.ogg', -15, '4th medal (2014) lands'),
    (30.98, 'ding/kenney-interface-glass-002.ogg', -15, 'Thai tile lights among 9'),
    (34.32, 'pop/fs-824189-pop-in-sfx.ogg', -12, 'send button pops on "พิมพ์มาเลย"'),
]
run = lambda c: subprocess.run(c, capture_output=True, text=True)
def lufs(path, peak=False):
    o = run(['ffmpeg', '-nostats', '-i', str(path), '-af', 'ebur128' + ('=peak=true' if peak else ''), '-f', 'null', '-']).stderr
    I = float(re.findall(r'I:\s+([-\d.]+) LUFS', o)[-1])
    P = float(re.findall(r'Peak:\s+([-\d.]+) dBFS', o)[-1]) if peak else None
    return I, P
def lufs_arr(a, name):
    f = HERE / f'_{name}.wav'; sf.write(f, a, SR); r = lufs(f, True); f.unlink(); return r
def load(p):
    a, _ = librosa.load(str(p), sr=SR, mono=False); a = np.atleast_2d(a)
    return (np.vstack([a, a]) if a.shape[0] == 1 else a[:2]).T
dur = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VID]).stdout)
N = int(round(dur * SR))
vo = load(PROJ / 'assets/audio/vo-th.mp3')[:N]; vo = np.pad(vo, ((0, N - len(vo)), (0, 0)))
look = json.loads((PROJ / 'look.json').read_text()); beats = json.loads((PROJ / 'assets/audio/beats.json').read_text())
ms = float(beats['music_start'])
mu = load(PROJ / 'assets/audio' / look['music_file']); mu = mu[int(ms * SR):int(ms * SR) + N]
mu = np.pad(mu, ((0, N - len(mu)), (0, 0)))
f = int(0.02 * SR); mu[:f] *= np.linspace(0, 1, f)[:, None]; f = int(0.35 * SR); mu[-f:] *= np.linspace(1, 0, f)[:, None]
vI, _ = lufs_arr(vo, 'vo'); mI, _ = lufs_arr(mu, 'mu')
g = (vI - MUSIC_LU) - mI; mu *= 10 ** (g / 20)
mI2, _ = lufs_arr(mu, 'mu2')
fx = np.zeros_like(vo); log = []
for t, fn, gdb, what, *off in CUES:
    a = load(SFX / fn); a = a[int((off[0] if off else 0) * SR):]; pk = np.abs(a).max() or 1; a = a / pk * 10 ** (gdb / 20)      # peak-normalised, then gain
    i = int(t * SR); n = min(len(a), N - i); fx[i:i + n] += a[:n]
    log.append(f'- {t:.2f} s {fn} (peak {gdb} dBFS before master) <- {what}')
mix = vo + mu + fx
mI0, mP0 = lufs_arr(mix, 'mix')
gain = -14.0 - mI0 + 0.5     # the AAC encode + limiter land ~0.3 LU low (measured)
raw = HERE / 'mix_raw.wav'; sf.write(raw, mix, SR, subtype='FLOAT')
# light true-peak safety limiter only (no compressor / leveler / duck): ceiling -2.7 dBFS sample peak, 4x oversampled
af = (f'volume={gain:.2f}dB,aresample=192000,alimiter=limit={10 ** (-2.7 / 20):.4f}:attack=1:release=40:level=false:asc=1,'
      'aresample=48000')
r = run(['ffmpeg', '-v', 'error', '-y', '-i', VID, '-i', str(raw), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', af,
         '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT])
if r.returncode: sys.exit(r.stderr)
I, P = lufs(OUT, True)
# how much the limiter touched: compare the gained mix without limiter
pre = mix * 10 ** (gain / 20); over = float((np.abs(pre) > 10 ** (-2.7 / 20)).mean() * 100)
br = run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=bit_rate,codec_name,sample_rate', '-of', 'csv=p=0', OUT]).stdout.strip()
vI_mix = vI  # both measured as they play (stereo)
rep = ['# SOUND.md (thai-proud, video/sound/mix_th.py)', '',
       'Planning room 2026-12-10: music heard all clip long ~19-20 LU under the voice, no heavy limiter / fast duck / leveler,',
       'final MP4 -14 LUFS, true peak <= -1.5 dBTP, AAC >= 256k. Measured with ffmpeg ebur128 on the files below.', '',
       f'- Voice vo-th.mp3 (stereo as played): {vI:.1f} LUFS', f'- Music {look["music_file"]} from {ms:.3f} s (beats.json music_start): gain {g:+.1f} dB -> {mI2:.1f} LUFS = **{vI - mI2:.1f} LU under the voice**; duck: none (0 dB)',
       f'- Mix before master: {mI0:.1f} LUFS, sample peak {mP0:.1f} dBFS; master gain {gain:+.2f} dB',
       f'- Safety limiter: alimiter ceiling -2.7 dBFS at 192 kHz, attack 1 ms, release 40 ms; {over:.2f} % of samples above the ceiling before it (peaks only)',
       f'- **FINAL {pathlib.Path(OUT).name}: {I:.1f} LUFS integrated, true peak {P:.1f} dBTP**, audio {br}', '',
       '## SFX (bundled CC0, .claude/skills/sound-effects/sfx; Freesound / Kenney, licences in LICENSES.md)'] + log + [
       '', '## Music', f'- {look["music_file"]}: see assets/CREDITS.md (CC BY 3.0, credit in the description)', '',
       '## Listen before upload', '- 13.3 s "กรังด์ปรีซ์ คานส์ไลออนส์" (TTS read from a phonetic spelling)', '- 26.36-27.2 s riser + reveal hit level', '- music level under the voice anywhere 3-10 s']
outd = PROJ / 'renders/sound-th'; outd.mkdir(parents=True, exist_ok=True)
(outd / 'SOUND.md').write_text('\n'.join(rep) + '\n'); print('\n'.join(rep))
