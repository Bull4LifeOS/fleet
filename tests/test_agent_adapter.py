"""Tests for ``superleader.agent_adapter``.

Every process test runs a fake executable (a small Python script written
into ``tmp_path``); no real agent is started and no network is touched.
The shared runner is what every headless agent adapter builds on, so these
tests pin the contract they all rely on: output is captured separately,
a ``RESULT:`` line wins over the exit code, the exit code is the fallback,
and a timeout means ``failed`` with the whole process group killed.
"""

import os
import sys
import time

import pytest

aa = pytest.importorskip("superleader.agent_adapter")


def _fake(tmp_path, body, name="fake_agent"):
    """Write a small executable Python script and return its path."""
    path = tmp_path / name
    path.write_text("#!" + sys.executable + "\n" + body, encoding="utf-8")
    path.chmod(0o755)
    return path


def test_successful_run(tmp_path):
    fake = _fake(
        tmp_path,
        "import sys\n"
        "print('agent ran')\n"
        "print('RESULT: done')\n"
        "sys.exit(0)\n",
    )
    argv = [str(fake), "do work"]
    result = aa.run_command(argv, timeout=10)
    assert result.status == "done"
    assert result.returncode == 0
    assert "agent ran" in result.stdout
    assert result.stderr == ""
    assert result.timed_out is False
    assert result.command == argv
    assert isinstance(result.duration, float)
    assert 0 <= result.duration < 10


def test_zero_exit_without_result_line_is_done(tmp_path):
    fake = _fake(tmp_path, "print('all good')\n")
    result = aa.run_command([str(fake)], timeout=10)
    assert result.status == "done"
    assert result.returncode == 0
    assert "all good" in result.stdout
    assert result.timed_out is False


def test_nonzero_exit_without_result_line_is_failed(tmp_path):
    fake = _fake(
        tmp_path,
        "import sys\nprint('boom', file=sys.stderr)\nsys.exit(3)\n",
    )
    result = aa.run_command([str(fake)], timeout=10)
    assert result.status == "failed"
    assert result.returncode == 3
    assert "boom" in result.stderr
    assert result.stdout == ""
    assert result.timed_out is False


def test_result_line_overrides_exit_code(tmp_path):
    fake = _fake(
        tmp_path,
        "import sys\nprint('RESULT: blocked')\nsys.exit(5)\n",
    )
    result = aa.run_command([str(fake)], timeout=10)
    assert result.status == "blocked"
    assert result.returncode == 5


def test_result_line_overrides_zero_exit_code(tmp_path):
    fake = _fake(
        tmp_path,
        "import sys\nprint('RESULT: failed')\nsys.exit(0)\n",
    )
    result = aa.run_command([str(fake)], timeout=10)
    assert result.status == "failed"
    assert result.returncode == 0


def test_result_line_on_stderr_counted(tmp_path):
    fake = _fake(
        tmp_path,
        "import sys\n"
        "print('working')\n"
        "print('RESULT: blocked', file=sys.stderr)\n"
        "sys.exit(0)\n",
    )
    result = aa.run_command([str(fake)], timeout=10)
    assert result.status == "blocked"
    assert "working" in result.stdout
    assert "RESULT: blocked" in result.stderr


def test_output_capture_keeps_stdout_and_stderr_separate(tmp_path):
    fake = _fake(
        tmp_path,
        "import sys\n"
        "print('out-line')\n"
        "print('err-line', file=sys.stderr)\n"
        "print('RESULT: done')\n",
    )
    result = aa.run_command([str(fake)], timeout=10)
    assert result.status == "done"
    assert "out-line" in result.stdout
    assert "err-line" not in result.stdout
    assert "err-line" in result.stderr
    assert "out-line" not in result.stderr


def test_timeout_is_failed_and_reports_partial_output(tmp_path):
    fake = _fake(
        tmp_path,
        "import time\n"
        "print('start', flush=True)\n"
        "time.sleep(30)\n"
        "print('RESULT: done')\n",
    )
    started = time.monotonic()
    result = aa.run_command([str(fake)], timeout=1)
    elapsed = time.monotonic() - started
    assert result.timed_out is True
    assert result.status == "failed"
    assert result.returncode is not None
    assert result.returncode != 0
    assert "start" in result.stdout
    assert elapsed < 10
    assert result.duration < 10


