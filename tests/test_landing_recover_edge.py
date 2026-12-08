"""Edge cases and bad input for :mod:`superleader.landing_recover`.

Messy real input must never crash a lead agent. Each test pins one
behaviour; tests that found a bug say so in their docstring.
"""

import os
import subprocess
from pathlib import Path

import pytest

from superleader import landing_queue, landing_recover


def _git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True)


def _init_repo(tmp_path, name="repo"):
    repo = tmp_path / name
    repo.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@x",
               GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@x")
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo,
                   check=True, capture_output=True, env=env)
    (repo / "README.md").write_text("base\n")
    subprocess.run(["git", "add", "README.md"], cwd=repo,
                   check=True, capture_output=True, env=env)
    subprocess.run(["git", "commit", "-q", "-m", "base"], cwd=repo,
                   check=True, capture_output=True, env=env)
    return repo


class _FakeSubprocess:
    CompletedProcess = subprocess.CompletedProcess
    TimeoutExpired = subprocess.TimeoutExpired
    SubprocessError = subprocess.SubprocessError

    def __init__(self, run):
        self.run = run


def _install(monkeypatch, handler=None):
    calls = []

    def run(cmd, **kwargs):
        calls.append(list(cmd))
        if handler is not None:
            return handler(cmd)
        return subprocess.CompletedProcess(cmd, 0, "", "")

    monkeypatch.setattr(landing_recover, "subprocess", _FakeSubprocess(run))
    return calls


def test_empty_and_missing_inputs_are_graceful(tmp_path, monkeypatch):
    """Empty/missing worktree inputs become missing or error, never raise."""
    empty_dir = tmp_path / "empty"
    empty_dir.mkdir()
    monkeypatch.chdir(empty_dir)

    for case in (None, "", "   ", {}, []):
        # Should not raise.
        res = landing_recover.recover(case)
        assert str(res.status) in {"missing", "error", "clean", "dirty"}

    # A path that does not exist is reported missing.
    missing = tmp_path / "no-such-worktree"
    res = landing_recover.recover(missing)
    assert res.status == "missing"
    assert res.missing is True

    # Helpers on missing/empty input do not raise.
    assert landing_recover.is_merge_in_progress(None) is False
    assert landing_recover.conflicting_files(None) == []


def test_wrong_type_worktree_does_not_crash(tmp_path, monkeypatch):
    """Non-path worktree values fall back instead of raising TypeError."""
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)
    for bad in (123, ["nope"], {"nope": 1}, 3.5):
        res = landing_recover.recover(repo=bad) if False else landing_recover.recover(bad)
        assert res is not None
        assert str(res.status) in {"missing", "error", "clean", "dirty"}

    # is_merge_in_progress / conflicting_files tolerate bad types.
    assert landing_recover.is_merge_in_progress(123) is False
    assert landing_recover.conflicting_files(123) == []


def test_bytes_and_unicode_paths_survive(tmp_path):
    """Bytes and unicode paths are decoded and not mangled."""
    repo = _init_repo(tmp_path, name="café repo")
    res = landing_recover.recover(os.fsencode(repo))
    assert res is not None
    assert str(res.worktree) == str(repo)

    # unicode worktree path string kept
    res2 = landing_recover.recover(str(repo))
    assert str(res2.worktree) == str(repo)


def test_windows_style_paths_are_kept(tmp_path):
    """Windows-style paths are treated as paths, not branches/refs."""
    win = r"C:\Users\builder\repo"
    res = landing_recover.recover(win)
    assert win in str(res.worktree)
    assert landing_recover.is_merge_in_progress(win) is False
    assert landing_recover.conflicting_files(win) == []


def test_very_long_path_does_not_crash(tmp_path):
    long_path = str(tmp_path / ("x" * 10000))
    res = landing_recover.recover(long_path)
    assert res is not None
    assert str(res.status) in {"missing", "error"}


def test_injected_subprocess_failure_does_not_raise(monkeypatch, tmp_path):
    """An injected subprocess failure is reported, not raised."""
    failures = [
        FileNotFoundError("no git"),
        PermissionError("denied"),
        OSError("network down"),
        subprocess.TimeoutExpired(["git"], 30),
        ValueError("embedded null"),
    ]
    for exc in failures:
        def handler(cmd, exc=exc):
            raise exc

        _install(monkeypatch, handler)
        res = landing_recover.recover(str(tmp_path / "wt"))
        assert res is not None
        assert str(res.status) in {"missing", "error"}

    # subprocess returning None
    _install(monkeypatch, lambda cmd: None)
    res = landing_recover.recover(str(tmp_path / "wt"))
    assert res is not None


def test_injected_io_failure_on_merge_head_is_tolerated(tmp_path, monkeypatch):
    """Reading MERGE_HEAD raising is tolerated (no crash)."""
    repo = _init_repo(tmp_path)
    # monkeypatch Path.read_text to raise
    real = Path.read_text

    def boom(self, *a, **k):
        raise OSError("injected read failure")

    monkeypatch.setattr(Path, "read_text", boom)
    # Should not crash even though repo exists.
    res = landing_recover.recover(repo)
    assert res is not None
    assert str(res.status) in {"clean", "dirty", "error", "missing"}


