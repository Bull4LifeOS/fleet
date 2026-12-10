"""Edge-case tests for ``superleader.aider_adapter``.

These pin how the adapter behaves on the messy input a new user feeds it:
empty and missing rows, wrong types, unicode and very long prompts,
Windows-style paths, and failures of the shared runner it delegates to
(faked here; no real process, network or agent is started). Tests that
found a bug in the original module say so in their docstring.
"""

import importlib.util
import itertools
import os
import sys
from collections import OrderedDict, namedtuple
from pathlib import Path, PureWindowsPath
from types import MappingProxyType, SimpleNamespace

import pytest

from superleader import aider_adapter as ad


class _BrokenText:
    """An object whose ``__str__`` raises, like a misbehaving row field."""

    def __str__(self):
        raise RuntimeError("boom from __str__")


class _BrokenGetDict(dict):
    """A dict whose ``.get`` raises; item access still works."""

    def get(self, key, default=None):
        raise RuntimeError("boom from get")


class _BrokenRow:
    """A row object whose attribute access raises."""

    @property
    def title(self):
        raise RuntimeError("boom from title")

    def __repr__(self):
        return "broken-row"


class FakeResult:
    """Minimal stand-in for the shared runner's result type."""

    def __init__(
        self,
        status=None,
        returncode=None,
        stdout="",
        stderr="",
        command=None,
        duration=0.0,
        timed_out=False,
    ):
        self.status = status
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr
        self.command = command
        self.duration = duration
        self.timed_out = timed_out


class FakeAdapter:
    """Fake shared runner: records calls, optionally raises or returns."""

    AgentResult = FakeResult

    def __init__(self, exc=None, result=None):
        self.exc = exc
        self.result = result
        self.calls = []

    def run_command(self, argv, timeout=None, cwd=None, env=None):
        self.calls.append(
            {"argv": argv, "timeout": timeout, "cwd": cwd, "env": env}
        )
        if self.exc is not None:
            raise self.exc
        if self.result is not None:
            return self.result
        return FakeResult(
            status="done", returncode=0, command=list(argv), duration=0.0
        )


def _install(monkeypatch, adapter):
    monkeypatch.setattr(ad, "_aa", adapter)
    return adapter


def _prompt_of(command):
    return command[2]


def test_none_and_empty_targets_yield_empty_prompt_not_repr():
    """Bug found: ``None`` became the prompt ``"None"`` and ``{}`` became
    ``"{}"``; blank known fields fell back to the whole row's repr."""
    assert _prompt_of(ad.build_command(None)) == ""
    assert _prompt_of(ad.build_command("")) == ""
    assert _prompt_of(ad.build_command({})) == ""
    assert _prompt_of(ad.build_command({"title": "   ", "body": ""})) == ""
    assert _prompt_of(ad.build_command({"id": "  "})) == ""
    assert _prompt_of(ad.build_command(SimpleNamespace(title=""))) == ""


def test_wrong_type_targets_are_coerced_not_repr():
    """Bug found: bytes prompts became ``b'...'`` reprs; numbers/bools must
    coerce to their plain text form and bytes must decode with replacement."""
    assert _prompt_of(ad.build_command(42)) == "42"
    assert _prompt_of(ad.build_command(True)) == "True"
    assert _prompt_of(ad.build_command(b"fix it")) == "fix it"
    assert _prompt_of(ad.build_command(bytearray(b"fix it"))) == "fix it"
    assert _prompt_of(ad.build_command(b"fix \xff")) == "fix �"
    row = {"title": 123, "body": b"bytes body"}
    assert _prompt_of(ad.build_command(row)) == "123\n\nbytes body"
    # Legacy fallback for an unstructured non-row value is kept.
    assert _prompt_of(ad.build_command(["a"])) == "['a']"


def test_non_dict_mappings_and_attribute_rows():
    """Bug found: mapping proxies, ordered dicts, namedtuples and attribute
    rows fell back to their repr instead of using title/body."""
    proxy = MappingProxyType({"title": "T", "body": "B"})
    assert _prompt_of(ad.build_command(proxy)) == "T\n\nB"
    ordered = OrderedDict([("title", "T"), ("body", "B")])
    assert _prompt_of(ad.build_command(ordered)) == "T\n\nB"
    row_type = namedtuple("Row", ["id", "title", "body"])
    assert _prompt_of(ad.build_command(row_type("r1", "T", "B"))) == "T\n\nB"
    assert _prompt_of(ad.build_command(SimpleNamespace(id="r9"))) == "r9"
    assert (
        _prompt_of(ad.build_command(SimpleNamespace(prompt="P", title="T")))
        == "P"
    )


