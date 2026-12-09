"""Tests for docs/howto/notify.md.

The page is a how-to for telling people through the notify path, so these
tests check that it exists, names only real kit modules, and covers the three
pieces the brief names: notify, dm_rules and notice_file. They also check that
the page shows the file sink and the dry-run form, so a reader can tell people
without sending status noise or touching the network.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "notify.md"

REQUIRED_MODULES = (
    "superleader/notify.py",
    "superleader/dm_rules.py",
    "superleader/notice_file.py",
)


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def test_doc_exists():
    assert DOC.is_file()


def test_named_modules_exist():
    """Every ``superleader/<name>.py`` path named in the page must exist."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_][A-Za-z0-9_]*)\.py", text))
    assert names, "doc names no modules"
    for name in names:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_page_names_the_three_modules():
    """The page names the notifier, the gate and the file sink."""
    text = _doc_text()
    for path in REQUIRED_MODULES:
        assert path in text, path


def test_page_shows_ask_gate_and_status_rule():
    """The page shows the ask gate and why status stays on the row."""
    text = _doc_text()
    assert "HELP" in text
    assert "DONE" in text
    assert "status" in text.lower()
    assert "dm_rules" in text


def test_page_shows_file_sink_and_read_back():
    """The page shows writing to a file sink and reading the notices back."""
    text = _doc_text()
    assert "notify" in text
    assert "path=" in text
    assert "read_notices" in text


def test_page_shows_dry_run():
    """The page shows a dry run, which sends nothing."""
    text = _doc_text()
    assert "dry_run=True" in text
    assert "dry-run" in text.lower()


def test_page_points_at_the_runnable_example():
    """The page names the shipped example a reader can run."""
    text = _doc_text()
    assert "examples/howto_notify.py" in text
    assert "python3 -m examples.howto_notify" in text


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 300 <= words <= 900, words
