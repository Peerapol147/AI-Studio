#!/usr/bin/env python3
"""Music check + beat grid for a short (dev v3.8; user 2026-11-30 "ใช้เพลงค่อนข้างสนุก").

  python3 tools/beats.py <music file> [--out assets/audio/beats.json] [--dur <clip s>] [--align 0.0]
                         [--shots assets/audio/shots-th.json]

Measures the track and writes beats.json:
  {"file", "bpm", "beats": [s ...], "downbeats": [s ...], "drop": s, "music_start": s, "lufs": .., "lra": ..,
   "energy": .., "verdict": "OK" | "WARN", "notes": [..]}
  beats / downbeats / drop are on the TRACK clock; music_start = where the clip starts in the track: the drop (the
  biggest rise into the loudest part) lands on clip time --align (default 0 = the energy is there from the hook), moved
  by at most +/- one beat so that the hard cuts of --shots fall on beats, and early enough that the track lasts --dur.
  templates/brainrot-v3/build_index.py reads beats.json (beat pulse, music in-point); tools/sound_pass_vo.py takes
  --music-start from it.

Criteria (MUSIC.md; the user's two liked clips had upbeat beds): tempo 110-140 BPM (half/double time counted: 55-70 or
220-280 read as 110-140), energetic (onset strength), a clear drop/lift. Out of range = WARN with the reason: pick
another track (WARN, not a refusal: the director decides with the reason in look.json "why").
Needs librosa, numpy, ffmpeg.
"""
import argparse, json, pathlib, re, subprocess, sys

BPM_RANGE = (110.0, 140.0)
ENERGY_MIN = 0.9          # mean onset strength (librosa, normalised track): calm lofi / ambient ~0.4-0.8, upbeat pop/EDM >= 1


def loudness(path):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', str(path), '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    i = re.findall(r'I:\s+([-\d.]+) LUFS', o)
    lra = re.findall(r'LRA:\s+([-\d.]+) LU', o)
    return (float(i[-1]) if i else None), (float(lra[-1]) if lra else None)


def fold_bpm(b):
    """Read half / double time into the 110-140 window when that is where it lands."""
    for k in (1, 2, 0.5):
        if BPM_RANGE[0] <= b * k <= BPM_RANGE[1]:
            return b * k, k
    return b, 1


def analyse(path):
    import numpy as np, librosa
    y, sr = librosa.load(str(path), sr=22050, mono=True)
    y = y / (np.max(np.abs(y)) or 1)
    env = librosa.onset.onset_strength(y=y, sr=sr)
    tempo, bf = librosa.beat.beat_track(onset_envelope=env, sr=sr)
    bpm = float(np.atleast_1d(tempo)[0])
    beats = librosa.frames_to_time(bf, sr=sr)
    fbpm, k = fold_bpm(bpm)
    if k == 2 and len(beats) > 1:          # librosa found half time: put a beat between every pair
        beats = np.sort(np.concatenate([beats, (beats[:-1] + beats[1:]) / 2]))
    elif k == 0.5:
        beats = beats[::2]
    # downbeats: the phase (of 4) whose beats carry the most onset strength
    if len(beats) >= 8:
        fr = librosa.time_to_frames(beats, sr=sr)
        fr = np.clip(fr, 0, len(env) - 1)
        phase = int(np.argmax([env[fr[p::4]].mean() for p in range(4)]))
        down = beats[phase::4]
    else:
        down = beats[::4]
    # drop: biggest rise of 2 s RMS (next 4 s vs previous 4 s), snapped to the nearest downbeat
    hop = 512
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    t = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=hop)
    win = max(1, int(4 * sr / hop))
    rise = np.array([rms[i:i + win].mean() - rms[max(0, i - win):i].mean() if i > 0 else 0 for i in range(len(rms))])
    rise[t > t[-1] - 6] = -1                                  # a drop needs some track after it
    i = int(np.argmax(rise))
    drop = float(t[i])
    lift = float(rise[i] / (rms.mean() or 1))
    if len(down):
        drop = float(down[np.argmin(np.abs(down - drop))])
    return {'bpm_raw': round(bpm, 1), 'bpm': round(fbpm, 1), 'beats': [round(float(b), 3) for b in beats],
            'downbeats': [round(float(b), 3) for b in down], 'drop': round(drop, 3), 'lift': round(lift, 2),
            'energy': round(float(env.mean()), 2), 'length': round(len(y) / sr, 2)}


