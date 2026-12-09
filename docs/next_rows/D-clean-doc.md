## INTENT
Document clean.py as the single verdict on whether a tree is dirty so every caller shares one rule.

## OPEN ROWS
clean.verdict is used by worktree_status, worktree_changes, worktree_prune and worktree_clean on each tree.

## DONE WHEN
- docs/howto/cleanup-verdict.md (new) lists the dirty conditions and the callers that rely on the verdict.
- `python3 -m pytest -q` passes (the new doc adds no code and breaks no existing test).

## FILES
- docs/howto/cleanup-verdict.md (new)

## CHECK
python3 -m pytest -q
