# H-worktree-cluster-retire.md: retire the dead git worktree family as one r7 cluster row

## INTENT
Retire the eight-module git worktree family in superleader/ as one dead cluster (r7): worktree.py (create, list and remove per-row worktrees behind an inside-root guard), worktree_changes.py (tracked changes by state), worktree_clean.py (remove a tree only after clean says it is clean), worktree_prune.py (remove trees whose branch merged), worktree_repair.py (forget registrations whose directory vanished), worktree_stale.py (report idle trees), worktree_status.py (clean/dirty status per tree) and worktree_sweep.py (one cleanup report). The live harness already does the whole worktree job outside the kit: the engine hands every seat its own worktree before burst/supervisor.py runs (supervisor.py:5) and run_row removes and re-adds it with raw git (`git worktree remove --force` then `git worktree add -q -B`, supervisor.py:1170-1172); no `git worktree` command in burst/, study/ or .github/ is served by any of these, and no measured seat-time gap (47% of seat hours left a commit, 41% to no-change doors, first write median 1560 s) touches worktree plumbing. Their only kit importers are each other plus branch_prune.py (a guarded import whose porcelain fallback is its only path once worktree.py is gone); nothing in burst/, study/ or .github/ imports any of them. Nine open single-module rows from rounds 78/82/85 each retire one module and strand the rest, waiting on each other and leaving the docs pages and doc tests stale; r7 retires a dead cluster in one row instead. This row deletes the whole family, its tests, the two doc tests and the two docs/howto pages that pin only these modules, in one branch.

## OPEN ROWS
- Supersedes the nine open single-module rows H-worktree-retire, H-worktree-changes-retire, H-worktree-clean-retire, H-worktree-prune-retire, H-worktree-repair-retire, H-worktree-stale-retire, H-worktree-status-retire and H-worktree-sweep-retire (rounds 78/82/85, filed 12-19): each names one module of this family and strands the others, the r6 pattern r7 replaces. If the feeder holds this brief for overlap with them, this cluster row is the one r7 says to build; the single rows then land nothing.
- H-webhook-retire (round 82, open) owns superleader/webhook.py and its tests; this row names neither.
- I-line rows own superleader/clean.py, the only dependency this family imports; clean.py is not in this row's FILES and stays.
- tests/test_branch_prune.py imports only branch_prune.py, which this row edits but does not delete, so it stays green.

## DONE WHEN
- The eight modules and their sixteen tests are deleted and no superleader/ file still imports them: `git grep -nE "import worktree|worktree_(changes|clean|prune|repair|stale|status|sweep)" -- superleader` prints nothing.
- superleader/branch_prune.py keeps its `_worktree = None` module-level name with the guarded import block removed, so its porcelain path is unchanged: `python3 -m pytest -q tests/test_branch_prune.py` passes.
- tests/test_docs_worktrees.py and tests/test_howto_worktrees.py, which pin this family's files into existence, are deleted, and docs/howto/worktrees.md and docs/howto/cleanup-verdict.md go with them.
- tests/retired_modules.txt gains one line per deleted module and is never rewritten: `python3 -m pytest -q tests/test_validate_next_rows.py` passes.
- `python3 -m pytest -q tests/` passes whole, with only the intended deletions.

## FILES
- superleader/worktree.py, superleader/worktree_changes.py, superleader/worktree_clean.py, superleader/worktree_prune.py, superleader/worktree_repair.py, superleader/worktree_stale.py, superleader/worktree_status.py, superleader/worktree_sweep.py (deleted)
- superleader/branch_prune.py (edited: guarded worktree import block replaced by the `_worktree = None` fallback only)
- tests/test_worktree.py, tests/test_worktree_edge.py, tests/test_worktree_changes.py, tests/test_worktree_changes_edge.py, tests/test_worktree_clean.py, tests/test_worktree_clean_edge.py, tests/test_worktree_prune.py, tests/test_worktree_prune_edge.py, tests/test_worktree_repair.py, tests/test_worktree_repair_edge.py, tests/test_worktree_stale.py, tests/test_worktree_stale_edge.py, tests/test_worktree_status.py, tests/test_worktree_status_edge.py, tests/test_worktree_sweep.py, tests/test_worktree_sweep_subdir_cycle504.py (deleted)
- tests/test_docs_worktrees.py, tests/test_howto_worktrees.py (deleted)
- docs/howto/worktrees.md, docs/howto/cleanup-verdict.md (deleted)
- tests/retired_modules.txt (edited: one added line per deleted module)

## CHECK
python3 -m pytest -q tests/
