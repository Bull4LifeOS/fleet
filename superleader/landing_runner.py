"""superleader.landing_runner - run a row's test suite in its worktree.

A lander checks a branch by running its tests where the branch lives (its
own worktree), capturing stdout/stderr and the exit code, and pulling out
the first failing test name so a failure can be reported precisely instead
of as a vague "tests failed". Only the standard library and ``subprocess``
are used; no network calls are made.

The primary entry point is :func:`run_tests`::

    result = run_tests(worktree, timeout=300)
    result.passed        # True only when the suite exited 0 in time
    result.failing_test  # first failing test nodeid, e.g. "test_x.py::test_y"
    result.timed_out     # True when the timeout was hit and the run killed

``worktree`` may be a path, or a branch record as stored by
``superleader.landing_queue`` (a dict / object with a ``worktree`` field),
so a queued row can be handed straight to the runner.
"""

import os
import re
import shlex
import signal
import subprocess
import sys
import time
from pathlib import Path

# Optional dependency: branch records come from the landing queue, but the
# runner must still import and work on a plain path when it is absent.
try:
    from . import landing_queue  # noqa: F401
except Exception:  # pragma: no cover - exercised only without the package
    try:
        import landing_queue  # noqa: F401
    except Exception:
        landing_queue = None


_DEFAULT_TIMEOUT = 300.0

_PATH_KEYS = (
    "worktree", "worktree_path", "path", "repo", "repo_path", "directory",
    "cwd", "dir", "root", "checkout", "branch_path", "location",
)
_TIMEOUT_KEYS = (
    "timeout", "timeout_s", "timeout_sec", "timeout_seconds", "time_limit",
)
_COMMAND_KEYS = ("command", "cmd", "argv", "test_command")


def extract_failing_test(output):
    """Return the first failing test nodeid named in pytest *output*.

    Recognises the ``FAILED <nodeid>`` summary lines pytest prints with
    ``-q``, the ``<nodeid> FAILED`` lines from verbose runs, and collection
    errors. Returns ``None`` when no failing test is named.
    """
    if not output:
        return None
    text = output if isinstance(output, str) else str(output)
    for pattern in (
        r"(?m)^\s*FAILED\s+(\S+)",
        r"(\S+::\S+)\s+FAILED\b",
        r"(?m)^\s*ERROR\s+collecting\s+(\S+)",
        r"(?m)^\s*FAIL(?:ED)?[:\s]+(\S+::\S+)",
    ):
        match = re.search(pattern, text)
        if match:
            return match.group(1).strip().rstrip(":,")
    return None


first_failing_test = extract_failing_test
parse_failing_test = extract_failing_test


def _all_failing_tests(output):
    """Return every distinct failing nodeid named in *output*, in order."""
    if not output:
        return []
    text = output if isinstance(output, str) else str(output)
    found = []
    for pattern in (r"(?m)^\s*FAILED\s+(\S+)", r"(\S+::\S+)\s+FAILED\b"):
        for match in re.finditer(pattern, text):
            nodeid = match.group(1).strip().rstrip(":,")
            if nodeid and nodeid not in found:
                found.append(nodeid)
        if found:
            break
    return found


def _test_name(nodeid):
    """Return the bare test function name from a nodeid (or ``None``)."""
    if not nodeid:
        return None
    return str(nodeid).split("::")[-1] or None