def test_dict_prompt_precedence_and_empty_prompt_fallback():
    """Bug found: an explicitly empty ``prompt`` shadowed a usable title."""
    row = {"prompt": "  do it  ", "title": "T"}
    assert _prompt_of(ad.build_command(row)) == "  do it  "
    assert _prompt_of(ad.build_command({"prompt": "", "title": "T"})) == "T"
    assert _prompt_of(ad.build_command({"prompt": "   ", "body": "B"})) == "B"
    assert _prompt_of(ad.build_command({"prompt": 0})) == "0"
    assert _prompt_of(ad.build_command({"id": 42})) == "42"
    spaced = {"title": "  T  ", "body": " B "}
    assert _prompt_of(ad.build_command(spaced)) == "T\n\nB"


def test_unicode_long_and_nul_prompts():
    """Bug found: NUL bytes survived into argv, which no exec can accept.
    Unicode (incl. combining marks) and very long prompts pass through
    untruncated and un-normalised."""
    text = "héllo 🌍 日本語 é مرحبا"
    assert _prompt_of(ad.build_command(text)) == text
    long_text = "é🌍" * 50000
    prompt = _prompt_of(ad.build_command(long_text))
    assert prompt == long_text
    assert len(prompt) == 100000
    assert _prompt_of(ad.build_command("a\x00b\x00")) == "ab"
    assert _prompt_of(ad.build_command({"title": "a\x00b"})) == "ab"


def test_executable_coercion_and_windows_paths():
    """Bug found: ``executable=None``/``""`` and non-string executables were
    put into argv verbatim; path objects and Windows paths must become the
    plain string and otherwise be preserved."""
    assert ad.build_command("p", executable=None)[0] == "aider"
    assert ad.build_command("p", executable="")[0] == "aider"
    assert ad.build_command("p", executable="   ")[0] == "aider"
    assert ad.build_command("p", executable=b"aider")[0] == "aider"
    assert ad.build_command("p", executable=123)[0] == "123"
    assert ad.build_command("p", executable=_BrokenText())[0] == "aider"
    win = ad.build_command("p", executable=PureWindowsPath(r"C:\tools\aider.exe"))
    assert win[0] == r"C:\tools\aider.exe"
    win_str = ad.build_command("p", executable=r"D:\tools\aider.exe")
    assert win_str[0] == r"D:\tools\aider.exe"
    assert ad.build_command("p", executable=Path("/opt/tools/aider"))[0] == (
        "/opt/tools/aider"
    )


def test_extra_args_single_string_is_one_arg_not_characters():
    """Bug found: ``extra_args="--model"`` was iterated into one-char args
    and bytes into ints; a scalar becomes a single whole argument."""
    cmd = ad.build_command("p", extra_args="--model")
    assert cmd == ["aider", "--message", "p", "--yes", "--model"]
    cmd = ad.build_command("p", extra_args=b"--model")
    assert cmd[4:] == ["--model"]
    assert ad.build_command("p", extra_args=None)[4:] == []
    assert ad.build_command("p", extra_args="")[4:] == []
    assert ad.build_command("p", extra_args=5)[4:] == ["5"]
    mixed = ad.build_command(
        "p", extra_args=["--count", 4, b"raw", Path("/tmp/x"), None]
    )
    assert mixed[4:] == ["--count", "4", "raw", "/tmp/x", ""]


def test_extra_args_generator_and_failing_iterator():
    """Bug found: a generator that raises part-way crashed build_command.
    Collected args are kept; a healthy generator is consumed once."""
    def healthy():
        yield "--model"
        yield "x"

    assert ad.build_command("p", extra_args=healthy())[4:] == ["--model", "x"]

    def broken():
        yield "--model"
        raise RuntimeError("boom from iterator")

    assert ad.build_command("p", extra_args=broken())[4:] == ["--model"]


