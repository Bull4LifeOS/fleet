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

import math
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

# Public, process-local measurements for K17 isolated reruns. The dictionary
# is reset in place so callers holding a reference never see a stale snapshot.
counters = {
    "reruns": 0,
    "pass_alone": 0,
    "fails_alone": 0,
    "unknown": 0,
    "extra_seconds": 0.0,
}


def reset_counters():
    """Reset the K17 rerun measurements in place for a new accounting period."""
    for name in counters:
        counters[name] = 0.0 if name == "extra_seconds" else 0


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
    text = _decode(output)
    for pattern in (
        r"(?m)^\s*FAILED\s+(\S+)",
        r"(\S+::\S+)\s+FAILED\b",
        r"(?m)^\s*ERROR\s+collecting\s+(\S+)",
        r"(?m)^\s*FAIL(?:ED)?[:\s]+(\S+::\S+)",
        # Last resort for noisy output (log prefixes, replacement chars
        # from undecodable bytes) in front of the FAILED marker.
        r"FAILED\s+(\S+::\S+)",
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
    text = _decode(output)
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
        stdout_text = _decode(stdout)
        stderr_text = _decode(stderr)
        combined = stdout_text
        if stderr_text:
            if combined and not combined.endswith("\n"):
                combined += "\n"
            combined += stderr_text
        try:
            duration_value = float(duration)
            if not math.isfinite(duration_value):
                duration_value = 0.0
        except (TypeError, ValueError, OverflowError):
            duration_value = 0.0
        coerced_command = _coerce_command(command)
        if coerced_command is not None:
            command_value = coerced_command
        elif isinstance(command, (list, tuple)):
            command_value = [_decode(part) for part in command]
        elif command is None:
            command_value = []
        elif isinstance(command, (str, bytes, bytearray)):
            command_value = [_decode(command)] if _decode(command) else []
        else:
            command_value = [_decode(command)]
        if failing_tests is None:
            failing_value = []
        elif isinstance(failing_tests, (str, bytes, bytearray)):
            text = _decode(failing_tests)
            failing_value = [text] if text else []
        else:
            try:
                failing_value = [_decode(item) for item in failing_tests]
            except TypeError:
                text = _decode(failing_tests)
                failing_value = [text] if text else []
        if isinstance(failing_test, (bytes, bytearray)):
            failing_test = _decode(failing_test) or None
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
        self.stdout = stdout_text
        self.stderr = stderr_text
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
        self.failing_tests = failing_value
        self.duration = duration_value
        self.elapsed = duration_value
        self.command = command_value
        self.cwd = _decode(cwd)
        self.path = self.cwd
        self.worktree = self.cwd
        self.worktree_path = self.cwd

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


def _as_path(value):
    """Return ``Path(value)`` for a usable path value, else ``None``.

    Bytes paths are decoded instead of being ignored, empty/blank strings
    count as missing (``Path("")`` would silently mean the current
    directory), and a ``PathLike`` whose ``__fspath__`` returns a non-string
    or a string with an embedded NUL is missing rather than an exception.
    """
    if isinstance(value, (bytes, bytearray)):
        value = os.fsdecode(bytes(value))
    if isinstance(value, str) and not value.strip():
        return None
    try:
        text = os.fspath(value)
    except (TypeError, ValueError):
        return None
    if isinstance(text, bytes):
        text = os.fsdecode(text)
    if not isinstance(text, str) or not text.strip() or "\x00" in text:
        return None
    try:
        return Path(text)
    except (TypeError, ValueError):
        return None


def _path_from(value, _depth=0):
    """Return a ``Path`` for a path / queue record / object, else ``None``.

    Accepts a path itself, a mapping with a worktree-ish key (the shape
    ``landing_queue`` stores), or an object with such an attribute (the
    shape ``landing_branch`` returns). A record whose first worktree-ish
    key holds an unusable value (``123``, ``False``, ``""`` ...) falls
    through to its later keys instead of giving up, and self-referential
    records stop at a bounded depth instead of recursing forever.
    """
    if _depth > 5:
        return None
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (Path, str, os.PathLike, bytes, bytearray)):
        return _as_path(value)
    if isinstance(value, dict):
        for key in _PATH_KEYS:
            if key in value:
                found = _path_from(value.get(key), _depth + 1)
                if found is not None:
                    return found
        for key in ("record", "row", "item", "entry"):
            if key in value:
                found = _path_from(value.get(key), _depth + 1)
                if found is not None:
                    return found
        return None
    for key in _PATH_KEYS:
        try:
            attr = getattr(value, key, None)
        except Exception:
            continue
        if attr is not None and isinstance(
                attr, (Path, str, os.PathLike, bytes, bytearray)):
            found = _as_path(attr)
            if found is not None:
                return found
    return None


