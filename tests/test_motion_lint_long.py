"""tools/motion_lint_long.mjs: ต้อง FAIL กับ motion แบบ Kodak และ PASS กับแม่แบบ doc-long-v2 (เปิด Chromium จริง)"""
import json, os, pathlib, shutil, subprocess

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def run(project, tmp_path):
    if not shutil.which("node"):
        pytest.skip("node not installed")
    npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    out = tmp_path / "lint.json"
    p = subprocess.run(["node", str(ROOT / "tools/motion_lint_long.mjs"), str(project), "--json", str(out)],
                       capture_output=True, text=True, env={**os.environ, "NODE_PATH": npm_root}, timeout=240)
    if "Cannot find module" in p.stderr or "Executable doesn't exist" in p.stderr:
        pytest.skip("playwright/chromium not installed")
    assert out.exists(), p.stderr[-2000:]
    return p.returncode, {r["code"]: r["result"] for r in json.loads(out.read_text())["results"]}


def test_template_passes(tmp_path):
    rc, r = run(ROOT / "templates/doc-long-v2", tmp_path)
    assert rc == 0, r
    assert all(r[k] == "PASS" for k in ("V1", "V2", "V3", "V4", "V6", "V7"))


def test_kodak_style_fails(tmp_path):
    rc, r = run(ROOT / "docs/review-assets/dev-long-v2/B/before-kodak-style", tmp_path)
    assert rc == 1
    assert all(r[k] == "FAIL" for k in ("V1", "V2", "V3", "V4"))


def _variant(tmp_path, name, inject_js="", inject_html=""):
    d = tmp_path / name
    shutil.copytree(ROOT / "templates/doc-long-v2", d, ignore=shutil.ignore_patterns(".hyperframes", "node_modules", "renders"))
    h = (d / "index.html").read_text(encoding="utf-8")
    if inject_js:
        h = h.replace('      window.__timelines = window.__timelines || {};', inject_js + '\n      window.__timelines = window.__timelines || {};', 1)
    if inject_html:
        h = h.replace('<div id="black"', inject_html + '\n      <div id="black"', 1)
    (d / "index.html").write_text(h, encoding="utf-8")
    return d


def test_escape_zoom_inner_img_is_caught(tmp_path):
    """ห้องตรวจ Y1 escape-cam: ซูม/หมุน <img> ข้างใน .cam ตรงๆ ต้อง FAIL V2"""
    d = _variant(tmp_path, "escape-cam", 'tl.fromTo("#s6cam img", {scale:1,rotation:0}, {scale:1.4, rotation:3, duration:1.5, ease:"power2.inOut"}, 32.5);')
    rc, r = run(d, tmp_path)
    assert rc == 1 and r["V2"] == "FAIL"


def test_escape_text_slide_is_caught(tmp_path):
    """ข้อความสไลด์จากขวา 400 px (B6 ห้าม) ต้อง FAIL V6 แม้ ease อนุญาต"""
    d = _variant(tmp_path, "slide", 'tl.fromTo("#q1", {x:400}, {x:0, duration:0.35, ease:"power2.out"}, 8.0);')
    rc, r = run(d, tmp_path)
    assert rc == 1 and r["V6"] == "FAIL"


def test_escape_subcomposition_is_caught(tmp_path):
    """ห้องตรวจ Y2 escape-subcomp: data-composition-src ที่ตัวตรวจไม่เห็น ต้อง FAIL V7"""
    d = _variant(tmp_path, "subcomp", inject_html='<div class="clip" data-start="0" data-duration="5" data-composition-src="compositions/x.html"></div>')
    rc, r = run(d, tmp_path)
    assert rc == 1 and r["V7"] == "FAIL"
