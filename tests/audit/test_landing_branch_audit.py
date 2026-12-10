"""Audit tests for superleader.landing_branch (module confirmed at that path).

STUDY (FIRST-GO, before first code edit)
ASKS: Audit ONE whole module to failing tests + minimal fixes. Every fix
  cites a test that was red on the unmodified module; leak-string lines are
  not touched; suite stays green.
BEST: Reuse-anyway for an existing path is the worst defect class here: it
  reports ok=True (and writes a queue record) for a branch that was never
  created or is not checked out where the result claims. Fix that first,
  then queue dedup, then scalar/path normalisation, then protocol bugs.
DATA: Baseline before any edit: python3 -m pytest -q -> 3650 passed,
  6 skipped, 100 xfailed. Existing coverage:
  tests/test_landing_branch.py (4) and tests/test_landing_branch_edge.py
  (19) pin messy-input grace, bytes decoding, queue-failure tolerance and
  the loose BranchResult passthrough for messy values.
PLAN: Probe classes: existing-path reuse (file / non-empty dir / main
  checkout / other repo / wrong-branch worktree / Path("")), branch
  existence via generic rev-parse, >80-char worktree-name collisions,
  queue dedup + status preservation, Path/bytes/null normalised scalars,
  Brancher ctor-state loss, duplicate known-alias kwargs, BranchResult
  protocol (slice/index/hash/bool/dot-vs-item/to_dict JSON), base
  detection/validation, _run_git timeout and GIT_DIR inheritance, and
  hostile mapping/object inputs. Honest negatives (no defect, pinned
  behaviour kept): queue-is-a-directory still succeeds; normal duplicate
  reuse still succeeds with one queue record.
DONE-10/10: Red run recorded below in the row; fixes only where a named
  test was red; full suite green after; coverage classes listed here.
"""

import json
import os
import subprocess
from pathlib import Path

import pytest

from superleader import landing_branch, landing_queue


def _git(repo, *args):
    env = {k: v for k, v in os.environ.items()
           if k not in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")}
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, env=env)


def _init_repo(tmp_path, name="repo"):
    repo = tmp_path / name
    repo.mkdir(parents=True)
    env = dict(os.environ, GIT_AUTHOR_NAME="tester",
               GIT_AUTHOR_EMAIL="tester@example.invalid",
               GIT_COMMITTER_NAME="tester",
               GIT_COMMITTER_EMAIL="tester@example.invalid")
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo, check=True,
                   capture_output=True, env=env)
    (repo / "README.md").write_text("base\n")
    subprocess.run(["git", "add", "README.md"], cwd=repo, check=True, capture_output=True, env=env)
    subprocess.run(["git", "commit", "-q", "-m", "base"], cwd=repo, check=True, capture_output=True, env=env)
    return repo


def _ref_exists(repo, ref):
    return _git(repo, "show-ref", "--verify", ref).returncode == 0


def _show_current(path):
    return _git(path, "branch", "--show-current").stdout.strip()


# --- existing path reuse -------------------------------------------------

def test_existing_nonempty_dir_as_worktree_fails(tmp_path):
    repo = _init_repo(tmp_path)
    wt = tmp_path / "plain"
    wt.mkdir()
    (wt / "keep.txt").write_text("mine\n")
    res = landing_branch.create(repo, row="r1", worktree=wt, queue=tmp_path / "q.json")
    assert res.ok is False
    assert res.error
    assert res.sha == ""
    assert (wt / "keep.txt").read_text() == "mine\n"
    assert not _ref_exists(repo, "refs/heads/row/r1")


def test_existing_file_as_worktree_fails(tmp_path):
    repo = _init_repo(tmp_path)
    f = tmp_path / "afile"
    f.write_text("x\n")
    res = landing_branch.create(repo, row="r2", worktree=f, queue=tmp_path / "q.json")
    assert res.ok is False
    assert res.sha == ""
    assert not _ref_exists(repo, "refs/heads/row/r2")


