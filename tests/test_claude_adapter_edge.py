"""Edge-case tests for ``superleader.claude_adapter``.

These tests feed the adapter the messy input a lead agent meets on a
user's repository: empty and missing values, wrong types, unicode and
very long strings, Windows-style paths, and a failing subprocess
runner. The runner is always faked in memory (by replacing the module
``_aa`` handle or registering a fake module), so no real agent process
is started, nothing sleeps, and no network is touched; the suite stays
fast. Tests that found a bug in the adapter say so in their docstring.
"""

import importlib.util
import sys
import types
from pathlib import Path, PureWindowsPath

import pytest

from superleader import claude_adapter as ca


def _install_fake_runner(monkeypatch, result="sentinel"):
    """Replace the shared-runner handle with a recording fake; return calls."""
    calls = []

    def fake_run_command(command, timeout=None, cwd=None, env=None):
        calls.append(
            {"command": command, "timeout": timeout, "cwd": cwd, "env": env}
        )
        return result

    monkeypatch.setattr(ca, "_aa", types.SimpleNamespace(run_command=fake_run_command))
    return calls


def test_empty_and_missing_input():
    """Empty / missing targets yield an empty prompt, never a crash."""
    assert ca.build_command("") == ["claude", "-p", ""]
    assert ca.build_command(None) == ["claude", "-p", ""]
    # Legacy fallback pinned: a mapping with no usable fields stringifies.
    assert ca.build_command({}) == ["claude", "-p", "{}"]


def test_missing_fields_fall_back_to_aliases_title_then_id():
    """Whitespace-only fields are skipped; id alone still yields a prompt."""
    assert ca.build_command({"id": "r9"}) == ["claude", "-p", "r9"]
    assert ca.build_command({"prompt": "  ", "title": "T"}) == ["claude", "-p", "T"]
    assert ca.build_command({"message": "hello"}) == ["claude", "-p", "hello"]
    assert ca.build_command({"title": "T", "body": "  "}) == ["claude", "-p", "T"]


def test_wrong_type_targets_are_stringified():
    """Numeric targets become their text form instead of raising."""
    assert ca.build_command(0) == ["claude", "-p", "0"]
    assert ca.build_command(123) == ["claude", "-p", "123"]
    assert ca.build_command(3.5) == ["claude", "-p", "3.5"]


def test_bytes_target_and_bytes_mapping_values_are_decoded():
    """Bug found: bytes mapping values became ``b'...'`` reprs, not text.

    A bytes target was already decoded by ``_prompt``; bytes inside a
    mapping now decode the same way, with invalid bytes replaced.
    """
    cmd = ca.build_command(b"do \xff work")
    assert "\ufffd" in cmd[2]
    cmd = ca.build_command({"title": b"Fix \xff bug"})
    assert cmd[2] == "Fix \ufffd bug"
    assert not cmd[2].startswith("b'")


def test_exploding_property_and_str_do_not_crash():
    """Bug found: a raising property or ``__str__`` crashed prompt building.

    ``hasattr`` only swallows ``AttributeError``, so a property raising
    ``RuntimeError`` (or a broken ``__str__`` used for the fallback)
    propagated straight out of ``build_command``.
    """

    class ExplodingTitle:
        body = "usable body"

        @property
        def title(self):
            raise RuntimeError("boom")

    assert ca.build_command(ExplodingTitle()) == ["claude", "-p", "usable body"]

    class ExplodingStr:
        def __str__(self):
            raise RuntimeError("no str")

    assert ca.build_command(ExplodingStr()) == ["claude", "-p", ""]


def test_noncallable_and_one_argument_get_do_not_crash():
    """Bug found: a non-callable ``get`` attribute or a one-argument
    ``get(self, key)`` method made every lookup raise ``TypeError``.
    """

    class NonCallableGet:
        get = "not-a-method"
        title = "from-attr"

    assert ca.build_command(NonCallableGet()) == ["claude", "-p", "from-attr"]

    class OneArgGet:
        def get(self, key):
            return {"title": "from-get"}.get(key)

    assert ca.build_command(OneArgGet()) == ["claude", "-p", "from-get"]


def test_attribute_row_still_works():
    """A plain attribute object row keeps its historical prompt shape."""

    class Row:
        title = "T"
        body = "B"

    assert ca.build_command(Row()) == ["claude", "-p", "T\n\nB"]


def test_string_and_bytes_extra_args_are_single_arguments():
    """Bug found: a string ``extra_args`` was split into single characters
    (and bytes into byte values) by ``list(extra_args)``.
    """
    assert ca.build_command("p", extra_args="--model x") == [
        "claude",
        "-p",
        "p",
        "--model x",
    ]
    assert ca.build_command("p", extra_args=b"--model") == [
        "claude",
        "-p",
        "p",
        "--model",
    ]