def test_build_command_returns_fresh_all_string_argv():
    """The returned argv is a fresh list of strings: mutating it or the
    caller's extra-args list afterwards cannot corrupt later builds."""
    extra = ["--model"]
    cmd = ad.build_command(_BrokenText(), executable=123, extra_args=extra)
    assert all(isinstance(part, str) for part in cmd)
    assert cmd == ["123", "--message", "", "--yes", "--model"]
    extra.append("--late")
    cmd.append("--mutated")
    assert "--late" not in cmd[:-1]
    rebuilt = ad.build_command("p", extra_args=["--model"])
    assert rebuilt == ["aider", "--message", "p", "--yes", "--model"]


def test_broken_objects_do_not_crash_prompt_building():
    """Bug found: an object whose ``__str__`` (or a mapping whose ``.get``)
    raises crashed build_command. Bad fields are skipped, not fatal."""
    assert _prompt_of(ad.build_command(_BrokenText())) == ""
    row = {"title": _BrokenText(), "body": "B"}
    assert _prompt_of(ad.build_command(row)) == "B"
    row = {"prompt": _BrokenText(), "title": "T"}
    assert _prompt_of(ad.build_command(row)) == "T"
    assert _prompt_of(ad.build_command(_BrokenGetDict(title="T"))) == "T"
    assert _prompt_of(ad.build_command(_BrokenRow())) == "broken-row"


def test_run_forwards_cwd_and_timeout_boundaries(monkeypatch, tmp_path):
    """Bug found: timeout/cwd were forwarded raw, so a negative, string,
    NaN or Path value could crash the runner. Valid values (incl. the
    boundary ``0``) are preserved; unusable ones become the runner
    default (``None``) / inherited cwd."""
    fake = _install(monkeypatch, FakeAdapter())

    ad.run("p", cwd=r"C:\work\repo", timeout=0)
    assert fake.calls[-1]["cwd"] == r"C:\work\repo"
    assert fake.calls[-1]["timeout"] == 0

    ad.run("p", cwd=PureWindowsPath(r"C:\work\repo"))
    assert fake.calls[-1]["cwd"] == r"C:\work\repo"

    ad.run("p", cwd=tmp_path, timeout="10")
    assert fake.calls[-1]["cwd"] == str(tmp_path)
    assert fake.calls[-1]["timeout"] == 10

    ad.run("p", cwd=b"/tmp/bytes", timeout=2.5)
    assert fake.calls[-1]["cwd"] == "/tmp/bytes"
    assert fake.calls[-1]["timeout"] == 2.5

    for bad_timeout in (-1, "bogus", True, float("inf"), float("nan"), b"3x"):
        ad.run("p", timeout=bad_timeout)
        assert fake.calls[-1]["timeout"] is None

    ad.run("p", timeout=b"3")
    assert fake.calls[-1]["timeout"] == 3

    ad.run("p", cwd="")
    assert fake.calls[-1]["cwd"] is None
    ad.run("p", cwd=123)
    assert fake.calls[-1]["cwd"] == "123"


def test_run_env_coercion_copy_and_boundaries(monkeypatch):
    """Bug found: a non-mapping env or non-string env values reached the
    runner raw. Env is copied with text keys/values, ``{}`` stays ``{}``
    (not inherit), and unusable env values inherit (``None``)."""
    fake = _install(monkeypatch, FakeAdapter())
    env = {"COUNT": 5, b"RAW": b"value", "EMPTY": None}
    ad.run("p", env=env)
    forwarded = fake.calls[-1]["env"]
    assert forwarded == {"COUNT": "5", "RAW": "value", "EMPTY": ""}
    assert forwarded is not env
    assert env == {"COUNT": 5, b"RAW": b"value", "EMPTY": None}

    ad.run("p", env={})
    assert fake.calls[-1]["env"] == {}

    ad.run("p", env="not-a-mapping")
    assert fake.calls[-1]["env"] is None

    ad.run("p", env=None)
    assert fake.calls[-1]["env"] is None


def test_run_builds_full_argv_through_fake_runner(monkeypatch):
    """Integration: a messy row, Windows executable, single-string
    extra_args and string timeout arrive at the runner coerced."""
    fake = _install(monkeypatch, FakeAdapter())
    result = ad.run(
        {"title": "T", "body": "B"},
        executable=r"C:\tools\aider.exe",
        timeout="5",
        extra_args="--model",
    )
    call = fake.calls[-1]
    assert call["argv"] == [
        r"C:\tools\aider.exe",
        "--message",
        "T\n\nB",
        "--yes",
        "--model",
    ]
    assert call["timeout"] == 5
    assert result.status == "done"
    assert result.command == call["argv"]