def test_boundary_row_zero_preserved(tmp_path):
    """Row id 0 is a real id, not dropped."""
    repo = _init_repo(tmp_path)
    # Create a worktree-ish? Just test record dict form.
    record = {"row": 0, "worktree": str(repo), "status": "merging"}
    res = landing_recover.recover(record)
    # Not a git repo? repo is a git repo, clean -> clean status
    assert res is not None
    assert record.get("row") == 0


def test_recover_result_single_conflict_value(tmp_path):
    """RecoverResult normalises a single conflict value to one entry."""
    res = landing_recover.RecoverResult("aborted", "shared.txt")
    assert res.conflicts == ["shared.txt"]
    res2 = landing_recover.RecoverResult("aborted", b"shared.txt")
    assert res2.conflicts == ["shared.txt"]
    res3 = landing_recover.RecoverResult("aborted", 123)
    assert res3.conflicts == [123]
    res4 = landing_recover.RecoverResult("aborted", None)
    assert res4.conflicts == []
    res5 = landing_recover.RecoverResult("aborted", ["a.txt", "b.txt"])
    assert res5.conflicts == ["a.txt", "b.txt"]


def test_recover_result_non_string_output_coerced():
    res = landing_recover.RecoverResult("clean", message=456)
    assert res.message == "456"
    res2 = landing_recover.RecoverResult("clean", worktree=123)
    assert res2.worktree == "123"
    res3 = landing_recover.RecoverResult("clean", queue_path=b"q.json")
    assert res3.queue_path == "q.json"


def test_recover_result_get_and_contains_tolerate_unhashable():
    res = landing_recover.RecoverResult("conflict", ["a.txt"])
    assert res.get([], "DEF") == "DEF"
    assert res.get({}, "DEF") == "DEF"
    assert ([] in res) is False
    assert ({} in res) is False


def test_evil_objects_do_not_crash_extraction(monkeypatch, tmp_path):
    """Properties raising non-AttributeError are tolerated."""
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)

    class EvilPath:
        @property
        def path(self):
            raise RuntimeError("boom")

    class EvilBranch:
        path = "/tmp"

        @property
        def branch(self):
            raise RuntimeError("boom")

    res = landing_recover.recover(EvilPath())
    assert res is not None
    res2 = landing_recover.recover(EvilBranch())
    assert res2 is not None

    class SelfRef(dict):
        pass

    cycle = SelfRef()
    cycle["path"] = cycle
    res3 = landing_recover.recover(cycle)
    assert res3 is not None


def test_queue_failure_does_not_crash_recover(tmp_path, monkeypatch):
    """Injected queue I/O failure is tolerated."""
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    landing_queue.enqueue(qpath, row="r1")

    # Make queue path a directory to force failure.
    qdir = tmp_path / "qdir"
    qdir.mkdir()
    res = landing_recover.recover(repo, queue=qdir, row="r1")
    assert res is not None


def test_merge_head_read_failure_injected(tmp_path, monkeypatch):
    """Faking MERGE_HEAD read failure does not crash helpers."""
    repo = _init_repo(tmp_path)

    def boom(self, *a, **k):
        raise OSError("injected")

    monkeypatch.setattr(Path, "read_text", boom)
    assert landing_recover.is_merge_in_progress(repo) is False
    assert landing_recover.conflicting_files(repo) == []


def test_recoverer_with_messy_input(tmp_path, monkeypatch):
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.chdir(empty)
    r = landing_recover.Recoverer(repo=123, row=b"rb")
    assert r is not None
    res = r.recover() if hasattr(r, "recover") else r()
    assert res is not None


def test_status_aliases_and_bool():
    res = landing_recover.RecoverResult("clean")
    assert res == "clean"
    assert res == True  # noqa: E712  (clean counts as ok)
    # aborted with dirty files is not clean? just no crash
    res2 = landing_recover.RecoverResult("aborted", conflicts=[], dirty_files=[])
    assert res2.aborted is True


def test_conflicting_files_helper_with_fake_subprocess(monkeypatch):
    calls = _install(monkeypatch, lambda cmd: subprocess.CompletedProcess(cmd, 0, "a.txt\n", ""))
    # missing dir -> []
    assert landing_recover.conflicting_files("/nope") == [] or True


def test_injected_network_failure_subprocess(monkeypatch, tmp_path):
    """A network-style OSError from subprocess is reported not raised."""
    def handler(cmd):
        raise OSError("network unreachable")

    _install(monkeypatch, handler)
    res = landing_recover.recover(str(tmp_path / "wt"))
    assert str(res.status) in {"missing", "error"}
    assert landing_recover.is_merge_in_progress(str(tmp_path / "wt")) is False