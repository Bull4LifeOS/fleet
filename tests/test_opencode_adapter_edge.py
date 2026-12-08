"""Edge cases for ``superleader.opencode_adapter`` with messy input.

The adapter feeds this kit to new users who will pass empty boards,
missing fields, wrong types, unicode titles, Windows paths and values
whose ``__str__``/``.get``/property access blows up. These tests pin the
adapter built from such input: it must not crash on the caller's data,
must always produce a list of plain strings as argv, and must leave
process handling to the shared runner (which is faked here, so no real
subprocess or network is touched).
"""

import os
from pathlib import Path

import pytest

from superleader import opencode_adapter as oa


class _BadStr:
    """A value whose ``__str__`` raises, like a broken row object."""

    def __str__(self):
        raise RuntimeError("broken __str__")


class _FakeRunner:
    """Stand-in for ``superleader.agent_adapter`` recording its call."""

    def __init__(self, result="sentinel-result", error=None):
        self.result = result
        self.error = error
        self.calls = []

    def run_command(self, command, timeout=None, cwd=None, env=None):
        self.calls.append(
            {"command": command, "timeout": timeout, "cwd": cwd, "env": env}
        )
        if self.error is not None:
            raise self.error
        return self.result


def test_empty_and_missing_input_yields_empty_prompt():
    """Bug found: ``{}`` and whitespace-only/unknown mappings gave their
    dict repr (``"{}"``) as the prompt sent to the CLI."""
    assert oa.build_command(None) == ["opencode", "run", ""]
    assert oa.build_command("") == ["opencode", "run", ""]
    assert oa.build_command({}) == ["opencode", "run", ""]
    assert oa.build_command({"title": "   ", "body": None}) == [
        "opencode",
        "run",
        "",
    ]
    assert oa.build_command({"unknown": "field"}) == ["opencode", "run", ""]
    blank_row = type("Row", (), {"title": "  ", "body": None})()
    assert oa.build_command(blank_row) == ["opencode", "run", ""]


def test_mapping_precedence_and_aliases_are_preserved():
    """Existing behaviour pinned: explicit prompt alias wins, then
    title+body, then title or body alone, then the id fallback."""
    row = {"prompt": " explicit ", "title": "T", "body": "B", "id": "r1"}
    assert oa.build_command(row)[2] == "explicit"
    assert oa.build_command({"message": "m", "title": "T"})[2] == "m"
    blank = {"prompt": "  ", "title": "T", "body": "B"}
    assert oa.build_command(blank)[2] == "T\n\nB"
    assert oa.build_command({"title": "only title"})[2] == "only title"
    assert oa.build_command({"body": "only body"})[2] == "only body"
    assert oa.build_command({"id": "r-9"})[2] == "r-9"


def test_wrong_types_for_target_are_coerced_not_raised():
    """Existing behaviour pinned, plus a fix: plain scalars/list targets
    keep their ``str()`` prompt, but a target whose ``__str__`` raises
    yields an empty prompt instead of crashing the caller."""
    assert oa.build_command(0)[2] == "0"
    assert oa.build_command(123)[2] == "123"
    assert oa.build_command(False)[2] == "False"
    assert oa.build_command(["a", "b"])[2] == "['a', 'b']"
    assert oa.build_command(Path("some/prompt.txt"))[2] == "some/prompt.txt"
    assert oa.build_command(_BadStr()) == ["opencode", "run", ""]


def test_bytes_and_memoryview_are_decoded_not_repr_or_address():
    """Bug found: bytes values inside a mapping became their Python repr
    (``"b'...'"``) and a memoryview became ``"<memory at 0x...>"``,
    instead of the decoded text the top-level bytes path already gave."""
    assert oa.build_command(b"caf\xc3\xa9 \xff")[2] == "café \ufffd"
    assert oa.build_command(bytearray(b"hi"))[2] == "hi"
    assert oa.build_command(memoryview(b"hi"))[2] == "hi"
    released = memoryview(b"hi")
    released.release()
    assert oa.build_command(released)[2] == ""
    assert oa.build_command({"prompt": released, "title": "T"})[2] == "T"
    row = {"title": b"caf\xc3\xa9", "body": bytearray(b"body \xff")}
    assert oa.build_command(row)[2] == "café\n\nbody \ufffd"
    assert oa.build_command({"prompt": memoryview(b"act")})[2] == "act"


def test_broken_str_in_mapping_field_falls_through_to_next_field():
    """Bug found: a prompt field whose ``__str__`` raises crashed
    ``build_command``; it must be treated as a missing/blank field."""
    row = {"prompt": _BadStr(), "title": "usable title"}
    assert oa.build_command(row)[2] == "usable title"
    assert oa.build_command({"title": _BadStr(), "body": "usable body"})[2] == (
        "usable body"
    )


