# DELIVERY.md: ถ้ำหลวง

| ขั้น | สถานะ | ไฟล์ |
|---|---|---|
| research | ✅ (เปิดได้: PMC 2 งาน + Wikipedia; ข่าวต่างประเทศเปิดไม่ได้จากเครือข่ายนี้ ติด ⚠️) | research.md |
| hook 3 แบบ + เลือก A | ✅ | script.md |
| บทล็อก (1,127 ตัว รวมวรรค) | ✅ | script.md, script-vo-th.txt |
| ภาพจริง ≥15 | ✅ 46 รายการ (ใช้ 22) | images.md, urls.tsv |
| เสียง | ⏸ ห้องวางแผนตัดสิน: **ผู้ใช้อัดเอง** (ElevenLabs ห้ามใช้) รอลิงก์ Google Drive | READ-ME-TO-RECORD.md |
| words.json | ⏸ รอเสียง | — |
| shotlist | ✅ เวลาประมาณ ต้องจับเวลาใหม่จาก words.json | shotlist.md |
| เพลง | ✅ Illway (CC BY 3.0, 86 BPM) | music.md, assets/audio/music-illway.mp3 |
| upload.md | ✅ | upload.md |

## ยอดใช้ ElevenLabs
- ห้องนี้ใช้จริง: **0 ตัว** (คำขอ TTS เดียวถูกปฏิเสธ quota_exceeded: เหลือ 589 ต้องใช้ 902 เครดิต) · ยอดบัญชีตอนเช็ก 9,411/10,000 · รีเซ็ต 2 ม.ค. 2027
- อัดเมื่อมีโควตา: `bash tools/tts.sh TX3LPaxmHKxFdv7VOQHJ projects/2026-12-04-knowledge-thamluang/script-vo-th.txt projects/2026-12-04-knowledge-thamluang/assets/audio/vo-raw-th.mp3 eleven_v3`
  แล้ว `tools/vo_finish.sh <raw> vo-th.mp3 <atempo ที่ทำให้ได้ ~14 ตัว/วิ> -18 0.45` (สูตร story: เว้นหายใจ 0.3-0.5 วิ ไม่ใช่ 0.2 ของ v3.8) → `tools/words.sh vo-th.mp3 words.json tha` → ถอดเสียงเช็กคำ: หมูป่า, ถ้ำหลวง, จ่าแซม, ริชาร์ด แฮร์ริส, ปีหกเอ็ด, กรกฎา
