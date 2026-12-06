import os
import sys
import time

import pytest

aa = pytest.importorskip("superleader.agent_adapter")
from superleader import claude_adapter as ca


def _script(tmp_path, body):
    path = tmp_path / "fake_claude.py"
    path.write_text(body, encoding="utf-8")
    return path


def test_import_skips_without_agent_adapter():
    # The module under test is importable only when the shared runner exists.
    assert ca is not None


def test_build_command_string():
    fake = "/bin/fake-claude"
    assert ca.build_command("do the thing", executable=fake) == [fake, "-p", "do the thing"]


def test_build_command_mapping():
    fake = "/bin/fake-claude"
    target = {"id": "r1", "title": "Fix bug", "body": "details here"}
    cmd = ca.build_command(target, executable=fake)
    assert cmd[0] == fake
    assert cmd[1] == "-p"
    assert "Fix bug" in cmd[2]
    assert "details here" in cmd[2]
    assert cmd[2] == "Fix bug\n\ndetails here"


def test_build_command_extra_args():
    fake = "/bin/fake-claude"
    cmd = ca.build_command("prompt", executable=fake, extra_args=("--model", "x"))
    assert cmd == [fake, "-p", "prompt", "--model", "x"]


def test_run_success_with_fake_executable(tmp_path):
    # Create a fake executable that ignores argv and prints success.
    fake = tmp_path / "fake_claude"
    fake.write_text(
        "#!/usr/bin/env python3\n"
        "import sys\n"
        "print('claude ran')\n"
        "print('RESULT: done')\n"
        "sys.exit(0)\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)
    result = ca.run("do work", executable=str(fake), timeout=10)
    assert result.status == "done"
    assert result.returncode == 0
    assert "claude ran" in result.stdout
    assert result.timed_out is False
    assert result.command == ca.build_command("do work", executable=str(fake))


def test_run_failed(tmp_path):
    fake = tmp_path / "fake_claude"
    fake.write_text(
        "#!/usr/bin/env python3\n"
        "import sys\n"
        "print('boom', file=sys.stderr)\n"
        "print('RESULT: failed')\n"
        "sys.exit(2)\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)
    result = ca.run("do work", executable=str(fake), timeout=10)
    assert result.status == "failed"
    assert result.returncode == 2
    assert "boom" in result.stderr


def test_run_blocked_overrides_exit_code(tmp_path):
    fake = tmp_path / "fake_claude"
    fake.write_text(
        "#!/usr/bin/env python3\n"
        "import sys\n"
        "print('RESULT: blocked')\n"
        "sys.exit(5)\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)
    result = ca.run({"title": "t", "body": "b"}, executable=str(fake), timeout=10)
    assert result.status == "blocked"
    assert result.returncode == 5


def test_run_timeout(tmp_path):
    fake = tmp_path / "fake_claude"
    fake.write_text(
        "#!/usr/bin/env python3\n"
        "import time, sys\n"
        "print('start', flush=True)\n"
        "time.sleep(30)\n"
        "print('RESULT: done')\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)
    start = time.monotonic()
    result = ca.run("do work", executable=str(fake), timeout=1)
    elapsed = time.monotonic() - start
    assert result.timed_out is True
    assert result.status == "failed"
    assert elapsed < 10
    assert "start" in result.stdout


def test_run_cwd_and_env(tmp_path):
    work = tmp_path / "work"
    work.mkdir()
    fake = tmp_path / "fake_claude"
    fake.write_text(
        "#!/usr/bin/env python3\n"
        "import os, sys\n"
        "print(os.getcwd())\n"
        "print(os.environ.get('FOO'))\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)
    result = ca.run("do work", executable=str(fake), timeout=10, cwd=str(work), env={"FOO": "bar", "PATH": os.environ.get("PATH", "")})
    assert str(work) in result.stdout
    assert "bar" in result.stdout
