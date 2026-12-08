# One worktree sweep pass for the lead

## INTENT
Add `superleader/worktree_sweep.py` giving the lead one dry-run-by-default pass that reports ghost registrations, merged worktrees, stale idle trees and dirty trees together, because `worktree_repair`, `worktree_prune`, `worktree_stale` and `worktree_changes` each answer one slice and a lead must call four modules in the right order by hand today, which is exactly the wiring that gets skipped during cleanup. `sweep(root, now=None, max_age_days=7, dry_run=True)` returns a result dataclass with `ghosts`, `merged`, `stale`, `dirty`, `kept`, `errors`, `dry_run` and `root` plus `to_dict`, delegating every decision and deletion to the existing modules: ghosts from `worktree_repair.repair`, merged removals from `worktree_prune.prune`, stale candidates from `worktree_stale.candidates`, and per-worktree dirty flags from `worktree_changes.changes` over `worktree.list_worktrees` records. The sweep itself deletes nothing directly, so dirty, locked and symlinked trees keep the guards those modules already enforce.

## OPEN ROWS
Imports `superleader/worktree.py`, `worktree_repair.py`, `worktree_prune.py`, `worktree_stale.py` and `worktree_changes.py`; a grep shows the last three are imported by no other superleader module today. With `dry_run=False` the delegated repair and prune calls apply, and their verified results are reported per group.

## DONE WHEN
- On a temp repo holding a ghost registration, a merged clean worktree, a dirty tracked-edit worktree and a stale clean worktree, a dry run reports each group correctly and removes nothing.
- An applying run forgets the ghost registration and removes the merged worktree while the dirty worktree remains on disk; `python3 -m pytest -q` passes including tests/test_worktree_sweep.py.

## FILES
- superleader/worktree_sweep.py (new)
- tests/test_worktree_sweep.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_sweep.py` then `python3 -m pytest -q`
