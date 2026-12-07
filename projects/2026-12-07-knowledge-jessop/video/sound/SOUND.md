# SOUND.md: เสียง v1 (jessop-th-v1.mp4)

- **เสียงพากย์:** `assets/audio/vo-th.mp3` (เสียงผู้ใช้ ไม่ตัด/ไม่เร่ง) 0 dB
- **เพลง:** "The Evidence – Dark Investigation Cinematic Suspense" โดย TheArtistArc (https://www.youtube.com/watch?v=adVmLfXLuFE) ไฟล์ `assets/audio/music-the-evidence.mp3`
  - **ไลเซนส์ยังไม่ยืนยัน:** มาจาก YouTube ผ่านคอมบ้าน คำอธิบายคลิประบุ copyright-free; ยังไม่ได้เปิดหน้ายืนยันเอง (ผู้ใช้ยอมรับความเสี่ยงลิขสิทธิ์) — ถ้าโดน Content ID ให้สลับเป็นเพลงสำรองใน `assets/footage/MAP.md`
  - เริ่มเพลงที่วินาที **14.068** ของแทร็ก เพื่อให้ drop (78.30 วิของเพลง จาก `tools/beats.py`) ลงตรง **64.23 วิ "ใบพัดยักษ์"** = จุดเฉลย
  - จุดตัดภาพทั้ง 51 ช็อตเลื่อนลงกริดเพลง (โน้ตตัวเขบ็ต 123 BPM จาก `assets/audio/beats.json`) ในกรอบ -0.14/+0.08 วิจากคำพูด (`cue` = เวลาคำ, `start` = เวลาตัดจริง ใน `shots.json`)
- **มิกซ์:** `tools/sound_pass_vo.py` ค่าเริ่มต้น: เพลงต่ำกว่าเสียงพูด 16 LU (วัดจริง bed -32.0 LUFS vs เสียงพูด -16.0 LUFS ในมิกซ์), duck 5 dB, sfx -3 dB
  - ผลวัดบน MP4 ที่ส่งออก: **-16.5 LUFS integrated, true peak -5.0 dBFS** (mono -16.5 / -5.0)
  - หมายเหตุ log: "Music ducked 100%" เพราะเสียงพากย์พูดต่อเนื่องแทบไม่มีช่วงหยุด (ช่วงหยุด ≤0.25 วิ) — bed ยังอยู่ 16 LU ใต้เสียงพูดตามเป้า; ตัวเลข "cut-to-beat error" ใน log ใช้กริดของ librosa (อ่านได้ 181 BPM ผิด) ไม่ใช่กริด 123 BPM ที่ใช้ตัดจริง ไม่ต้องสนใจ
- **SFX (CC0 ทั้งหมด จากคลัง skill sound-effects, ไม่มี Mixkit)** 13 จุด เฉพาะจุดมีความหมาย ≈1 ต่อ 7 วิ: cue อยู่ใน `shots.json` `"sfx"` → build เขียน `sound/cues.json`

| วิ | จุด | ไฟล์ |
|---|---|---|
| 2.87 | "แต่" → Britannic | whoosh/fs-683101-quick-woosh.ogg |
| 5.07 | "เรือล่มซ้ำสอง" | impact/fs-222517-dramatic-hit.ogg |
| 13.87 | ชื่อเธอ | whoosh/fs-264777-swoosh.ogg |
| 21.69 | Hawke พุ่งชน (+shake) | impact/kenney-impact-impactpunch-heavy-000.ogg |
| 28.54 | ภูเขาน้ำแข็ง | whoosh/fs-169867-swoosh.ogg |
| 37.50 | 4 ปีต่อมา (light leak) | transition/fs-816262-broomstick-whoosh-3-quiet-okm1.ogg |
| 51.28 | ทุ่นระเบิด (แสงวาบ+shake) | impact/kenney-sci-lowfrequency-explosion-000.ogg |
| 57.65 | กระโดดลงทะเล | whoosh/fs830856.ogg |
| 63.40-64.23 | ไต่เข้าเฉลย | riser/fs-396161-scary-hits-risers-001.ogg |
| 64.23 | ใบพัดยักษ์ (flash) | impact/fs-177242-cinematic-impact.ogg |
| 70.95 | เรือชูชีพแหลก | impact/kenney-impact-impactpunch-heavy-001.ogg |
| 78.62 | หัวกระแทก (ดำวาบ+shake) | impact/kenney-impact-impactsoft-heavy-000.ogg |
| 92.06 | สามลำ | whoosh/fs-683101-quick-woosh.ogg |

## ทำซ้ำ
```
cd video && python3 build.py && npx hyperframes render -o ../renders/jessop-th-v1-silent.mp4
python3 tools/sound_pass_vo.py --video renders/jessop-th-v1-silent.mp4 --cues video/sound/cues.json \
  --music assets/audio/music-the-evidence.mp3 --music-start 14.068 --voice assets/audio/vo-th.mp3 \
  --manifest .claude/skills/sound-effects/sfx/manifest.json --out <dir>     # -> <dir>/after.mp4
ffmpeg -i renders/jessop-th-v1-silent.mp4 -i <dir>/after.mp4 -map 0:v -map 1:a -c copy renders/jessop-th-v1.mp4
```
(ต้องมี python ที่มี librosa/matplotlib: venv; ภาพแก้แต่เวลาไม่เปลี่ยน = mux เสียงเดิมด้วย `-c copy` ได้เลย ไม่เข้ารหัสเสียงซ้ำ)

## ฟังด้วยหูฟัง 5 จุด
2.87 (whoosh ตัดจาก hook), 5.07 (impact "ซ้ำสอง"), 51.28 (ระเบิด: ดังสุดในคลิป ไม่ควรกลบคำว่า "ทุ่นระเบิด"), 63.4-64.23 (riser → drop ตรง "ใบพัดยักษ์"), 78.62 (impact "หัวกระแทก")
