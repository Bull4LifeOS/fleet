# List stale worktrees by last commit

INTENT: Add `superleader/worktree_stale.py` with `report(root, now=None, max_age_days=7)` returning dicts for linked worktrees only (main and bare entries excluded) sorted oldest first, each with `path`, `branch` (None when detached), `last_commit_epoch` from `git log -1 --format=%ct`, `age_days`, `dirty`, `locked` and `stale`, where `stale` is true only when the age is known, exceeds `max_age_days`, and the worktree is neither dirty nor locked. Add a `candidates(root, now=None, max_age_days=7)` helper returning just the stale entries in the same order, so the lead can pick idle per-row trees for the existing cleanup modules instead of guessing from directory times. Dirty means `git status --porcelain` is non-empty or cannot be read; unreadable HEAD times give `last_commit_epoch` None, `age_days` None, dirty true and stale false. Standard library only; tests build temp git repositories and use no network.

OPEN ROWS: Reports only and deletes nothing, building on the listing and safety approach in `superleader/worktree_prune.py` and leaving removal to `superleader/worktree_clean.py` and `superleader/worktree_prune.py`, neither of which this row changes. The round-1 core listing brief `D-worktree-core` had not landed when this was written.

DONE WHEN:
- `python3 -m pytest -q tests/test_worktree_stale.py` passes
- tests in `tests/test_worktree_stale.py` cover an old clean worktree in a temp repository whose HEAD commit date is set in the past via the `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE` environment in test setup: at a fixed injected `now` it is stale and appears in `candidates`
- tests in `tests/test_worktree_stale.py` cover a fresh clean worktree at the same injected `now`: `stale` is false and it is absent from `candidates`
- tests in `tests/test_worktree_stale.py` cover an old dirty worktree (an untracked file) and an old locked clean worktree (`git worktree lock` in test setup): both have `stale` false, with `dirty` and `locked` set respectively
- tests in `tests/test_worktree_stale.py` cover ordering and exclusion: the main worktree never appears in `report`, and two stale worktrees come back oldest first
- `python3 -m pytest -q` passes

FILES:
- superleader/worktree_stale.py (new)
- tests/test_worktree_stale.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_stale.py`
