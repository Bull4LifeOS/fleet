## INTENT
Document the cleanup path so a lead removes a worktree only after clean.verdict and the link guard pass.

## OPEN ROWS
worktree_clean.cleanup wraps worktree.remove_worktree; clean.py supplies the single dirty verdict it trusts.

## DONE WHEN
- docs/howto/worktree-cleanup.md (new) explains the clean check, the link guard and the dry-run preview.
- `python3 -m pytest -q` passes (the new doc adds no code and breaks no existing test).

## FILES
- docs/howto/worktree-cleanup.md (new)

## CHECK
python3 -m pytest -q
