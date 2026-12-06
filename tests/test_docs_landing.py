"""Tests for docs/howto/landing.md."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "landing.md"

# The landing modules that exist in the repo and that the page must name.
# This is a fixed snapshot of the modules present when the page was written
# on the newest main (brief: name later pieces only once they have landed),
# rather than a glob over superleader/landing_*.py: a glob would turn this
# test red the moment a sibling landing module lands, even though the page
# was correct for the main it was built on. Update the list deliberately,
# together with the page, when a new landing module lands.
LANDING_MODULES = (
    "landing_queue",
    "landing_branch",
    "landing_merge",
    "landing_runner",
    "landing_decide",
    "landing_apply",
    "land_gate",
)


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def test_doc_exists():
    assert DOC.is_file()


def test_names_each_landing_module():
    text = _doc_text()
    for name in LANDING_MODULES:
        # The module the list claims must really be there to name.
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name
        assert "superleader/%s.py" % name in text, name


def test_named_modules_exist():
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_]+)\.py", text))
    assert names, "doc names no modules"
    for name in names:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 400 <= words <= 1200, words


def test_flow_steps_are_named():
    text = _doc_text()
    # queue a row and create its branch in its own worktree
    assert "landing_queue.enqueue" in text or "enqueue" in text
    assert "worktree" in text
    # merge the newest main, then run the row's tests
    assert "landing_merge.merge" in text
    assert "landing_runner.run_tests" in text
    assert "failing_test" in text
    # gate decides, then landing_decide lands or sends back
    assert "land_gate" in text
    assert "send_back" in text
    assert "hold" in text
    assert "FIX:" in text
    # a decided-land branch is applied to main by landing_apply
    assert "landing_apply.apply_land" in text
    assert "landed_sha" in text
    # recovering a stuck merge
    assert "merge --abort" in text
    assert "conflict" in text
