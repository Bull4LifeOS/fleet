"""Edge-case tests for ``superleader.agent_adapter``.

These cover the messy inputs a lead agent meets when driving the shared
runner: empty argv, missing executables, and ``timeout=None`` default
behaviour. Every process test uses a fake executable written into
``tmp_path``; no real agent runs and no network is touched.
"""

import os
import sys
import time

import pytest

aa = pytest.importorskip("superleader.agent_adapter")


def _fake(tmp_path, body, name="fake_agent"):
    path = tmp_path / name
    path.write_text("#!" + sys.executable + "\n" + body, encoding="utf-8")
    path.chmod(0o755)
    return path


def test_run_command_empty_argv_is_failed(tmp_path):
    result = aa.run_command([], timeout=5)
    assert result.status == "failed"
    assert result.returncode is not None
    assert result.timed_out is False
    assert result.stdout == ""
    assert result.command == []


def test_run_command_empty_argv_with_none_timeout_is_failed():
    result = aa.run_command([], timeout=None)
    assert result.status == "failed"
    assert result.returncode is not None
    assert result.timed_out is False


def test_run_command_missing_executable_is_failed(tmp_path):
    argv = ["definitely-not-a-real-binary-xyz-123"]
    result = aa.run_command(argv, timeout=5)
    assert result.status == "failed"
    assert result.returncode is not None
    assert result.returncode != 0
    assert result.timed_out is False
    assert result.command == argv
    assert result.stderr != ""


def test_run_command_missing_executable_with_none_timeout(tmp_path):
    argv = ["definitely-not-a-real-binary-xyz-123"]
    result = aa.run_command(argv, timeout=None)
    assert result.status == "failed"
    assert result.returncode is not None
    assert result.timed_out is False
    assert result.stderr != ""


def test_run_command_none_timeout_uses_default_and_completes(tmp_path):
    fake = _fake(tmp_path, "print('quick')\nprint('RESULT: done')\n")
    result = aa.run_command([str(fake)], timeout=None)
    assert result.status == "done"
    assert result.timed_out is False
    assert result.returncode == 0
    assert "quick" in result.stdout


def test_run_shell_empty_command_is_failed():
    result = aa.run_shell("", timeout=5)
    assert result.status == "failed"
    assert result.returncode is not None
    assert result.timed_out is False


def test_run_shell_missing_command_is_failed():
    # A shell command that cannot be found inside the shell.
    result = aa.run_shell("definitely-not-a-real-binary-xyz-123", timeout=5)
    assert result.status == "failed"
    assert result.returncode is not None
    assert result.timed_out is False


def test_run_shell_none_timeout_completes(tmp_path):
    result = aa.run_shell("echo hello-edge", timeout=None)
    assert result.status == "done"
    assert result.timed_out is False
    assert "hello-edge" in result.stdout


def test_agent_result_positional_and_keyword():
    result = aa.AgentResult(
        status="done",
        returncode=0,
        stdout="o",
        stderr="e",
        command=["x"],
        duration=1.0,
        timed_out=False,
    )
    assert result.status == "done"
    assert aa.AgentResult("blocked", 5, "out", "err", ["fake"], 0.25, True).timed_out is True


def test_parse_status_empty_and_missing():
    assert aa.parse_status("", 0) == "done"
    assert aa.parse_status("", 7) == "failed"
    assert aa.parse_status("no result", 0) == "done"
    assert aa.parse_status("no result", 2) == "failed"


def test_default_timeout_constant():
    assert aa.DEFAULT_TIMEOUT > 0
