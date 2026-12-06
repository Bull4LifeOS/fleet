# Worktrees documentation and examples

INTENT: Add docs/WORKTREES.md documenting safe worktree creation, listing, removal and cleanup with short examples, referencing the worktree modules and clean.py checks, so new users can run worktrees without a person in the loop.

OPEN ROWS: documents rows 1 to 4; modules may not exist yet, so examples use importorskip.

DONE WHEN:
- `test -f docs/WORKTREES.md`
- `grep -q "worktree" docs/WORKTREES.md`
- `python3 -m pytest -q`

FILES: docs/WORKTREES.md (new)

CHECK: `python3 -m pytest -q`
