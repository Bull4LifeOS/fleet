"""superleader.worktree_stale - linked worktrees whose last commit is old.

The lead needs idle per-row worktrees to hand to the cleanup modules
(``superleader.worktree_clean`` / ``superleader.worktree_prune``), but
directory times say when a tree was last touched, not when its work last
advanced. This module instead asks git when each linked worktree's HEAD
was committed and reports only worktrees that are old, clean and
unlocked -- the ones cleanup may safely consider. It reports and
deletes nothing.

The listing follows the approach in ``superleader.worktree_prune``:
parse ``git worktree list --porcelain`` and run git in each worktree.
Its own parser is needed here because porcelain flags such as ``bare``,
``detached`` and a reason-less ``locked`` carry no value, so they must be
detected by the presence of the key, not by a truthy value.

``dirty`` means exactly ``git status --porcelain`` is non-empty, or that
status cannot be read (git fails). A worktree whose HEAD time cannot be
read reports ``last_commit_epoch`` and ``age_days`` as None, ``dirty`` as
True and ``stale`` as False: unknown age is never treated as idle.
"""

import math
import os
import subprocess
import time
from datetime import date, datetime
from pathlib import Path

__all__ = ["report", "candidates"]

_SECONDS_PER_DAY = 24 * 60 * 60
# A hung git (prompting, waiting on a dead remote) must never hang the
# caller: every invocation is bounded and gets no stdin to prompt on.
_GIT_TIMEOUT_SECONDS = 30


def _stdout_text(result):
    """Stdout of a completed process as text.

    None, bytes (undecodable bytes are replaced, never raised on) and
    other odd shapes from a fake or a failing subprocess all become a
    plain string instead of crashing the caller.
    """
    out = getattr(result, "stdout", None)
    if out is None:
        return ""
    if isinstance(out, (bytes, bytearray)):
        return bytes(out).decode("utf-8", "replace")
    return str(out)


def _run_git(cwd, *args):
    """Run git in ``cwd`` and return the completed process (never raises).

    Failures that ``subprocess.run`` can raise -- git missing (OSError),
    a NUL byte in an argument (ValueError), undecodable output, or the
    timeout expiring -- all become a non-zero CompletedProcess, so
    callers keep their one simple returncode check.
    """
    try:
        return subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True, text=True, errors="replace",
            stdin=subprocess.DEVNULL, timeout=_GIT_TIMEOUT_SECONDS,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        return subprocess.CompletedProcess(
            ["git", *args], 124, "", str(exc),
        )
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        return subprocess.CompletedProcess(["git", *args], 127, "", str(exc))


def _git_toplevel(path):
    """Repository toplevel containing ``path``, or None if there is none."""
    result = _run_git(path, "rev-parse", "--show-toplevel")
    stdout = _stdout_text(result).strip()
    if result.returncode == 0 and stdout:
        return Path(stdout)
    return None


def _coerce_root(root):
    """``root`` as a Path, or ValueError for a wrong-type/empty/NUL root.

    An empty string must not silently mean the current directory, and
    non-path roots (None, numbers, bytes, containers) are the caller's
    ValueError to fix, not a TypeError from pathlib.
    """
    try:
        given_fs = os.fspath(root)
    except TypeError:
        raise ValueError(
            "root must be a path or string, not %s" % (type(root).__name__,)
        ) from None
    if isinstance(given_fs, bytes) or not isinstance(given_fs, str):
        raise ValueError(
            "root must be a text path, not %s" % (type(root).__name__,)
        )
    if not given_fs or "\x00" in given_fs:
        raise ValueError("root does not exist: %r" % (given_fs,))
    return Path(given_fs).expanduser()


