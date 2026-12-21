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
    "landing_runner",
    "land_gate",
    "ready_note",
)


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def _retired_module_names():
    """Module stems listed as retired in tests/retired_modules.txt.

    The registry is the single source for which modules a retire row removed.
    A docs page may still name such a module (it predates the retirement), so
    those names are exempt from the "must exist on disk" check.
    """
    retired = set()
    path = ROOT / "tests" / "retired_modules.txt"
    if not path.is_file():
        return retired
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.match(r"superleader/([A-Za-z_]+)\.py$", line)
        if match is not None:
            retired.add(match.group(1))
    return retired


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
    retired = _retired_module_names()
    for name in sorted(names - retired):
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_retired_module_names_reads_registry():
    text = (ROOT / "tests" / "retired_modules.txt").read_text(encoding="utf-8")
    expected = set()
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.match(r"superleader/([A-Za-z_]+)\.py$", line)
        if match is not None:
            expected.add(match.group(1))
    assert _retired_module_names() == expected


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 400 <= words <= 1200, words


def test_flow_steps_are_named():
    text = _doc_text()
    # run the row's tests in its worktree
    assert "worktree" in text
    assert "landing_runner.run_tests" in text
    assert "failing_test" in text
    # notes are written, then the gate decides
    assert "ready_note.seen" in text
    assert "ready_note.ready" in text
    assert "land_gate" in text
    assert "SEEN:" in text
    assert "READY" in text
    assert "FIX" in text
    assert "hold" in text
    # the gate's verdict vocabulary
    assert "land" in text
