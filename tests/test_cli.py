import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _run(csv_name):
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT / "src") + os.pathsep + env.get("PYTHONPATH", "")
    return subprocess.run(
        [sys.executable, "-m", "teleop_doctor", "report",
         str(ROOT / "data" / csv_name), "--config", str(ROOT / "config" / "thresholds.json")],
        capture_output=True, text=True, env=env, cwd=str(ROOT),
    )


def test_cli_good_exit_0():
    r = _run("sample_good.csv")
    assert r.returncode == 0, r.stderr
    assert "Result: PASS" in r.stdout


def test_cli_bad_exit_1():
    r = _run("sample_bad.csv")
    assert r.returncode == 1, r.stderr
    assert "Result: FAIL" in r.stdout
