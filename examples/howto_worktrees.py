"""examples.howto_worktrees - one worktree through its whole lifecycle.

A new user runs ``python -m examples.howto_worktrees`` and watches a single
git worktree be created in a temporary repository, reported clean, dirtied
by an untracked scratch file, cleaned up, committed and merged, and finally
removed by the shipped prune helper -- first as a dry run, then for real.
This is the runnable version of the snippets in ``docs/WORKTREES.md``, built
on ``superleader.worktree_status`` and ``superleader.worktree_prune`` instead
of reimplemented helpers.

Only the standard library plus those two shipped modules are used. The
temporary repository gets a dummy local git identity, so the example needs
no account and no network, and the ``TemporaryDirectory`` context removes
everything when the walkthrough ends.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import worktree_prune, worktree_status

SCRATCH_NAME = "scratch.txt"
BRANCH_NAME = "example-branch"


def _run_git(cwd, *args):
    """Run one git command in ``cwd``, raising RuntimeError with its output.

    Output is captured so the example's own printed walkthrough stays the
    only thing on stdout; a failure names the git error instead of leaving
    a bare exit code to decode.
    """
    completed = subprocess.run(
        ["git", *args],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        detail = (completed.stderr or completed.stdout or "").strip()
        raise RuntimeError("git %s failed: %s" % (" ".join(args), detail))
    return completed


def _print_status(result):
    """Print one worktree status dict as a clean or dirty line.

    A dirty line names the untracked files, because that is what a lead
    agent needs to see before deciding a worktree may be removed.
    """
    if result.get("ok"):
        print("status: clean %s" % result.get("path", ""))
    else:
        names = ", ".join(result.get("untracked") or [])
        print(
            "status: dirty %s: %s"
            % (result.get("path", ""), names or result.get("why", ""))
        )


def main():
    """Walk one worktree from creation to merged-and-pruned; return 0."""
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "repo"
        repo.mkdir()
        _run_git(repo, "init", "-q", "-b", "main")
        # Dummy identity, local to this temporary repository only.
        _run_git(repo, "config", "user.email", "example@example.invalid")
        _run_git(repo, "config", "user.name", "example")
        _run_git(repo, "config", "commit.gpgsign", "false")
        (repo / "README.md").write_text("demo\n", encoding="utf-8")
        _run_git(repo, "add", "README.md")
        _run_git(repo, "commit", "-q", "-m", "init")

        # Create the worktree on its own branch, inside the repository
        # tree so the prune helper's inside-the-root safety check passes.
        worktree = repo / ".worktrees" / "example-row"
        worktree.parent.mkdir(parents=True, exist_ok=True)
        _run_git(repo, "worktree", "add", "-b", BRANCH_NAME, str(worktree), "HEAD")
        print("created worktree %s on branch %s" % (worktree, BRANCH_NAME))

        _print_status(worktree_status.status(str(repo), str(worktree)))

        # An untracked scratch file makes the worktree dirty.
        scratch = worktree / SCRATCH_NAME
        scratch.write_text("scratch\n", encoding="utf-8")
        _print_status(worktree_status.status(str(repo), str(worktree)))

        # Remove the scratch file, then commit a real change on the branch.
        scratch.unlink()
        (worktree / "README.md").write_text("demo\nexample change\n", encoding="utf-8")
        _run_git(worktree, "add", "README.md")
        _run_git(worktree, "commit", "-q", "-m", "example change")

        # Merge the branch back into main, leaving the worktree behind.
        _run_git(repo, "merge", "--no-ff", "-m", "merge example change", BRANCH_NAME)
        print("merged branch %s into main" % BRANCH_NAME)

        # Prune dry run first: report what would go, remove nothing.
        dry_run = worktree_prune.prune(str(repo), main_branch="main", dry_run=True)
        if dry_run.errors:
            raise RuntimeError("; ".join(dry_run.errors))
        for path in dry_run.removed:
            print("would remove %s" % path)

        # Now apply the prune; the merged worktree should actually go.
        pruned = worktree_prune.prune(str(repo), main_branch="main")
        if pruned.errors:
            raise RuntimeError("; ".join(pruned.errors))
        for path in pruned.removed:
            print("removed %s" % path)
        if worktree.exists():
            raise RuntimeError("worktree still exists after prune: %s" % worktree)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