def test_scalar_path_and_mixed_extra_args_are_coerced():
    """Bug found: non-iterable extra args (int, Path) raised ``TypeError``
    and mixed-type tuples leaked non-string argv elements downstream.
    """
    assert ca.build_command("p", extra_args=123)[3:] == ["123"]
    assert ca.build_command("p", extra_args=Path("/tmp/x"))[3:] == ["/tmp/x"]
    cmd = ca.build_command(
        "p", extra_args=(1, None, b"x", Path("/tmp/y"), 2.5, ("--nested", 7))
    )
    assert cmd[3:] == ["1", "x", "/tmp/y", "2.5", "--nested", "7"]
    assert all(isinstance(token, str) for token in cmd)


def test_broken_iterable_extra_args_keep_collected_tokens():
    """Bug found: an iterable raising mid-iteration (a lazy generator that
    fails) crashed ``build_command`` instead of keeping what it yielded.
    """

    def flaky():
        yield "--first"
        raise RuntimeError("mid-iteration failure")

    assert ca.build_command("p", extra_args=flaky())[3:] == ["--first"]

    class ExplodingStr:
        def __iter__(self):
            raise RuntimeError("no iteration")

        def __str__(self):
            raise RuntimeError("no str")

    assert ca.build_command("p", extra_args=ExplodingStr()) == ["claude", "-p", "p"]


def test_executable_wrong_types_fall_back_or_coerce():
    """Bug found: ``None``/empty executables landed in argv as ``None``/``""``
    and path-like executables stayed ``Path`` objects in argv.
    """
    assert ca.build_command("p", executable=None)[0] == "claude"
    assert ca.build_command("p", executable="")[0] == "claude"
    assert ca.build_command("p", executable="   ")[0] == "claude"
    assert ca.build_command("p", executable=[])[0] == "claude"
    assert ca.build_command("p", executable=b"/bin/claude")[0] == "/bin/claude"
    assert ca.build_command("p", executable=Path("/bin/claude"))[0] == "/bin/claude"
    assert ca.build_command("p", executable=[Path("/bin/claude")])[0] == "/bin/claude"
    assert ca.build_command("p", executable="  /bin/claude  ")[0] == "/bin/claude"


def test_windows_style_paths_are_preserved_as_single_argv_elements():
    """Backslashes and spaces in Windows paths survive untouched: the
    executable, prompt text and flags each stay one argv element.
    """
    exe = r"C:\Program Files\Claude\claude.exe"
    cmd = ca.build_command(
        {"title": r"Edit C:\work\file.txt"},
        executable=exe,
        extra_args=(r"--log=C:\logs\x.txt",),
    )
    assert cmd == [exe, "-p", r"Edit C:\work\file.txt", r"--log=C:\logs\x.txt"]
    # A PureWindowsPath value stringifies with its backslashes intact.
    cmd = ca.build_command("p", executable=PureWindowsPath(exe))
    assert cmd[0] == exe


def test_unicode_and_verbatim_string_prompts_are_preserved():
    """Ordinary unicode (accents, CJK, emoji, combining marks) and a plain
    string target's leading/trailing spaces pass through verbatim.
    """
    text = "café テスト 🚀 e\u0301 — naïve"
    assert ca.build_command(text) == ["claude", "-p", text]
    cmd = ca.build_command({"title": "café", "body": "テスト 🚀"})
    assert cmd[2] == "café\n\nテスト 🚀"
    assert ca.build_command("  spaced  ")[2] == "  spaced  "


def test_very_long_prompt_passes_through_undamaged():
    """A prompt far longer than any real row is neither truncated nor
    mangled, and building it stays a single linear pass.
    """
    prompt = "start-" + ("x" * 200_000) + "-🚀-end"
    cmd = ca.build_command(prompt)
    assert cmd[2] == prompt
    assert len(cmd[2]) == len(prompt)


def test_nul_and_lone_surrogates_cannot_reach_argv():
    """Bug found: NUL bytes and lone surrogates in the prompt / argv made
    the OS process APIs raise when the runner spawned the executable.
    Every argv element must now be encodable UTF-8 text with no NUL.
    """
    cmd = ca.build_command(
        "a\x00b\ud800c",
        executable="cl\x00aude",
        extra_args=("--flag\x00x",),
    )
    for token in cmd:
        assert "\x00" not in token
        token.encode("utf-8")  # raises if a lone surrogate survived
    assert cmd[2] == "ab?c"
    cmd = ca.build_command({"title": "t\x00itle", "body": "b\ud800ody"})
    assert "\x00" not in cmd[2]
    cmd[2].encode("utf-8")


