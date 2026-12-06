import os
import sys

import pytest

agent_adapter = pytest.importorskip("superleader.agent_adapter")
from superleader import codex_adapter


def _make_script(tmp_path, body):
    path = tmp_path / "fake_codex.py"
    path.write_text("#!/usr/bin/env python3\n" + body)
    path.chmod(0o755)
    return path


def test_build_command_string():
    assert codex_adapter.build_command("do the thing") == [
        "codex", "exec", "do the thing",
    ]


def test_build_command_mapping():
    target = {"id": "r1", "title": "Fix bug", "body": "details here"}
    cmd = codex_adapter.build_command(target)
    assert cmd[0] == "codex"
    assert cmd[1] == "exec"
    assert "Fix bug" in cmd[2]
    assert "details here" in cmd[2]


def test_build_command_extra_args():
    assert codex_adapter.build_command("prompt", executable="codex", extra_args=["--foo", "bar"]) == [
        "codex", "exec", "prompt", "--foo", "bar",
    ]


def test_run_success(tmp_path):
    script = _make_script(tmp_path, "import sys\nprint('RESULT: done')\nsys.exit(0)\n")
    result = codex_adapter.run("hello", executable=str(script), timeout=5)
    assert result.status == "done"
    assert result.returncode == 0
    assert result.timed_out is False
    assert "RESULT: done" in result.stdout


def test_run_failure(tmp_path):
    script = _make_script(tmp_path, "import sys\nprint('boom', file=sys.stderr)\nsys.exit(2)\n")
    result = codex_adapter.run("hello", executable=str(script), timeout=5)
    assert result.status == "failed"
    assert result.returncode == 2
    assert result.timed_out is False


def test_run_blocked_status(tmp_path):
    script = _make_script(tmp_path, "import sys\nprint('RESULT: blocked')\nsys.exit(0)\n")
    result = codex_adapter.run("hello", executable=str(script), timeout=5)
    assert result.status == "blocked"


def test_run_timeout(tmp_path):
    script = _make_script(tmp_path, "import time\nprint('start', flush=True)\ntime.sleep(10)\n")
    result = codex_adapter.run("hello", executable=str(script), timeout=0.2)
    assert result.timed_out is True
    assert result.status == "failed"


def test_run_mapping_target(tmp_path):
    script = _make_script(tmp_path, "import sys\nprint('RESULT: done')\nsys.exit(0)\n")
    target = {"title": "Do it", "body": "please"}
    result = codex_adapter.run(target, executable=str(script), timeout=5)
    assert result.status == "done"


def test_run_cwd_env(tmp_path):
    script = _make_script(tmp_path, "import os, sys\nprint(os.getcwd())\nprint(os.environ.get('FOO'))\nsys.exit(0)\n")
    result = codex_adapter.run("hi", executable=str(script), timeout=5, cwd=str(tmp_path), env={**os.environ, "FOO": "bar"})
    assert result.returncode == 0