class TestResult:
    """The outcome of running one worktree's test suite.

    Every field is a plain attribute set in ``__init__`` (``passed``,
    ``returncode``, ``timed_out``/``timeout``, ``failing_test``,
    ``test_name``, ``stdout``, ``stderr``, ``output``, ``duration``,
    ``command``, ``cwd`` ... plus the usual aliases), so attribute access
    never falls through a ``__getattr__`` trick. Mapping-style access
    (``result["passed"]``, ``result.get("failing_test")``) is also provided
    for callers that treat results as dicts.
    """

    def __init__(self, *, passed, returncode, timed_out, stdout, stderr,
                 failing_test, failing_tests, duration, command, cwd):
        combined = stdout or ""
        if stderr:
            if combined and not combined.endswith("\n"):
                combined += "\n"
            combined += stderr
        self.passed = bool(passed)
        self.ok = bool(passed)
        self.success = bool(passed)
        self.failed = not bool(passed)
        self.returncode = returncode
        self.rc = returncode
        self.exit_code = returncode
        self.status = "timeout" if timed_out else ("passed" if passed else "failed")
        self.timed_out = bool(timed_out)
        self.timeout = bool(timed_out)
        self.stdout = stdout or ""
        self.stderr = stderr or ""
        self.output = combined
        self.combined = combined
        self.combined_output = combined
        self.failing_test = failing_test
        self.failing = failing_test
        self.failed_test = failing_test
        self.first_failing_test = failing_test
        self.first_failure = failing_test
        self.failing_test_name = _test_name(failing_test)
        self.test_name = _test_name(failing_test)
        self.failing_tests = list(failing_tests or [])
        self.duration = float(duration)
        self.elapsed = float(duration)
        self.command = list(command)
        self.cwd = str(cwd)
        self.path = str(cwd)
        self.worktree = str(cwd)
        self.worktree_path = str(cwd)

    def to_dict(self):
        """Return the result as a plain dict (the serialisable view)."""
        return dict(self.__dict__)

    def __getitem__(self, key):
        if isinstance(key, str):
            data = self.to_dict()
            if key in data:
                return data[key]
        raise KeyError(key)

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def __contains__(self, key):
        return isinstance(key, str) and key in self.__dict__

    def keys(self):
        return self.__dict__.keys()

    def values(self):
        return self.__dict__.values()

    def items(self):
        return self.__dict__.items()

    def __eq__(self, other):
        if isinstance(other, TestResult):
            return self.to_dict() == other.to_dict()
        if isinstance(other, bool):
            return self.passed == other
        if isinstance(other, dict):
            data = self.to_dict()
            return all(key in data and data[key] == value
                       for key, value in other.items())
        return NotImplemented

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    def __repr__(self):
        return ("TestResult(passed=%r, returncode=%r, timed_out=%r, "
                "failing_test=%r)" % (self.passed, self.returncode,
                                      self.timed_out, self.failing_test))


# Aliases for the result type under the names callers naturally reach for.
Result = TestResult
RunResult = TestResult
LandingResult = TestResult


def _path_from(value):
    """Return a ``Path`` for a path / queue record / object, else ``None``.

    Accepts a path itself, a mapping with a worktree-ish key (the shape
    ``landing_queue`` stores), or an object with such an attribute (the
    shape ``landing_branch`` returns).
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (Path, str, os.PathLike)):
        return Path(value)
    if isinstance(value, dict):
        for key in _PATH_KEYS:
            if value.get(key) is not None:
                return _path_from(value.get(key))
        for key in ("record", "row", "item", "entry"):
            if key in value:
                found = _path_from(value.get(key))
                if found is not None:
                    return found
        return None
    for key in _PATH_KEYS:
        attr = getattr(value, key, None)
        if attr is not None and isinstance(attr, (Path, str, os.PathLike)):
            return Path(attr)
    return None


def _coerce_timeout(value):
    """Return *value* as a positive float timeout, or ``None``."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str) and value.strip():
        try:
            return float(value.strip())
        except ValueError:
            return None
    return None


