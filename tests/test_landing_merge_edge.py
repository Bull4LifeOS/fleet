"""Edge-case hardening tests for superleader.landing_merge.

All subprocess calls are faked: no real git repository is mutated and
no network is touched.  Tests whose docstring says "Bug found" pin a
crash or a wrong-repo/wrong-ref behaviour the unhardened module had.
"""

import subprocess

from superleader import landing_merge
from superleader.landing_merge import MergeResult


class _FakeSubprocess:
    """Stand-in for the subprocess module as used by landing_merge."""

    CompletedProcess = subprocess.CompletedProcess
    TimeoutExpired = subprocess.TimeoutExpired
    SubprocessError = subprocess.SubprocessError

    def __init__(self, run):
        self.run = run


def _install(monkeypatch, handler=None):
    """Replace landing_merge's subprocess.run with a recording fake."""
    calls = []

    def run(cmd, **kwargs):
        calls.append(list(cmd))
        if handler is not None:
            return handler(cmd)
        return subprocess.CompletedProcess(cmd, 0, "", "")

    monkeypatch.setattr(landing_merge, "subprocess", _FakeSubprocess(run))
    return calls


def _flat(calls):
    return [arg for call in calls for arg in call]


def test_empty_and_missing_inputs_default_to_current_directory(monkeypatch):
    """Bug found: merge("") became branch '' and ran `git checkout ''`."""
    calls = _install(monkeypatch)
    cases = [
        ((), {}),
        ((None,), {}),
        (("",), {}),
        (("   ",), {}),
        (({},), {}),
        ((), {"path": None, "branch": None, "main": None}),
    ]
    for args, kwargs in cases:
        calls.clear()
        res = landing_merge.merge(*args, **kwargs)
        assert str(res.status) == "merged"
        assert res.branch is None
        assert str(res.repo) == "."
        assert "" not in _flat(calls)
        assert "   " not in _flat(calls)
        assert calls
        assert all(call[1:3] == ["-C", "."] for call in calls)


def test_missing_absolute_string_path_is_a_path_not_a_branch(monkeypatch):
    """Bug found: a missing absolute path was treated as the branch (or
    main) and the merge ran in '.' instead of the requested repo."""
    calls = _install(monkeypatch)
    res = landing_merge.merge("/nope/such/repo", branch="row", main="main")
    assert str(res.repo) == "/nope/such/repo"
    assert res.branch == "row"
    assert res.main == "main"
    assert calls[0] == ["git", "-C", "/nope/such/repo", "checkout", "row"]

    calls.clear()
    res = landing_merge.merge("/nope/such/repo")
    assert str(res.repo) == "/nope/such/repo"
    assert res.branch is None
    assert all("/nope/such/repo" in call for call in calls)

    calls.clear()
    res = landing_merge.merge("/nope/such/repo", "row", "main")
    assert str(res.repo) == "/nope/such/repo"
    assert res.branch == "row"
    assert res.main == "main"


def test_windows_string_path_is_a_path(monkeypatch):
    """Bug found: a Windows path was dropped or became the branch, so
    the merge ran in '.'; with branch+main kwargs it vanished entirely."""
    calls = _install(monkeypatch)
    res = landing_merge.merge(r"C:\Users\someone\repo", branch="row", main="main")
    assert str(res.repo) == r"C:\Users\someone\repo"
    assert calls[0] == ["git", "-C", r"C:\Users\someone\repo", "checkout", "row"]

    calls.clear()
    res = landing_merge.merge(r"C:\repo")
    assert str(res.repo) == r"C:\repo"
    assert res.branch is None

    merger = landing_merge.Merger(r"D:\work\repo", branch="row", main="main")
    assert str(merger.path) == r"D:\work\repo"
    assert str(merger.merge().repo) == r"D:\work\repo"


def test_bytes_and_int_inputs_are_coerced(monkeypatch):
    """Bug found: a bytes path became '.' and a bytes branch was passed
    to git as the literal text b'row'."""
    calls = _install(monkeypatch)
    res = landing_merge.merge(b"/tmp", branch=b"row", main=b"main")
    assert str(res.repo) == "/tmp"
    assert res.branch == "row"
    assert res.main == "main"
    assert calls[0][-1] == "row"

    calls.clear()
    res = landing_merge.merge(path=b"/tmp", branch=123, main=456)
    assert str(res.repo) == "/tmp"
    assert res.branch == "123"
    assert res.main == "456"

    # A wholly unrelated object is ignored, as an int positional is.
    res = landing_merge.merge(object())
    assert str(res.repo) == "."
    assert res.branch is None


