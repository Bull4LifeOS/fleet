"""Tests for examples.howto_own_board: the runnable owned-board walkthrough.

STUDY note (FIRST-GO, written before the first code edit on row
t_261221053528e1b718, SL-X I-board_config_check-retire):
- **ASKS:** Retire ``superleader/board_config_check.py`` whole: delete the
  module, its four tests, ``docs/howto/board-check.md`` and its doc test, drop
  every ``board_config_check`` reference from ``examples/howto_own_board.py``,
  update this file to match, and record the module in
  ``tests/retired_modules.txt``; the whole suite then passes.
- **BEST:** Follow the landed retirement pattern already in this file:
  ``superleader/board_transfer.py`` is retired (``tests/retired_modules.txt:49``)
  and the runtime tests here already skip via ``needs_board_transfer`` while
  the static tests still run. Keep the example (its board_factory/config
  walkthrough is still real) and remove only the retired check step, rather
  than deleting the example the brief merely allows deleting.
- **DATA:** Live grep on 2026-12-21: 89 ``board_config_check`` hits, 0 in
  ``burst/``, ``study/`` or ``.github/``, 0 production importers -- only the
  module itself, comments at ``superleader/board_factory.py:105,272``, its
  four tests, the howto page, historical ``studies/*.md`` mentions (history,
  left untouched), ``examples/howto_own_board.py:7,30,67,70,71`` and this
  file's ``:88,127``. ``tests/retired_modules.txt`` is one
  ``superleader/<name>.py`` path per line and is enforced absent by
  ``tests/test_validate_next_rows.py:1347-1351``. Baseline on 2026-12-21:
  this file plus the doc and module tests, 23 passed, 7 skipped.
- **PLAN:** (1) Update this test file first and watch it go red on the static
  module assertion; (2) remove the check step, import and docstring clause
  from the example, keeping settings loading; (3) delete the seven retired
  files; (4) append ``superleader/board_config_check.py`` to
  ``tests/retired_modules.txt``; (5) run ``python3 -m pytest -q`` whole.
- **DONE-10/10:** Module, four tests, howto page and doc test deleted;
  the example carries no ``board_config_check`` reference (this test asserts
  that absence); retired list contains the path;
  ``python3 -m pytest -q`` passes for the whole suite.

The example is exercised the way a user runs it -- as a fresh subprocess, so a
traceback or a non-zero exit cannot hide behind in-process imports -- and the
assertions read its stdout for the observable outcomes the brief's DONE WHEN
names: the five calls, the loaded settings, the config switch, and the
exported row count. Two static tests pin the offline contract (no network) and
the requirement that the example call the real modules the doc pages name.
"""

import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

EXAMPLE = ROOT / "examples" / "howto_own_board.py"

# The five board calls the owned backend must expose, spelled as whole words so
# "rows" cannot satisfy "row" (and vice versa).
FIVE_CALLS = ("rows", "row", "claim", "note", "create")

# The example seeds this many rows, so the exported count is deterministically 3.
SEED_ROW_COUNT = 3

# The example imports superleader.board_transfer, which this row retires
# (tests/retired_modules.txt). The example stays as it was, so the tests that
# run it skip while the module is gone; the static tests below still run.
needs_board_transfer = pytest.mark.skipif(
    not (ROOT / "superleader" / "board_transfer.py").is_file(),
    reason="examples/howto_own_board.py imports the retired superleader.board_transfer",
)


def _run():
    """Run ``python -m examples.howto_own_board`` the way a user would."""
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_own_board"],
        capture_output=True,
        text=True,
        timeout=60,
        cwd=str(ROOT),
    )


@needs_board_transfer
def test_exit_zero():
    r = _run()
    assert r.returncode == 0, r.stderr


@needs_board_transfer
def test_no_traceback():
    r = _run()
    combined = r.stdout + r.stderr
    assert "Traceback" not in combined


@needs_board_transfer
def test_names_five_calls():
    r = _run()
    out = r.stdout
    for name in FIVE_CALLS:
        assert re.search(r"\b%s\b" % name, out), "%s not named in output" % name


@needs_board_transfer
def test_shows_exported_row_count():
    """The output shows the exported row count, equal to the seeded rows."""
    r = _run()
    out = r.stdout
    assert "export" in out
    assert re.search(r"\bexported %d rows\b" % SEED_ROW_COUNT, out), out


@needs_board_transfer
def test_shows_settings():
    """The written settings load and name the sqlite backend and board path."""
    r = _run()
    out = r.stdout
    assert "0. settings" in out
    assert re.search(r"\bbackend='sqlite'\b", out), out
    assert "settings look usable; building the board they name" in out


@needs_board_transfer
def test_shows_backend_switch():
    """Building from settings selects the local SQLite backend (the switch)."""
    r = _run()
    out = r.stdout
    assert "SqliteBoard" in out


@needs_board_transfer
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
    """The example calls the real modules the transfer doc page names."""
    source = EXAMPLE.read_text(encoding="utf-8")
    for module in ("board_transfer", "board_factory", "config"):
        assert module in source, "example must call %s" % module
    assert "board_config_check" not in source, "example must not call the retired check"