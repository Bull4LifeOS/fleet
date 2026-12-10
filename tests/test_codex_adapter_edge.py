"""Edge-case tests for ``superleader.codex_adapter``.

These pin how the adapter handles the messy input a new user's
repository may hold: empty/missing targets, wrong types, unicode and
very long strings, Windows-style paths, and a failing subprocess runner.

No test here starts a real process or touches the network: ``run`` is
exercised only against an injected fake adapter, so the suite stays
fast (a previous attempt that drove real subprocesses with no timeout
hung the whole suite).  Tests that found a bug say so in their docstring.
"""

import importlib.util
import sys
import types
from collections import UserDict
from pathlib import Path, PureWindowsPath

import pytest

from superleader import codex_adapter


class _BadStr:
    """An object whose ``__str__`` raises, like a broken row class might."""

    def __str__(self):
        raise ValueError("cannot stringify")


class _RaisingTitle:
    """An attribute object whose ``title`` property raises."""

    @property
    def title(self):
        raise RuntimeError("title boom")

    def __str__(self):
        return "fallback-prompt"


class _CallableTitle:
    """An attribute object with a method where a row would put ``title``."""

    def title(self):
        return "method-title"

    body = "real body"


class _FakeAdapter:
    """Stand-in for ``superleader.agent_adapter``; records calls, never runs."""

    def __init__(self, result="sentinel-result", exc=None):
        self.result = result
        self.exc = exc
        self.calls = []

    def run_command(self, argv, timeout=None, cwd=None, env=None):
        self.calls.append(
            {"argv": argv, "timeout": timeout, "cwd": cwd, "env": env}
        )
        if self.exc is not None:
            raise self.exc
        return self.result


def _install(monkeypatch, fake):
    monkeypatch.setattr(codex_adapter, "agent_adapter", fake)
    return fake


def test_empty_and_missing_targets_yield_empty_prompt():
    """Bug found: ``None`` became ``"None"`` and ``{}`` became ``"{}"``."""
    for target in (None, "", {}, {"title": "   ", "body": None, "id": ""},
                   {"prompt": None}):
        assert codex_adapter.build_command(target) == ["codex", "exec", ""]
    assert codex_adapter.build_command({"title": "  ", "prompt": ""}) == [
        "codex", "exec", "",
    ]


def test_bytes_targets_decode_instead_of_method_repr():
    """Bug found: bytes hit ``bytes.title`` (a method) and used its repr."""
    assert codex_adapter.build_command(b"do it") == ["codex", "exec", "do it"]
    assert codex_adapter.build_command(bytearray(b"hi"))[2] == "hi"
    assert codex_adapter.build_command("café".encode("utf-8"))[2] == "café"
    # Invalid UTF-8 is replaced, never raised.
    assert codex_adapter.build_command(b"a\xffb")[2] == "a�b"


def test_wrong_type_targets_are_coerced():
    """Numbers and other scalars stringify; ``0`` stays ``"0"``, not empty."""
    assert codex_adapter.build_command(123)[2] == "123"
    assert codex_adapter.build_command(0)[2] == "0"
    assert codex_adapter.build_command(1.5)[2] == "1.5"
    assert codex_adapter.build_command(True)[2] == "True"
    assert codex_adapter.build_command(["a"])[2] == "['a']"


def test_unicode_and_very_long_prompts_preserved():
    prompt = "café — fix 日本語 🎉 e" + "́"  # combining accent included
    long_prompt = "x" * 100_000
    assert codex_adapter.build_command(prompt)[2] == prompt
    cmd = codex_adapter.build_command(long_prompt)
    assert cmd[2] == long_prompt
    assert len(cmd[2]) == 100_000
    title = "Ünïcodé tïtle" * 1000
    cmd = codex_adapter.build_command({"title": title, "body": "bödÿ"})
    assert cmd[2] == title + "\n\nbödÿ"


def test_mapping_variants_and_field_precedence():
    """Bug found: non-dict mappings were repr'd instead of read via ``.get``."""
    assert codex_adapter.build_command(
        UserDict(title="T", body="B")
    )[2] == "T\n\nB"
    assert codex_adapter.build_command(
        types.MappingProxyType({"title": "T"})
    )[2] == "T"
    # Historical precedence is kept: title/body, then id, then prompt.
    assert codex_adapter.build_command(
        {"title": "T", "prompt": "P"}
    )[2] == "T"
    assert codex_adapter.build_command({"id": "r1", "prompt": "P"})[2] == "r1"
    assert codex_adapter.build_command({"prompt": "P"})[2] == "P"
    assert codex_adapter.build_command({"body": "only body"})[2] == "only body"


def test_mapping_non_string_and_boundary_values():
    assert codex_adapter.build_command({"title": 123})[2] == "123"
    assert codex_adapter.build_command({"title": 0})[2] == "0"
    assert codex_adapter.build_command({"id": 0})[2] == "0"
    assert codex_adapter.build_command({"title": b"bytes-title"})[2] == (
        "bytes-title"
    )


def test_attribute_objects_and_bad_attributes_do_not_crash():
    """Bug found: raising ``title`` properties and callable titles crashed
    or leaked into the prompt; a broken ``__str__`` crashed outright."""
    ns = types.SimpleNamespace(title="T", body="B")
    assert codex_adapter.build_command(ns)[2] == "T\n\nB"
    assert codex_adapter.build_command(
        types.SimpleNamespace(id="x9")
    )[2] == "x9"
    assert codex_adapter.build_command(
        types.SimpleNamespace(prompt="attr prompt")
    )[2] == "attr prompt"
    # A method named ``title`` is not a title; the real body wins.
    assert codex_adapter.build_command(_CallableTitle())[2] == "real body"
    # A raising property falls back to the object's string form.
    assert codex_adapter.build_command(_RaisingTitle())[2] == "fallback-prompt"
    # An object whose __str__ raises yields an empty prompt, not a crash.
    assert codex_adapter.build_command(_BadStr())[2] == ""
    # ... and as a mapping field it is skipped for the next field.
    assert codex_adapter.build_command(
        {"title": _BadStr(), "body": "B"}
    )[2] == "B"


