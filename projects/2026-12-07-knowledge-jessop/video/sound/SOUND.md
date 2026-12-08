# SOUND.md: เสียง v2 (jessop-th-v2.mp4)

v2 (2026-12-08): เสียงพากย์เทคใหม่ 97.65 วิ (ตัดหลวมขึ้น) ทุกช็อต/ซับ/ตัวนับ/ป้าย/sfx retime ตามคำเดิม (จับคู่ข้อความเก่า↔ใหม่ทีละตัวอักษร) เพลงเริ่มใหม่ที่ 12.488 วิ ให้ drop ลง "ใบพัดยักษ์" 65.81 วิ; เพลงผ่าน acompressor 4:1 (threshold -26 dBFS) ก่อนมิกซ์ เพื่อให้ช่วงหลัง drop ไม่ดังขึ้นมากลบเสียงพูด และ impact ลดลง 5 dB

- **เสียงพากย์:** `assets/audio/vo-th.mp3` (เสียงผู้ใช้ ไม่ตัด/ไม่เร่ง) 0 dB
- **เพลง:** "The Evidence – Dark Investigation Cinematic Suspense" โดย TheArtistArc (https://www.youtube.com/watch?v=adVmLfXLuFE) ไฟล์ `assets/audio/music-the-evidence.mp3`
  - **ไลเซนส์ยังไม่ยืนยัน:** มาจาก YouTube ผ่านคอมบ้าน คำอธิบายคลิประบุ copyright-free; ยังไม่ได้เปิดหน้ายืนยันเอง (ผู้ใช้ยอมรับความเสี่ยงลิขสิทธิ์) — ถ้าโดน Content ID ให้สลับเป็นเพลงสำรองใน `assets/footage/MAP.md`
  - เริ่มเพลงที่วินาที **12.488** ของแทร็ก เพื่อให้ drop (78.30 วิของเพลง จาก `tools/beats.py`) ลงตรง **65.81 วิ "ใบพัดยักษ์"** = จุดเฉลย
  - จุดตัดภาพทั้ง 51 ช็อตเลื่อนลงกริดเพลง (โน้ตตัวเขบ็ต 123 BPM จาก `assets/audio/beats.json`) ในกรอบ -0.14/+0.08 วิจากคำพูด (`cue` = เวลาคำ, `start` = เวลาตัดจริง ใน `shots.json`)
- **มิกซ์:** `tools/sound_pass_vo.py` ค่าเริ่มต้น: เพลงต่ำกว่าเสียงพูด 16 LU (วัดจริง bed -32.0 LUFS vs เสียงพูด -16.0 LUFS ในมิกซ์), duck 5 dB, sfx -3 dB
  - ผลวัดบน MP4 ที่ส่งออก v2: **-16.5 LUFS integrated, true peak -4.6 dBFS** (mono -16.5 / -4.6)
  - **ความชัดของเสียงพูด (วัดเสียงพูดเทียบเพลง+sfx ในช่วงเดียวกัน):** hook 0-3 วิ 17.8 dB, impact "ซ้ำสอง" 10.3 dB, drop 65.7-66.8 14.7 dB, หลัง drop 10.7 dB, ช่วงเฉลย 69-75 15.3 dB, ทุ่นระเบิด 9.7 dB, หัวกระแทก 12.3 dB, กลางคลิป 12.8 dB
  - หมายเหตุ log: "Music ducked 100%" เพราะเสียงพากย์พูดต่อเนื่องแทบไม่มีช่วงหยุด (ช่วงหยุด ≤0.25 วิ) — bed ยังอยู่ 16 LU ใต้เสียงพูดตามเป้า; ตัวเลข "cut-to-beat error" ใน log ใช้กริดของ librosa (อ่านได้ 181 BPM ผิด) ไม่ใช่กริด 123 BPM ที่ใช้ตัดจริง ไม่ต้องสนใจ
- **SFX (CC0 ทั้งหมด จากคลัง skill sound-effects, ไม่มี Mixkit)** 13 จุด เฉพาะจุดมีความหมาย ≈1 ต่อ 7 วิ: cue อยู่ใน `shots.json` `"sfx"` → build เขียน `sound/cues.json`

| วิ | จุด | ไฟล์ |
|---|---|---|
| 2.98 | แต่ -> Britannic (-10 dB) | whoosh/fs-683101-quick-woosh.ogg |
| 5.18 | เรือล่มซ้ำสอง (-14 dB) | impact/fs-222517-dramatic-hit.ogg |
| 14.22 | ชื่อเธอ (-12 dB) | whoosh/fs-264777-swoosh.ogg |
| 22.68 | Hawke พุ่งชน (-12 dB) | impact/kenney-impact-impactpunch-heavy-000.ogg |
| 29.51 | ภูเขาน้ำแข็ง (-12 dB) | whoosh/fs-169867-swoosh.ogg |
| 38.53 | 4 ปีต่อมา (-8 dB) | transition/fs-816262-broomstick-whoosh-3-quiet-okm1.ogg |
| 53.05 | ทุ่นระเบิด (-10 dB) | impact/kenney-sci-lowfrequency-explosion-000.ogg |
| 59.62 | กระโดดลงทะเล (-10 dB) | whoosh/fs830856.ogg |
| 64.98 | ไต่เข้าเฉลย (-10 dB) | riser/fs-396161-scary-hits-risers-001.ogg |
| 65.81 | ใบพัดยักษ์ (-11 dB) | impact/fs-177242-cinematic-impact.ogg |
| 73.27 | เรือชูชีพแหลก (-12 dB) | impact/kenney-impact-impactpunch-heavy-001.ogg |
| 81.33 | หัวกระแทก (-11 dB) | impact/kenney-impact-impactsoft-heavy-000.ogg |
| 94.37 | 3 ลำ (-12 dB) | whoosh/fs-683101-quick-woosh.ogg |

## ทำซ้ำ
```
cd video && python3 build.py && npx hyperframes render -o ../renders/jessop-th-v2-silent.mp4
python3 tools/sound_pass_vo.py --video renders/jessop-th-v2-silent.mp4 --cues video/sound/cues.json \
  --music assets/audio/music-the-evidence.mp3 --music-start 12.488 (เพลงผ่าน acompressor=threshold=0.05:ratio=4:attack=20:release=400 ก่อน) --voice assets/audio/vo-th.mp3 \
  --manifest .claude/skills/sound-effects/sfx/manifest.json --out <dir>     # -> <dir>/after.mp4
ffmpeg -i renders/jessop-th-v2-silent.mp4 -i <dir>/after.mp4 -map 0:v -map 1:a -c copy renders/jessop-th-v2.mp4
```
(ต้องมี python ที่มี librosa/matplotlib: venv; ภาพแก้แต่เวลาไม่เปลี่ยน = mux เสียงเดิมด้วย `-c copy` ได้เลย ไม่เข้ารหัสเสียงซ้ำ)

## ฟังด้วยหูฟัง 5 จุด
0-3 (hook: เสียงพูดเหนือเพลง 17.8 dB), 5.18 (impact "ซ้ำสอง"), 53.11 (ระเบิด: ดังสุด ไม่ควรกลบ "ทุ่นระเบิด"), 64.98-65.81 (riser → drop "ใบพัดยักษ์"), 81.33 (impact "หัวกระแทก")
