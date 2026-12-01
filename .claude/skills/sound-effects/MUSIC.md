# Music (AI Studio)

**Mixkit is not used** (planning room 2026-11-28: its licence cannot be verified for this channel). The Mixkit track
list that was here was removed.

Music for an episode is **only** the track in the project's `look.json` `"music_file"`:

1. The voice step searches by the look's `music_mood` with `tools/music.sh music "<mood in English>" <project>`
   (Openverse -> Jamendo / Wikimedia, CC0 or CC BY only, never NC/ND) and writes the credit into `assets/CREDITS.md`.
2. Openverse answers 429: download a known track straight from Jamendo with
   `bash tools/get.sh "https://prod-1.storage.jamendo.com/?trackid=<id>&format=mp31" assets/audio/music-jamendo-<id>.mp3`,
   only after the track page (`https://www.jamendo.com/track/<id>`) or an earlier credit shows CC BY / CC BY-SA / CC0;
   add the credit with `tools/credits.py add`.
3. No verified licence = no track: the director asks the user. The editor never picks another track.

## Choosing the track (dev v3.8, user 2026-11-30 "ใช้เพลงค่อนข้างสนุก")
- Tempo **~110-140 BPM**, upbeat / energetic (pop, funk, electro, hip-hop beat). Not lofi, ambient, piano or "calm".
- A clear **drop / lift** that can sit on the hook (the clip starts on the energetic part, not a slow intro).
- Check every candidate: `python3 tools/beats.py assets/audio/<file> --dur <clip s> [--shots assets/audio/shots-th.json]`
  -> `music: OK` (tempo, energy, drop) and `assets/audio/beats.json` (beat grid, drop, `music_start`). `music: WARN` =
  pick another track, or write why in look.json "why".
- Download 3-5 candidates, keep the best OK one. Measured 2026-11-30: "Upbeat Corporate" (Jamendo 1670486) 117.5 BPM OK;
  "happy hour" / "Awesomeway Ongsay" 161 BPM and "Gliding Through City Streets" 152 BPM too fast; "FUNNY FACE" 99 BPM.

## Level and beat sync
Masters differ by 7 LU (the same five tracks: -7.9 to -14.8 LUFS; the desert track -22.3 LUFS) so a fixed dB is wrong
(desert: -24 dB = 37 LU under the voice, inaudible). `tools/sound_pass_vo.py` now sets the bed **16 LU under the voice**
by measurement (`--music-lu 16`, 14-18 ok; duck 5 dB — r3: at 19 LU / duck 8 the duck never released between the
short pauses and the bed sat ~-35 LUFS, review v3.8-B; nobody has listened yet; `off` = old fixed `--music-db`) and starts the track at
`--music-start <beats.json music_start>`. build_index.py reads beats.json for the beat pulse (look.json fx.beat) and
the preview's music in-point.

Pass the track to the mix with `--music assets/audio/<music_file>` and its source and licence from `assets/CREDITS.md`:

    --music-source '"<title>" by <artist>, Jamendo <link>' --music-license "CC BY 4.0" \
    --music-start "$(python3 -c 'import json;print(json.load(open("assets/audio/beats.json"))["music_start"])')"

The mix scripts (`scripts/sound_pass.py`, `tools/sound_pass_vo.py`) refuse a Mixkit track, licence or sound.
