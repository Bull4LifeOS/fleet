# Categorize worktree changes by state

INTENT: Add `superleader/worktree_changes.py` with `changes(root, worktree)` returning a dict with `path`, `clean`, `dirty`, `staged`, `unstaged`, `untracked`, `deleted`, `renamed` and `conflicted` entries parsed from `git status --porcelain=v1` XY codes, so the lead can see tracked edits and staged work that `superleader.clean` verdicts (untracked plus stale temp files only) and `superleader.worktree_status` currently report as clean. Reuse `worktree_status.inside_root` for the path guard and `clean.untracked` for the untracked list so answers stay consistent; `deleted` lists paths whose X or Y code is `D` and `renamed` lists the `old -> new` text for `R` entries. Standard library only; tests build temp git repositories and use no network.

OPEN ROWS: Builds on `superleader/clean.py` and `superleader/worktree_status.py` without changing either, because other callers rely on clean verdict semantics; a path outside the root raises ValueError, matching worktree_status. The round-1 core listing brief `D-worktree-core` had not landed when this was written.

DONE WHEN:
- `python3 -m pytest -q tests/test_worktree_changes.py` passes
- tests in `tests/test_worktree_changes.py` cover a clean committed tree in a temp repository: `clean` is true, `dirty` is false, and every list is empty
- tests in `tests/test_worktree_changes.py` cover an unstaged tracked edit: the file is in `unstaged`, not in `staged`, and `clean` is false
- tests in `tests/test_worktree_changes.py` cover a staged new file: the file is in `staged`, not in `unstaged`, and `clean` is false
- tests in `tests/test_worktree_changes.py` cover an untracked file: the `untracked` list equals `superleader.clean.untracked` applied to the same porcelain output
- tests in `tests/test_worktree_changes.py` cover a deleted tracked file and a staged rename via `git mv`: the deleted path is in `deleted`, and `renamed` has one entry containing the new name
- tests in `tests/test_worktree_changes.py` cover a path outside the root raising ValueError
- `python3 -m pytest -q` passes

FILES:
- superleader/worktree_changes.py (new)
- tests/test_worktree_changes.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_changes.py`