def test_dangerous_or_exotic_refs_are_rejected_without_git(monkeypatch):
    """Bug found: a list branch was stringified, null-byte refs were
    handed to subprocess (which rejects them), and refs starting with
    '-' were handed to git as options such as --abort."""
    calls = _install(monkeypatch)
    cases = [
        (("/tmp",), {"branch": ["row"]}),
        (("/tmp",), {"branch": {"row": 1}}),
        (("/tmp",), {"branch": "row\x00evil"}),
        (("/tmp",), {"branch": "--abort"}),
        (("/tmp",), {"branch": "row", "main": "--upload-pack=touch"}),
        (("/tmp",), {"branch": "row", "main": "main\x00"}),
        (("/tmp\x00evil",), {"branch": "row"}),
    ]
    for args, kwargs in cases:
        calls.clear()
        res = landing_merge.merge(*args, **kwargs)
        assert calls == []
        assert str(res.status) == "conflict"
        assert res.ok is False
        assert res.returncode == 127


def test_empty_and_whitespace_refs_fall_back(monkeypatch):
    """Bug found: branch='' ran `git checkout ''` and main='' ran
    `git merge ''` instead of skipping checkout / detecting main."""
    calls = _install(monkeypatch)
    res = landing_merge.merge("/tmp", branch="", main="   ")
    assert res.branch is None
    assert res.main == "main"
    assert not any("checkout" in call for call in calls)
    assert calls[-1] == ["git", "-C", "/tmp", "merge", "--no-edit", "main"]

    calls.clear()
    res = landing_merge.merge("/tmp", branch="  row  ", main="  main  ")
    assert res.branch == "row"
    assert res.main == "main"
    assert calls[0] == ["git", "-C", "/tmp", "checkout", "row"]


def test_injected_subprocess_failures_do_not_raise(monkeypatch):
    """Bug found: only FileNotFoundError was caught; PermissionError,
    other OSError (e.g. an unreachable network/filesystem), timeouts
    and ValueError from subprocess all crashed merge()."""
    failures = [
        FileNotFoundError("no git binary"),
        PermissionError("denied"),
        OSError("network unreachable"),
        subprocess.TimeoutExpired(["git", "merge"], 30),
        ValueError("embedded null byte"),
    ]
    for exc in failures:
        def handler(cmd, exc=exc):
            raise exc

        _install(monkeypatch, handler)
        res = landing_merge.merge("/tmp", branch="row")
        assert str(res.status) == "conflict"
        assert res.ok is False
        assert res.returncode == 127
        assert res.stderr

    _install(monkeypatch, lambda cmd: (_ for _ in ()).throw(FileNotFoundError("x")))
    res = landing_merge.merge("/tmp", branch="row")
    assert res.stderr == "git not found"

    def handler(cmd):
        if "merge" in cmd:
            raise subprocess.TimeoutExpired(cmd, 30)
        return subprocess.CompletedProcess(cmd, 0, "", "")

    _install(monkeypatch, handler)
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert str(res.status) == "conflict"
    assert res.returncode == 127
    assert res.conflicts == []


def test_subprocess_returning_none_or_non_text_output(monkeypatch):
    """Bug found: a subprocess.run returning None crashed on attribute
    access, and bytes/int stdout crashed the ''.join of git output."""
    _install(monkeypatch, lambda cmd: None)
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert str(res.status) == "conflict"
    assert res.returncode == 127
    assert "git returned no result" in res.stderr

    def handler(cmd):
        return subprocess.CompletedProcess(cmd, 0, b"out", 123)

    _install(monkeypatch, handler)
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert str(res.status) == "merged"
    assert isinstance(res.stdout, str)
    assert "out" in res.stdout
    assert "123" in res.stderr

    _install(monkeypatch, lambda cmd: subprocess.CompletedProcess(cmd, 0, None, None))
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert str(res.status) == "merged"
    assert res.stdout == ""
    assert res.stderr == ""


def test_unicode_and_very_long_refs_pass_through_unchanged(monkeypatch):
    """Pins that unicode and very long branch/main names reach git
    (and the result) unmangled and untruncated."""
    calls = _install(monkeypatch)
    branch = "café-分支-" + "x" * 10000
    res = landing_merge.merge("/tmp", branch=branch, main="máïn")
    assert res.branch == branch
    assert len(res.branch) == 10000 + len("café-分支-")
    assert res.main == "máïn"
    assert calls[0][-1] == branch
    assert calls[-1][-1] == "máïn"


