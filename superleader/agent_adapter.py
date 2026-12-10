"""superleader.agent_adapter - shared runner for headless agent commands.

Every headless adapter (codex, claude, opencode, aider, shell) turns a row
into an argv list and then hands it to this module, which is the single
place that actually spawns a process. Centralising the process handling
here means timeouts, output capture and status derivation are identical for
every agent, and an adapter never has to reimplement ``subprocess`` plumbing.

The runner enforces a timeout on every run (killing the whole process
group on POSIX so a hung grandchild cannot outlive the run), captures
stdout and stderr as separate streams, and derives the ``done`` /
``blocked`` / ``failed`` status from a ``RESULT:`` line when one is
present, falling back to the exit code otherwise.
"""

import os
import re
import signal
import subprocess
import time
from dataclasses import dataclass
from typing import Any, List, Optional

__all__ = [
    "DEFAULT_TIMEOUT",
    "AgentResult",
    "run_command",
    "run_shell",
    "parse_status",
]

#: Timeout (seconds) used when the caller passes ``timeout=None``. A run
#: always ends up with an explicit timeout so a hung agent cannot wait
#: forever; adapters and ``agent_run`` already normalise ``None`` to their
#: own default, but the runner keeps its own so direct callers are safe.
DEFAULT_TIMEOUT = 300


# Matches a ``RESULT: <status>`` line anywhere in the captured output. The
# status token is case-insensitive and the last match wins, so a later
# RESULT line can override an earlier one (mirrors the kit's other runners).
_RESULT_RE = re.compile(r"RESULT\s*:\s*([A-Za-z]+)", re.IGNORECASE)


@dataclass
class AgentResult:
    """Outcome of one agent run.

    ``status`` is one of ``"done"``, ``"blocked"`` or ``"failed"``.
    ``returncode`` is the process exit code (or a synthetic non-zero code
    when the process could not be started). ``stdout`` and ``stderr`` are
    captured separately. ``command`` is the argv (or shell command) that
    was run, ``duration`` is the wall-clock seconds, and ``timed_out``
    records whether the timeout fired.
    """

    status: str
    returncode: Optional[int]
    stdout: str
    stderr: str
    command: List[Any]
    duration: float
    timed_out: bool


def parse_status(output, returncode):
    """Derive ``done``/``blocked``/``failed`` from output and exit code.

    A ``RESULT:`` line anywhere in ``output`` wins over the exit code and
    its status token is lower-cased. When no such line is present, a zero
    exit code means ``done`` and anything else means ``failed``.
    """
    text = output
    if isinstance(text, (bytes, bytearray)):
        try:
            text = bytes(text).decode("utf-8", "replace")
        except Exception:
            text = ""
    elif text is None:
        text = ""
    else:
        try:
            text = str(text)
        except Exception:
            text = ""

    matches = _RESULT_RE.findall(text)
    if matches:
        token = matches[-1].lower()
        if token in ("done", "blocked", "failed"):
            return token
        # An unrecognised token still names an explicit result; keep it so
        # callers see what the agent reported rather than a silent fallback.
        if token:
            return token

    try:
        rc = returncode
        if rc is None:
            return "failed"
        return "done" if rc == 0 else "failed"
    except Exception:
        return "failed"


def _decode_bytes(value):
    """Decode bytes-like ``value`` as UTF-8, replacing bad sequences."""
    if value is None:
        return ""
    if isinstance(value, (bytes, bytearray, memoryview)):
        try:
            return bytes(value).decode("utf-8", "replace")
        except Exception:
            return ""
    try:
        return str(value)
    except Exception:
        return ""


def _coerce_timeout(timeout):
    """Return a finite timeout or the default when ``timeout`` is ``None``."""
    if timeout is None:
        return DEFAULT_TIMEOUT
    return timeout


def _normalise_command_list(argv):
    """Return ``argv`` as a list without splitting strings into characters."""
    if argv is None:
        return []
    if isinstance(argv, (list, tuple)):
        return list(argv)
    if isinstance(argv, (str, bytes, bytearray)):
        # A bare string is a single command, not an iterable of chars.
        return [argv]
    try:
        return list(argv)
    except TypeError:
        return [argv]


