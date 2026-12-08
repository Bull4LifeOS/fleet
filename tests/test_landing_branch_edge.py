"""Edge cases for superleader.landing_branch under messy real input.

The kit is handed to new users who feed it empty boards, missing
repositories, unicode titles, Windows-style paths and failing tools.
These tests pin the behaviour for such input: a bad call returns a
failed BranchResult instead of raising, and a usable call whose input
merely looks odd (unicode, separators, an over-long title) still
creates its branch and worktree. No test touches the network; the git
subprocess and the landing queue are the only external calls, and both
are faked where a failure must be injected.
"""

import os
import subprocess
from pathlib import Path

from superleader import landing_branch, landing_queue


def _git_env():
    """Environment for the throwaway repositories created below."""
    return dict(
        os.environ,
        GIT_AUTHOR_NAME="tester",
        GIT_AUTHOR_EMAIL="tester",
        GIT_COMMITTER_NAME="tester",
        GIT_COMMITTER_EMAIL="tester",
    )


def _run_git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True, text=True, env=_git_env(),
    )


def _init_repo(tmp_path, name="repo"):
    repo = tmp_path / name
    repo.mkdir(parents=True)
    env = _git_env()
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo,
                   check=True, capture_output=True, env=env)
    (repo / "README.md").write_text("base\n")
    subprocess.run(["git", "add", "README.md"], cwd=repo,
                   check=True, capture_output=True, env=env)
    subprocess.run(["git", "commit", "-q", "-m", "base"], cwd=repo,
                   check=True, capture_output=True, env=env)
    return repo


def _boom_subprocess(*args, **kwargs):
    raise PermissionError("subprocess unavailable")


def _boom_timeout(*args, **kwargs):
    raise subprocess.TimeoutExpired(cmd="git", timeout=1)


def _boom_queue(*args, **kwargs):
    raise RuntimeError("queue unavailable")


def _boom_queue_method(self, *args, **kwargs):
    raise RuntimeError("queue unavailable")


def test_missing_repository_is_graceful(tmp_path):
    """Missing input: a repository that does not exist is a failed
    result with an ENOENT error, not an exception."""
    result = landing_branch.create(
        tmp_path / "does-not-exist", row="r1", queue=tmp_path / "q.json")
    assert result.ok is False
    assert result.error == "ENOENT"
    assert result.sha == ""
    assert result.branch == "row/r1"


def test_no_arguments_in_empty_directory_is_graceful(tmp_path, monkeypatch):
    """Empty input: no arguments at all, in a directory that is not a
    repository, fails cleanly instead of raising (and creates nothing
    outside that directory)."""
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)
    result = landing_branch.create()
    assert result.branch == "row/row"
    assert result.ok is False
    none_result = landing_branch.create(None, None, None)
    assert none_result.branch == "row/row"
    assert none_result.ok is False


def test_blank_and_none_row_fall_back_to_default_branch(tmp_path):
    """Boundary values: an empty row and a None row both use the
    default branch, and a one-character row works unchanged."""
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    blank = landing_branch.create(repo, row="", queue=qpath)
    assert blank.ok is True
    assert blank.row == "row"
    assert blank.branch == "row/row"
    none_row = landing_branch.create(repo, row=None, queue=qpath)
    assert none_row.ok is True
    assert none_row.branch == "row/row"
    single = landing_branch.create(repo, row="x", queue=qpath)
    assert single.ok is True
    assert single.branch == "row/x"


def test_wrong_type_paths_do_not_crash(tmp_path, monkeypatch):
    """Bug found: a non-path repo or worktree (int, list, mapping)
    raised TypeError from Path() and escaped create(). Such values now
    fall back to the current directory and the computed default
    worktree instead."""
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)
    qpath = tmp_path / "q.json"
    for bad_repo in (123, ["nope"], {"nope": 1}):
        result = landing_branch.create(repo=bad_repo, row="rwrong", queue=qpath)
        assert result.ok is False
        assert result.branch == "row/rwrong"
    repo = _init_repo(tmp_path)
    for bad_worktree in (123, ["nope"]):
        result = landing_branch.create(
            repo, row="rwt", worktree=bad_worktree, queue=qpath)
        assert result.ok is True
        fallback = Path(result.worktree)
        assert fallback.exists()
        assert (fallback / ".git").exists()


def test_bytes_paths_and_row_are_decoded(tmp_path):
    """Bug found: bytes paths crashed Path() with TypeError, and a
    bytes row produced a branch literally naming the repr of the
    bytes. Bytes are now decoded for the repo, worktree, queue and
    row alike."""
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    wtpath = tmp_path / "wt-bytes"
    result = landing_branch.create(
        os.fsencode(repo), row=b"rbytes",
        worktree=os.fsencode(wtpath), queue=os.fsencode(qpath))
    assert result.ok is True
    assert result.row == "rbytes"
    assert result.branch == "row/rbytes"
    assert Path(result.worktree) == wtpath
    items = landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["branch"] == "row/rbytes"


