# Create a branch per row in its own worktree

INTENT: Create one git branch and worktree for each row that is ready to land, recording the branch, sha and worktree path in the landing queue, so work never lands from a shared checkout and each row stays isolated. Uses subprocess to drive git and only the standard library.

OPEN ROWS: needs C-landing-queue (first C brief) for the queue record; tests skip with pytest.importorskip if that module is absent.

DONE WHEN:
- tests/test_landing_branch.py covers branch creation, duplicate handling and path recording using temp git repos
- missing landing_queue is skipped cleanly via pytest.importorskip

FILES: superleader/landing_branch.py (new), tests/test_landing_branch.py (new)

CHECK: python3 -m pytest -q tests/test_landing_branch.py
