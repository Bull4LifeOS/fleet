import os
import sys
import time

import pytest

pytest.importorskip("superleader.agent_adapter")

from superleader import aider_adapter as ad


def test_build_command_string_target():
    fake = "/fake/aider"
    cmd = ad.build_command("do the thing", executable=fake)
    assert cmd == [fake, "--message", "do the thing", "--yes"]


def test_build_command_mapping_target():
    fake = "/fake/aider"
    target = {"id": "r1", "title": "Fix bug", "body": "details here"}
    cmd = ad.build_command(target, executable=fake)
    assert cmd == [fake, "--message", "Fix bug\n\ndetails here", "--yes"]


def test_build_command_mapping_title_only():
    fake = "/fake/aider"
    target = {"id": "r1", "title": "Fix bug"}
    cmd = ad.build_command(target, executable=fake)
    assert cmd == [fake, "--message", "Fix bug", "--yes"]


def test_build_command_mapping_body_only():
    fake = "/fake/aider"
    target = {"id": "r1", "body": "details here"}
    cmd = ad.build_command(target, executable=fake)
    assert cmd == [fake, "--message", "details here", "--yes"]


def test_build_command_extra_args():
    fake = "/fake/aider"
    cmd = ad.build_command("prompt", executable=fake, extra_args=["--model", "gpt-4"])
    assert cmd == [fake, "--message", "prompt", "--yes", "--model", "gpt-4"]


def test_build_command_default_executable():
    cmd = ad.build_command("prompt")
    assert cmd[0] == "aider"
    assert cmd[1:4] == ["--message", "prompt", "--yes"]


def _make_exe(tmp_path, body):
    exe = tmp_path / "aider_bin"
    exe.write_text("#!/usr/bin/env python3\n" + body, encoding="utf-8")
    os.chmod(exe, 0o755)
    return str(exe)


def test_successful_run(tmp_path):
    exe = _make_exe(tmp_path, "import sys\nprint('hello out')\nprint('RESULT: done')\nsys.exit(0)\n")
    result = ad.run("do work", executable=exe, timeout=10)
    assert result.status == "done"
    assert result.returncode == 0
    assert "hello out" in result.stdout
    assert result.timed_out is False


def test_failed_run(tmp_path):
    exe = _make_exe(tmp_path, "import sys\nprint('boom', file=sys.stderr)\nsys.exit(2)\n")
    result = ad.run("do work", executable=exe, timeout=10)
    assert result.status == "failed"
    assert result.returncode == 2
    assert "boom" in result.stderr
    assert result.timed_out is False


def test_timeout(tmp_path):
    exe = _make_exe(tmp_path, "import time\nprint('start', flush=True)\ntime.sleep(30)\nprint('RESULT: done')\n")
    start = time.monotonic()
    result = ad.run("do work", executable=exe, timeout=1)
    elapsed = time.monotonic() - start
    assert result.timed_out is True
    assert result.status == "failed"
    assert elapsed < 10
    assert "start" in result.stdout


def test_status_parsing_result_line(tmp_path):
    exe = _make_exe(tmp_path, "import sys\nprint('RESULT: blocked')\nsys.exit(0)\n")
    result = ad.run("do work", executable=exe, timeout=10)
    assert result.status == "blocked"


def test_cwd_and_env(tmp_path):
    exe = _make_exe(tmp_path, "import os, sys\nprint(os.getcwd())\nprint(os.environ.get('FOO'))\n")
    work = tmp_path / "work"
    work.mkdir()
    result = ad.run("do work", executable=exe, timeout=10, cwd=str(work), env={"FOO": "bar", "PATH": os.environ.get("PATH", "")})
    assert str(work) in result.stdout
    assert "bar" in result.stdout


def test_missing_executable():
    result = ad.run("do work", executable="definitely-not-a-real-binary-xyz", timeout=5)
    assert result.status == "failed"
    assert result.returncode is not None