def test_self_referential_mapping_input_does_not_crash(tmp_path, monkeypatch):
    """Bug found: a mapping that contains itself sent path coercion
    into infinite recursion (RecursionError). It is now treated as an
    unusable path and falls back to the current directory."""
    cycle = {}
    cycle["path"] = cycle
    brancher = landing_branch.Brancher(repo=cycle)
    assert str(brancher.repo) == "."
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)
    result = landing_branch.create(cycle, queue=tmp_path / "q.json")
    assert result.ok is False
    assert result.branch == "row/row"


def test_null_and_control_characters_in_branch_are_sanitized(tmp_path):
    """Bug found: a null byte in a branch name raised ValueError from
    the subprocess call and escaped create(). Control characters are
    now replaced, so the branch is created normally."""
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    result = landing_branch.create(repo, branch="bad\x00branch", queue=qpath)
    assert result.ok is True
    assert result.branch == "bad-branch"
    assert "\x00" not in result.branch
    assert Path(result.worktree).exists()
    assert _run_git(repo, "rev-parse", "--verify", result.branch).returncode == 0
    other = landing_branch.create(repo, branch="bad\x01name\n", queue=qpath)
    assert other.ok is True
    assert other.branch == "bad-name"


def test_git_ref_oddities_in_branch_names_are_sanitized(tmp_path):
    """Bug found: doubled dots and a trailing folded suffix are
    illegal in a git ref, so rows or branches containing them always
    failed to land. They are now flattened to a legal name."""
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    dotted = landing_branch.create(repo, row="a..b", queue=qpath)
    assert dotted.ok is True
    assert dotted.branch == "row/a-b"
    folded = landing_branch.create(repo, branch="feature.lock", queue=qpath)
    assert folded.ok is True
    assert folded.branch == "feature"
    assert Path(folded.worktree).exists()


def test_very_long_row_and_branch_are_truncated(tmp_path):
    """Bug found: a 5000-character row produced a branch and
    worktree name longer than any filesystem allows one component to
    be, so creation always failed. Slugs are capped at 80 characters
    and branch names at 200."""
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    result = landing_branch.create(repo, row="x" * 5000, queue=qpath)
    assert result.ok is True
    assert len(result.branch) <= 120
    assert len(Path(result.worktree).name) <= 80
    assert Path(result.worktree).exists()
    long_branch = landing_branch.create(repo, branch="b" * 5000, queue=qpath)
    assert long_branch.ok is True
    assert len(long_branch.branch) <= 200
    assert Path(long_branch.worktree).exists()
    boundary = landing_branch.create(repo, row="y" * 80, queue=qpath)
    assert boundary.ok is True
    assert boundary.branch == "row/" + "y" * 80


def test_unicode_row_and_repository_path(tmp_path):
    """Unicode input: titles and directory names with accented
    letters and symbols keep working, and a title of pure symbols
    falls back to the default branch name."""
    repo = _init_repo(tmp_path, name="café repo")
    qpath = tmp_path / "q.json"
    result = landing_branch.create(repo, row="café-🎉 row", queue=qpath)
    assert result.ok is True
    assert result.branch.startswith("row/café")
    assert Path(result.worktree).exists()
    symbols = landing_branch.create(repo, row="🎉🎉", queue=qpath)
    assert symbols.ok is True
    assert symbols.branch == "row/row"


def test_windows_style_paths(tmp_path):
    """Windows-style paths: a drive path that does not exist here is
    a clean ENOENT failure, and backslashes in a row or branch are
    treated as separators instead of breaking the ref."""
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    missing = landing_branch.create("C:\\missing\\repo", row="rwin", queue=qpath)
    assert missing.ok is False
    assert missing.error == "ENOENT"
    by_row = landing_branch.create(repo, row="a\\b/c", queue=qpath)
    assert by_row.ok is True
    assert by_row.branch == "row/a-b-c"
    by_branch = landing_branch.create(repo, branch="feat\\win", queue=qpath)
    assert by_branch.ok is True
    assert by_branch.branch == "feat-win"


def test_subprocess_permission_error_is_graceful(tmp_path, monkeypatch):
    """Bug found: a PermissionError from the git subprocess (for
    example a tool that cannot be executed) escaped create(). It is
    now reported as a failed result. The subprocess is faked; no real
    tool runs while the patch is active."""
    repo = _init_repo(tmp_path)
    monkeypatch.setattr(landing_branch.subprocess, "run", _boom_subprocess)
    result = landing_branch.create(repo, row="rperm", queue=tmp_path / "q.json")
    assert result.ok is False
    assert result.sha == ""
    assert result.error