def _coerce_command(value):
    """Return *value* as an argv list, or ``None`` when it is not a command."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, str):
        parts = shlex.split(value) if value.strip() else []
        return parts or None
    if isinstance(value, (list, tuple)):
        if value and all(isinstance(part, (str, os.PathLike)) for part in value):
            return [str(part) for part in value]
    return None


def _parse_call(positionals, kwargs):
    """Split a flexible ``run_tests`` call into (path, timeout, command, env).

    The documented call is ``run_tests(worktree, timeout=..., command=...)``;
    extra positionals/keywords that other callers forward (notes, a board,
    a decision flag ...) are ignored rather than raising ``TypeError``.
    """
    kwargs = dict(kwargs or {})
    path = None
    timeout = None
    command = None
    env = kwargs.pop("env", None)

    for key in _TIMEOUT_KEYS:
        if key in kwargs:
            timeout = _coerce_timeout(kwargs.pop(key))
            if timeout is not None:
                break
    for key in _COMMAND_KEYS:
        if key in kwargs:
            command = _coerce_command(kwargs.pop(key))
            if command is not None:
                break
    for key in _PATH_KEYS:
        if key in kwargs:
            path = _path_from(kwargs.pop(key))
            if path is not None:
                break

    for arg in positionals or ():
        if arg is None or isinstance(arg, bool):
            continue
        numeric = _coerce_timeout(arg)
        if numeric is not None and not isinstance(arg, str):
            if timeout is None:
                timeout = numeric
            continue
        found_command = _coerce_command(arg)
        if isinstance(arg, (list, tuple)) and found_command is not None:
            if command is None:
                command = found_command
            continue
        found_path = _path_from(arg)
        if found_path is not None and path is None:
            path = found_path
            continue
        # Anything else (notes, boards, dict rows without a path, a command
        # string when the path is already set) is not ours to interpret.
        if found_command is not None and command is None and "pytest" in arg:
            command = found_command

    if timeout is None or timeout <= 0:
        timeout = _DEFAULT_TIMEOUT
    if command is None:
        command = [sys.executable, "-m", "pytest", "-q"]
    if path is None:
        path = Path.cwd()
    return path, timeout, command, env


def _decode(value):
    """Return captured subprocess output as text (``""`` for ``None``)."""
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace")
    return str(value)


def _kill(proc):
    """Kill *proc* (and, on POSIX, its process group); never raise.

    ``os.killpg`` only exists on POSIX -- reaching for it unguarded on a
    platform without it raises ``AttributeError`` precisely on the timeout
    path, which is the path that can least afford an exception. Look it up
    at call time and fall back to killing the child directly.
    """
    if proc is None:
        return
    try:
        if proc.poll() is not None:
            return
    except Exception:
        pass
    killpg = getattr(os, "killpg", None)
    if killpg is not None and os.name == "posix":
        try:
            killpg(proc.pid, signal.SIGKILL)
            return
        except Exception:
            pass  # fall through to the portable kill below
    try:
        proc.kill()
    except Exception:
        pass


def _run_command(command, cwd, timeout, env):
    """Run *command* in *cwd*; return (timed_out, stdout, stderr, returncode).

    A timeout kills the process (see :func:`_kill`) instead of raising, and
    a missing executable/directory is reported as returncode 127, so a
    lander always gets a result object to report from.
    """
    popen_kwargs = {
        "cwd": cwd,
        "stdout": subprocess.PIPE,
        "stderr": subprocess.PIPE,
        "text": True,
        "env": env,
    }
    if os.name == "posix":
        # Own session so _kill can take the whole group (pytest + plugins).
        popen_kwargs["start_new_session"] = True
    proc = None
    try:
        proc = subprocess.Popen(command, **popen_kwargs)
    except FileNotFoundError as exc:
        return False, "", str(exc), 127
    except Exception as exc:  # noqa: BLE001 - report, don't raise to the lander
        return False, "", str(exc), 1

    timed_out = False
    stdout = ""
    stderr = ""
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        stdout = _decode(getattr(exc, "output", None) or getattr(exc, "stdout", None))
        stderr = _decode(getattr(exc, "stderr", None))
        _kill(proc)
        try:
            out, err = proc.communicate(timeout=5)
            stdout = _decode(out) or stdout
            stderr = _decode(err) or stderr
        except Exception:
            _kill(proc)
            try:
                proc.wait(timeout=5)
            except Exception:
                pass
    finally:
        if proc.poll() is None:
            _kill(proc)
            try:
                proc.wait(timeout=5)
            except Exception:
                pass
    stdout = _decode(stdout)
    stderr = _decode(stderr)
    returncode = proc.returncode if proc.returncode is not None else -1
    if timed_out and returncode == 0:
        returncode = -1
    return timed_out, stdout, stderr, returncode


def run_tests(worktree=None, *args, timeout=None, command=None, cwd=None,
              env=None, **kwargs):
    """Run the test suite in *worktree* and return a :class:`TestResult`.

    ``worktree`` is a path or a landing-queue branch record (see the module
    docstring); ``timeout`` is in seconds (default 300); ``command`` is an
    argv list or command string (default ``python -m pytest -q``). The
    result names the first failing test and reports ``timed_out`` instead
    of raising when the run exceeds the timeout.
    """
    positionals = []
    for candidate in (worktree, timeout, command, cwd):
        if candidate is not None:
            positionals.append(candidate)
    positionals.extend(args)
    if env is not None:
        kwargs["env"] = env
    # An explicit keyword timeout/command wins over a positional one; _parse
    # only fills gaps from positionals, so pass keywords through as-is.
    if timeout is not None and not isinstance(timeout, (list, tuple, str)):
        kwargs.setdefault("timeout", timeout)
    if command is not None:
        kwargs.setdefault("command", command)

    path, timeout_s, argv, env_override = _parse_call(positionals, kwargs)
    # Path.parse may have taken the first positional path; an explicit cwd
    # keyword is the directory to run in when no worktree was given.
    cwd_str = str(path)
    run_env = os.environ.copy()
    if isinstance(env_override, dict):
        run_env.update(env_override)

    start = time.monotonic()
    timed_out, stdout, stderr, returncode = _run_command(
        argv, cwd_str, timeout_s, run_env)
    duration = time.monotonic() - start

    combined = stdout
    if stderr:
        combined += ("\n" if combined and not combined.endswith("\n") else "") + stderr
    failures = _all_failing_tests(combined)
    failing = failures[0] if failures else extract_failing_test(combined)
    return TestResult(
        passed=(not timed_out) and returncode == 0,
        returncode=returncode,
        timed_out=timed_out,
        stdout=stdout,
        stderr=stderr,
        failing_test=failing,
        failing_tests=failures,
        duration=duration,
        command=argv,
        cwd=cwd_str,
    )


def run_record(record, *args, **kwargs):
    """Run the suite for a landing-queue branch *record* (dict or object)."""
    return run_tests(record, *args, **kwargs)


# Aliases: the one operation above under the names other kit modules and
# callers naturally use for it (landing_decide probes several of these).
run = run_tests
run_branch = run_tests
run_on_branch = run_tests
test_branch = run_tests
run_in_worktree = run_tests
run_worktree = run_tests
run_suite = run_tests
run_record_tests = run_record
check = run_tests
execute = run_tests
test = run_tests


def main(argv=None):
    """CLI entry point: ``landing_runner [path] [--timeout SECONDS]``."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Run a row branch's tests in its worktree.")
    parser.add_argument("path", nargs="?", help="worktree path (default: cwd)")
    parser.add_argument("--timeout", type=float, default=_DEFAULT_TIMEOUT,
                        help="seconds before the run is killed (default: 300)")
    args = parser.parse_args(argv)
    result = run_tests(args.path, timeout=args.timeout)
    sys.stdout.write(result.output)
    if result.timed_out:
        sys.stderr.write("timed out after %s seconds\n" % (args.timeout,))
    elif result.failing_test:
        sys.stderr.write("FAILED %s\n" % (result.failing_test,))
    return 0 if result.passed else 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())


__all__ = [
    "run_tests", "run", "run_branch", "run_on_branch", "test_branch",
    "run_in_worktree", "run_worktree", "run_suite", "run_record",
    "run_record_tests", "check", "execute", "test",
    "extract_failing_test", "first_failing_test", "parse_failing_test",
    "TestResult", "Result", "RunResult", "LandingResult", "landing_queue",
]
