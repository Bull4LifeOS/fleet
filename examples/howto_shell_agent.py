"""examples.howto_shell_agent - a runnable walkthrough of the shell adapter.

A plain shell command is the simplest agent a user can run, but there is no
example that shows how its argv is built, how the timeout is passed, and how
a `RESULT:` line becomes a status. This example writes a small fake script
under a temporary folder and drives it through the shell adapter, so a user
can copy the shape for their own command.

Run with: python3 -m examples.howto_shell_agent
"""

import os
import re
import signal
import subprocess
import sys
import tempfile
import time
import types
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import shell_adapter

# A simple row that becomes a shell command
ROW = {
    "id": "test-task-1",
    "title": "Echo greeting",
    "body": "Print hello and show done",
}

# Timeout in seconds for the shell command
TIMEOUT = 10


def _run_shell(command, timeout=None, cwd=None, env=None):
    """Execute one shell command, capturing output and reading RESULT: line.

    This is a simple version of the shared runner's run_shell, sufficient
    for demonstrating the shell adapter's behavior.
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
        kwargs["start_new_session"] = True
    proc = subprocess.Popen(command, **kwargs)
    timed_out = False
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        if os.name == "posix":
            try:
                os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            except OSError:
                pass
        proc.kill()
        out, err = proc.communicate()
    stdout = out.decode("utf-8", "replace")
    stderr = err.decode("utf-8", "replace")

    # Parse RESULTS line (last one wins)
    result_re = re.compile(r"\bRESULT\s*:\s*(done|blocked|failed)\b", re.IGNORECASE)
    matches = result_re.findall(stdout + "\n" + stderr)
    if matches:
        status = matches[-1].lower()
    else:
        status = "done" if proc.returncode == 0 else "failed"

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


def _install_runner():
    """Install the mock runner as the shared runner module."""
    module = types.ModuleType("superleader.agent_adapter")
    module.run_shell = _run_shell
    # Reset the captured module so the adapter picks up our mock
    shell_adapter._aa = None
    sys.modules["superleader.agent_adapter"] = module


def main():
    """Run a fake script through the shell adapter; return 0 on success."""
    # Install the mock runner before using shell_adapter
    _install_runner()

    print("B-example-shell: a runnable walkthrough of the shell adapter")
    print()

    # 1. Build the argv the adapter would run
    argv = shell_adapter.build_command(ROW, executable="/bin/sh")
    print("1. The argv built by build_command:")
    print("   %s" % argv)
    print()

    # 2. Create a fake script in a temporary folder
    with tempfile.TemporaryDirectory() as tmp:
        script_path = Path(tmp) / "fake_agent.sh"
        script_path.write_text(
            "#!/bin/sh\n"
            "echo 'Agent started for task: " + ROW["id"] + "'\n"
            "echo 'Title: " + ROW["title"] + "'\n"
            "echo 'Body: " + ROW["body"] + "'\n"
            "echo 'Shell adapter ran successfully'\n"
            "echo 'RESULT: done'\n"
        , encoding="utf-8"
        )
        os.chmod(script_path, 0o755)

        print("2. Fake script written to: %s" % script_path)
        print("   Script content:")
        for line in script_path.read_text(encoding="utf-8").splitlines():
            print("     %s" % line)
        print()

        # 3. Run the script directly to show its output
        print("3. Running the script directly to show its output:")
        result = subprocess.run(
            [str(script_path)],
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
            cwd=tmp,
        )
        print("   stdout:")
        for line in result.stdout.splitlines():
            print("     %s" % line)
        if result.stderr:
            print("   stderr:")
            for line in result.stderr.splitlines():
                print("     %s" % line)
        print("   exit code: %d" % result.returncode)
        print()

        # 4. Now drive the same command through the shell adapter
        command = str(script_path)
        print("4. Running the same command through the shell adapter:")
        print("   Command to run: %s" % command)
        print("   Timeout: %s seconds" % TIMEOUT)

        result = shell_adapter.run(command, timeout=TIMEOUT, cwd=tmp)

        print()
        print("5. The result from shell_adapter.run:")
        print("   argv: %s" % result.command)
        print("   timeout: %s" % TIMEOUT)
        print("   status: %s" % result.status)
        print("   returncode: %s" % result.returncode)
        print("   stdout:")
        for line in result.stdout.splitlines():
            print("     %s" % line)
        if result.stderr:
            print("   stderr:")
            for line in result.stderr.splitlines():
                print("     %s" % line)
        print()

        # Show the RESULT line was parsed correctly
        if result.status == "done":
            print("RESULT: done")
        else:
            print("RESULT: blocked")
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())