def test_run_returns_runner_result_unchanged(monkeypatch):
    """The adapter returns exactly the object the runner produced."""
    sentinel = object()
    _install(monkeypatch, FakeAdapter(result=sentinel))
    assert ad.run("p") is sentinel


def test_run_injected_runner_failure_returns_failed_result(monkeypatch):
    """Bug found: a runner that raises (the injected subprocess failure)
    crashed the caller. With an AgentResult type available, run() reports
    a failed result carrying the command and the error instead."""
    fake = _install(monkeypatch, FakeAdapter(exc=OSError("spawn boom")))
    result = ad.run("do work", executable="aider")
    assert result.status == "failed"
    assert result.returncode == 1
    assert result.stdout == ""
    assert "spawn boom" in result.stderr
    assert result.command == ["aider", "--message", "do work", "--yes"]
    assert result.timed_out is False
    assert fake.calls[-1]["argv"] == result.command


def test_run_runner_failure_without_result_type_raises_clearly(monkeypatch):
    """Without an AgentResult type, a raising runner surfaces as one clear
    RuntimeError chained from the original failure, not the raw OSError."""
    def boom(argv, timeout=None, cwd=None, env=None):
        raise OSError("spawn boom")

    _install(monkeypatch, SimpleNamespace(run_command=boom))
    with pytest.raises(RuntimeError, match="spawn boom") as excinfo:
        ad.run("p")
    assert isinstance(excinfo.value.__cause__, OSError)


def test_run_adapter_without_run_command(monkeypatch):
    """An adapter module lacking ``run_command`` yields a failed result
    when it has an AgentResult type, else a clear RuntimeError."""
    fake = _install(
        monkeypatch, SimpleNamespace(AgentResult=FakeResult)
    )
    result = ad.run("p")
    assert result.status == "failed"
    assert "run_command" in result.stderr

    _install(monkeypatch, SimpleNamespace())
    with pytest.raises(RuntimeError, match="run_command"):
        ad.run("p")


def test_run_missing_agent_adapter_raises_clear_runtime_error(monkeypatch):
    """Bug found: a missing shared runner raised
    ``ModuleNotFoundError: No module named 'agent_adapter'``. It now raises
    one RuntimeError naming the real dependency. The import is poisoned
    via sys.modules so this holds whether or not the module exists."""
    if importlib.util.find_spec("superleader.agent_adapter") is not None:
        pytest.skip("a real shared runner is installed in this environment")
    monkeypatch.setitem(sys.modules, "superleader.agent_adapter", None)
    monkeypatch.setitem(sys.modules, "agent_adapter", None)
    monkeypatch.setattr(ad, "_aa", None)
    with pytest.raises(RuntimeError, match="superleader.agent_adapter"):
        ad.run("p")


def test_extra_args_endless_iterator_is_capped_not_hanging():
    """Bug found (the lander timeout): an endless ``extra_args`` iterator
    was consumed forever, so the suite never finished. Consumption is now
    capped; this test itself would hang if the cap regressed."""
    cmd = ad.build_command("p", extra_args=itertools.repeat("--x"))
    assert cmd[:4] == ["aider", "--message", "p", "--yes"]
    assert 0 < len(cmd[4:]) <= 10000
    assert set(cmd[4:]) == {"--x"}


def test_env_endless_items_is_capped_not_hanging(monkeypatch):
    """Bug found: an ``env`` whose ``items()`` never ends was listed
    forever. It is now capped, so ``run`` returns promptly."""
    fake = _install(monkeypatch, FakeAdapter())

    class EndlessEnv:
        def items(self):
            return itertools.repeat(("A", "1"))

    ad.run("p", env=EndlessEnv())
    assert fake.calls[-1]["env"] == {"A": "1"}


def test_pathlike_whose_fspath_returns_itself_does_not_recurse():
    """Bug found: a PathLike whose ``__fspath__`` returns itself recursed
    in text coercion until RecursionError. It now falls back to str()."""

    class SelfPath(os.PathLike):
        def __fspath__(self):
            return self

        def __str__(self):
            return "self-path"

    assert ad.build_command("p", executable=SelfPath())[0] == "self-path"