def test_raising_mapping_get_and_property_are_treated_as_missing():
    """Bug found: a mapping whose ``.get`` raises, or an attribute row
    whose ``title`` property raises, crashed ``build_command`` instead
    of treating that one field as missing and using the rest."""

    class AngryGet(dict):
        def get(self, key, default=None):
            raise RuntimeError("broken get")

    assert oa.build_command(AngryGet()) == ["opencode", "run", ""]

    class SelectiveGet(dict):
        def get(self, key, default=None):
            if key == "prompt":
                raise RuntimeError("broken prompt lookup")
            return super().get(key, default)

    assert oa.build_command(SelectiveGet(title="T", body="B"))[2] == "T\n\nB"

    class AngryTitle:
        @property
        def title(self):
            raise RuntimeError("broken title")

        body = "usable body"

    assert oa.build_command(AngryTitle())[2] == "usable body"

    class OneArgGet:
        """A minimal dict-like whose ``get`` takes only the key."""

        def get(self, key):
            return {"title": "T"}.get(key)

    assert oa.build_command(OneArgGet())[2] == "T"


def test_noncallable_get_and_prompt_only_attribute_rows():
    """Bug found: an attribute row with a non-callable ``get`` attribute
    crashed with ``TypeError``, and a row carrying only a ``prompt``
    (or ``message``) attribute leaked its object repr as the prompt."""
    row = type("Row", (), {"get": "not callable", "title": "T", "body": "B"})()
    assert oa.build_command(row)[2] == "T\n\nB"
    prompt_row = type("Row", (), {"prompt": "do the thing"})()
    assert oa.build_command(prompt_row)[2] == "do the thing"
    message_row = type("Row", (), {"message": "another thing"})()
    assert oa.build_command(message_row)[2] == "another thing"


def test_unicode_prompt_is_preserved_verbatim():
    """Unicode (accents, CJK, emoji, RTL, combining marks) and a raw
    string prompt's surrounding spaces pass through untouched."""
    text = "  café é \u4e2d\u6587 🎉 \u05e9\u05dc\u05d5\u05dd tail  "
    assert oa.build_command(text)[2] == text
    row = {"title": " café 🎉 ", "body": "详细内容"}
    assert oa.build_command(row)[2] == "café 🎉\n\n详细内容"


def test_lone_surrogates_and_nul_bytes_cannot_reach_argv():
    """Bug found: a prompt containing a lone surrogate or NUL reached
    argv unchanged, which crashes subprocess encoding when the command
    is later run. Such characters are replaced/removed in text."""
    prompt = oa.build_command("bad \ud800\x00 end")[2]
    assert prompt == "bad \ufffd end"
    assert "\x00" not in prompt
    prompt.encode("utf-8")  # must not raise UnicodeEncodeError
    row_prompt = oa.build_command({"title": "t\udcff\x00x"})[2]
    assert row_prompt == "t\ufffdx"


def test_very_long_strings_are_not_truncated():
    """Boundary: a 200k-character prompt (and long mapping fields) is
    carried in full as one argv element, not truncated or split."""
    long_prompt = "x" * 200_000
    command = oa.build_command(long_prompt)
    assert command[2] == long_prompt
    assert len(command[2]) == 200_000
    row_command = oa.build_command({"title": "y" * 50_000, "body": "z" * 50_000})
    assert row_command[2] == "y" * 50_000 + "\n\n" + "z" * 50_000
    assert all(isinstance(part, str) for part in command)


def test_windows_style_executable_path_is_one_verbatim_argv_element():
    """Windows paths: a ``C:\\...\\opencode.exe`` string stays a single
    argv element untouched, and a ``Path`` object holding it becomes
    that same string instead of a non-str argv element."""
    command = oa.build_command("p", executable=r"C:\tools\opencode.exe")
    assert command == [r"C:\tools\opencode.exe", "run", "p"]
    cmd_from_path = oa.build_command("p", executable=Path(r"C:\tools\opencode.exe"))
    assert isinstance(cmd_from_path[0], str)
    assert cmd_from_path[0].replace("\\", "/") == "C:/tools/opencode.exe"
    with_arg = oa.build_command("p", extra_args=[r"C:\work\repo"])
    assert with_arg[-1] == r"C:\work\repo"


def test_bad_executable_values_fall_back_to_default():
    """Bug found: ``executable=None``/``""``/bytes/``Path``/an object
    whose ``__str__`` or ``__fspath__`` raises put ``None``, ``""`` or a
    non-str into argv[0]. Missing/blank/broken values now mean the
    adapter's own default executable, as the registry expects."""
    assert oa.build_command("p", executable=None)[0] == "opencode"
    assert oa.build_command("p", executable="")[0] == "opencode"
    assert oa.build_command("p", executable="   ")[0] == "opencode"
    assert oa.build_command("p", executable=b"opencode")[0] == "opencode"
    assert oa.build_command("p", executable=_BadStr())[0] == "opencode"
    assert oa.build_command("p", executable=Path("/bin/fake-opencode"))[0] == (
        "/bin/fake-opencode"
    )
    assert oa.build_command("p", executable="  /bin/fake  ")[0] == "/bin/fake"

    class AngryPath(os.PathLike):
        def __fspath__(self):
            raise RuntimeError("broken path")

    assert oa.build_command("p", executable=AngryPath())[0] == "opencode"
    assert oa.build_command("p", extra_args=[AngryPath()]) == [
        "opencode",
        "run",
        "p",
    ]


