"""Tests for ``superleader.shell_adapter``.

The shared runner (``superleader.agent_adapter``) is its own board row and
may not be installed in this tree, so a shell-running double stands in for
it: it really starts every command, captures the two streams separately,
reads the ``RESULT:`` line with the exit code as the fallback and kills the
whole process group on a timeout -- the contract this adapter depends on.
Every command used here is a fake one (``echo`` / ``sleep``), so no real
agent is started and no network is touched.
"""

import importlib.util
import os
import re
import signal
import subprocess
import sys
import time
import types

import pytest

from superleader import shell_adapter as sa

# The same RESULT-line contract the shared runner implements: the last
# matching line wins, and with no such line the exit code decides.
_RESULT_RE = re.compile(r"\bRESULT\s*:\s*(done|blocked|failed)\b", re.IGNORECASE)


def _status(output, returncode):
    """Return the status a ``RESULT:`` line gives, or the exit code's."""
    matches = _RESULT_RE.findall(output or "")
    if matches:
        return matches[-1].lower()
    return "done" if returncode == 0 else "failed"


def _kill_group(proc):
    """Kill the child with its descendants, so a timeout leaves nothing behind."""
    if os.name == "posix":
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            return
        except OSError:
            pass
    proc.kill()


def _run_shell(command, timeout=None, cwd=None, env=None):
    """Execute one shell command the way the shared runner's run_shell does.

    Output is captured separately, a timeout kills the process group (the
    grandchild holding the pipe open would otherwise block the capture), and
    the ``RESULT:`` line overrides the exit code, which is the fallback.
    """
    started = time.monotonic()
    kwargs = {
        "shell": True,
        "stdout": subprocess.PIPE,
        "stderr": subprocess.PIPE,
        "cwd": cwd,
        "env": env,
    }
    if os.name == "posix":
        # Own session, so the timeout can kill the grandchildren too.
        kwargs["start_new_session"] = True
    proc = subprocess.Popen(command, **kwargs)
    timed_out = False
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        _kill_group(proc)
        out, err = proc.communicate()
    stdout = out.decode("utf-8", "replace")
    stderr = err.decode("utf-8", "replace")
    status = _status(stdout + "\n" + stderr, proc.returncode)
    if timed_out:
        status = "failed"
    return types.SimpleNamespace(
        status=status,
        returncode=proc.returncode,
        stdout=stdout,
        stderr=stderr,
        command=[command],
        duration=time.monotonic() - started,
        timed_out=timed_out,
    )


@pytest.fixture
def runner(monkeypatch):
    """Install the shell-running double as the shared runner; return its calls.

    The handle the adapter captured at import time is rewound first, because
    this row lands while the real runner row is still open, and the double
    is registered in ``sys.modules`` where the adapter's lazy lookup finds it.
    """
    calls = []

    def fake_run_shell(command, timeout=None, cwd=None, env=None):
        calls.append({"command": command, "timeout": timeout, "cwd": cwd, "env": env})
        return _run_shell(command, timeout=timeout, cwd=cwd, env=env)

    module = types.ModuleType("superleader.agent_adapter")
    module.run_shell = fake_run_shell
    monkeypatch.setattr(sa, "_aa", None)
    monkeypatch.setitem(sys.modules, "superleader.agent_adapter", module)
    return calls


def test_build_command_from_a_prompt_string(runner):
    """A prompt string is the shell command itself, in an sh argv.

    The adapter reports the same shape the CLI adapters do -- a list of
    strings -- so a lead reads ``sh -c <command>`` and knows what will run.
    """
    assert sa.build_command("echo hello") == ["sh", "-c", "echo hello"]


def test_build_command_from_a_row_mapping(runner):
    """A row mapping becomes its command from title and body, then its id.

    A plain shell command's prompt is built like the other adapters build
    theirs, so the five adapters are interchangeable to their callers.
    """
    assert sa.build_command({"title": "Fix bug", "body": "make test"}) == [
        "sh",
        "-c",
        "Fix bug\n\nmake test",
    ]
    assert sa.build_command({"id": "row-9"})[2] == "row-9"
    assert sa.build_command({"prompt": "run it"})[2] == "run it"
    assert sa.build_command({"title": "T", "body": "  "})[2] == "T"


def test_build_command_extra_args_join_into_the_command(runner):
    """Extra args extend the command line, not the sh argv's own arguments.

    After ``-c <command>``, further argv elements become the script's
    positional parameters, so flags the lead adds belong in the command.
    """
    assert sa.build_command("make test", extra_args=("--verbose", "-j2")) == [
        "sh",
        "-c",
        "make test --verbose -j2",
    ]
    assert sa.build_command("", extra_args=("--verbose",))[2] == "--verbose"
    assert sa.build_command("make test", extra_args=None) == ["sh", "-c", "make test"]


def test_build_command_with_a_named_shell(runner):
    """A named executable is reported as argv[0] for a lead's own shell."""
    assert sa.build_command("echo hi", executable="/bin/bash") == [
        "/bin/bash",
        "-c",
        "echo hi",
    ]


