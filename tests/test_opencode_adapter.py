import os
import sys
import time

import pytest

aa = pytest.importorskip("superleader.agent_adapter")
from superleader import opencode_adapter as oa


def _script(tmp_path, body):
    path = tmp_path / "fake_opencode"
    path.write_text(body, encoding="utf-8")
    path.chmod(0o755)
    return path


def test_import_skips_without_agent_adapter():
    assert oa is not None


def test_build_command_string():
    fake = "/bin/fake-opencode"
    assert oa.build_command("do the thing", executable=fake) == [fake, "run", "do the thing"]


def test_build_command_default_executable():
    assert oa.build_command("do the thing") == ["opencode", "run", "do the thing"]


def test_build_command_mapping():
    fake = "/bin/fake-opencode"
    target = {"id": "r1", "title": "Fix bug", "body": "details here"}
    cmd = oa.build_command(target, executable=fake)
    assert cmd[0] == fake
    assert cmd[1] == "run"
    assert "Fix bug" in cmd[2]
    assert "details here" in cmd[2]
    assert cmd[2] == "Fix bug\n\ndetails here"


def test_build_command_extra_args():
    fake = "/bin/fake-opencode"
    cmd = oa.build_command("prompt", executable=fake, extra_args=("--foo", "bar"))
    assert cmd == [fake, "run", "prompt", "--foo", "bar"]


def test_run_success_with_fake_executable(tmp_path):
    fake = _script(
        tmp_path,
        "#!/usr/bin/env python3\n"
        "import sys\n"
        "print('opencode ran')\n"
        "print('RESULT: done')\n"
        "sys.exit(0)\n",
    )
    result = oa.run("do work", executable=str(fake), timeout=10)
    assert result.status == "done"
    assert result.returncode == 0
    assert "opencode ran" in result.stdout
    assert result.timed_out is False
    assert result.command == oa.build_command("do work", executable=str(fake))


def test_run_failed(tmp_path):
    fake = _script(
        tmp_path,
        "#!/usr/bin/env python3\n"
        "import sys\n"
        "print('boom', file=sys.stderr)\n"
        "print('RESULT: failed')\n"
        "sys.exit(2)\n",
    )
    result = oa.run("do work", executable=str(fake), timeout=10)
    assert result.status == "failed"
    assert result.returncode == 2
    assert "boom" in result.stderr


def test_run_blocked_overrides_exit_code(tmp_path):
    fake = _script(
        tmp_path,
        "#!/usr/bin/env python3\n"
        "import sys\n"
        "print('RESULT: blocked')\n"
        "sys.exit(5)\n",
    )
    result = oa.run({"title": "t", "body": "b"}, executable=str(fake), timeout=10)
    assert result.status == "blocked"
    assert result.returncode == 5


def test_run_timeout(tmp_path):
    fake = _script(
        tmp_path,
        "#!/usr/bin/env python3\n"
        "import time, sys\n"
        "print('start', flush=True)\n"
        "time.sleep(30)\n"
        "print('RESULT: done')\n",
    )
    start = time.monotonic()
    result = oa.run("do work", executable=str(fake), timeout=1)
    elapsed = time.monotonic() - start
    assert result.timed_out is True
    assert result.status == "failed"
    assert elapsed < 10
    assert "start" in result.stdout


def test_run_cwd_and_env(tmp_path):
    work = tmp_path / "work"
    work.mkdir()
    fake = _script(
        tmp_path,
        "#!/usr/bin/env python3\n"
        "import os, sys\n"
        "print(os.getcwd())\n"
        "print(os.environ.get('FOO'))\n",
    )
    result = oa.run("do work", executable=str(fake), timeout=10, cwd=str(work), env={"FOO": "bar", "PATH": os.environ.get("PATH", "")})
    assert str(work) in result.stdout
    assert "bar" in result.stdout


def test_status_parsing(tmp_path):
    fake = _script(
        tmp_path,
        "#!/usr/bin/env python3\n"
        "import sys\n"
        "print('RESULT: blocked')\n"
        "sys.exit(0)\n",
    )
    result = oa.run("do work", executable=str(fake), timeout=10)
    assert result.status == "blocked"