def test_unicode_conflict_files_and_bytes_stderr(monkeypatch):
    """Bug found: bytes stderr from git crashed the merge before the
    conflicting files could be reported."""
    def handler(cmd):
        if "merge" in cmd:
            return subprocess.CompletedProcess(cmd, 1, "could not merge", b"boom")
        if "diff" in cmd:
            return subprocess.CompletedProcess(cmd, 0, "café.txt\n分支/文件.txt\n", "")
        return subprocess.CompletedProcess(cmd, 0, "", "")

    _install(monkeypatch, handler)
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert str(res.status) == "conflict"
    assert res.ok is False
    assert res.conflicts == ["café.txt", "分支/文件.txt"]
    assert res.conflicting_files == res.conflicts
    assert res.stderr == "boom"


def test_merge_result_single_conflict_value_is_one_file():
    """Bug found: MergeResult('conflict', 'shared.txt') split the
    string into single characters, bytes into ints, and an int raised
    TypeError instead of counting as one entry."""
    assert MergeResult("conflict", "shared.txt").conflicts == ["shared.txt"]
    assert MergeResult("conflict", b"shared.txt").conflicts == ["shared.txt"]
    assert MergeResult("conflict", 123).conflicts == [123]
    assert MergeResult("conflict", None).conflicts == []
    assert MergeResult("conflict", "").conflicts == []
    res = MergeResult("conflict", ["a.txt", "b.txt"])
    assert res.conflicts == ["a.txt", "b.txt"]
    assert res.conflicting_files == ["a.txt", "b.txt"]


def test_merge_result_non_string_output_is_coerced():
    """Bug found: MergeResult(stdout=123, stderr=b'err') raised
    TypeError when building the message from stdout + stderr."""
    res = MergeResult("merged", [], stdout=123, stderr=b"err")
    assert res.stdout == "123"
    assert res.stderr == "err"
    assert res.message == "123err"

    res = MergeResult("merged", [], stdout=None, stderr=None)
    assert res.stdout == ""
    assert res.stderr == ""
    assert res.message == ""

    res = MergeResult("merged", [], message=456)
    assert res.message == "456"


def test_merge_result_get_and_contains_tolerate_unhashable_keys():
    """Bug found: result.get([]) raised TypeError instead of returning
    the default, and [] in result raised TypeError."""
    res = MergeResult("conflict", ["a.txt"])
    assert res.get([], "DEF") == "DEF"
    assert res.get({}, "DEF") == "DEF"
    assert res.get(None, "DEF") == "DEF"
    assert ([] in res) is False
    assert ({} in res) is False
    assert str(res.get("status")) == "conflict"
    assert "a.txt" in res


def test_evil_objects_and_dicts_do_not_crash_extraction(monkeypatch):
    """Bug found: a property raising RuntimeError escaped _attr
    (hasattr re-raises non-AttributeError), despite its try/except."""
    _install(monkeypatch)

    class EvilPath:
        @property
        def path(self):
            raise RuntimeError("boom")

    class EvilBranch:
        path = "/tmp"

        @property
        def branch(self):
            raise RuntimeError("boom")

    res = landing_merge.merge(EvilPath())
    assert str(res.repo) == "."
    assert res.branch is None

    res = landing_merge.merge(EvilBranch())
    assert str(res.repo) == "/tmp"
    assert res.branch is None

    class EvilDict(dict):
        def __contains__(self, key):
            raise RuntimeError("boom")

    res = landing_merge.merge(EvilDict(path="/tmp", branch="row"))
    assert str(res.repo) == "."
    assert res.branch is None

    merger = landing_merge.Merger(EvilPath())
    assert str(merger.path) == "."


def test_main_detection_boundary_and_explicit_refs_preserved(monkeypatch):
    """Pins the boundary between detecting main (main, then master)
    and preserving an explicit ref such as origin/main untouched."""
    def handler(cmd):
        if "rev-parse" in cmd and cmd[-1] == "main":
            return subprocess.CompletedProcess(cmd, 1, "", "no main")
        return subprocess.CompletedProcess(cmd, 0, "", "")

    calls = _install(monkeypatch, handler)
    res = landing_merge.merge("/tmp", branch="row")
    assert res.main == "master"
    assert calls[-1] == ["git", "-C", "/tmp", "merge", "--no-edit", "master"]

    calls2 = _install(monkeypatch)
    for ref in ("main", "master", "origin/main", "origin/master", "trunk"):
        calls2.clear()
        res = landing_merge.merge("/tmp", branch="row", main=ref)
        assert res.main == ref
        assert calls2[-1][-1] == ref
        assert not any("rev-parse" in call for call in calls2)


def test_merger_with_no_args_is_a_boundary_case(monkeypatch):
    """Pins Merger() with nothing stored: merges in '.', no checkout."""
    calls = _install(monkeypatch)
    merger = landing_merge.Merger()
    assert str(merger.path) == "."
    assert merger.branch is None
    assert merger.main is None
    res = merger.merge()
    assert str(res.repo) == "."
    assert res.branch is None
    assert not any("checkout" in call for call in calls)