def test_executable_coercion_and_windows_paths():
    """Bug found: ``executable=None``/``""``/bytes/Path landed raw in argv[0]."""
    assert codex_adapter.build_command("p", executable=None)[0] == "codex"
    assert codex_adapter.build_command("p", executable="")[0] == "codex"
    assert codex_adapter.build_command("p", executable="   ")[0] == "codex"
    assert codex_adapter.build_command("p", executable=b"codex")[0] == "codex"
    assert codex_adapter.build_command("p", executable=123)[0] == "123"
    assert codex_adapter.build_command("p", executable=_BadStr())[0] == "codex"
    assert codex_adapter.build_command(
        "p", executable=Path("some") / "codex"
    )[0] == str(Path("some") / "codex")
    # Windows-style paths (with spaces and unicode) survive verbatim.
    win = r"C:\Program Files\café\codex.exe"
    assert codex_adapter.build_command("p", executable=win)[0] == win
    assert codex_adapter.build_command(
        "p", executable=PureWindowsPath(win)
    )[0] == win
    assert codex_adapter.build_command("p", executable="x")[0] == "x"


def test_extra_args_bare_values_are_single_arguments():
    """Bug found: ``extra_args="--verbose"`` was split into characters."""
    assert codex_adapter.build_command("p", extra_args="--verbose") == [
        "codex", "exec", "p", "--verbose",
    ]
    assert codex_adapter.build_command("p", extra_args=b"--flag") == [
        "codex", "exec", "p", "--flag",
    ]
    assert codex_adapter.build_command("p", extra_args=5) == [
        "codex", "exec", "p", "5",
    ]
    assert codex_adapter.build_command("p", extra_args=None) == [
        "codex", "exec", "p",
    ]
    assert codex_adapter.build_command(
        "p", extra_args=(a for a in ["--a", "--b"])
    ) == ["codex", "exec", "p", "--a", "--b"]


def test_extra_args_bad_elements_coerced_or_skipped():
    """Bug found: ints/bytes/``None`` in extra_args crashed the subprocess."""
    cmd = codex_adapter.build_command(
        "p",
        extra_args=[1, 0, b"--x", None, Path("a") / "b", _BadStr(), "--y"],
    )
    assert cmd == [
        "codex", "exec", "p", "1", "0", "--x", str(Path("a") / "b"), "--y",
    ]
    # Duplicates and empty-string arguments are preserved verbatim.
    assert codex_adapter.build_command("p", extra_args=["--x", "--x", ""]) == [
        "codex", "exec", "p", "--x", "--x", "",
    ]


def test_extra_args_raising_iterator_keeps_collected_args():
    """Bug found: an iterator raising mid-way crashed command building."""
    def gen():
        yield "--a"
        raise RuntimeError("iterator boom")

    assert codex_adapter.build_command("p", extra_args=gen()) == [
        "codex", "exec", "p", "--a",
    ]


def test_build_command_does_not_mutate_inputs():
    extra = ["--a"]
    target = {"title": "T"}
    cmd = codex_adapter.build_command(target, extra_args=extra)
    cmd.append("mutated")
    assert extra == ["--a"]
    assert target == {"title": "T"}


def test_run_passes_through_to_injected_adapter(monkeypatch):
    fake = _install(monkeypatch, _FakeAdapter(result="the-result"))
    env = {"FOO": "bär"}
    result = codex_adapter.run(
        {"title": "T", "body": "B"},
        executable=r"C:\tools\codex.exe",
        timeout=0,
        cwd=r"C:\work\café",
        env=env,
        extra_args="--verbose",
    )
    assert result == "the-result"
    assert fake.calls == [{
        "argv": [r"C:\tools\codex.exe", "exec", "T\n\nB", "--verbose"],
        "timeout": 0,
        "cwd": r"C:\work\café",
        "env": env,
    }]


def test_run_defaults_are_passed_verbatim(monkeypatch):
    fake = _install(monkeypatch, _FakeAdapter())
    codex_adapter.run("hi")
    assert fake.calls == [{
        "argv": ["codex", "exec", "hi"],
        "timeout": None,
        "cwd": None,
        "env": None,
    }]


def test_run_injected_subprocess_failure_propagates(monkeypatch):
    """A failing runner call is not swallowed into a fake success/failure.

    The fake stands in for any I/O/subprocess/network failure in the
    shared runner; no real process or network is involved.
    """
    for exc in (OSError("subprocess boom"), RuntimeError("runner boom")):
        fake = _install(monkeypatch, _FakeAdapter(exc=exc))
        with pytest.raises(type(exc), match="boom"):
            codex_adapter.run("hi", timeout=5)


def test_run_missing_adapter_raises_clear_runtime_error(monkeypatch):
    """Bug found: a missing runner raised ``ModuleNotFoundError`` naming a
    bare ``agent_adapter`` module that does not exist in the package."""
    if importlib.util.find_spec("superleader.agent_adapter") is not None:
        pytest.skip("a real shared runner is installed in this environment")
    monkeypatch.setattr(codex_adapter, "agent_adapter", None)
    monkeypatch.setitem(sys.modules, "superleader.agent_adapter", None)
    monkeypatch.setitem(sys.modules, "agent_adapter", None)
    with pytest.raises(RuntimeError, match="agent_adapter is required"):
        codex_adapter.run("hi", timeout=5)