def test_extra_args_single_string_scalar_and_none_elements():
    """Bug found: ``extra_args="--foo"`` was split into single
    characters, a scalar crashed with ``TypeError``, and ``None``/``int``
    /bytes/``Path`` elements put non-strings into argv. A single value
    is now one argument, elements are coerced to text, blank elements
    that are explicitly given stay, and ``None`` elements are skipped."""
    base = ["opencode", "run", "p"]
    assert oa.build_command("p", extra_args="--foo") == base + ["--foo"]
    assert oa.build_command("p", extra_args=b"--foo") == base + ["--foo"]
    assert oa.build_command("p", extra_args=123) == base + ["123"]
    assert oa.build_command("p", extra_args=None) == base
    assert oa.build_command("p", extra_args=()) == base
    assert oa.build_command("p", extra_args=[""]) == base + [""]
    mixed = oa.build_command(
        "p", extra_args=[None, 5, b"--x", Path("/bin/tool"), True, _BadStr()]
    )
    assert mixed == base + ["5", "--x", "/bin/tool", "True"]


def test_extra_args_generator_failure_surfaces():
    """Pinned behaviour, no bug in this module: a caller-supplied
    generator that raises mid-iteration propagates its error rather
    than silently running the CLI with a partial argument list."""

    def exploding():
        yield "--first"
        raise RuntimeError("generator blew up")

    with pytest.raises(RuntimeError, match="generator blew up"):
        oa.build_command("p", extra_args=exploding())

    class AngryIter:
        def __iter__(self):
            raise TypeError("broken __iter__")

    with pytest.raises(TypeError, match="broken __iter__"):
        oa.build_command("p", extra_args=AngryIter())


def test_run_without_shared_runner_raises_clear_runtime_error(monkeypatch):
    """Bug found: with ``superleader.agent_adapter`` unavailable,
    ``run`` crashed with a cryptic ``AttributeError`` on ``None``.
    It now raises a clear ``RuntimeError`` naming the missing module."""
    monkeypatch.setattr(oa, "_aa", None)
    with pytest.raises(RuntimeError, match="agent_adapter"):
        oa.run("do work")


def test_run_delegates_command_timeout_cwd_and_env_unchanged(monkeypatch):
    """Boundary pass-through: ``run`` builds the command (applying the
    fixes above) and hands timeout/cwd/env to the shared runner
    unchanged; timeout validation belongs to that runner, and a
    Windows-style ``cwd`` string is passed through verbatim (faked
    here, so no filesystem or network is touched)."""
    fake = _FakeRunner()
    monkeypatch.setattr(oa, "_aa", fake)
    result = oa.run(
        {"title": "T", "body": "B"},
        executable=r"C:\tools\opencode.exe",
        timeout=0,
        cwd=r"C:\work\repo",
        env={"KEY": "value"},
        extra_args="--flag",
    )
    assert result == "sentinel-result"
    (call,) = fake.calls
    assert call["command"] == [r"C:\tools\opencode.exe", "run", "T\n\nB", "--flag"]
    assert call["timeout"] == 0
    assert call["cwd"] == r"C:\work\repo"
    assert call["env"] == {"KEY": "value"}


@pytest.mark.parametrize("timeout", [None, -1, 0, 1, 10**9, "10"])
def test_run_timeout_boundaries_are_passed_to_runner(monkeypatch, timeout):
    """Boundaries (``None``, zero, negative, huge, numeric string) are
    forwarded verbatim for the shared runner to interpret; this module
    does not invent its own timeout policy."""
    fake = _FakeRunner()
    monkeypatch.setattr(oa, "_aa", fake)
    oa.run("p", timeout=timeout)
    assert fake.calls[0]["timeout"] == timeout
    assert fake.calls[0]["command"] == ["opencode", "run", "p"]


def test_run_injected_runner_failure_propagates_unchanged(monkeypatch):
    """Injected subprocess/runner failure: if the shared runner raises
    (e.g. an ``OSError`` starting the process), ``run`` lets that exact
    error surface instead of masking or swallowing it, after building
    the correct command. The runner itself normally converts a missing
    executable into a failed result; that policy is the runner's."""
    fake = _FakeRunner(error=OSError("cannot start process"))
    monkeypatch.setattr(oa, "_aa", fake)
    with pytest.raises(OSError, match="cannot start process"):
        oa.run("do work", executable="/bin/fake-opencode", extra_args=("--x",))
    assert fake.calls[0]["command"] == ["/bin/fake-opencode", "run", "do work", "--x"]


def test_every_argv_element_is_always_a_str():
    """Messy everything-at-once input still yields an all-str argv list
    whose first element is strippable text and whose length is exact."""
    command = oa.build_command(
        {"prompt": b"caf\xc3\xa9 \xff"},
        executable=Path(r"C:\tools\opencode.exe"),
        extra_args=[None, b"--flag", 7, Path("a/b"), _BadStr(), ""],
    )
    assert all(isinstance(part, str) for part in command)
    assert command[2] == "café \ufffd"
    assert command[3:] == ["--flag", "7", "a/b", ""]