def _find_repo(root):
    """Return ``(given_absolute, repo_dir)`` for ``root``.

    ``root`` may be a repository root (or any directory inside one, or a
    bare repository / ``.git`` directory), or a workspace directory
    holding the repository as an immediate child -- the same shapes
    ``superleader.worktree_prune._find_repo`` accepts, plus a bare
    repository, whose ``--show-toplevel`` is empty but which can still
    list its linked worktrees. Raises ValueError when no repository can
    be found that way.
    """
    given = _coerce_root(root).absolute()
    try:
        exists = given.exists()
    except (OSError, ValueError):
        exists = False
    if not exists:
        raise ValueError("root does not exist: %s" % (root,))
    toplevel = _git_toplevel(given)
    if toplevel is not None:
        return given, toplevel
    # A bare repository (or a .git directory) has no toplevel, but git
    # can still enumerate its worktrees from inside it.
    if _run_git(given, "rev-parse", "--git-dir").returncode == 0:
        return given, given
    if given.is_dir():
        try:
            children = sorted(given.iterdir())
        except (OSError, ValueError):
            children = []  # unreadable directory: no repository found below
        for child in children:
            # Never look inside a linked directory for the repository.
            if child.is_symlink() or not child.is_dir():
                continue
            if (child / ".git").exists():
                toplevel = _git_toplevel(child)
                if toplevel is not None:
                    return given, toplevel
            elif (child / "HEAD").exists() and (
                child / "objects"
            ).exists() and _run_git(
                child, "rev-parse", "--git-dir"
            ).returncode == 0:
                return given, child
    raise ValueError(
        "not a git repository (or a directory holding one): %s" % (root,)
    )


def _parse_porcelain(text):
    """Parse ``git worktree list --porcelain`` into raw records.

    Each record is a dict of the keys git printed for one worktree;
    value-less flags (``bare``, ``detached``, ``locked``) map to ``""``,
    so callers must test key presence, not value truthiness.
    """
    if text is None:
        text = ""
    elif isinstance(text, (bytes, bytearray)):
        text = bytes(text).decode("utf-8", "replace")
    elif not isinstance(text, str):
        text = str(text)
    records = []
    current = {}
    for line in text.splitlines():
        if line == "":
            if current:
                records.append(current)
                current = {}
            continue
        key, sep, value = line.partition(" ")
        current[key] = value if sep else ""
    if current:
        records.append(current)
    return records


def _branch_name(raw):
    """Short branch name from a porcelain ref such as ``refs/heads/x``."""
    if raw is None:
        return None
    if isinstance(raw, (bytes, bytearray)):
        branch = bytes(raw).decode("utf-8", "replace").strip()
    else:
        branch = str(raw).strip()
    if branch.startswith("refs/heads/"):
        branch = branch[len("refs/heads/"):]
    return branch or None


def _last_commit_epoch(worktree_path):
    """Committer epoch of the worktree's HEAD commit, or None if unreadable."""
    result = _run_git(worktree_path, "log", "-1", "--format=%ct")
    if result.returncode != 0:
        return None
    text = _stdout_text(result).strip()
    if not text:
        return None
    try:
        epoch = int(text.split()[0])
    except (ValueError, IndexError, OverflowError):
        return None
    # Outside the int64 range this is not a real commit time; accepting
    # it would overflow the age arithmetic in report().
    if not (-(2 ** 63) <= epoch < 2 ** 63):
        return None
    return epoch


def _is_dirty(worktree_path):
    """True when ``git status --porcelain`` is non-empty or cannot be read."""
    result = _run_git(worktree_path, "status", "--porcelain")
    if result.returncode != 0:
        return True
    return bool(_stdout_text(result).strip())


def _finite_float(value, label):
    """``value`` as a finite float, or ValueError naming ``label``.

    Bools, containers and non-finite values (nan/inf, which would
    silently poison every age comparison) are rejected uniformly
    instead of leaking float()'s TypeError or passing through.
    """
    if isinstance(value, bool):
        raise ValueError("%s must be a number, not a bool" % (label,))
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("%s must be a number" % (label,)) from None
    if not math.isfinite(number):
        raise ValueError("%s must be a finite number" % (label,))
    return number


def _coerce_now(now):
    """``now`` as an epoch float: None means the current time."""
    if now is None:
        return time.time()
    if isinstance(now, datetime):
        try:
            return _finite_float(now.timestamp(), "now")
        except (OverflowError, OSError, ValueError):
            # e.g. a year the platform mktime cannot represent
            raise ValueError("now is out of range") from None
    if isinstance(now, date):
        try:
            stamp = datetime(now.year, now.month, now.day).timestamp()
        except (OverflowError, OSError, ValueError):
            raise ValueError("now is out of range") from None
        return _finite_float(stamp, "now")
    return _finite_float(now, "now")


