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
    assert all(r[k] == "PASS" for k in ("V1", "V2", "V3", "V4"))


def test_kodak_style_fails(tmp_path):
    rc, r = run(ROOT / "docs/review-assets/dev-long-v2/B/before-kodak-style", tmp_path)
    assert rc == 1
    assert all(r[k] == "FAIL" for k in ("V1", "V2", "V3", "V4"))