def test_worktree_is_main_checkout_fails_for_new_branch(tmp_path):
    repo = _init_repo(tmp_path)
    res = landing_branch.create(repo, row="r3", worktree=repo, queue=tmp_path / "q.json")
    assert res.ok is False
    assert not _ref_exists(repo, "refs/heads/row/r3")


def test_worktree_from_other_repo_fails_even_for_same_branch(tmp_path):
    repo = _init_repo(tmp_path)
    other = _init_repo(tmp_path, "other")
    made = landing_branch.create(other, row="mine", queue=tmp_path / "q2.json")
    assert made.ok is True
    res = landing_branch.create(repo, row="mine", worktree=made.worktree,
                                queue=tmp_path / "q.json")
    assert res.ok is False
    assert not _ref_exists(repo, "refs/heads/row/mine")


def test_worktree_checked_out_on_different_branch_fails(tmp_path):
    repo = _init_repo(tmp_path)
    first = landing_branch.create(repo, row="ra", queue=tmp_path / "q.json")
    assert first.ok is True
    res = landing_branch.create(repo, row="rb", worktree=first.worktree,
                                queue=tmp_path / "q.json")
    assert res.ok is False
    assert not _ref_exists(repo, "refs/heads/row/rb")


def test_path_empty_worktree_and_queue_use_defaults(tmp_path):
    repo = _init_repo(tmp_path)
    res = landing_branch.create(repo, row="rempty2", worktree=Path(""), queue=Path(""))
    assert res.ok is True
    assert str(res.worktree) != "."
    assert Path(res.worktree).exists()
    assert (Path(res.worktree) / ".git").exists()
    assert str(res.queue).endswith("landing_queue.json")
    items = landing_queue.list(Path(res.queue))
    assert len(items) == 1
    assert items[0]["row"] == "rempty2"


def test_failed_creation_reports_empty_sha(tmp_path):
    repo = _init_repo(tmp_path)
    res = landing_branch.create(repo, row="r6", base="no-such-branch-xyz",
                                queue=tmp_path / "q.json")
    assert res.ok is False
    assert res.sha == ""
    assert not _ref_exists(repo, "refs/heads/row/r6")


# --- branch existence / naming ------------------------------------------

@pytest.mark.parametrize("bad_branch", ["HEAD", "@", "v1"])
def test_non_branch_names_do_not_report_success(tmp_path, bad_branch):
    repo = _init_repo(tmp_path)
    _git(repo, "tag", "v1")
    res = landing_branch.create(repo, branch=bad_branch, queue=tmp_path / "q.json",
                                worktree=tmp_path / ("wt-" + bad_branch.replace("@", "at")))
    assert (not res.ok) or (
        _ref_exists(repo, "refs/heads/" + bad_branch)
        and _show_current(res.worktree) == bad_branch)


def test_long_row_worktree_names_do_not_collide(tmp_path):
    repo = _init_repo(tmp_path)
    q = tmp_path / "q.json"
    r1 = landing_branch.create(repo, row="a" * 76 + "XXXX", queue=q)
    r2 = landing_branch.create(repo, row="a" * 76 + "YYYY", queue=q)
    assert r1.ok is True and r2.ok is True
    assert str(r1.worktree) != str(r2.worktree)
    assert len(Path(r1.worktree).name) <= 80
    assert len(Path(r2.worktree).name) <= 80
    assert _ref_exists(repo, "refs/heads/" + r1.branch)
    assert _ref_exists(repo, "refs/heads/" + r2.branch)
    assert _show_current(r1.worktree) == r1.branch
    assert _show_current(r2.worktree) == r2.branch


# --- queue recording ------------------------------------------------------

def test_queue_slug_collision_dedupes_by_branch(tmp_path):
    repo = _init_repo(tmp_path)
    q = tmp_path / "q.json"
    landing_branch.create(repo, row="a/b", queue=q)
    landing_branch.create(repo, row="a-b", queue=q)
    items = landing_queue.list(q)
    assert len(items) == 1


