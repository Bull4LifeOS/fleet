"""Worktree-sweep subdir-root audit: dirty trees vanish into errors.

Row t_261215070329b06b1c (SL-GOAL study git20, fill5 cycle504).

DECIDED: land ONLY this test file; the production fix travels as the
READY-PATCH below for a code row (or the lead) whose FILES name
``superleader/worktree_sweep.py``. Why: round 1 (commit ef54213,
2026-12-15) was sent back by the burst lander for changed files
outside the brief's FILES (``studies/git20-worktree-sweep-subdir-
cycle504-1215.md``, ``superleader/worktree_sweep.py``); the test file
itself was not named. Same test-only form this seat landed before
(git20 fill23 cycle496 commit 6f6bfed and fill3 cycle501 commit
eb082d9, both 2026-12-15). No GATES.md is committed - an extra file
risks the same out-of-FILES rejection, so gates live in DONE-10/10
below (a local GATES.md was used during the run and deleted before
commit).

STUDY (FIRST-GO, written before the first test code in this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a
  fix, or one study question to dated sources and a ranked recipe;
  row note with evidence, CHECK result stated. This file is the row
  note: failing tests pinned here, fix as READY-PATCH, dated ranked
  recipe below.
- BEST: reuse-after-audit, gap only. ``superleader/worktree_sweep.py``
  promises "root is a repository root (or a directory inside one)"
  (worktree_sweep.py:111-112) but passes the caller's raw root to
  ``worktree_changes.changes`` (worktree_sweep.py:150), which raises
  "worktree path escapes the repository tree" for every tree not
  inside that subdir (worktree_changes.py:223-224) - so dirty trees
  vanish into ``errors`` and ``dirty`` comes back empty, the one
  group that must never be silently empty. Listing in the same
  function already uses the resolved repo (worktree_sweep.py:132).
  Second defect, same loop: ``changes`` returns an ``error`` dict
  instead of raising when a tree cannot be read
  (worktree_changes.py:225-231); sweep tests only
  ``change.get("dirty")``, so a failed read reports as clean,
  contradicting the SweepResult contract (worktree_sweep.py:47-48).
- DATA: live reads 2026-12-15 on HEAD 28f8674 - worktree_sweep.py:150
  still passes the raw caller ``root``; :132 lists worktrees from
  the resolved ``repair_result.repo``; changes escape at
  worktree_changes.py:223-224, error dict at :225-231. Existing
  tests/test_worktree_sweep.py calls ``sweep(repo, ...)`` at lines
  128,159,195,206,215,236,259 and ``sweep(missing, ...)`` at :229 -
  no subdir-of-repo root case exists (reader survey 2026-12-15).
  Round-1 probe (ef54213, 2026-12-15): subdir-root sweep missed the
  dirty tree with one escape error per tree, and an error dict was
  swallowed as clean (2 red tests), both green with the patch below.
- PLAN: (1) this test file first, watch defect tests fail under
  --runxfail and the anchor pass; (2) apply the READY-PATCH below
  temporarily, watch anchor + defects + existing sweep tests pass;
  (3) revert superleader/worktree_sweep.py byte-identical so the
  branch stays test-only and xfail(strict=True) keeps the suite
  green (XPASS(strict) is the signal the patch landed); (4) full
  suite + checker re-run, freshness on this file.
- DONE-10/10: anchor passes now and after the patch (neighbouring
  contract pinned); defect tests fail red now for the named reasons
  and pass green with the patch; ranked recipe with named winner
  and deciding numbers; >=5 dated lines; production file
  byte-unchanged on this branch; full suite green; committed diff
  is this test file only.

READY-PATCH (apply to superleader/worktree_sweep.py, then remove
the xfail(strict=True) marks below - XPASS(strict) is the signal it
landed; verified green in this run, then reverted):

    --- a/superleader/worktree_sweep.py
    +++ b/superleader/worktree_sweep.py
    @@ sweep loop, dirty check
             try:
    -            change = _changes.changes(root, path)
    +            # Check against the resolved repo, not the caller's
    +            # root: a subdir root would make every sibling
    +            # worktree "escape".
    +            change = _changes.changes(repair_result.repo or root, path)
             except (OSError, ValueError) as exc:
                 result.errors.append("%s: %s" % (path, exc))
                 continue
    +        if change.get("error"):
    +            result.errors.append("%s: %s" % (path, change["error"]))
    +            continue
             if change.get("dirty"):
                 result.dirty.append(path)

Ranked recipe (deciding evidence read 2026-12-15):
1. WINNER - pass the already-resolved ``repair_result.repo`` (falling
   back to the caller root when empty, so delegate fakes that omit
   ``repo`` keep working) and surface ``change["error"]`` into
   ``result.errors``: sweep already resolves the repo for listing
   (worktree_sweep.py:130-132) and calls ``changes`` "over
   worktree.list_worktrees records" (:115), so the dirty check is
   the only call still on the raw root; two lines in the same loop,
   both contracts already promised in the docstrings.
2. Resolve the toplevel inside ``worktree_changes.changes`` instead
   - REJECTED: its escape guard (worktree_changes.py:223-224) is the
   documented safety behaviour other callers/tests pin; widening it
   changes every caller to fix one caller that already resolved
   the repo itself.
3. Report worktrees physically outside the repo tree (burst layout)
   - REJECTED for this patch: those also "escape", but whether
   sweep should report trees outside the repo tree is a design
   decision for the lead; the documented subdir case (root inside
   the repo, trees beside it) decides this patch alone and no test
   is pinned for the outside-tree case.

RESULTS (measured 2026-12-15, this run): red with --runxfail on the
unpatched tree - 2 failed (subdir dirty missed, error dict swallowed
as clean), 1 passed (anchor). With the READY-PATCH temporarily
applied: this file + tests/test_worktree_sweep.py all pass under
--runxfail (11 passed); in normal mode the 2 defect tests
XPASS(strict), the documented landed-patch signal. Patch then
reverted (git checkout -- superleader/worktree_sweep.py; md5 back
to 14c3c5fd1dfaa50a67ebc6534673393e). Normal mode on the shipped
branch: this file 1 passed, 2 xfailed; with the existing sweep
file 9 passed, 2 xfailed. Full suite (checker re-run 2026-12-15):
5804 passed, 4 skipped, 490 xfailed in 78.02s, exit 0; freshness
on this file (--today 2026-12-15): dated=10, oldest=2026-12-15,
no STALE, exit 0.
"""

