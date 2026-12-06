# Abort a stuck merge in a row worktree

INTENT: Give a row worktree left mid-merge by a conflict a safe way back: landing_merge reports conflicting files but leaves the merge in progress, so the next attempt fails confusingly. The new module detects an in-progress merge in a row worktree, reports the conflicting files, aborts the merge, verifies the worktree is clean again at its pre-merge head, and records the outcome on the queue record so the row can be retried fresh. A merely dirty worktree with no merge in progress is reported and left exactly as found. Standard library only, driving git with subprocess.

OPEN ROWS: Builds on landing_queue for the record and on the conflict reporting of landing_merge; area D worktree cleanup modules are untouched, and no other row needs this module.

DONE WHEN:
- tests/test_landing_recover.py covers a conflicted worktree aborted back to a clean pre-merge state, a clean worktree reported unchanged, a dirty non-merging worktree reported and left alone, and a missing worktree reported, using temp git repos in tmp_path
- `python3 -m pytest -q tests/test_landing_recover.py` passes

FILES: superleader/landing_recover.py (new), tests/test_landing_recover.py (new)

CHECK: python3 -m pytest -q tests/test_landing_recover.py