@pytest.mark.skipif(os.name != "posix", reason="process groups are POSIX")
def test_timeout_kills_whole_process_group(tmp_path):
    marker = tmp_path / "grandchild-wrote-this"
    child_code = (
        "import time\n"
        "time.sleep(1.5)\n"
        "open(%r, 'w').write('x')\n" % str(marker)
    )
    fake = _fake(
        tmp_path,
        "import subprocess, sys, time\n"
        "subprocess.Popen([sys.executable, '-c', %r])\n"
        "print('start', flush=True)\n"
        "time.sleep(30)\n" % child_code,
    )
    result = aa.run_command([str(fake)], timeout=1)
    assert result.timed_out is True
    assert result.status == "failed"
    # Give a surviving grandchild ample time to write the marker.
    time.sleep(2.5)
    assert not marker.exists()


def test_parse_status_result_line_wins():
    assert aa.parse_status("working\nRESULT: done\n", 2) == "done"
    assert aa.parse_status("RESULT: blocked", 0) == "blocked"
    assert aa.parse_status("RESULT: failed", 0) == "failed"
    assert aa.parse_status("RESULT: DONE", 1) == "done"


def test_parse_status_falls_back_to_exit_code():
    assert aa.parse_status("no result line", 0) == "done"
    assert aa.parse_status("no result line", 1) == "failed"
    assert aa.parse_status("", 0) == "done"
    assert aa.parse_status("", 7) == "failed"


def test_cwd_and_env_are_passed_to_child(tmp_path):
    work = tmp_path / "work"
    work.mkdir()
    fake = _fake(
        tmp_path,
        "import os\nprint(os.getcwd())\nprint(os.environ.get('FOO'))\n",
    )
    env = {"FOO": "bar", "PATH": os.environ.get("PATH", "")}
    result = aa.run_command([str(fake)], timeout=10, cwd=str(work), env=env)
    assert result.returncode == 0
    assert str(work) in result.stdout
    assert "bar" in result.stdout


def test_missing_executable_is_failed_not_raised():
    argv = ["definitely-not-a-real-binary-xyz"]
    result = aa.run_command(argv, timeout=5)
    assert result.status == "failed"
    assert result.returncode is not None
    assert result.returncode != 0
    assert result.timed_out is False
    assert result.command == argv
    assert result.stderr != ""


def test_empty_command_is_failed_not_raised():
    result = aa.run_command([], timeout=5)
    assert result.status == "failed"
    assert result.returncode is not None
    assert result.timed_out is False


def test_none_timeout_uses_default_and_completes(tmp_path):
    # Adapters that defer to the runner pass timeout=None through.
    fake = _fake(tmp_path, "print('quick')\nprint('RESULT: done')\n")
    result = aa.run_command([str(fake)], timeout=None)
    assert result.status == "done"
    assert result.timed_out is False


def test_run_shell_runs_a_shell_command():
    result = aa.run_shell("echo hello-from-shell", timeout=10)
    assert result.status == "done"
    assert result.returncode == 0
    assert "hello-from-shell" in result.stdout
    assert result.timed_out is False


def test_run_shell_supports_pipes_and_result_line():
    result = aa.run_shell(
        "printf 'abc\\n' | tr a-z A-Z; echo 'RESULT: done'", timeout=10
    )
    assert result.status == "done"
    assert "ABC" in result.stdout


def test_run_shell_nonzero_exit_is_failed():
    result = aa.run_shell("echo oops >&2; exit 4", timeout=10)
    assert result.status == "failed"
    assert result.returncode == 4
    assert "oops" in result.stderr


def test_agent_result_fields():
    result = aa.AgentResult(
        status="blocked",
        returncode=5,
        stdout="out",
        stderr="err",
        command=["fake"],
        duration=0.25,
        timed_out=False,
    )
    assert result.status == "blocked"
    assert result.returncode == 5
    assert result.stdout == "out"
    assert result.stderr == "err"
    assert result.command == ["fake"]
    assert result.duration == 0.25
    assert result.timed_out is False
    positional = aa.AgentResult("done", 0, "o", "e", ["x"], 1.5, True)
    assert positional.status == "done"
    assert positional.timed_out is True
