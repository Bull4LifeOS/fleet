"""Tests for examples.howto_own_board: the runnable owned-board walkthrough.

The example is exercised the way a user runs it -- as a fresh subprocess, so a
traceback or a non-zero exit cannot hide behind in-process imports -- and the
assertions read its stdout for the observable outcomes the brief's DONE WHEN
names: the five calls, the offline settings check, the config switch, and the
exported row count. Two static tests pin the offline contract (no network) and
the requirement that the example call the real modules the doc pages name.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

EXAMPLE = ROOT / "examples" / "howto_own_board.py"

# The five board calls the owned backend must expose, spelled as whole words so
# "rows" cannot satisfy "row" (and vice versa).
FIVE_CALLS = ("rows", "row", "claim", "note", "create")

# The example seeds this many rows, so the exported count is deterministically 3.
SEED_ROW_COUNT = 3


def _run():
    """Run ``python -m examples.howto_own_board`` the way a user would."""
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_own_board"],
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


def test_names_five_calls():
    r = _run()
    out = r.stdout
    for name in FIVE_CALLS:
        assert re.search(r"\b%s\b" % name, out), "%s not named in output" % name


def test_shows_exported_row_count():
    """The output shows the exported row count, equal to the seeded rows."""
    r = _run()
    out = r.stdout
    assert "export" in out
    assert re.search(r"\bexported %d rows\b" % SEED_ROW_COUNT, out), out


def test_shows_settings_check():
    """The offline settings check runs and reports no problems on the board."""
    r = _run()
    out = r.stdout
    # The real module the check-doc page names must be exercised, and the
    # offline check must report a clean selection.
    assert "board_config_check" in out
    assert re.search(r"\bfound 0 problems\b", out), out


def test_shows_backend_switch():
    """Building from settings selects the local SQLite backend (the switch)."""
    r = _run()
    out = r.stdout
    assert "SqliteBoard" in out


def test_shows_json_roundtrip():
    """Rows move as JSON: the import recreates them on the new owned board."""
    r = _run()
    out = r.stdout
    assert "board_transfer" in out
    assert re.search(r"\bimported %d rows\b" % SEED_ROW_COUNT, out), out


def test_offline_no_network():
    """The example and its test make no network call (rule 2: offline only)."""
    source = EXAMPLE.read_text(encoding="utf-8")
    for marker in (
        "urllib",
        "socket",
        "http.client",
        "requests",
        "urlopen",
        "http://",
        "https://",
    ):
        assert marker not in source, "example must not use %s" % marker


def test_calls_real_modules():
    """The example calls the real modules the check/transfer doc pages name."""
    source = EXAMPLE.read_text(encoding="utf-8")
    for module in ("board_config_check", "board_transfer", "config"):
        assert module in source, "example must call %s" % module
    # "config" alone is satisfied by config.load/Settings; pin the build path
    # the retired factory's callers now go through.
    assert "config.board_from" in source, "example must build through the config switch"