def _coerce_max_age_days(max_age_days):
    """``max_age_days`` as a float; None means the default of a week."""
    if max_age_days is None:
        return 7.0
    return _finite_float(max_age_days, "max_age_days")


def _resolved(path):
    """Resolved form of ``path`` for identity checks, or None on failure.

    Empty and None paths resolve to None: ``Path("")`` would otherwise
    resolve to the current directory and alias a real worktree there.
    ValueError covers paths a syscall rejects outright (e.g. a NUL).
    """
    if path is None or (isinstance(path, str) and path == ""):
        return None
    try:
        return Path(path).resolve(strict=False)
    except (OSError, RuntimeError, ValueError):
        return None


def report(root, now=None, max_age_days=7):
    """List linked worktrees of ``root`` by last-commit age, oldest first.

    The main worktree and bare entries are excluded. Each dict has
    ``path`` (as git lists it), ``branch`` (None when detached),
    ``last_commit_epoch`` (committer time of HEAD, or None when it
    cannot be read), ``age_days`` (``(now - last_commit_epoch)`` in
    days, or None), ``dirty``, ``locked`` and ``stale``. ``stale`` is
    true only when the age is known, exceeds ``max_age_days``, and the
    worktree is neither dirty nor locked. ``now`` is an epoch (or a
    datetime); None means the current time. Entries are sorted oldest
    first; entries with an unreadable HEAD time sort last, since their
    age is unknown, and ties break by path for determinism. Raises
    ValueError if ``root`` holds no repository, or if ``now`` /
    ``max_age_days`` is not a finite number.
    """
    # Validate the scalar arguments before touching the filesystem or
    # git, so a bad ``now``/``max_age_days`` fails the same way (and
    # just as fast) whatever ``root`` points at.
    now_epoch = _coerce_now(now)
    limit = _coerce_max_age_days(max_age_days)
    _given, repo_dir = _find_repo(root)

    result = _run_git(repo_dir, "worktree", "list", "--porcelain")
    if result.returncode != 0:
        return []
    records = _parse_porcelain(_stdout_text(result))

    # Git lists the main worktree (or the bare repository) first. Excluding
    # its resolved path as well guards against a duplicate listing.
    main_resolved = None
    if records and "bare" not in records[0]:
        main_resolved = _resolved(records[0].get("worktree", ""))

    entries = []
    for index, record in enumerate(records):
        if "bare" in record:
            continue
        if index == 0:
            continue  # the main worktree: never a cleanup candidate
        path = record.get("worktree") or ""
        if not path:
            continue
        if main_resolved is not None and _resolved(path) == main_resolved:
            continue

        locked = "locked" in record
        if "detached" in record:
            branch = None
        else:
            branch = _branch_name(record.get("branch"))

        epoch = _last_commit_epoch(path)
        dirty = _is_dirty(path)
        if epoch is None:
            # Unknown HEAD time: treat as not idle and never stale.
            dirty = True
            age_days = None
        else:
            try:
                age_days = (now_epoch - epoch) / _SECONDS_PER_DAY
            except OverflowError:
                age_days = (
                    float("inf") if now_epoch >= epoch else float("-inf")
                )
        stale = (
            epoch is not None
            and age_days is not None
            and age_days > limit
            and not dirty
            and not locked
        )
        entries.append({
            "path": path,
            "branch": branch,
            "last_commit_epoch": epoch,
            "age_days": age_days,
            "dirty": dirty,
            "locked": locked,
            "stale": stale,
        })

    entries.sort(key=lambda e: (
        e["last_commit_epoch"] is None,
        e["last_commit_epoch"] if e["last_commit_epoch"] is not None else 0,
        e["path"],
    ))
    return entries


def candidates(root, now=None, max_age_days=7):
    """The stale entries of :func:`report`, in the same oldest-first order.

    These are the idle per-row worktrees the lead can hand to the
    existing cleanup modules; this helper only reports them.
    """
    return [e for e in report(root, now=now, max_age_days=max_age_days) if e["stale"]]
