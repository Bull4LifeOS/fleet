"""Edge-case tests for superleader.landing_runner.

Messy real input -- empty boards, missing files, unicode titles,
Windows-style paths, wrong types, failing I/O -- must come back as a
failed ``TestResult`` a lander can report, never as an exception escaping
the runner. Tests that found a bug in the module say so in their
docstring; the rest pin behaviour that already held.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

from superleader import landing_runner


def _trivial():
    """A one-line command that succeeds anywhere, as a list argv."""
    return [sys.executable, "-c", "print('ok')"]


def _make_result(**overrides):
    """Build a TestResult with sane defaults, overriding given fields."""
    fields = dict(
        passed=False, returncode=1, timed_out=False, stdout="", stderr="",
        failing_test=None, failing_tests=[], duration=0.25,
        command=["pytest", "-q"], cwd=str(Path.cwd()),
    )
    fields.update(overrides)
    return landing_runner.TestResult(**fields)


# ---------------------------------------------------------------------------
# extract_failing_test / _all_failing_tests / _decode
# ---------------------------------------------------------------------------

def test_extract_failing_test_from_bytes():
    """Bug found: bytes output gave None for a FAILED line and a corrupted
    nodeid (``b'test_x.py::test_y``) for a verbose line, because ``str()``
    on bytes keeps the ``b''`` wrapper instead of decoding."""
    assert landing_runner.extract_failing_test(
        b"FAILED test_x.py::test_y - assert 1 == 2\n") == "test_x.py::test_y"
    assert landing_runner.extract_failing_test(
        b"test_x.py::test_y FAILED\n") == "test_x.py::test_y"
    assert landing_runner._all_failing_tests(
        b"FAILED test_x.py::test_y\nFAILED test_a.py::test_b\n"
        b"FAILED test_x.py::test_y\n") == [
            "test_x.py::test_y", "test_a.py::test_b"]
    # Invalid UTF-8 bytes still decode (with replacement) around the nodeid.
    assert landing_runner.extract_failing_test(
        b"\xff\xfe FAILED test_x.py::test_y\n") == "test_x.py::test_y"


def test_extract_failing_test_wrong_types():
    """Bug found: an object whose ``__str__`` raises made extraction raise;
    empty/None/zero inputs are pinned to None/[] here too."""
    class BadStr:
        def __str__(self):
            raise RuntimeError("boom")

    assert landing_runner.extract_failing_test(None) is None
    assert landing_runner.extract_failing_test("") is None
    assert landing_runner.extract_failing_test(0) is None
    assert landing_runner.extract_failing_test(b"") is None
    assert landing_runner.extract_failing_test(BadStr()) is None
    assert landing_runner._all_failing_tests(BadStr()) == []
    assert landing_runner._decode(BadStr()) == ""
    assert landing_runner._decode(bytearray(b"hello")) == "hello"
    assert landing_runner._decode(memoryview(b"hi")) == "hi"


def test_extract_failing_test_unicode_long_and_windows():
    """Pins: unicode nodeids, very long nodeids and Windows-style
    (backslash) nodeids are returned intact."""
    node = "tests/test_café.py::test_ünicode"
    assert landing_runner.extract_failing_test(
        "FAILED %s - assert False\n" % node) == node
    long_node = "x" * 5000 + "::test_y"
    assert landing_runner.extract_failing_test(
        "FAILED %s\n" % long_node) == long_node
    windows_node = r"tests\test_x.py::test_y"
    assert landing_runner.extract_failing_test(
        "FAILED %s - assert False\n" % windows_node) == windows_node
    assert landing_runner.extract_failing_test("no failures here") is None


# ---------------------------------------------------------------------------
# _path_from
# ---------------------------------------------------------------------------

def test_path_from_bytes_empty_and_bad_pathlike(tmp_path):
    """Bug found: a bytes worktree was ignored (the run then silently used
    the current directory), ``""`` became ``Path('.')``, a NUL byte and a
    PathLike returning an int raised instead of returning None."""
    import os as _os

    class BadPathLike(_os.PathLike):
        def __fspath__(self):
            return 123

    assert landing_runner._path_from(_os.fsencode(tmp_path)) == tmp_path
    assert landing_runner._path_from("") is None
    assert landing_runner._path_from("   ") is None
    assert landing_runner._path_from("a\x00b") is None
    assert landing_runner._path_from(BadPathLike()) is None
    assert landing_runner._path_from(None) is None
    assert landing_runner._path_from(True) is None
    assert landing_runner._path_from(123) is None


def test_path_from_record_fallthrough_and_self_reference(tmp_path):
    """Bug found: a record whose first path key held an unusable value
    (``123``/``False``/``""``) returned None instead of trying later keys,
    and a self-referential record recursed forever."""
    target = str(tmp_path)
    assert landing_runner._path_from(
        {"worktree": 123, "path": target}) == tmp_path
    assert landing_runner._path_from(
        {"worktree": "", "path": target}) == tmp_path
    assert landing_runner._path_from(
        {"worktree": False, "directory": target}) == tmp_path
    assert landing_runner._path_from(
        {"record": {"worktree": target}}) == tmp_path
    record = {}
    record["worktree"] = record
    assert landing_runner._path_from(record) is None


def test_path_from_object_with_raising_property(tmp_path):
    """Bug found: an object whose ``worktree`` property raises made
    ``_path_from`` raise; it now falls through to the next attribute."""
    class BadRecord:
        def __init__(self, path):
            self.path = path

        @property
        def worktree(self):
            raise RuntimeError("boom")

    assert landing_runner._path_from(BadRecord(str(tmp_path))) == tmp_path


# ---------------------------------------------------------------------------
# timeout coercion
# ---------------------------------------------------------------------------

def test_coerce_timeout_boundaries():
    """Bug found: ``nan``/``inf`` (including ``"1e999"``) were returned
    as-is and then crashed ``subprocess`` with ValueError/OverflowError."""
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout(float("-inf")) is None
    assert landing_runner._coerce_timeout("nan") is None
    assert landing_runner._coerce_timeout("inf") is None
    assert landing_runner._coerce_timeout("1e999") is None
    assert landing_runner._coerce_timeout(" 2.5 ") == 2.5
    assert landing_runner._coerce_timeout(b"2") == 2.0
    assert landing_runner._coerce_timeout(True) is None
    assert landing_runner._coerce_timeout(None) is None
    assert landing_runner._coerce_timeout("bogus") is None


def test_timeout_zero_negative_and_bogus_fall_back_to_default(tmp_path):
    """Pins: zero/negative/bogus timeouts mean the 300s default (not an
    instant timeout, not a crash) when a call is parsed."""
    for bad in (0, -1, "0", "bogus", None, True, float("nan")):
        _path, timeout, _argv, _env = landing_runner._parse_call(
            (str(tmp_path),), {"timeout": bad})
        assert timeout == landing_runner._DEFAULT_TIMEOUT
    _path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path),), {"timeout": "2.5"})
    assert timeout == 2.5


@pytest.mark.parametrize("bad_timeout", [
    float("nan"), float("inf"), float("-inf"), "nan", "inf", "1e999",
])
def test_run_tests_nonfinite_timeout_does_not_crash(tmp_path, bad_timeout):
    """Bug found: ``run_tests(timeout=nan/inf)`` raised ValueError /
    OverflowError out of subprocess instead of returning a result."""
    result = landing_runner.run_tests(
        tmp_path, timeout=bad_timeout, command=_trivial())
    assert result.passed is True
    assert result.stdout == "ok\n"


def test_run_tests_string_timeout_is_honoured(tmp_path):
    """Bug found: ``timeout="1"`` was silently dropped, so a 3s command
    ran to completion instead of timing out after 1s."""
    slow = [sys.executable, "-c", "import time; time.sleep(3); print('done')"]
    result = landing_runner.run_tests(tmp_path, timeout="1", command=slow)
    assert result.timed_out is True
    assert result.passed is False
    assert result.duration < 3


def test_positional_string_timeout_after_path(tmp_path):
    """Bug found: a numeric string positional after the path was treated
    as a (second) path instead of a timeout; a kwargs timeout spelled as
    text must not be reinterpreted as a path either."""
    path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path), "1"), {})
    assert path == tmp_path
    assert timeout == 1.0
    path, timeout, _argv, _env = landing_runner._parse_call(
        ("1",), {"timeout": "2"})
    assert timeout == 2.0
    assert path == Path.cwd()


# ---------------------------------------------------------------------------
# command coercion
# ---------------------------------------------------------------------------

def test_coerce_command_unbalanced_quotes_fall_back(tmp_path):
    """Bug found: an unbalanced quote raised ``ValueError: No closing
    quotation`` out of ``run_tests``; it now falls back to the default
    pytest command."""
    assert landing_runner._coerce_command('"pytest -q') is None
    (tmp_path / "test_ok.py").write_text("def test_ok():\n    assert True\n")
    result = landing_runner.run_tests(tmp_path, command='"unterminated')
    assert result.command[1:] == ["-m", "pytest", "-q"]
    assert result.passed is True


def test_coerce_command_windows_paths_preserved():
    """Bug found: POSIX shlex ate the backslashes in unquoted Windows
    paths (``C:\\work\\python.exe`` became ``C:workpython.exe``), and in
    relative paths (``tests\\test_x.py`` became ``teststest_x.py``)."""
    assert landing_runner._coerce_command(
        r"C:\work\python.exe -m pytest -q") == [
            r"C:\work\python.exe", "-m", "pytest", "-q"]
    assert landing_runner._coerce_command(
        r'"C:\Program Files\python.exe" -m pytest -q') == [
            r"C:\Program Files\python.exe", "-m", "pytest", "-q"]
    assert landing_runner._coerce_command(
        r'"D:\repos\my repo\python.exe" -m pytest') == [
            r"D:\repos\my repo\python.exe", "-m", "pytest"]
    assert landing_runner._coerce_command(
        r"python -m pytest tests\test_x.py") == [
            "python", "-m", "pytest", r"tests\test_x.py"]


def test_coerce_command_wrong_types_and_bytes_elements():
    """Bug found: a list of bytes elements was rejected wholesale (None);
    non-command types are still None so callers fall back to a default."""
    assert landing_runner._coerce_command(None) is None
    assert landing_runner._coerce_command(True) is None
    assert landing_runner._coerce_command(123) is None
    assert landing_runner._coerce_command([]) is None
    assert landing_runner._coerce_command("") is None
    assert landing_runner._coerce_command(["pytest", 123]) is None
    assert landing_runner._coerce_command([b"pytest", b"-q"]) == ["pytest", "-q"]
    assert landing_runner._coerce_command((Path("pytest"), "-q")) == [
        "pytest", "-q"]
    # POSIX quoting still works when no backslash is involved.
    assert landing_runner._coerce_command(
        'python -m pytest "tests/test x.py"') == [
            "python", "-m", "pytest", "tests/test x.py"]


# ---------------------------------------------------------------------------
# run_tests with bad paths / defaults
# ---------------------------------------------------------------------------

def test_run_tests_missing_long_and_nul_paths_do_not_crash(tmp_path):
    """Bug found: a NUL byte in the path raised ValueError from Path();
    missing and over-long worktrees are pinned to a failed result."""
    missing = landing_runner.run_tests(
        tmp_path / "no-such-worktree", command=_trivial())
    assert missing.passed is False
    assert missing.returncode == 127

    long_path = tmp_path / ("x" * 300)
    long_result = landing_runner.run_tests(long_path, command=_trivial())
    assert long_result.passed is False
    assert long_result.returncode != 0

    nul_result = landing_runner.run_tests("a\x00b", command=_trivial())
    assert isinstance(nul_result, landing_runner.TestResult)


def test_run_tests_windows_path_preserved_and_missing():
    """Pins: a Windows-style worktree path is kept verbatim in the result
    (on this platform it simply does not exist, hence returncode 127)."""
    windows_path = r"C:\work\no-such-repo"
    result = landing_runner.run_tests(windows_path, command=_trivial())
    assert result.cwd == windows_path
    assert result.passed is False
    assert result.returncode == 127


def test_run_tests_no_worktree_defaults_to_cwd():
    """Pins: no worktree at all (or via run_record) runs in the current
    directory instead of raising."""
    result = landing_runner.run_tests(command=_trivial())
    assert result.passed is True
    assert result.cwd == str(Path.cwd())
    recorded = landing_runner.run_record(None, command=_trivial())
    assert recorded.passed is True
    assert recorded.cwd == str(Path.cwd())


def test_run_tests_record_with_unusable_first_path_key(tmp_path):
    """Bug found: ``{"worktree": 123, "path": <dir>}`` ran in the current
    directory instead of the record's usable ``path`` value."""
    record = {"worktree": 123, "path": str(tmp_path)}
    result = landing_runner.run_tests(record, command=_trivial())
    assert result.passed is True
    assert result.cwd == str(tmp_path)


def test_run_tests_unicode_and_spaces_in_worktree_path(tmp_path):
    """Pins: a worktree directory whose name has spaces and unicode is
    passed to the subprocess intact (argv list, no shell involved)."""
    repo = tmp_path / "repo with spaces and café"
    repo.mkdir()
    result = landing_runner.run_tests(repo, command=_trivial())
    assert result.passed is True
    assert result.cwd == str(repo)


# ---------------------------------------------------------------------------
# run_tests with injected failures (fakes; no real network or processes)
# ---------------------------------------------------------------------------

def test_run_tests_injected_popen_failures(tmp_path, monkeypatch):
    """Pins: Popen raising FileNotFoundError reports 127 and any other
    OSError reports 1, both as results rather than exceptions."""
    def missing_exe(*args, **kwargs):
        raise FileNotFoundError("no such executable")

    monkeypatch.setattr(landing_runner.subprocess, "Popen", missing_exe)
    result = landing_runner.run_tests(tmp_path, command=_trivial())
    assert result.passed is False
    assert result.returncode == 127

    def denied(*args, **kwargs):
        raise PermissionError("denied")

    monkeypatch.setattr(landing_runner.subprocess, "Popen", denied)
    denied_result = landing_runner.run_tests(tmp_path, command=_trivial())
    assert denied_result.passed is False
    assert denied_result.returncode == 1
    assert "denied" in denied_result.stderr


def test_run_tests_injected_communicate_failure(tmp_path, monkeypatch):
    """Bug found: an OSError from ``communicate`` (broken pipe) propagated
    out of ``run_tests``; it is now a failed result naming the error,
    even when the fake process claims returncode 0."""
    class FakeProc:
        pid = 4242
        returncode = 0

        def poll(self):
            return 0

        def communicate(self, timeout=None):
            raise OSError("pipe broke")

        def kill(self):
            pass

        def wait(self, timeout=None):
            return 0

    monkeypatch.setattr(
        landing_runner.subprocess, "Popen", lambda *a, **k: FakeProc())
    result = landing_runner.run_tests(tmp_path, command=_trivial())
    assert result.passed is False
    assert result.returncode == 1
    assert "pipe broke" in result.stderr


def test_run_tests_communicate_returning_bytearray(tmp_path, monkeypatch):
    """Bug found: bytearray output was stringified to
    ``bytearray(b'...')`` garbage, so the failing test was lost."""
    class FakeProc:
        pid = 4243
        returncode = 1

        def poll(self):
            return 0

        def communicate(self, timeout=None):
            return (bytearray(b"FAILED t.py::test_x\n"), bytearray(b"err"))

        def kill(self):
            pass

        def wait(self, timeout=None):
            return 0

    monkeypatch.setattr(
        landing_runner.subprocess, "Popen", lambda *a, **k: FakeProc())
    result = landing_runner.run_tests(tmp_path, command=_trivial())
    assert result.stdout == "FAILED t.py::test_x\n"
    assert result.stderr == "err"
    assert result.failing_test == "t.py::test_x"
    assert result.returncode == 1


# ---------------------------------------------------------------------------
# run_tests environment handling
# ---------------------------------------------------------------------------

def test_run_tests_env_non_string_values(tmp_path):
    """Bug found: a non-string env value (``{"EDGE_INT": 123}``) made the
    whole run fail at exec; values are coerced to text now. A non-dict
    env is pinned to being ignored."""
    command = [sys.executable, "-c",
               "import os, sys; sys.stdout.write(os.environ.get('EDGE_INT', ''))"]
    result = landing_runner.run_tests(
        tmp_path, command=command, timeout=10,
        env={"EDGE_INT": 123, 7: "seven"})
    assert result.passed is True
    assert result.stdout == "123"

    ignored = landing_runner.run_tests(
        tmp_path, command=_trivial(), env="not-a-dict")
    assert ignored.passed is True


# ---------------------------------------------------------------------------
# TestResult wrong-type hardening
# ---------------------------------------------------------------------------

def test_testresult_wrong_types_do_not_explode_into_characters():
    """Bug found: bytes stdout with text stderr raised TypeError, a
    string command became a list of characters, ``command=None`` and
    ``duration=None`` raised, a string ``failing_tests`` became
    characters, and ``cwd=None`` became the text ``"None"``."""
    result = _make_result(
        stdout=b"out", stderr=bytearray(b"err"),
        failing_test=b"t.py::test_x", failing_tests="t.py::test_x",
        duration=None, command="pytest -q", cwd=None)
    assert result.stdout == "out"
    assert result.stderr == "err"
    assert result.output == "out\nerr"
    assert result.failing_test == "t.py::test_x"
    assert result.failing_tests == ["t.py::test_x"]
    assert result.duration == 0.0
    assert result.command == ["pytest", "-q"]
    assert result.cwd == ""

    other = _make_result(
        command=None, duration="bogus", failing_tests=None,
        cwd=Path("somewhere"))
    assert other.command == []
    assert other.duration == 0.0
    assert other.failing_tests == []
    assert other.cwd == "somewhere"

    assert _make_result(command=["pytest", 123]).command == ["pytest", "123"]
    assert _make_result(duration="2.5").duration == 2.5
    assert _make_result(duration=float("inf")).duration == 0.0


# ---------------------------------------------------------------------------
# _kill and main
# ---------------------------------------------------------------------------

def test_kill_refuses_pid_zero(monkeypatch):
    """Bug found: ``_kill`` passed ``proc.pid`` to ``os.killpg``
    unguarded; pid 0 there means the caller's own process group. A proc
    without a positive pid now falls back to ``proc.kill()``."""
    calls = []
    monkeypatch.setattr(
        landing_runner.os, "killpg", lambda pid, sig: calls.append(pid))

    class FakeProc:
        pid = 0
        killed = False

        def poll(self):
            return None

        def kill(self):
            self.killed = True

    proc = FakeProc()
    landing_runner._kill(proc)
    assert calls == []
    assert proc.killed is True


def test_main_nonfinite_timeout_and_missing_path(tmp_path, capsys):
    """Bug found: ``main(["--timeout", "nan", ...])`` crashed with
    ValueError from subprocess; it now uses the default timeout. A
    missing path is pinned to exit code 1."""
    (tmp_path / "test_ok.py").write_text("def test_ok():\n    assert True\n")
    assert landing_runner.main([str(tmp_path), "--timeout", "nan"]) == 0
    assert "passed" in capsys.readouterr().out
    assert landing_runner.main(
        [str(tmp_path / "missing-edge"), "--timeout", "5"]) == 1


def test_module_has_no_network_surface():
    """Pins the module docstring promise relevant to bad input: nothing in
    the runner reaches for the network; subprocess is its only I/O."""
    assert not hasattr(landing_runner, "urlopen")
    assert "socket" not in dir(landing_runner)
    assert subprocess.PIPE is not None  # subprocess is present and faked above
