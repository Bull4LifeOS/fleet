## INTENT
Document the worktree safety guarantees so a lead trusts that no removal ever follows a link out of the tree.

## OPEN ROWS
worktree.py enforces the inside-root and link guards; clean.py and prune depend on the same boundary.

## DONE WHEN
- docs/howto/worktree-safety.md (new) states each guard and the ValueError each unsafe path raises before git.
- `python3 -m pytest -q` passes (the new doc adds no code and breaks no existing test).

## FILES
- docs/howto/worktree-safety.md (new)

## CHECK
python3 -m pytest -q