import os
import subprocess
from pathlib import Path

import pytest

from superleader import worktree_changes, worktree_sweep

DAY = 24 * 60 * 60
NOW = 1735689600
FRESH_EPOCH = NOW - DAY


def _git(cwd, *args, epoch=None):
    """Run one git command in ``cwd``, asserting it succeeded."""
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "t")
    env.setdefault("GIT_AUTHOR_EMAIL", "<email>")
    env.setdefault("GIT_COMMITTER_NAME", "t")
    env.setdefault("GIT_COMMITTER_EMAIL", "<email>")
    env.setdefault("GIT_PAGER", "cat")
    if epoch is not None:
        stamp = "@%d +0000" % (epoch,)
        env["GIT_AUTHOR_DATE"] = stamp
        env["GIT_COMMITTER_DATE"] = stamp
    result = subprocess.run(
        ["git", "-C", str(cwd), *args],
        capture_output=True, text=True, env=env,
    )
    assert result.returncode == 0, "git %s failed: %s" % (
        " ".join(args), result.stderr.strip(),
    )
    return result


def _canon(path):
    """Canonical string for one path, modulo git spelling and links."""
    return str(Path(path).resolve())


def _contains(paths, path):
    """True when ``path`` names one of ``paths`` canonically."""
    return _canon(path) in [_canon(p) for p in paths]


def _fixture(tmp_path):
    """Repo with a docs/ subdir and one dirty worktree beside it."""
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "docs").mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "<email>")
    _git(repo, "config", "user.name", "t")
    (repo / "a.txt").write_text("hi\n")
    _git(repo, "add", "a.txt")
    _git(repo, "commit", "-q", "-m", "init", epoch=FRESH_EPOCH)

    dirty = repo / "wt-dirty"
    _git(repo, "branch", "dirty-branch")
    _git(repo, "worktree", "add", "-q", str(dirty), "dirty-branch")
    (dirty / "b.txt").write_text("feat\n")
    _git(dirty, "add", "b.txt")
    _git(dirty, "commit", "-q", "-m", "feat", epoch=FRESH_EPOCH)
    (dirty / "a.txt").write_text("edited but not committed\n")
    return repo, dirty


def test_anchor_repo_root_reports_dirty_tree(tmp_path):
    """Anchor (passes now): the documented repo-root case works."""
    repo, dirty = _fixture(tmp_path)

    res = worktree_sweep.sweep(repo, now=NOW)

    assert _contains(res.dirty, dirty), (
        "repo-root sweep must report the dirty worktree; "
        "errors=%r dirty=%r" % (res.errors, res.dirty)
    )


@pytest.mark.xfail(strict=True, reason="READY-PATCH: dirty check on resolved repo")
def test_subdir_root_reports_dirty_tree(tmp_path):
    """Defect: a root inside the repo (worktree_sweep.py:111) is
    passed raw to changes (:150), so sibling trees "escape", dirty
    comes back empty and errors collect one escape per tree."""
    repo, dirty = _fixture(tmp_path)

    res = worktree_sweep.sweep(repo / "docs", now=NOW)

    assert _contains(res.dirty, dirty), (
        "a subdir root must still report the dirty sibling worktree; "
        "errors=%r dirty=%r" % (res.errors, res.dirty)
    )
    assert res.errors == [], "no tree may 'escape' a subdir root: %r" % (res.errors,)


@pytest.mark.xfail(strict=True, reason="READY-PATCH: surface change error dict")
def test_changes_error_result_is_reported_not_silently_clean(tmp_path, monkeypatch):
    """Defect: changes() returning an error dict (worktree_changes.py
    :225-231) must land in errors per worktree_sweep.py:47-48, not
    read as clean because dirty is falsy."""
    repo, dirty = _fixture(tmp_path)

    def fake_changes(root, worktree):
        """A delegate that cannot read the tree, reporting it in-band."""
        return {"path": str(worktree), "clean": False, "dirty": False,
                "error": "not a git worktree: boom"}

    monkeypatch.setattr(worktree_changes, "changes", fake_changes)

    res = worktree_sweep.sweep(repo, now=NOW)

    assert any("boom" in err for err in res.errors), (
        "an unreadable tree must land in errors, not read as clean: %r" % (res.errors,)
    )
    assert not _contains(res.dirty, dirty)
