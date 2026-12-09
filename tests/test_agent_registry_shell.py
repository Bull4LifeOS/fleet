"""Tests for the shell adapter's entry in ``superleader.agent_registry``.

The registry is how a lead names an agent in config or on a command line.
The shell adapter must be selectable the same way as the CLI adapters, under
``shell`` and its ``shell-command`` alias, and the registry's ``build_command``
and ``run`` must forward ``executable``, ``timeout``, ``cwd``, ``env`` and
``extra_args`` to that adapter unchanged.
"""

import pytest

from superleader import agent_registry as reg
from superleader import shell_adapter


def test_list_names_includes_shell():
    assert "shell" in reg.list_names()


def test_get_adapter_shell_returns_the_shell_adapter_module():
    assert reg.get_adapter("shell") is shell_adapter


@pytest.mark.parametrize(
    "alias",
    [
        "shell",
        "SHELL",
        "  Shell  ",
        "shell-command",
        "shell_command",
        "Shell-Command",
    ],
)
def test_get_adapter_shell_name_and_alias(alias):
    assert reg.get_adapter(alias) is shell_adapter


def test_build_command_shell_matches_the_adapter():
    """The registry builds exactly the argv the shell adapter builds."""
    assert reg.build_command("shell", "echo hi") == shell_adapter.build_command("echo hi")
    assert reg.build_command(
        "shell", "echo hi", executable="/bin/bash", extra_args=("--verbose",)
    ) == shell_adapter.build_command(
        "echo hi", executable="/bin/bash", extra_args=("--verbose",)
    )


def test_build_command_forwards_executable_and_extra_args(monkeypatch):
    calls = []

    def fake_build_command(target, **kwargs):
        calls.append((target, kwargs))
        return ["stub"]

    monkeypatch.setattr(shell_adapter, "build_command", fake_build_command)
    assert reg.build_command(
        "shell", "make test", executable="/bin/zsh", extra_args=("--verbose",)
    ) == ["stub"]
    assert calls == [
        ("make test", {"executable": "/bin/zsh", "extra_args": ("--verbose",)})
    ]


def test_build_command_omits_a_none_executable(monkeypatch):
    """An omitted executable lets the adapter's own default apply."""
    calls = []

    def fake_build_command(target, **kwargs):
        calls.append((target, kwargs))
        return ["stub"]

    monkeypatch.setattr(shell_adapter, "build_command", fake_build_command)
    reg.build_command("shell", "make test")
    assert calls == [("make test", {"extra_args": ()})]


def test_run_forwards_every_argument_unchanged(monkeypatch):
    calls = []

    def fake_run(target, **kwargs):
        calls.append((target, kwargs))
        return "result"

    monkeypatch.setattr(shell_adapter, "run", fake_run)
    env = {"FOO": "bar"}
    assert reg.run(
        "shell",
        "make test",
        executable="/bin/zsh",
        timeout=7,
        cwd="/tmp",
        env=env,
        extra_args=("--verbose",),
    ) == "result"
    assert calls == [
        (
            "make test",
            {
                "executable": "/bin/zsh",
                "timeout": 7,
                "cwd": "/tmp",
                "env": env,
                "extra_args": ("--verbose",),
            },
        )
    ]


def test_run_omits_none_executable_and_timeout(monkeypatch):
    """Omitted executable and timeout defer to the adapter, never reach it as None."""
    calls = []

    def fake_run(target, **kwargs):
        calls.append((target, kwargs))
        return "result"

    monkeypatch.setattr(shell_adapter, "run", fake_run)
    reg.run("shell", "make test", cwd="/tmp")
    assert calls == [("make test", {"cwd": "/tmp", "env": None, "extra_args": ()})]


def test_run_through_the_shell_command_alias(monkeypatch):
    calls = []

    def fake_run(target, **kwargs):
        calls.append((target, kwargs))
        return "result"

    monkeypatch.setattr(shell_adapter, "run", fake_run)
    assert reg.run(" shell-command ", "make test") == "result"
    assert calls == [("make test", {"cwd": None, "env": None, "extra_args": ()})]