def _spawn_and_wait(argv, timeout, cwd, env, shell=False):
    """Spawn one process, enforce ``timeout``, return (proc, out, err, timed_out)."""
    started = None  # caller tracks duration
    timed_out = False
    out = b""
    err = b""
    proc = None
    try:
        kwargs = {
            "stdout": subprocess.PIPE,
            "stderr": subprocess.PIPE,
            "cwd": cwd,
            "env": env,
        }
        if shell:
            kwargs["shell"] = True
        if os.name == "posix":
            kwargs["start_new_session"] = True
        proc = subprocess.Popen(argv, **kwargs)
        try:
            out, err = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            if os.name == "posix":
                try:
                    os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                except (OSError, ProcessLookupError):
                    try:
                        proc.kill()
                    except OSError:
                        pass
            else:
                try:
                    proc.kill()
                except OSError:
                    pass
            try:
                out, err = proc.communicate()
            except Exception:
                out, err = b"", b""
    except (OSError, ValueError, TypeError) as exc:
        # Missing executable / bad argv: report as a failed run rather than
        # raising, so adapters never have to handle subprocess errors.
        message = str(exc) if str(exc) else type(exc).__name__
        return None, None, message, False, exc
    return proc, out, err, timed_out, None


def run_command(argv, timeout=None, cwd=None, env=None, **kwargs):
    """Run ``argv`` as a subprocess and return an :class:`AgentResult`.

    ``timeout`` (seconds) is enforced; ``None`` uses :data:`DEFAULT_TIMEOUT`.
    ``cwd`` and ``env`` are forwarded to the child. Output streams are
    captured separately. A missing executable or empty argv yields a failed
    result instead of raising.
    """
    started = time.monotonic()
    command = _normalise_command_list(argv)

    # Empty argv cannot be executed; report a failed result rather than
    # letting subprocess raise ValueError.
    if not command:
        return AgentResult(
            status="failed",
            returncode=127,
            stdout="",
            stderr="empty command",
            command=command,
            duration=time.monotonic() - started,
            timed_out=False,
        )

    timeout_value = _coerce_timeout(timeout)

    proc, out, err, timed_out, exc = _spawn_and_wait(
        command, timeout_value, cwd, env, shell=False
    )

    if exc is not None:
        # Could not start the process (missing executable, bad cwd, ...).
        message = str(exc) if str(exc) else type(exc).__name__
        return AgentResult(
            status="failed",
            returncode=127,
            stdout="",
            stderr=message,
            command=command,
            duration=time.monotonic() - started,
            timed_out=False,
        )

    stdout = _decode_bytes(out)
    stderr = _decode_bytes(err)
    returncode = getattr(proc, "returncode", None)
    if returncode is None:
        returncode = 0 if not timed_out else 127

    if timed_out:
        status = "failed"
    else:
        status = parse_status(stdout + "\n" + stderr, returncode)

    return AgentResult(
        status=status,
        returncode=returncode,
        stdout=stdout,
        stderr=stderr,
        command=command,
        duration=time.monotonic() - started,
        timed_out=timed_out,
    )


def run_shell(command, timeout=None, cwd=None, env=None, **kwargs):
    """Run ``command`` through the platform shell and return an :class:`AgentResult`.

    ``command`` is a shell command string (or a single-element list). The
    runner spawns it with ``shell=True`` so pipes and redirections work,
    enforces ``timeout`` and captures the two streams separately.
    """
    started = time.monotonic()

    # Normalise to a shell command string.
    if isinstance(command, (list, tuple)):
        if len(command) == 1:
            shell_command = command[0]
        else:
            shell_command = " ".join(str(x) for x in command)
    elif command is None:
        shell_command = ""
    else:
        shell_command = command

    command_field = [shell_command]

    if shell_command == "":
        return AgentResult(
            status="failed",
            returncode=127,
            stdout="",
            stderr="empty command",
            command=command_field,
            duration=time.monotonic() - started,
            timed_out=False,
        )

    timeout_value = _coerce_timeout(timeout)

    # For shell=True we pass the command string as the first positional arg.
    proc, out, err, timed_out, exc = _spawn_and_wait(
        shell_command, timeout_value, cwd, env, shell=True
    )

    if exc is not None:
        message = str(exc) if str(exc) else type(exc).__name__
        return AgentResult(
            status="failed",
            returncode=127,
            stdout="",
            stderr=message,
            command=command_field,
            duration=time.monotonic() - started,
            timed_out=False,
        )

    stdout = _decode_bytes(out)
    stderr = _decode_bytes(err)
    returncode = getattr(proc, "returncode", None)
    if returncode is None:
        returncode = 0 if not timed_out else 127

    if timed_out:
        status = "failed"
    else:
        status = parse_status(stdout + "\n" + stderr, returncode)

    return AgentResult(
        status=status,
        returncode=returncode,
        stdout=stdout,
        stderr=stderr,
        command=command_field,
        duration=time.monotonic() - started,
        timed_out=timed_out,
    )
