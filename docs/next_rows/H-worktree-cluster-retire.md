# H-worktree-cluster-retire.md: retire the two stale worktree docs pages left behind by the family's single-module retires

## INTENT
Retire the two stale docs/howto pages the worktree family's r6 single-module retire rows left behind: docs/howto/worktrees.md and docs/howto/cleanup-verdict.md (these pages name the eight now-deleted worktree modules and their API, so they are stale the moment the family retires). The live harness never reads them (burst/supervisor.py and study/worker.py use raw git, not these pages), and no measured seat-time gap (47% commit rate, 41% no-change doors, 1560s first write) is a docs page. The nine open single-module rows own the modules and their tests plus the two doc tests, but their FILES (r6 format) deliberately leave these two pages in place ("go stale with the family"), and r7 now admits docs/howto pages in *-retire rows, so this row deletes them instead. It is the composed successor to round 91's dropped cluster brief (95ade147): that brief overlapped the nine on module files, while this one names only the two pages they do not own, so it composes with them.

## OPEN ROWS
- H-worktree-clean-retire (round 82, filed 08:56Z, open): owns superleader/worktree_clean.py, its tests, and tests/test_docs_worktrees.py (which reads docs/howto/worktrees.md). This row builds after it lands, so the page is untested when it is deleted here.
- H-worktree-status-retire (round 82, filed 08:56Z, open): owns superleader/worktree_status.py, its tests, and tests/test_howto_worktrees.py (which runs examples/howto_worktrees.py). This row builds after it lands.
- H-worktree-retire (round 85, filed 12:41Z, open): owns superleader/worktree.py and superleader/branch_prune.py (its import block); lands last in the family. This row shares no file with it.
- H-webhook-retire (round 82, filed 08:56Z, open): owns superleader/webhook.py and its tests; no file overlap with this row.
- H-worktree-changes-retire (round 78, filed 07:41Z, open): owns superleader/worktree_changes.py and its tests; builds first in the family (worktree_sweep depends on it). This row shares no file with it.
- H-worktree-prune-retire (round 82, filed 08:56Z, open): owns superleader/worktree_prune.py and its tests; no file overlap with this row.
- H-worktree-repair-retire (round 78, filed 07:41Z, open): owns superleader/worktree_repair.py and its tests; no file overlap with this row.
- H-worktree-stale-retire (round 78, filed 07:41Z, open): owns superleader/worktree_stale.py and its tests; no file overlap with this row.
- H-worktree-sweep-retire (round 78, filed 07:41Z, open): owns superleader/worktree_sweep.py and its tests; no file overlap with this row.
- G-status-retire (round 83, open): edits superleader/zombie.py; no file overlap with this row.
- The fed adapter, fleet, landing, ledger and notice rows name no file this row lists.

## DONE WHEN
- docs/howto/worktrees.md and docs/howto/cleanup-verdict.md are deleted.
- No test under tests/ references either page: `grep -rn "worktrees.md\|cleanup-verdict.md" tests/` prints nothing.
- No other docs page links them (this row file itself is the only remaining reference): `grep -rn "howto/worktrees.md\|howto/cleanup-verdict.md" docs/ | grep -v "next_rows/H-worktree-cluster-retire.md"` prints nothing.
- `python3 -m pytest -q tests/` passes whole, with only the intended deletions.

## FILES
- docs/howto/worktrees.md (deleted)
- docs/howto/cleanup-verdict.md (deleted)

## CHECK
python3 -m pytest -q tests/
