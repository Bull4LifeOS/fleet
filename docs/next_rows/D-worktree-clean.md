# Worktree cleanup wired to clean.py

INTENT: Add superleader/worktree_clean.py that runs clean.verdict before removing worktrees, wiring clean.py's untracked and stale checks into worktree cleanup so a dirty tree is never silently deleted; import worktree when available and skip with pytest.importorskip in tests.

OPEN ROWS: needs row 1 worktree.py (D-worktree-core); works alone when it has not landed by guarding the import and skipping tests.

DONE WHEN:
- tests/test_worktree_clean.py passes
- cleanup aborts when clean.verdict is not ok
- stale worktrees older than the limit are reported
- only paths inside the root are removed

FILES: superleader/worktree_clean.py (new), tests/test_worktree_clean.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_clean.py`