def test_subprocess_timeout_is_graceful(tmp_path, monkeypatch):
    """Bug found: a timed-out git subprocess raised TimeoutExpired
    out of create(). It is now reported as a failed result."""
    repo = _init_repo(tmp_path)
    monkeypatch.setattr(landing_branch.subprocess, "run", _boom_timeout)
    result = landing_branch.create(repo, row="rtime", queue=tmp_path / "q.json")
    assert result.ok is False
    assert result.sha == ""
    assert result.error


def test_queue_failure_does_not_fail_branch_creation(tmp_path, monkeypatch):
    """Injected queue failure: when recording the landing queue
    record raises, the branch and worktree are still created and the
    result stays successful."""
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    monkeypatch.setattr(landing_queue, "enqueue", _boom_queue)
    monkeypatch.setattr(landing_queue.LandingQueue, "enqueue", _boom_queue_method)
    result = landing_branch.create(repo, row="rqfail", queue=qpath)
    assert result.ok is True
    assert result.branch == "row/rqfail"
    assert Path(result.worktree).exists()
    assert _run_git(repo, "rev-parse", "--verify", result.branch).returncode == 0


def test_queue_path_is_a_directory_is_graceful(tmp_path):
    """I/O failure on the queue file itself: pointing the queue at a
    directory cannot be recorded, but branch creation still succeeds."""
    repo = _init_repo(tmp_path)
    qdir = tmp_path / "queue-dir"
    qdir.mkdir()
    result = landing_branch.create(repo, row="rqdir", queue=qdir)
    assert result.ok is True
    assert Path(result.worktree).exists()


def test_blank_path_strings_fall_back_to_defaults(tmp_path):
    """Bug found: a blank worktree or queue string coerced to the
    current directory, so the repository itself was treated as the
    worktree. Blank paths now use the computed defaults."""
    repo = _init_repo(tmp_path)
    result = landing_branch.create(repo, row="rempty", worktree="", queue="")
    assert result.ok is True
    worktree = Path(result.worktree)
    assert str(worktree) != "."
    assert worktree.exists()
    assert (worktree / ".git").exists()
    assert str(result.queue).endswith("landing_queue.json")
    items = landing_queue.list(Path(result.queue))
    assert len(items) == 1
    assert items[0]["row"] == "rempty"


def test_worktree_parent_is_a_regular_file_is_graceful(tmp_path):
    """I/O failure on the worktree path: a regular file where the
    parent directory should be makes creation fail cleanly with a
    failed result instead of an exception."""
    repo = _init_repo(tmp_path)
    blocker = tmp_path / "blocker"
    blocker.write_text("not a directory\n")
    result = landing_branch.create(
        repo, row="rparent", worktree=blocker / "wt", queue=tmp_path / "q.json")
    assert result.ok is False
    assert result.error == "git worktree add failed"


def test_branch_result_accepts_messy_values():
    """Bug found: BranchResult raised TypeError for an int, bytes or
    mapping worktree. Messy values are kept as given (bytes are
    decoded to a path) instead of crashing result construction."""
    plain = landing_branch.BranchResult("b", "sha", 123)
    assert plain.branch == "b"
    assert plain.worktree == 123
    as_bytes = landing_branch.BranchResult(
        "b", "sha", os.fsencode(os.path.join("tmp", "wt")))
    assert str(as_bytes.worktree) == str(Path("tmp", "wt"))
    mapping = landing_branch.BranchResult("b", "sha", {"bad": 1})
    assert mapping.worktree == {"bad": 1}
    empty = landing_branch.BranchResult(
        None, None, None,
        repo=os.fsencode(os.path.join("tmp", "r")), queue=123)
    assert empty.worktree is None
    assert str(empty.repo) == str(Path("tmp", "r"))
    assert empty.queue == 123
    assert empty.to_dict()["branch"] is None
    assert empty.to_dict()["repo"] == str(Path("tmp", "r"))


def test_brancher_with_messy_input(tmp_path, monkeypatch):
    """Bug found: constructing a Brancher with a non-path repository
    or a bytes row stored values that crashed the later create()
    call. The stored fields are normalised up front."""
    brancher = landing_branch.Brancher(repo=123, row=b"rb")
    assert str(brancher.repo) == "."
    assert brancher.row == "rb"
    assert brancher.branch == "row/rb"
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)
    default = landing_branch.Brancher()
    assert str(default.repo) == "."
    assert default.branch == "row/row"
    result = default.create()
    assert result.ok is False
    assert result.branch == "row/row"
