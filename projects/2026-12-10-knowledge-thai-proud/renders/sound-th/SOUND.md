# SOUND.md (thai-proud, video/sound/mix_th.py)

Planning room 2026-12-10: music heard all clip long ~19-20 LU under the voice, no heavy limiter / fast duck / leveler,
final MP4 -14 LUFS, true peak <= -1.5 dBTP, AAC >= 256k. Measured with ffmpeg ebur128 on the files below.

- Voice vo-th.mp3 (stereo as played): -15.5 LUFS
- Music music-jamendo-367026.mp3 from 239.905 s (beats.json music_start): gain -26.1 dB -> -35.0 LUFS = **19.5 LU under the voice**; duck: none (0 dB)
- Mix before master: -15.4 LUFS, sample peak -1.0 dBFS; master gain +1.90 dB
- Safety limiter: alimiter ceiling -2.7 dBFS at 192 kHz, attack 1 ms, release 40 ms; 0.18 % of samples above the ceiling before it (peaks only)
- **FINAL thai-proud-th.mp4: -14.0 LUFS integrated, true peak -2.5 dBTP**, audio aac,48000,275488

## SFX (bundled CC0, .claude/skills/sound-effects/sfx; Freesound / Kenney, licences in LICENSES.md)
- 2.06 s pop/kenney-interface-pluck-001.ogg (peak -16 dBFS before master) <- hook: rank tiles 5 4 3 2 pop
- 3.74 s pop/fs-824189-pop-in-sfx.ogg (peak -10 dBFS before master) <- rank 5 tile pops
- 9.34 s ding/kenney-interface-confirmation-001.ogg (peak -13 dBFS before master) <- UNESCO list stamped "ครบ 4"
- 9.86 s pop/fs-824189-pop-in-sfx.ogg (peak -10 dBFS before master) <- rank 4 tile pops
- 11.84 s pop/fs-447910-plop.ogg (peak -14 dBFS before master) <- map pin "คลองเตย" drops
- 14.28 s impact/kenney-impact-impactpunch-heavy-000.ogg (peak -12 dBFS before master) <- "2017" slams in
- 15.06 s pop/fs-824189-pop-in-sfx.ogg (peak -10 dBFS before master) <- rank 3 tile pops
- 18.18 s ding/kenney-interface-confirmation-002.ogg (peak -13 dBFS before master) <- age counter lands on 18
- 20.20 s pop/fs-824189-pop-in-sfx.ogg (peak -10 dBFS before master) <- rank 2 tile pops
- 22.84 s ding/kenney-interface-confirmation-001.ogg (peak -13 dBFS before master) <- counter lands on 2,000+
- 26.36 s impact/kenney-impact-impactsoft-heavy-000.ogg (peak -12 dBFS before master) <- big "1" + ??? box
- 26.36 s riser/fs-685256-riser-sound-effect-short-wav.ogg (peak -16 dBFS before master) <- riser into the reveal (ends 27.12)
- 27.12 s impact/fs-222517-dramatic-hit.ogg (peak -12 dBFS before master) <- reveal flash: name card นิปุณ
- 27.86 s whoosh/fs810485.ogg (peak -16 dBFS before master) <- gold medal spins in
- 29.60 s pop/kenney-interface-drop-001.ogg (peak -15 dBFS before master) <- first of 4 medals drops
- 29.90 s ding/kenney-interface-glass-001.ogg (peak -15 dBFS before master) <- 4th medal (2014) lands
- 30.98 s ding/kenney-interface-glass-002.ogg (peak -15 dBFS before master) <- Thai tile lights among 9
- 34.32 s pop/fs-824189-pop-in-sfx.ogg (peak -12 dBFS before master) <- send button pops on "พิมพ์มาเลย"

## Music
- music-jamendo-367026.mp3: see assets/CREDITS.md (CC BY 3.0, credit in the description)

## Listen before upload
- 13.3 s "กรังด์ปรีซ์ คานส์ไลออนส์" (TTS read from a phonetic spelling)
- 26.36-27.2 s riser + reveal hit level
- music level under the voice anywhere 3-10 s