def choose_start(a, dur, align, cuts):
    import numpy as np
    beats = np.array(a['beats'])
    period = float(np.median(np.diff(beats))) if len(beats) > 1 else 0.5
    base = a['drop'] - align
    best = None
    for s in np.arange(base - period, base + period + 1e-9, 0.01):
        if s < 0 or (dur and s + dur > a['length']):
            continue
        err = sum(float(np.min(np.abs(beats - s - c))) for c in cuts) if cuts and len(beats) else abs(s - base)
        err += 0.2 * abs(s - base)
        if best is None or err < best[0]:
            best = (err, float(s))
    if best is None:                                          # track too short after the drop: end with the track
        return max(0.0, round(a['length'] - (dur or 0), 3))
    return round(best[1], 3)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('music', type=pathlib.Path)
    ap.add_argument('--out', type=pathlib.Path)
    ap.add_argument('--dur', type=float, default=0.0, help='clip length (s): the track must last from music_start')
    ap.add_argument('--align', type=float, default=0.0, help='clip time where the drop should land (default 0)')
    ap.add_argument('--shots', type=pathlib.Path, help='shots-<lang>.json: hard cuts are pulled onto beats')
    a = ap.parse_args(argv)
    r = analyse(a.music)
    cuts = [s['start'] for s in json.loads(a.shots.read_text())['shots'][1:]] if a.shots else []
    r['music_start'] = choose_start(r, a.dur, a.align, cuts)
    r['lufs'], r['lra'] = loudness(a.music)
    notes = []
    if not BPM_RANGE[0] <= r['bpm'] <= BPM_RANGE[1]:
        notes.append(f'tempo {r["bpm"]} BPM outside {BPM_RANGE[0]:.0f}-{BPM_RANGE[1]:.0f} (user: "เพลงค่อนข้างสนุก"): pick a faster/slower track')
    if r['energy'] < ENERGY_MIN:
        notes.append(f'energy {r["energy"]} < {ENERGY_MIN} (calm / ambient bed): pick an upbeat / energetic track')
    if r['lift'] < 0.25:
        notes.append(f'no clear drop/lift (rise {r["lift"]}): the hook gets no energy kick; pick a track with a build + drop')
    if a.dur and r['music_start'] + a.dur > r['length']:
        notes.append(f'track {r["length"]} s too short for {a.dur} s from {r["music_start"]} s')
    if cuts:
        import numpy as np
        b = np.array(r['beats']) - r['music_start']
        errs = [float(np.min(np.abs(b - c))) for c in cuts] if len(b) else []
        r['cut_beat_ms'] = round(1000 * sum(errs) / len(errs)) if errs else None
    r['verdict'] = 'WARN' if notes else 'OK'
    r['notes'] = notes
    r['file'] = a.music.name
    out = a.out or a.music.parent / 'beats.json'
    out.write_text(json.dumps(r, indent=1) + '\n')
    print(f'{a.music.name}: {r["bpm"]} BPM (raw {r["bpm_raw"]}), energy {r["energy"]}, drop {r["drop"]} s (lift {r["lift"]}), '
          f'{r["lufs"]} LUFS LRA {r["lra"]}, music_start {r["music_start"]} s'
          + (f', cuts {r["cut_beat_ms"]} ms off the beat on average' if r.get('cut_beat_ms') is not None else '') + f' -> {out}')
    for n in notes:
        print('WARN', n)
    print('music:', r['verdict'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