def test_build_command_returns_fresh_list_and_leaves_inputs_alone():
    """Mutating the returned argv must not mutate the caller's extra_args."""
    extra = ["--a"]
    cmd = ca.build_command("p", extra_args=extra)
    cmd.append("mutated")
    assert extra == ["--a"]
    assert ca.build_command("p", extra_args=extra)[3:] == ["--a"]


def test_run_delegates_to_fake_runner_with_all_arguments(monkeypatch):
    """``run`` builds the command and passes timeout/cwd/env through to
    the (faked) shared runner, returning its result object unchanged --
    including a Windows-style ``cwd``.
    """
    calls = _install_fake_runner(monkeypatch)
    result = ca.run(
        {"title": r"Edit C:\work\file.txt"},
        executable=r"C:\Program Files\claude.exe",
        timeout=7,
        cwd=r"C:\work\repo",
        env={"A": "1"},
        extra_args=("--verbose",),
    )
    assert result == "sentinel"
    assert calls == [
        {
            "command": [
                r"C:\Program Files\claude.exe",
                "-p",
                r"Edit C:\work\file.txt",
                "--verbose",
            ],
            "timeout": 7,
            "cwd": r"C:\work\repo",
            "env": {"A": "1"},
        }
    ]


def test_run_injected_runner_failure_propagates(monkeypatch):
    """Injected subprocess failure: when the faked runner raises (the
    shape of a spawn failure), ``run`` propagates that exception
    unchanged instead of masking it -- and never touches a real process.
    """
    calls = []

    def failing_run_command(command, timeout=None, cwd=None, env=None):
        calls.append(command)
        raise OSError("spawn failed")

    monkeypatch.setattr(
        ca, "_aa", types.SimpleNamespace(run_command=failing_run_command)
    )
    with pytest.raises(OSError, match="spawn failed"):
        ca.run("do work", executable="whatever")
    assert calls == [["whatever", "-p", "do work"]]


def test_run_boundary_timeouts_pass_through_to_runner(monkeypatch):
    """Boundary timeout values (0, negative, None, huge) are handed to
    the runner unchanged: this adapter does not clamp or invent its own
    timeout semantics, and none of them can hang here because the
    runner is faked.
    """
    calls = _install_fake_runner(monkeypatch)
    for timeout in (0, -1, None, 0.5, 10**9):
        ca.run("p", timeout=timeout)
        assert calls[-1]["timeout"] == timeout


def test_run_without_runner_raises_runtime_error(monkeypatch):
    """With no shared runner available, ``run`` raises a clear
    ``RuntimeError`` (its historical contract) rather than crashing
    with an attribute error on ``None``. Skipped where a real runner
    module is installed, since then there is no missing-runner case.
    """
    if importlib.util.find_spec("superleader.agent_adapter") is not None:
        pytest.skip("a real shared runner is installed in this environment")
    monkeypatch.setattr(ca, "_aa", None)
    monkeypatch.delitem(sys.modules, "superleader.agent_adapter", raising=False)
    monkeypatch.delitem(sys.modules, "agent_adapter", raising=False)
    with pytest.raises(RuntimeError, match="agent_adapter is required"):
        ca.run("p")


def test_run_runner_without_run_command_raises_runtime_error(monkeypatch):
    """Bug found: a runner object lacking a callable ``run_command``
    surfaced as a bare ``AttributeError``; it now reports the same
    clear missing-runner ``RuntimeError`` as a fully absent runner.
    """
    monkeypatch.setattr(ca, "_aa", types.SimpleNamespace())
    with pytest.raises(RuntimeError, match="agent_adapter is required"):
        ca.run("p")


def test_run_picks_up_runner_registered_after_import(monkeypatch):
    """Bug found: the runner was only captured at import time, so a
    runner module registered later (``sys.modules``) was missed forever
    and ``run`` kept raising the missing-runner error.
    """
    recorded = []

    def fake_run_command(command, timeout=None, cwd=None, env=None):
        recorded.append(
            {"command": command, "timeout": timeout, "cwd": cwd, "env": env}
        )
        return "late-sentinel"

    fake_module = types.ModuleType("superleader.agent_adapter")
    fake_module.run_command = fake_run_command
    # Rewind the import-time handle and register the fake as the module
    # the lazy lookup consults, as a late-landing runner would appear.
    monkeypatch.setattr(ca, "_aa", None)
    monkeypatch.setitem(sys.modules, "superleader.agent_adapter", fake_module)
    assert ca.run("p", timeout=3) == "late-sentinel"
    assert recorded[-1]["command"] == ["claude", "-p", "p"]
    assert recorded[-1]["timeout"] == 3
