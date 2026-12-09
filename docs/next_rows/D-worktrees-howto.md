# How to use per-row worktrees, as a docs page

## INTENT
Write `docs/howto/worktrees.md` showing a new user how to create, inspect, repair, prune and sweep per-row git worktrees, because `docs/WORKTREES.md` and `examples/howto_worktrees.py` cover the mechanics but no howto page ties `worktree.py`, `worktree_status.py`, `worktree_changes.py`, `worktree_repair.py`, `worktree_prune.py`, `worktree_stale.py` and `worktree_sweep.py` into one flow, so worktree cleanup stays undiscoverable and a lead must read five modules to do it safely. The page follows the shape of docs/howto/landing.md: what a worktree is and why one per row, how to create and list them with `worktree.create` and `worktree.list_worktrees`, how to check a tree with `worktree_status.status` and `worktree_changes.changes`, how to repair ghost registrations with `worktree_repair.repair`, how to prune merged trees with `worktree_prune.prune` or `branch_prune.prune`, how to find stale trees with `worktree_stale.candidates`, and how `worktree_sweep.sweep` runs one dry-run-by-default pass over all of them. It names only modules that exist in superleader/ at build time, states that removal never follows a link out of the tree, and states plainly that `dry_run=True` is the default so nothing is deleted until the lead opts in.

## OPEN ROWS
Sibling brief D-worktree-sweep.md may add `superleader/worktree_sweep.py` in the same round; name it in the page only if the file exists when this row is built, as docs/howto/landing.md does for its module list. Builds on `superleader/worktree.py`, `worktree_status.py`, `worktree_changes.py`, `worktree_repair.py`, `worktree_prune.py`, `worktree_stale.py`, `worktree_clean.py`, `branch_prune.py` and `clean.py`; examples/howto_worktrees.py already runs offline with a temporary repository. The word count and module-existence checks follow tests/test_docs_howto_boards.py and tests/test_docs_landing.py.

## DONE WHEN
- docs/howto/worktrees.md exists, runs 400 to 1200 words, and every `superleader/<name>.py` it names exists on disk.
- The page shows the create/list/status/changes/repair/prune/stale/sweep flow, names `dry_run`, and states that removal never follows a link out of the tree.
- tests/test_docs_worktrees.py (new, in the style of tests/test_docs_landing.py) passes and `python3 -m pytest -q` passes in full.

## FILES
- docs/howto/worktrees.md (new)
- tests/test_docs_worktrees.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_worktrees.py` then `python3 -m pytest -q`