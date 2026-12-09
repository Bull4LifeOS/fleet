## INTENT
Document worktree_prune so a lead previews merged trees and removes only clean, unlocked, already-merged ones.

## OPEN ROWS
worktree_prune.prune shares the merge-base check with branch_prune and with landing_branch on each row.

## DONE WHEN
- docs/howto/worktree-prune.md (new) describes the dry-run preview and the kept, skipped and removed buckets.
- `python3 -m pytest -q` passes (the new doc adds no code and breaks no existing test).

## FILES
- docs/howto/worktree-prune.md (new)

## CHECK
python3 -m pytest -q
