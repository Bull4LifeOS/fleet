"""Tests for docs/howto/queue.md."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "queue.md"

SCORE_FIELDS = ("id", "score", "cost", "blocked", "age_h")


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def test_doc_exists():
    assert DOC.is_file()


# Retired on 2026-12-19 by row F-pace-retire while this page still names
# it: the page is not that row's file, so its stale mention of that one
# retired module waits for a doc row. Every other module the page names must
# exist, or this check stays red.
RETIRED_BUT_STILL_NAMED = {"pace"}


def test_named_modules_exist():
    """Every ``superleader/<name>.py`` path named in the page must exist,
    minus the modules a retire row already removed while the page still
    names them."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_][A-Za-z0-9_]*)\.py", text))
    assert names, "doc names no modules"
    for name in names - RETIRED_BUT_STILL_NAMED:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_page_names_queue_module():
    """The page names the queue module it teaches."""
    assert "superleader/queue.py" in _doc_text()


def test_page_shows_input_shape():
    """The page names every field an item can carry."""
    text = _doc_text()
    for field in SCORE_FIELDS:
        assert re.search(r"\b%s\b" % field, text), field


def test_page_shows_the_three_calls():
    """The page names the value, rank and biggest calls."""
    text = _doc_text()
    for call in ("value", "rank", "biggest"):
        assert re.search(r"\b%s\b" % call, text), call


def test_page_shows_how_to_run_the_example():
    """The page gives the shipped command that shows the flow."""
    assert "python -m examples.howto_queue" in _doc_text()


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 300 <= words <= 900, words
