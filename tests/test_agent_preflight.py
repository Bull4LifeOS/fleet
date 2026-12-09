"""Tests for ``superleader.agent_preflight``.

A lead must learn that an agent's executable is missing before a run starts
it, instead of from a raw ``OSError`` inside the process layer. These tests
pin the preflight answer for a fake executable found on ``PATH``, a missing
name reported as not ok, the adapter's own default executable, and an
unknown adapter name raising the registry's ``ValueError`` without starting
any process.
"""

import os
import subprocess
import sys

import pytest

from superleader import agent_preflight, agent_registry


def _fake_agent(folder, name, marker=None):
    """Write an executable Python script into ``folder`` and return its path.

    When ``marker`` is given the script writes that file if it is ever
    started, so a preflight test can prove the check did not run it.
    """
    path = folder / name
    body = "#!" + sys.executable + "\n"
    if marker is not None:
        body += "open(%r, 'w').write('ran')\n" % str(marker)
    path.write_text(body, encoding="utf-8")
    path.chmod(0o755)
    return path


def test_resolve_returns_the_adapter_default_executable():
    assert agent_preflight.resolve("opencode") == "opencode"
    assert agent_preflight.resolve("  Claude-Code ") == "claude"
    assert agent_preflight.resolve("codex") == "codex"
    assert agent_preflight.resolve("aider") == "aider"


def test_resolve_uses_an_explicit_executable():
    assert agent_preflight.resolve("opencode", executable="/tmp/other-agent") == (
        "/tmp/other-agent"
    )


def test_fake_executable_on_path_is_ok_and_is_not_started(tmp_path, monkeypatch):
    marker = tmp_path / "started"
    fake = _fake_agent(tmp_path, "opencode", marker=marker)
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ.get("PATH", ""))

    report = agent_preflight.preflight("opencode")

    assert report["ok"] is True
    assert report["name"] == "opencode"
    assert report["executable"] == "opencode"
    assert report["path"] == str(fake)
    assert report["why"] == ""
    assert not marker.exists(), "preflight must not start the executable"


def test_missing_executable_is_reported_as_not_ok(tmp_path, monkeypatch):
    monkeypatch.setenv("PATH", str(tmp_path))

    report = agent_preflight.preflight("opencode")

    assert report["ok"] is False
    assert report["name"] == "opencode"
    assert report["executable"] == "opencode"
    assert report["path"] is None
    assert "opencode" in report["why"]


def test_check_is_the_same_preflight_answer(tmp_path, monkeypatch):
    monkeypatch.setenv("PATH", str(tmp_path))
    assert agent_preflight.check("claude") == agent_preflight.preflight("claude")


def test_unknown_adapter_raises_value_error_and_starts_nothing(monkeypatch):
    started = []

    def _start(*args, **kwargs):
        started.append((args, kwargs))
        raise AssertionError("a process was started")

    monkeypatch.setattr(agent_registry, "run", _start)
    monkeypatch.setattr(subprocess, "run", _start)
    monkeypatch.setattr(subprocess, "Popen", _start)
    monkeypatch.setattr(os, "system", _start)
    monkeypatch.setattr(os, "execv", _start)

    with pytest.raises(ValueError) as excinfo:
        agent_preflight.preflight("not-an-agent")

    message = str(excinfo.value)
    assert "not-an-agent" in message
    for known in agent_registry.list_names():
        assert known in message
    assert started == []
