# Repair missing worktree registrations

INTENT: Add `superleader/worktree_repair.py` with `repair(root, dry_run=True)` returning a result with `missing`, `would_prune`, `pruned`, `skipped` and `kept` path lists plus a `dry_run` flag, that finds registrations whose worktree directory has vanished and forgets them by running only `git worktree prune --expire now` when not in dry-run, so a crashed builder's ghost entries stop confusing later listings while the tool never deletes a directory itself. Standard library only; tests build temp git repositories and use no network.

OPEN ROWS: Complements `superleader/worktree_prune.py` (merged branches) and `superleader/worktree_clean.py` (dirty trees) without changing either; the main worktree, bare entries, locked entries and symlink paths are reported as kept or skipped and are never handed to a deletion step. The round-1 core listing brief `D-worktree-core` had not landed when this was written.

DONE WHEN:
- `python3 -m pytest -q tests/test_worktree_repair.py` passes
- tests in `tests/test_worktree_repair.py` cover dry-run on a temp repository: a worktree whose directory was deleted by hand is reported in `missing` and `would_prune`, and `git worktree list --porcelain` still lists it afterwards
- tests in `tests/test_worktree_repair.py` cover apply mode: `repair(root, dry_run=False)` forgets the missing registration while the main worktree and a surviving worktree stay listed
- tests in `tests/test_worktree_repair.py` cover a locked worktree and a symlink path: both survive a repair run, appear in `kept` or `skipped`, and a marker file in the symlink target is untouched
- `python3 -m pytest -q` passes

FILES:
- superleader/worktree_repair.py (new)
- tests/test_worktree_repair.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_repair.py`
