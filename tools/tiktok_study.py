#!/usr/bin/env python3
"""เรียน hook/โครงสร้างจากช่อง TikTok (ทีมใช้เอง ไม่ต้องให้ผู้ใช้ดู)

ใช้ Apify MCP (proxy แนบ key ให้) + ffmpeg + ElevenLabs STT (proxy แนบ key ให้)
วิดีโอ/เสียงที่โหลดมาเก็บนอก repo (ค่าเริ่มต้น $STUDY_DIR หรือ /tmp/tiktok-study) ห้าม commit คลิปของคนอื่น
commit ได้เฉพาะบทวิเคราะห์ใน docs/hooks/

  python3 tools/tiktok_study.py list  <handle> [--n 60]           # ดึงรายการคลิป → <dir>/<handle>/list.json + ตารางเรียงวิว
  python3 tools/tiktok_study.py fetch <handle> <video_id|url>...    # โหลดคลิป + contact sheet (24 ภาพ) + เฟรม 0-3 วิ
  python3 tools/tiktok_study.py stt   <handle> <video_id>... [--max-sec 75]  # ถอดเสียง (กินโควตา ElevenLabs: เช็กก่อน)
  python3 tools/tiktok_study.py top   <handle> [--k 12]             # = fetch คลิปวิวสูงสุด k ตัว (ไม่ถอดเสียง)

ผลต่อคลิป: <dir>/<handle>/<id>/{meta.json, v.mp4, sheet.jpg, hook.jpg, stt.json, transcript.txt}
"""
import json, os, subprocess, sys, time, urllib.request

MCP = "https://mcp.apify.com/"
ACTOR = "clockworks/tiktok-scraper"
BASE = os.environ.get("STUDY_DIR", "/tmp/tiktok-study")


def sh(*a, **k):
    return subprocess.run(a, check=True, capture_output=True, text=True, **k).stdout


def _post(body, sid=None):
    h = ["-H", "Content-Type: application/json", "-H", "Accept: application/json, text/event-stream",
         "-H", "Mcp-Protocol-Version: 2025-06-18"]
    if sid:
        h += ["-H", f"Mcp-Session-Id: {sid}"]
    out = subprocess.run(["curl", "-s", "-m", "600", "-D", "-", MCP, *h, "-d", json.dumps(body)],
                         check=True, capture_output=True, text=True).stdout
    sid_out, data = sid, None
    for line in out.splitlines():
        if line.lower().startswith("mcp-session-id:"):
            sid_out = line.split(":", 1)[1].strip()
        if line.startswith("data: "):
            data = json.loads(line[6:])
    return sid_out, data


def apify_call(input_):
    sid, _ = _post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
        "protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "tiktok_study", "version": "1"}}})
    _post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
    _, d = _post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {
        "name": "call-actor", "arguments": {"actor": ACTOR, "input": input_, "waitSecs": 45}}}, sid)
    if not d or "result" not in d:
        sys.exit(f"apify: ไม่มีผลลัพธ์ {d}")
    run = json.loads(d["result"]["content"][0]["text"])
    for _ in range(40):  # รอสูงสุด ~30 นาที
        if run.get("status") not in ("READY", "RUNNING"):
            break
        print("apify: รอ run", run.get("runId"), run.get("statusMessage") or "", file=sys.stderr)
        _, d = _post({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {
            "name": "get-actor-run", "arguments": {"runId": run["runId"], "waitSecs": 45}}}, sid)
        run = {**run, **json.loads(d["result"]["content"][0]["text"])}
    if "output" not in run:
        ds = (run.get("storages") or {}).get("datasets", {}).get("default", {}).get("id") or run.get("defaultDatasetId")
        run["output"] = {"dataset": f"https://api.apify.com/v2/datasets/{ds}/items"}
    if run.get("status") != "SUCCEEDED":
        sys.exit(f"apify: {run.get('status')} {run.get('statusMessage')}")
    url = run["output"]["dataset"]
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.load(r)


def slim(it):
    vm = it.get("videoMeta") or {}
    return {
        "id": it["id"], "url": it.get("webVideoUrl"), "text": it.get("text"),
        "date": (it.get("createTimeISO") or "")[:10], "dur": vm.get("duration"),
        "views": it.get("playCount", 0), "likes": it.get("diggCount", 0), "comments": it.get("commentCount", 0),
        "shares": it.get("shareCount", 0), "saves": it.get("collectCount", 0),
        "pinned": it.get("isPinned"), "slideshow": it.get("isSlideshow"),
        "media": (it.get("mediaUrls") or [None])[0],
    }


def d_handle(h):
    p = os.path.join(BASE, h.lstrip("@"))
    os.makedirs(p, exist_ok=True)
    return p