def _coerce_timeout(value):
    """Return *value* as a finite float timeout, or ``None``.

    Non-finite values (``nan``/``inf``, including strings like ``"1e999"``)
    are rejected: ``subprocess`` raises ``ValueError``/``OverflowError``
    for them, which would crash a lander instead of falling back to the
    default timeout. Zero/negative values are returned as-is; the caller
    (``_parse_call``) replaces those with the default.
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (bytes, bytearray)):
        value = _decode(value)
    if isinstance(value, (int, float)):
        result = float(value)
    elif isinstance(value, str) and value.strip():
        try:
            result = float(value.strip())
        except ValueError:
            return None
    else:
        return None
    return result if math.isfinite(result) else None


def _coerce_command(value):
    """Return *value* as an argv list, or ``None`` when it is not a command.

    An unbalanced quote in a command string yields ``None`` (so the caller
    falls back to the default test command) instead of the ``ValueError``
    ``shlex.split`` raises. Windows-style paths keep their backslashes:
    POSIX ``shlex`` would eat them (``C:\\work\\python.exe`` became
    ``C:workpython.exe``), so a string containing a backslash before a
    word character is split with ``posix=False`` and unquoted by hand.
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (bytes, bytearray)):
        value = _decode(value)
    if isinstance(value, str):
        if not value.strip():
            return None
        try:
            if os.name == "nt" or re.search(r"\\[\w.]", value):
                parts = []
                for word in shlex.split(value, posix=False):
                    if len(word) >= 2 and word[0] == word[-1] \
                            and word[0] in ("'", '"'):
                        word = word[1:-1]
                    parts.append(word)
            else:
                parts = shlex.split(value)
        except ValueError:
            return None
        return parts or None
    if isinstance(value, (list, tuple)):
        if value and all(isinstance(part, (str, os.PathLike, bytes, bytearray))
                         for part in value):
            return [_decode(part) if isinstance(part, (bytes, bytearray))
                    else str(part) for part in value]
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
        if isinstance(arg, str) and numeric is not None \
                and (path is not None or timeout is not None):
            # A numeric string after the path is a timeout spelled as text
            # (``run_tests(worktree, "5")``), not a second path; and one
            # already consumed as the timeout keyword must not be
            # reinterpreted as a path either.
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
        if found_command is not None and command is None \
                and isinstance(arg, (str, bytes, bytearray)) \
                and "pytest" in _decode(arg):
            command = found_command

    if timeout is None or timeout <= 0:
        timeout = _DEFAULT_TIMEOUT
    if command is None:
        command = [sys.executable, "-m", "pytest", "-q"]
    if path is None:
        path = Path.cwd()
    return path, timeout, command, env