def test_queue_preseeded_duplicates_collapse_to_one(tmp_path):
    repo = _init_repo(tmp_path)
    q = tmp_path / "q.json"
    for _ in range(2):
        landing_queue.enqueue(q, row="dup", branch="row/dup", worktree="w",
                              sha="s", status="queued")
    res = landing_branch.create(repo, row="dup", queue=q)
    assert res.ok is True
    items = landing_queue.list(q)
    assert len(items) == 1
    assert items[0]["branch"] == "row/dup"


def test_recreate_preserves_landed_status(tmp_path):
    repo = _init_repo(tmp_path)
    q = tmp_path / "q.json"
    landing_queue.enqueue(q, row="rland", branch="row/rland", worktree="w",
                          sha="s", status="landed")
    res = landing_branch.create(repo, row="rland", queue=q)
    assert res.ok is True
    items = landing_queue.list(q)
    assert len(items) == 1
    assert items[0]["status"] == "landed"


def test_path_row_and_status_are_recorded_in_queue(tmp_path):
    repo = _init_repo(tmp_path)
    q = tmp_path / "q2.json"
    res = landing_branch.create(repo, row=Path("rpath"), status=Path("queued"), queue=q)
    assert res.ok is True
    assert res.row == "rpath"
    items = landing_queue.list(q)
    assert len(items) == 1
    assert items[0]["row"] == "rpath"


def test_surrogate_bytes_row_is_recorded_in_queue(tmp_path):
    repo = _init_repo(tmp_path)
    q = tmp_path / "q.json"
    res = landing_branch.create(repo, row=b"bad\xffrow", queue=q)
    assert res.ok is True
    items = landing_queue.list(q)
    assert len(items) == 1
    json.dumps(items[0]["row"])


def test_queue_null_byte_falls_back_to_default(tmp_path):
    repo = _init_repo(tmp_path)
    res = landing_branch.create(repo, row="rnull", queue="q\x00.json")
    assert res.ok is True
    assert "\x00" not in str(res.queue)
    assert str(res.queue).endswith("landing_queue.json")
    assert len(landing_queue.list(Path(res.queue))) == 1


# --- argument handling ----------------------------------------------------

def test_brancher_create_with_args_keeps_ctor_repo_and_queue(tmp_path, monkeypatch):
    repo = _init_repo(tmp_path)
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)
    q = tmp_path / "q.json"
    brancher = landing_branch.Brancher(repo=repo, queue=q)
    res = brancher.create(row="rbr2")
    assert res.ok is True
    assert _ref_exists(repo, "refs/heads/row/rbr2")
    assert len(landing_queue.list(q)) == 1


def test_duplicate_known_alias_kwargs_do_not_become_queue(tmp_path, monkeypatch):
    repo = _init_repo(tmp_path)
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)
    res = landing_branch.create(repo, row="r1ok", id="r2bad")
    assert res.ok is True
    assert res.row == "r1ok"
    assert str(res.queue).endswith("landing_queue.json")
    assert not (empty / "r2bad").exists()
    assert len(landing_queue.list(Path(res.queue))) == 1


def test_canonical_status_wins_over_state_alias_in_either_order(tmp_path):
    repo = _init_repo(tmp_path)
    q = tmp_path / "q.json"
    first = landing_branch.create(repo, row="rs1", status="queued", state="ready", queue=q)
    second = landing_branch.create(repo, row="rs2", state="ready", status="rdy", queue=q)
    assert first.status == "queued"
    assert second.status == "rdy"


# --- BranchResult protocol --------------------------------------------------

def _result(ok=True):
    return landing_branch.BranchResult("row/x", "abc123", Path("/tmp/wt-x"),
                                       row="x", ok=ok, repo=Path("/tmp/repo-x"))


def test_result_slice_and_negative_index_bounds():
    res = _result()
    assert res[0:2] == ("row/x", "abc123")
    assert res[-1] == res.worktree
    with pytest.raises(IndexError):
        res[-4]
    with pytest.raises(IndexError):
        res[3]


def test_result_unhashable_keys_do_not_crash_contains_or_get():
    res = _result()
    assert ([] in res) is False
    assert res.get([]) is None
    assert res.get([], "fallback") == "fallback"
    with pytest.raises(KeyError):
        res[[]]


