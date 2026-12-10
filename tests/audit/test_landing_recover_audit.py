"""Audit round 2 for :mod:`superleader.landing_recover`.

STUDY (FIRST-GO, before the first module edit):
ASKS: ONE whole module audited end to end -- hunt edge cases and bad
input, prove each defect with a test that fails on the unmodified
module, then fix only what a red test proves wrong.
BEST: recover() must never act on the wrong repo: an unusable worktree
must not silently become ".", a verified abort must be clean before the
row is requeued, and the queue/result must never claim something that
did not happen (fabricated queued rows, recorded=True on failure,
merge_in_progress=True after the merge is gone).
DATA: baseline before edits ``python3 -m pytest -q`` ->
3650 passed, 6 skipped, 100 xfailed. Module read fully (1294 lines);
existing coverage in tests/test_landing_recover.py (9) and
tests/test_landing_recover_edge.py (18, mostly no-crash pins that mask
the cwd fallback by running in an empty non-repo dir).
PLAN: red tests below first; fix each proven defect minimally; rerun
this file then the whole suite.
DONE-10/10: every red test named here is green after its fix, the
whole suite passes, and probed classes with no defect are listed.

Probed classes: None/int/list/blank worktree (cwd fallback), dirty tree
after a successful abort, queue fabrication on missing worktree, queue
path that is a directory (recorded lie), alias status strings given to
RecoverResult, stale expected_head after a real abort, empty/garbage
MERGE_HEAD, bare repository (git status fails), git-quoted unicode
filenames in conflicts and dirty lists, filename containing " -> ",
and a worktree directory name full of shell metacharacters (honest
negative: list-argv git calls, no defect found).
"""

import subprocess

from superleader import landing_queue, landing_recover


def _git(repo, *args, check=True):
    result = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True
    )
    if check:
        assert result.returncode == 0, (args, result.stdout, result.stderr)
    return result


def _head(repo):
    return _git(repo, "rev-parse", "HEAD").stdout.strip()


def _make_repo(tmp_path, name="repo"):
    repo = tmp_path / name
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t@example.invalid")
    _git(repo, "config", "user.name", "t")
    (repo / "README.md").write_text("base\n")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-q", "-m", "base")
    return repo


def _make_conflicted(tmp_path, filename="shared.txt"):
    """Repo + row worktree left mid-merge over a conflicting *filename*."""
    repo = _make_repo(tmp_path)
    _git(repo, "branch", "row")
    worktree = tmp_path / "wt-row"
    _git(repo, "worktree", "add", "-q", str(worktree), "row")

    (worktree / filename).write_text("row version\n")
    _git(worktree, "add", filename)
    _git(worktree, "commit", "-q", "-m", "row work")

    (repo / filename).write_text("main version\n")
    _git(repo, "add", filename)
    _git(repo, "commit", "-q", "-m", "main work")

    pre_merge_head = _head(worktree)
    result = _git(worktree, "merge", "main", check=False)
    assert result.returncode != 0
    assert landing_recover.is_merge_in_progress(worktree) is True
    return repo, worktree, pre_merge_head


# -- invalid worktree must never fall back to the current directory ----

def test_invalid_worktree_never_operates_on_cwd(tmp_path, monkeypatch):
    """recover(None)/recover(123) aborted the CWD repo's stuck merge."""
    _, worktree, pre_merge_head = _make_conflicted(tmp_path)
    monkeypatch.chdir(worktree)

    for bad in (None, 123, [], ""):
        result = landing_recover.recover(bad)
        assert result.status == "missing"
        assert landing_recover.is_merge_in_progress(worktree) is True
        assert _head(worktree) == pre_merge_head

    assert landing_recover.is_merge_in_progress(None) is False
    assert landing_recover.conflicting_files(None) == []


# -- a dirty tree after abort is not a verified-clean abort -------------

def test_dirty_after_abort_is_error_and_not_requeued(tmp_path):
    """Abort succeeded but scratch.txt remains: old code still reported
    "aborted", claimed clean, and requeued the row onto a dirty tree."""
    _, worktree, _ = _make_conflicted(tmp_path)
    queue = tmp_path / "landing_queue.json"
    landing_queue.enqueue(
        queue, row="r1", branch="row", worktree=str(worktree),
        status="merging",
    )
    (worktree / "scratch.txt").write_text("left behind\n")

    result = landing_recover.recover(worktree, queue=queue, row="r1")

    assert result.status == "error"
    assert "scratch.txt" in list(result.dirty_files)
    assert result.merge_in_progress is False
    assert landing_recover.is_merge_in_progress(worktree) is False
    records = landing_queue.list(queue)
    assert records[0]["status"] == "merging"
    assert records[0]["recovery_status"] == "error"


# -- queue recording must not invent rows or claim success --------------