def cmd_list(h, n=60):
    items = apify_call({"profiles": [h.lstrip("@")], "resultsPerPage": n, "shouldDownloadVideos": False,
                        "shouldDownloadCovers": False, "shouldDownloadSubtitles": False})
    rows = sorted((slim(i) for i in items if i.get("id")), key=lambda r: -r["views"])
    json.dump(rows, open(os.path.join(d_handle(h), "list.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{len(rows)} คลิป (เรียงวิว)  save%=เซฟ/วิว share%=แชร์/วิว")
    for r in rows:
        v = max(r["views"], 1)
        print(f'{r["id"]} {r["date"]} {r["dur"]:>4}s {r["views"]:>9,} save {100*r["saves"]/v:4.1f}% '
              f'share {100*r["shares"]/v:4.2f}%  {(r["text"] or "")[:60]}')


def cmd_fetch(h, ids):
    ids = [i.rstrip("/").split("/")[-1].split("?")[0] for i in ids]
    urls = [f"https://www.tiktok.com/@{h.lstrip('@')}/video/{i}" for i in ids]
    items = apify_call({"postURLs": urls, "shouldDownloadVideos": True, "shouldDownloadCovers": False,
                        "shouldDownloadSubtitles": False})
    for it in items:
        m = slim(it)
        d = os.path.join(d_handle(h), m["id"])
        os.makedirs(d, exist_ok=True)
        json.dump(m, open(os.path.join(d, "meta.json"), "w"), ensure_ascii=False, indent=1)
        v = os.path.join(d, "v.mp4")
        if m["media"] and not os.path.exists(v):
            urllib.request.urlretrieve(m["media"], v)
        if not os.path.exists(v):
            print(m["id"], "ไม่มีวิดีโอ (slideshow/โหลดไม่ได้)")
            continue
        dur = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v))
        fps = min(1.0, 24 / dur)
        sh("ffmpeg", "-v", "error", "-y", "-i", v, "-vf", f"fps={fps:.4f},scale=270:-1,tile=6x4", "-frames:v", "1",
           os.path.join(d, "sheet.jpg"))
        # 3 วิแรก: 8 เฟรม (ทุก 0.375 วิ) ดู hook ละเอียด
        sh("ffmpeg", "-v", "error", "-y", "-t", "3", "-i", v, "-vf", "fps=8/3,scale=270:-1,tile=4x2", "-frames:v", "1",
           os.path.join(d, "hook.jpg"))
        sh("ffmpeg", "-v", "error", "-y", "-i", v, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k",
           os.path.join(d, "a.mp3"))
        print(m["id"], f"{dur:.0f}s", "→", d)


def cmd_stt(h, ids, max_sec=75):
    for i in ids:
        d = os.path.join(d_handle(h), i)
        a = os.path.join(d, "a.mp3")
        if os.path.exists(os.path.join(d, "transcript.txt")):
            print(i, "มีแล้ว"); continue
        src = a
        if max_sec:
            src = os.path.join(d, "a_cut.mp3")
            sh("ffmpeg", "-v", "error", "-y", "-t", str(max_sec), "-i", a, src)
        out = subprocess.run(["curl", "-s", "-m", "300", "https://api.elevenlabs.io/v1/speech-to-text",
                              "-H", "xi-api-key: proxy-injected", "-F", "model_id=scribe_v1", "-F", "language_code=tha",
                              "-F", f"file=@{src}"], check=True, capture_output=True, text=True).stdout
        j = json.loads(out)
        if "words" not in j:
            sys.exit(f"stt {i}: {out[:300]}")
        json.dump(j, open(os.path.join(d, "stt.json"), "w"), ensure_ascii=False)
        lines, line, st = [], "", None
        for w in j["words"]:
            if w["type"] != "word":
                continue
            st = w["start"] if st is None else st
            line += w["text"]
            if len(line) > 28:
                lines.append(f"{st:5.1f}s {line}"); line, st = "", None
        if line:
            lines.append(f"{st:5.1f}s {line}")
        open(os.path.join(d, "transcript.txt"), "w").write("\n".join(lines) + "\n")
        print(i, "ถอดแล้ว", len(lines), "บรรทัด")
        time.sleep(1)


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    cmd, h, rest = a[0], a[1], a[2:]
    opt = lambda k, dflt: int(rest[rest.index(k) + 1]) if k in rest else dflt
    pos = [x for j, x in enumerate(rest) if not x.startswith("--") and (j == 0 or not rest[j - 1].startswith("--"))]
    if cmd == "list":
        cmd_list(h, opt("--n", 60))
    elif cmd == "fetch":
        cmd_fetch(h, pos)
    elif cmd == "stt":
        cmd_stt(h, pos, opt("--max-sec", 75))
    elif cmd == "top":
        rows = json.load(open(os.path.join(d_handle(h), "list.json")))
        cmd_fetch(h, [r["id"] for r in rows if not r["slideshow"]][:opt("--k", 12)])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
