"""Tests for docs/howto/worktrees.md."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "worktrees.md"

# The worktree modules present when this page was built. This is a fixed
# snapshot, like the landing page test, so a module added by a sibling row
# does not turn this page red until the page is deliberately updated.
WORKTREE_MODULES = (
    "worktree",
    "worktree_status",
    "worktree_changes",
    "worktree_repair",
    "worktree_prune",
    "worktree_stale",
    "worktree_clean",
    "clean",
)


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def test_doc_exists():
    assert DOC.is_file()


def test_names_each_worktree_module():
    text = _doc_text()
    for name in WORKTREE_MODULES:
        # The module the list claims must really be there to name.
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name
        assert "superleader/%s.py" % name in text, name


def test_named_modules_exist():
    """Every ``superleader/<name>.py`` path named in the page must exist."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_][A-Za-z0-9_]*)\.py", text))
    assert names, "doc names no modules"
    for name in names:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 400 <= words <= 1200, words


def test_flow_steps_are_named():
    text = _doc_text()
    # create one per-row worktree, then list them
    assert "worktree.create" in text or "create_worktree" in text
    assert "worktree.list_worktrees" in text
    # check a tree's status, then the fuller change breakdown
    assert "worktree_status.status" in text
    assert "worktree_changes.changes" in text
    # repair ghost registrations, prune merged trees, find idle trees
    assert "worktree_repair.repair" in text
    assert "worktree_prune.prune" in text
    assert "worktree_stale.candidates" in text
    # one pass over all of the above
    assert "sweep" in text.lower()


def test_dry_run_is_named_and_described():
    text = _doc_text()
    assert "dry_run" in text
    assert "dry_run=True" in text
    assert "default" in text.lower()


def test_removal_never_follows_a_link_out_of_the_tree():
    text = _doc_text().lower()
    assert "removal never follows a link out of the tree" in text