def _decode(value):
    """Return captured subprocess output as text (``""`` for ``None``).

    ``bytearray``/``memoryview`` output decodes like ``bytes`` (``str()``
    on it would produce ``"bytearray(b'...')"`` garbage), invalid UTF-8 is
    replaced rather than raising, and a value whose ``__str__`` raises
    decodes to ``""`` so bad input can never crash a lander here.
    """
    if value is None:
        return ""
    if isinstance(value, (bytes, bytearray, memoryview)):
        return bytes(value).decode("utf-8", "replace")
    if isinstance(value, str):
        return value
    try:
        return str(value)
    except Exception:
        return ""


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
    pid = getattr(proc, "pid", None)
    if killpg is not None and os.name == "posix" \
            and isinstance(pid, int) and pid > 0:
        # pid 0 would mean "the caller's own process group" to killpg;
        # a real child always has a positive pid, so refuse anything else.
        try:
            killpg(pid, signal.SIGKILL)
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
    comm_error = ""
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
    except Exception as exc:  # noqa: BLE001 - a broken pipe is a result, not a crash
        comm_error = str(exc)
    finally:
        try:
            still_running = proc.poll() is None
        except Exception:
            still_running = False
        if still_running:
            _kill(proc)
            try:
                proc.wait(timeout=5)
            except Exception:
                pass
    stdout = _decode(stdout)
    stderr = _decode(stderr)
    if comm_error:
        stderr = (stderr + "\n" + comm_error) if stderr else comm_error
    try:
        returncode = proc.returncode if proc.returncode is not None else -1
    except Exception:
        returncode = -1
    if timed_out and returncode == 0:
        returncode = -1
    if comm_error and returncode == 0:
        returncode = 1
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
    if worktree is not None:
        positionals.append(worktree)
    if timeout is not None and not isinstance(timeout, str):
        positionals.append(timeout)
    if command is not None:
        positionals.append(command)
    if cwd is not None:
        positionals.append(cwd)
    positionals.extend(args)
    if env is not None:
        kwargs["env"] = env
    # An explicit keyword timeout/command wins over a positional one; _parse
    # only fills gaps from positionals, so pass keywords through as-is. A
    # string timeout goes only through kwargs: as a positional it would be
    # mistaken for a path, and was previously dropped entirely (so
    # ``timeout="1"`` silently meant the 300s default).
    if timeout is not None and not isinstance(timeout, (list, tuple)):
        kwargs.setdefault("timeout", timeout)
    if command is not None:
        kwargs.setdefault("command", command)

    path, timeout_s, argv, env_override = _parse_call(positionals, kwargs)
    # Path.parse may have taken the first positional path; an explicit cwd
    # keyword is the directory to run in when no worktree was given.
    cwd_str = str(path)
    run_env = os.environ.copy()
    if isinstance(env_override, dict):
        # Environment keys/values must be text for exec; coerce stray
        # types (``{"RETRIES": 3}``) instead of failing the whole run.
        try:
            for env_key, env_value in env_override.items():
                run_env[_decode(env_key)] = _decode(env_value)
        except Exception:
            pass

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


def rerun_alone(result, worktree=None, timeout=None, command=None, limit=5):
    """Rerun each test named by a failed suite in a fresh pytest process.

    This implements the "Take first" mechanism in ``docs/research/sl-q8.md``,
    copying the 2026-11-30 merge-queue changelog "re-run just the failed checks
    and keep the pull request's place in the queue". It only measures: the
    caller retains the landing decision and the original result is unchanged.

    ``result`` is the failed suite's :class:`TestResult`. Up to ``limit`` of
    its ordered, distinct failing nodeids run once each as ``pytest NODEID -q``
    through :func:`run_tests`. The default checkout is ``result.cwd``; the
    optional worktree, timeout, and base command have the same meanings as in
    :func:`run_tests`. The return value contains ``verdict``, per-test
    ``nodeid``/``passed_alone``/``seconds`` records, and ``extra_seconds``.
    Every test passing alone gives ``pass-alone``; any isolated failure gives
    ``fails-alone``. No named test, a timed-out suite, or more failures than
    ``limit`` gives ``unknown`` without launching a rerun.

    The public ``counters`` dictionary exposes ``reruns`` (individual isolated
    invocations), ``pass_alone``, ``fails_alone``, ``unknown`` (one per suite
    verdict), and total ``extra_seconds``. :func:`reset_counters` starts a new
    accounting period without replacing that dictionary.
    """
    nodeids = _all_failing_tests(result.output)
    if result.timed_out or not nodeids or len(nodeids) > limit:
        counters["unknown"] += 1
        return {"verdict": "unknown", "tests": [], "extra_seconds": 0.0}

    where = result.cwd if worktree is None else worktree
    base_command = _coerce_command(command) or [sys.executable, "-m", "pytest"]
    tests = []
    extra_seconds = 0.0
    for nodeid in nodeids:
        alone = run_tests(
            where, timeout=timeout, command=base_command + [nodeid, "-q"])
        seconds = alone.duration
        tests.append({
            "nodeid": nodeid,
            "passed_alone": alone.passed,
            "seconds": seconds,
        })
        counters["reruns"] += 1
        extra_seconds += seconds

    verdict = ("pass-alone" if all(item["passed_alone"] for item in tests)
               else "fails-alone")
    counters[verdict.replace("-", "_")] += 1
    counters["extra_seconds"] += extra_seconds
    return {"verdict": verdict, "tests": tests, "extra_seconds": extra_seconds}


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
    "rerun_alone", "counters", "reset_counters",
    "TestResult", "Result", "RunResult", "LandingResult", "landing_queue",
]
