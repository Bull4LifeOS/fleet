import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _run():
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_queue"],
        capture_output=True,
        text=True,
        timeout=60,
        cwd=ROOT,
    )


def test_exit_zero():
    r = _run()
    assert r.returncode == 0, r.stderr


def test_prints_ranked_rows():
    r = _run()
    out = r.stdout
    assert "ranked rows" in out.lower() or "ranked" in out.lower()


def test_gain_per_cost_beats_score_alone():
    r = _run()
    out = r.stdout
    assert "gain per cost" in out.lower()
    # In the ranked list "b" must come before "a".
    assert out.find("1. b") != -1
    assert out.find("3. a") != -1
    assert out.find("1. b") < out.find("3. a")


def test_no_traceback():
    r = _run()
    combined = r.stdout + r.stderr
    assert "Traceback" not in combined


def test_support_importorskip():
    # H-example-support may not have landed yet; skip cleanly if so.
    pytest.importorskip("examples.support")
