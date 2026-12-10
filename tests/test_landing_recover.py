"""Tests for superleader.landing_recover using temp git repos in tmp_path."""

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


def _status_porcelain(repo):
    return _git(repo, "status", "--porcelain").stdout


def _make_repo(tmp_path):
    """Create a repo on main with one base commit."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t\u0040example.invalid")
    _git(repo, "config", "user.name", "t")
    (repo / "README.md").write_text("base\n")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-q", "-m", "base")
    return repo


def _make_worktree(tmp_path):
    """Create repo + a linked row worktree on branch ``row`` (clean)."""
    repo = _make_repo(tmp_path)
    _git(repo, "branch", "row")
    worktree = tmp_path / "wt-row"
    _git(repo, "worktree", "add", "-q", str(worktree), "row")
    return repo, worktree


def _make_conflicted_worktree(tmp_path):
    """Return (repo, worktree, pre_merge_head) left mid-merge by a conflict.

    The row branch and main both change ``shared.txt`` differently, so
    merging main into the row worktree stops with a conflict and leaves
    ``MERGE_HEAD`` behind -- exactly the state landing_merge reports.
    """
    repo, worktree = _make_worktree(tmp_path)
    (worktree / "shared.txt").write_text("row version\n")
    _git(worktree, "add", "shared.txt")
    _git(worktree, "commit", "-q", "-m", "row work")

    (repo / "shared.txt").write_text("main version\n")
    _git(repo, "add", "shared.txt")
    _git(repo, "commit", "-q", "-m", "main work")

    pre_merge_head = _head(worktree)
    result = _git(worktree, "merge", "main", check=False)
    assert result.returncode != 0
    assert landing_recover.is_merge_in_progress(worktree) is True
    return repo, worktree, pre_merge_head


def test_conflicted_worktree_aborted_back_to_clean_premerge_state(tmp_path):
    repo, worktree, pre_merge_head = _make_conflicted_worktree(tmp_path)
    queue = tmp_path / "landing_queue.json"
    landing_queue.enqueue(
        queue, row="r1", branch="row", worktree=str(worktree),
        sha=pre_merge_head, status="merging",
    )

    result = landing_recover.recover(worktree, queue=queue, row="r1")

    assert result.status == "aborted"
    assert result.aborted is True
    assert result.recovered is True
    assert result.clean is True
    assert result.merge_in_progress is True
    assert "shared.txt" in list(result.conflicts)
    assert "shared.txt" in list(result.conflicting_files)
    assert result.pre_merge_head == pre_merge_head
    assert result.head == pre_merge_head
    assert result.head_sha == pre_merge_head
    # The merge is gone and the worktree is clean again at the old head.
    assert landing_recover.is_merge_in_progress(worktree) is False
    assert _head(worktree) == pre_merge_head
    assert _status_porcelain(worktree) == ""
    assert (worktree / "shared.txt").read_text() == "row version\n"
    # The outcome is recorded on the queue record so the row can retry fresh.
    records = landing_queue.list(queue)
    assert len(records) == 1
    assert records[0]["status"] == "queued"
    assert records[0]["recovery_status"] == "aborted"
    assert "shared.txt" in records[0]["conflicting_files"]
    assert records[0]["pre_merge_head"] == pre_merge_head
    assert records[0]["sha"] == pre_merge_head
    assert result.recorded is True


def test_clean_worktree_reported_unchanged(tmp_path):
    repo, worktree = _make_worktree(tmp_path)
    head_before = _head(worktree)
    assert _status_porcelain(worktree) == ""

    result = landing_recover.recover(worktree)

    assert result.status == "clean"
    assert result.aborted is False
    assert result.clean is True
    assert result.merge_in_progress is False
    assert list(result.conflicts) == []
    assert result.head == head_before
    assert _head(worktree) == head_before
    assert _status_porcelain(worktree) == ""


def test_dirty_non_merging_worktree_reported_and_left_alone(tmp_path):
    repo, worktree = _make_worktree(tmp_path)
    head_before = _head(worktree)
    (worktree / "README.md").write_text("base\nlocal edit\n")
    (worktree / "scratch.txt").write_text("untracked work\n")
    porcelain_before = _status_porcelain(worktree)
    assert "README.md" in porcelain_before

    result = landing_recover.recover(worktree)

    assert result.status == "dirty"
    assert result.dirty is True
    assert result.aborted is False
    assert result.merge_in_progress is False
    assert "README.md" in list(result.dirty_files)
    assert "scratch.txt" in list(result.dirty_files)
    # Left exactly as found: same head, same contents, still dirty.
    assert result.head == head_before
    assert _head(worktree) == head_before
    assert (worktree / "README.md").read_text() == "base\nlocal edit\n"
    assert (worktree / "scratch.txt").read_text() == "untracked work\n"
    assert _status_porcelain(worktree) == porcelain_before


def test_missing_worktree_reported(tmp_path):
    missing = tmp_path / "no-such-worktree"

    result = landing_recover.recover(missing)

    assert result.status == "missing"
    assert result.missing is True
    assert result.aborted is False
    assert result.clean is False
    assert list(result.conflicts) == []
    assert list(result.conflicting_files) == []
    assert not missing.exists()


def test_helpers_report_merge_state_and_conflicts(tmp_path):
    repo, worktree, pre_merge_head = _make_conflicted_worktree(tmp_path)

    assert landing_recover.is_merge_in_progress(worktree) is True
    assert "shared.txt" in landing_recover.conflicting_files(worktree)

    landing_recover.recover(worktree)

    assert landing_recover.is_merge_in_progress(worktree) is False
    assert landing_recover.conflicting_files(worktree) == []


def test_abort_merge_alias_and_result_mapping(tmp_path):
    repo, worktree, pre_merge_head = _make_conflicted_worktree(tmp_path)

    result = landing_recover.abort_merge(worktree)

    assert result["status"] == "aborted"
    assert result["conflicting_files"] == result.conflicts
    assert result.get("pre_merge_head") == pre_merge_head
    assert result.to_dict()["status"] == "aborted"
    assert _head(worktree) == pre_merge_head
    assert _status_porcelain(worktree) == ""


def test_record_dict_form_records_outcome_on_the_dict(tmp_path):
    repo, worktree, pre_merge_head = _make_conflicted_worktree(tmp_path)
    record = {"row": "r2", "branch": "row", "worktree": str(worktree),
              "sha": pre_merge_head, "status": "merging"}

    result = landing_recover.recover(record)

    assert result.status == "aborted"
    assert record["status"] == "queued"
    assert record["recovery_status"] == "aborted"
    assert "shared.txt" in record["conflicting_files"]
    assert _head(worktree) == pre_merge_head


def test_dirty_worktree_queue_status_left_unchanged(tmp_path):
    repo, worktree = _make_worktree(tmp_path)
    queue = tmp_path / "landing_queue.json"
    landing_queue.enqueue(
        queue, row="r3", branch="row", worktree=str(worktree), status="merging"
    )
    (worktree / "README.md").write_text("base\nlocal edit\n")

    result = landing_recover.recover(worktree, queue=queue, row="r3")

    assert result.status == "dirty"
    records = landing_queue.list(queue)
    assert records[0]["recovery_status"] == "dirty"
    assert records[0]["status"] == "merging"
    assert (worktree / "README.md").read_text() == "base\nlocal edit\n"


def test_recoverer_class(tmp_path):
    repo, worktree, pre_merge_head = _make_conflicted_worktree(tmp_path)
    queue = tmp_path / "landing_queue.json"
    landing_queue.enqueue(
        queue, row="r9", branch="row", worktree=str(worktree),
        sha=pre_merge_head, status="merging",
    )

    result = landing_recover.Recoverer(worktree, queue=queue, row="r9").recover()

    assert result.status == "aborted"
    assert _head(worktree) == pre_merge_head
    records = landing_queue.list(queue)
    assert records[0]["recovery_status"] == "aborted"
    assert records[0]["status"] == "queued"
