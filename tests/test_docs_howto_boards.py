"""Tests for docs/howto/boards.md."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "boards.md"

REQUIRED_MODULES = (
    "superleader/sqlite_board.py",
    "superleader/board_backend.py",
    "superleader/config.py",
)

FIVE_CALLS = ("rows", "row", "claim", "note", "create")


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


def test_page_names_backends_factory_and_base():
    """The page names the owned board, the config switch and the base."""
    text = _doc_text()
    for path in REQUIRED_MODULES:
        assert path in text, path
    # The factory retired into config.board_from: the page must name the
    # switch that replaced it, or the module list above would pass a page
    # that mentions no build path at all.
    assert "config.board_from" in text


def test_page_names_five_calls():
    """The page names all five calls: rows, row, claim, note and create."""
    text = _doc_text()
    for call in FIVE_CALLS:
        assert re.search(r"\b%s\b" % call, text), call


def test_page_shows_board_init_and_backend_switch():
    """The page shows the shipped init command and the config switch."""
    text = _doc_text()
    assert "superleader board init" in text
    assert "SUPERLEADER_BACKEND" in text


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 300 <= words <= 900, words