def test_missing_worktree_does_not_fabricate_queued_row(tmp_path):
    """A typo'd row on a missing worktree gained a brand-new queued
    record, ready for the runner to land."""
    queue = tmp_path / "landing_queue.json"
    landing_queue.enqueue(queue, row="r1", status="merging")

    result = landing_recover.recover(
        tmp_path / "no-such-worktree", queue=queue, row="typo-row")

    assert result.status == "missing"
    records = landing_queue.list(queue)
    assert [r["row"] for r in records] == ["r1"]
    assert records[0]["status"] == "merging"


def test_queue_path_that_is_a_directory_reports_not_recorded(tmp_path):
    """Persistence to a directory always fails, yet recorded was True."""
    repo = _make_repo(tmp_path)
    qdir = tmp_path / "qdir"
    qdir.mkdir()

    result = landing_recover.recover(repo, queue=qdir, row="r1")

    assert result.status == "clean"
    assert result.recorded is False


# -- result object: alias statuses must drive the flags -----------------

def test_result_alias_status_is_canonicalised():
    """RecoverResult('recovered') set every flag False: status was
    stored uncanonicalised while flags test exact canonical strings."""
    res = landing_recover.RecoverResult("recovered")
    assert res.status == "aborted"
    assert res.aborted is True
    assert res.recovered is True
    assert res.ok is True

    assert landing_recover.RecoverResult("ABORTED").aborted is True
    res2 = landing_recover.RecoverResult("unchanged")
    assert res2.status == "clean"
    assert res2.clean is True
    assert res2.ok is True

    # Honest negative: an unknown status word stays unknown.
    res3 = landing_recover.RecoverResult("conflict")
    assert res3.ok is False
    assert res3.aborted is False


# -- error result must not claim a merge is still in progress -----------

def test_error_result_merge_in_progress_reflects_actual_state(tmp_path):
    """With a stale expected_head the abort really happened, but the
    error result hardcoded merge_in_progress=True."""
    _, worktree, _ = _make_conflicted(tmp_path)

    result = landing_recover.recover(worktree, expected_head="0" * 40)

    assert result.status == "error"
    assert landing_recover.is_merge_in_progress(worktree) is False
    assert result.merge_in_progress is False


# -- bogus MERGE_HEAD and bare repos ------------------------------------

def test_bogus_merge_head_is_not_a_merge(tmp_path):
    """An empty/garbage MERGE_HEAD file was treated as a real merge."""
    repo = _make_repo(tmp_path)
    git_dir = _git(repo, "rev-parse", "--git-dir").stdout.strip()
    (repo / git_dir / "MERGE_HEAD").write_text("not-a-sha\n")

    assert landing_recover.is_merge_in_progress(repo) is False
    assert landing_recover.recover(repo).status == "clean"


def test_bare_repository_is_error_not_clean(tmp_path):
    """git status fails on a bare repo; the failure was read as clean."""
    bare = tmp_path / "bare.git"
    subprocess.run(
        ["git", "init", "-q", "--bare", str(bare)],
        check=True, capture_output=True,
    )

    result = landing_recover.recover(bare)

    assert result.status == "error"


# -- git-quoted filenames ------------------------------------------------

def test_unicode_conflict_filename_is_unquoted(tmp_path):
    """git quotes non-ASCII paths; conflicts kept the quoted escapes."""
    _, worktree, _ = _make_conflicted(tmp_path, filename="café.txt")

    result = landing_recover.recover(worktree)

    assert result.status == "aborted"
    assert list(result.conflicts) == ["café.txt"]


def test_unicode_dirty_filename_is_unquoted(tmp_path):
    repo = _make_repo(tmp_path)
    (repo / "café-new.txt").write_text("new\n")

    result = landing_recover.recover(repo)

    assert result.status == "dirty"
    assert "café-new.txt" in list(result.dirty_files)


def test_arrow_in_untracked_filename_is_not_truncated(tmp_path):
    """The porcelain rename split ran on every line, so an untracked
    file named 'a -> b.txt' was reported as just 'b.txt'."""
    repo = _make_repo(tmp_path)
    (repo / "a -> b.txt").write_text("new\n")

    result = landing_recover.recover(repo)

    assert result.status == "dirty"
    assert "a -> b.txt" in list(result.dirty_files)


# -- honest negative: shell metacharacters in a directory name ----------

def test_shell_metacharacters_in_worktree_name_are_inert(tmp_path, monkeypatch):
    """No defect: git runs as list argv, so metachars are just a name."""
    repo = _make_repo(tmp_path, name="repo;touch pwned")
    monkeypatch.chdir(tmp_path)

    result = landing_recover.recover(repo)

    assert result.status == "clean"
    assert not (tmp_path / "pwned").exists()