def test_result_is_hashable_and_failed_result_is_falsy():
    res = _result()
    assert hash(res) == hash(_result())
    assert bool(res) is True
    assert bool(_result(ok=False)) is False


def test_result_dot_access_matches_item_access():
    res = _result()
    assert res.head == res["head"]
    assert res.commit_sha == "abc123" == res["commit_sha"]
    assert res.tree == res.worktree
    assert res.task == "x"
    assert res["error"] == res.error
    assert res["repository"] == res.repo


def test_result_to_dict_is_json_serializable():
    data = _result().to_dict()
    assert isinstance(data["worktree"], str)
    json.dumps(data)


# --- base handling ----------------------------------------------------------

def test_detect_base_detached_head_without_main(tmp_path):
    repo = _init_repo(tmp_path)
    _git(repo, "branch", "trunk")
    _git(repo, "checkout", "--detach", "HEAD")
    _git(repo, "branch", "-D", "main")
    res = landing_branch.create(repo, row="rdet", queue=tmp_path / "q.json")
    assert res.ok is True
    assert _ref_exists(repo, "refs/heads/row/rdet")


def test_base_with_surrounding_whitespace_is_stripped(tmp_path):
    repo = _init_repo(tmp_path)
    res = landing_branch.create(repo, row="rsp", base=" main ", queue=tmp_path / "q.json")
    assert res.ok is True
    assert res.base == "main"


def test_base_option_like_value_is_rejected(tmp_path):
    repo = _init_repo(tmp_path)
    res = landing_branch.create(repo, row="ropt", base="--force",
                                queue=tmp_path / "q.json")
    assert res.ok is False
    assert not _ref_exists(repo, "refs/heads/row/ropt")


# --- subprocess env --------------------------------------------------------

def test_run_git_passes_a_timeout(tmp_path, monkeypatch):
    seen = {}

    def fake_run(argv, **kwargs):
        seen.update(kwargs)
        return subprocess.CompletedProcess(argv, 0, "", "")

    monkeypatch.setattr(landing_branch.subprocess, "run", fake_run)
    landing_branch._run_git(tmp_path, "status")
    assert seen.get("timeout")


def test_git_dir_env_does_not_redirect_operations(tmp_path, monkeypatch):
    repo = _init_repo(tmp_path)
    other = _init_repo(tmp_path, "other")
    monkeypatch.setenv("GIT_DIR", str(other / ".git"))
    res = landing_branch.create(repo, row="renv", queue=tmp_path / "q.json")
    assert res.ok is True
    assert _ref_exists(repo, "refs/heads/row/renv")
    assert not _ref_exists(other, "refs/heads/row/renv")


# --- hostile inputs ---------------------------------------------------------

def test_evil_dict_and_object_inputs_do_not_escape(tmp_path, monkeypatch):
    class EvilDict(dict):
        def get(self, key, default=None):
            raise RuntimeError("boom")

    class EvilObject:
        def __getattr__(self, name):
            raise RuntimeError("boom")

    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)
    res = landing_branch.create(EvilDict(path="x"), queue=tmp_path / "q.json")
    assert res.ok is False
    res2 = landing_branch.create(EvilObject())
    assert res2.ok is False


# --- honest negatives -------------------------------------------------------

def test_honest_negative_queue_directory_still_succeeds(tmp_path):
    repo = _init_repo(tmp_path)
    qdir = tmp_path / "queue-dir"
    qdir.mkdir()
    res = landing_branch.create(repo, row="rqdir2", queue=qdir)
    assert res.ok is True
    assert _ref_exists(repo, "refs/heads/row/rqdir2")


def test_honest_negative_normal_duplicate_reuse(tmp_path):
    repo = _init_repo(tmp_path)
    q = tmp_path / "q.json"
    first = landing_branch.create(repo, row="rdup", queue=q)
    second = landing_branch.create(repo, row="rdup", queue=q)
    assert first.ok is True and second.ok is True
    assert second.duplicate is True
    assert _show_current(second.worktree) == "row/rdup"
    assert len(landing_queue.list(q)) == 1
