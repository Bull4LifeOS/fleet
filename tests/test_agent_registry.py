"""Tests for ``superleader.agent_registry``.

The registry lets a lead select an agent adapter by the name found in
config or on a command line, instead of importing adapter modules
directly. These tests pin the registered names and their order, the
module each name resolves to, alias/case handling, ``build_command``
passthrough (with a fake executable and with adapter defaults), the
error for an unknown name, and --- only when the shared agent runner
is available --- one real run through a fake executable.
"""

import sys

import pytest

from superleader import agent_registry as reg
from superleader import (
    aider_adapter,
    claude_adapter,
    codex_adapter,
    opencode_adapter,
    shell_adapter,
)


EXPECTED = [
    ("opencode", opencode_adapter),
    ("claude", claude_adapter),
    ("codex", codex_adapter),
    ("aider", aider_adapter),
    ("shell", shell_adapter),
]

# The argv tail each adapter builds after the executable, for ``"do work"``.
EXPECTED_TAILS = {
    "opencode": ["run", "do work"],
    "claude": ["-p", "do work"],
    "codex": ["exec", "do work"],
    "aider": ["--message", "do work", "--yes"],
    "shell": ["-c", "do work"],
}

# The default executable each adapter uses when none is supplied.
DEFAULT_EXECUTABLES = {
    "opencode": "opencode",
    "claude": "claude",
    "codex": "codex",
    "aider": "aider",
    "shell": "sh",
}


def test_list_names_order():
    assert reg.list_names() == ["opencode", "claude", "codex", "aider", "shell"]


def test_list_names_returns_a_fresh_list():
    names = reg.list_names()
    names.append("bogus")
    assert reg.list_names() == ["opencode", "claude", "codex", "aider", "shell"]


@pytest.mark.parametrize("name,module", EXPECTED)
def test_get_adapter_returns_landed_module(name, module):
    assert reg.get_adapter(name) is module


@pytest.mark.parametrize(
    "alias,module",
    [
        ("opencode", opencode_adapter),
        ("OPENCODE", opencode_adapter),
        ("  opencode  ", opencode_adapter),
        ("open-code", opencode_adapter),
        ("open_code", opencode_adapter),
        ("Open-Code", opencode_adapter),
        (" OPEN_CODE ", opencode_adapter),
        ("claude", claude_adapter),
        ("CLAUDE", claude_adapter),
        ("  Claude  ", claude_adapter),
        ("claude-code", claude_adapter),
        ("claude_code", claude_adapter),
        ("Claude-Code", claude_adapter),
        (" CLAUDE_CODE ", claude_adapter),
        ("codex", codex_adapter),
        ("CODEX", codex_adapter),
        ("  Codex ", codex_adapter),
        ("aider", aider_adapter),
        ("AIDER", aider_adapter),
        ("  Aider ", aider_adapter),
        ("shell", shell_adapter),
        ("SHELL", shell_adapter),
        ("  Shell ", shell_adapter),
        ("shell-command", shell_adapter),
        ("shell_command", shell_adapter),
        ("Shell-Command", shell_adapter),
    ],
)
def test_get_adapter_alias_case_and_whitespace(alias, module):
    assert reg.get_adapter(alias) is module


@pytest.mark.parametrize("name,tail", EXPECTED_TAILS.items())
def test_build_command_with_fake_executable(name, tail):
    fake = "/bin/fake-agent"
    assert reg.build_command(name, "do work", executable=fake) == [fake] + tail


@pytest.mark.parametrize("name,default", DEFAULT_EXECUTABLES.items())
def test_build_command_with_adapter_default_executable(name, default):
    assert reg.build_command(name, "do work") == [default] + EXPECTED_TAILS[name]
    # An explicit None must defer to the adapter default, never land in argv.
    command = reg.build_command(name, "do work", executable=None)
    assert command == [default] + EXPECTED_TAILS[name]
    assert None not in command


@pytest.mark.parametrize("name,module", EXPECTED)
def test_build_command_passes_through_to_adapter(name, module):
    assert reg.build_command(name, "do work", executable="/bin/fake-agent") == (
        module.build_command("do work", executable="/bin/fake-agent")
    )
    assert reg.build_command(name, "do work") == module.build_command("do work")


def test_build_command_extra_args_passthrough():
    fake = "/bin/fake-agent"
    assert reg.build_command(
        "opencode", "do work", executable=fake, extra_args=("--verbose",)
    ) == [fake, "run", "do work", "--verbose"]
    assert reg.build_command("claude-code", "do work", executable=None, extra_args=()) == [
        "claude",
        "-p",
        "do work",
    ]


def test_build_command_alias_name():
    assert reg.build_command(" Open-Code ", "do work", executable="/bin/fake") == [
        "/bin/fake",
        "run",
        "do work",
    ]


@pytest.mark.parametrize("bad", ["bogus", "not-an-agent", "gemini", ""])
def test_unknown_name_get_adapter_raises_value_error(bad):
    with pytest.raises(ValueError) as excinfo:
        reg.get_adapter(bad)
    message = str(excinfo.value)
    assert bad in message or repr(bad) in message
    for known in ("opencode", "claude", "codex", "aider"):
        assert known in message


def test_unknown_name_build_command_raises_value_error():
    with pytest.raises(ValueError) as excinfo:
        reg.build_command("bogus", "do work")
    message = str(excinfo.value)
    assert "bogus" in message
    for known in ("opencode", "claude", "codex", "aider"):
        assert known in message


def test_unknown_name_run_raises_value_error():
    with pytest.raises(ValueError) as excinfo:
        reg.run("bogus", "do work")
    message = str(excinfo.value)
    assert "bogus" in message
    for known in ("opencode", "claude", "codex", "aider"):
        assert known in message


def test_run_through_fake_executable(tmp_path):
    # The shared runner may not have landed yet; this run test alone is
    # guarded so the registry contract above is still checked without it.
    pytest.importorskip("superleader.agent_adapter")

    fake = tmp_path / "fake_agent"
    fake.write_text(
        "#!" + sys.executable + "\n"
        "import sys\n"
        "print('registry ran')\n"
        "print('RESULT: done')\n"
        "sys.exit(0)\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)
    result = reg.run("opencode", "do work", executable=str(fake), timeout=10)
    assert result.status == "done"
    assert result.returncode == 0
    assert "registry ran" in result.stdout
    assert result.command == reg.build_command(
        "opencode", "do work", executable=str(fake)
    )
