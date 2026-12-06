"""Tests for examples.howto_board."""

import subprocess
import sys

import pytest

ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# The example optionally builds on examples.support when it has landed. Import it
# defensively so this test still runs (with inline demo-board setup) otherwise.
try:
    import examples.support as support  # noqa: F401
except ImportError:  # pragma: no cover - support not landed yet
    support = None


def _run():
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_board"],
        capture_output=True,
        text=True,
        timeout=60,
        cwd=str(ROOT),
    )


def test_exit_zero():
    r = _run()
    assert r.returncode == 0, r.stderr


def test_no_traceback():
    r = _run()
    combined = r.stdout + r.stderr
    assert "Traceback" not in combined


def test_mentions_five_calls():
    r = _run()
    out = r.stdout
    for name in ("rows", "row", "claim", "note", "create"):
        assert name in out


def test_claimed_and_noted():
    r = _run()
    out = r.stdout
    assert "claimed" in out
    assert "note" in out