def test_build_command_never_crashes_on_messy_targets(runner):
    """Messy rows degrade to plain strings instead of a traceback.

    A row from a user's board may be empty, absent, wrongly typed or hold
    bytes; every result is three strings, because a non-string in argv
    could only fail later inside the runner.
    """
    for target in (None, {}, 42, b"make test", "", {"title": None}):
        argv = sa.build_command(target)
        assert isinstance(argv, list)
        assert len(argv) == 3
        assert argv[0] == "sh"
        assert argv[1] == "-c"
        assert isinstance(argv[2], str)
    assert sa.build_command(b"make test")[2] == "make test"
    assert sa.build_command(42)[2] == "42"
    assert sa.build_command({})[2] == ""


def test_run_done_result_line(runner):
    """A command printing a done RESULT line reports done, with its output.

    This is the ordinary case: the lead's command runs, prints one final
    line, and the adapter hands the runner's result back unchanged.
    """
    result = sa.run("echo shell-ran; echo 'RESULT: done'", timeout=10)
    assert result.status == "done"
    assert result.returncode == 0
    assert "shell-ran" in result.stdout
    assert result.timed_out is False
    assert result.command == ["echo shell-ran; echo 'RESULT: done'"]
    assert runner[-1]["timeout"] == 10


def test_run_zero_exit_without_result_line_is_done(runner):
    """A plain command that succeeds is done even with no RESULT line.

    Most shell commands (``make test``) print no RESULT line, and the exit
    code is their verdict, so the adapter must not require the line.
    """
    result = sa.run("echo all-good", timeout=10)
    assert result.status == "done"
    assert result.returncode == 0
    assert "all-good" in result.stdout


def test_run_nonzero_exit_is_failed(runner):
    """A non-zero exit with no RESULT line is a failed run, not an exception.

    The exit code is the fallback verdict, so a broken command reaches the
    lead as a failed status it can act on, with its stderr kept.
    """
    result = sa.run("echo oops >&2; exit 4", timeout=10)
    assert result.status == "failed"
    assert result.returncode == 4
    assert "oops" in result.stderr
    assert result.timed_out is False


def test_run_blocked_result_line_overrides_exit_code(runner):
    """A blocked RESULT line wins over a non-zero exit.

    A command reports its own blocked or failed outcome; the exit code
    alone would report that as merely failed and lose the distinction.
    """
    result = sa.run("echo 'RESULT: blocked'; exit 5", timeout=10)
    assert result.status == "blocked"
    assert result.returncode == 5


def test_run_timeout_is_failed_and_returns_promptly(runner):
    """A hung command is a failed, timed-out result that returns quickly.

    The lead sets the timeout, so the run must come back in about that long
    with the output captured so far instead of blocking the wake loop.
    """
    started = time.monotonic()
    result = sa.run("echo start; sleep 30", timeout=1)
    elapsed = time.monotonic() - started
    assert result.timed_out is True
    assert result.status == "failed"
    assert elapsed < 10
    assert "start" in result.stdout
    assert runner[-1]["timeout"] == 1


def test_run_row_prompt_and_extra_args_reach_the_shell(runner):
    """The command handed to the runner is the one build_command reports.

    One source of truth: what the argv shows is exactly what the shell runs.
    """
    target = {"title": "Fix bug", "body": "make test"}
    sa.run(target, extra_args=("--verbose",), timeout=10)
    assert runner[-1]["command"] == "Fix bug\n\nmake test --verbose"
    assert runner[-1]["command"] == sa.build_command(target, extra_args=("--verbose",))[2]


def test_run_cwd_and_env_reach_the_shell(runner):
    """cwd and env are passed to the runner, not applied by the adapter.

    The shared runner owns the child's environment; the adapter only
    forwards what the lead asked for, unchanged.
    """
    result = sa.run("pwd; echo $FOO", timeout=10, cwd="/tmp", env={"FOO": "bar"})
    assert "/tmp" in result.stdout
    assert "bar" in result.stdout
    assert runner[-1]["cwd"] == "/tmp"
    assert runner[-1]["env"] == {"FOO": "bar"}


def test_run_without_a_runner_raises_one_clear_error(monkeypatch):
    """No shared runner means one clear RuntimeError, not an AttributeError.

    The runner is its own row in this fleet, so the adapter can be asked to
    run before it lands; the error names the missing module.
    """
    if importlib.util.find_spec("superleader.agent_adapter") is not None:
        pytest.skip("the shared runner is installed, so there is no missing case")
    monkeypatch.setattr(sa, "_aa", None)
    monkeypatch.delitem(sys.modules, "superleader.agent_adapter", raising=False)
    monkeypatch.delitem(sys.modules, "agent_adapter", raising=False)
    with pytest.raises(RuntimeError, match="agent_adapter"):
        sa.run("echo hi")


def test_run_with_a_runner_without_run_shell_raises_one_clear_error(monkeypatch):
    """A runner module lacking run_shell reports the same missing dependency.

    A half-landed runner must not surface as a bare AttributeError from
    inside the call.
    """
    monkeypatch.setattr(sa, "_aa", types.SimpleNamespace())
    with pytest.raises(RuntimeError, match="run_shell"):
        sa.run("echo hi")