"""superleader.worktree_prune - remove worktrees whose branch merged into main.

A merged branch leaves its worktree behind, taking disk and confusing the
fleet. This module lists a repository's worktrees, keeps every one whose
branch is not an ancestor of the main branch, and removes the rest with
``git worktree remove`` -- but only after two guards pass:

* the worktree must be clean (``git status --porcelain`` empty, as judged
  through ``superleader.clean`` when it is available), and
* the worktree path must resolve strictly inside a trusted root: the
  directory the caller passed, or the repository toplevel. A path that is
  itself a link, that passes through a link below the root, or that
  resolves outside the roots is skipped and never handed to git or to any
  deletion call, so a link can never drag an unrelated directory into a
  removal. The main worktree, detached-head worktrees, locked worktrees
  and worktrees on the main branch itself are always kept.

Row 1 (``superleader.worktree``) is used to list worktrees when it has
landed, and row 2 (``superleader.worktree_clean``) is consulted in dry-run
mode for its dirty verdict. Either import may be missing; the module then
falls back to calling ``git`` directly, so it works on its own.
"""

import os
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path

try:
    from . import clean as _clean
except ImportError:  # pragma: no cover - flat layout fallback
    try:
        import clean as _clean
    except ImportError:
        _clean = None

try:
    from . import worktree as _worktree
except ImportError:  # pragma: no cover - flat layout fallback
    try:
        import worktree as _worktree
    except ImportError:
        _worktree = None

try:
    from . import worktree_clean as _worktree_clean
except ImportError:  # pragma: no cover - flat layout fallback
    try:
        import worktree_clean as _worktree_clean
    except ImportError:
        _worktree_clean = None

__all__ = ["prune", "prune_merged_worktrees", "prune_merged", "PruneResult"]


@dataclass
class PruneResult:
    """Outcome of one :func:`prune` run; paths are strings as git listed them."""

    removed: list[str] = field(default_factory=list)
    kept: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    dry_run: bool = False
    root: str = ""
    repo: str = ""
    main_branch: str = "main"

    @property
    def pruned(self):
        """Alias for ``removed`` (the worktrees this run pruned)."""
        return self.removed

    def to_dict(self):
        """Plain-dict view of the result, for reports and JSON logs."""
        return {
            "removed": list(self.removed),
            "kept": list(self.kept),
            "skipped": list(self.skipped),
            "errors": list(self.errors),
            "dry_run": self.dry_run,
            "root": self.root,
            "repo": self.repo,
            "main_branch": self.main_branch,
        }


_GIT_TIMEOUT_SECONDS = 30


def _as_text(value):
    """``value`` as text: None becomes "", bytes are decoded lossily."""
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    if isinstance(value, str):
        return value
    return str(value)


def _git_env():
    """Environment for git calls: never page, never prompt for credentials."""
    env = dict(os.environ)
    env.setdefault("GIT_PAGER", "cat")
    env.setdefault("PAGER", "cat")
    env.setdefault("GIT_TERMINAL_PROMPT", "0")
    return env


def _run_git(cwd, *args):
    """Run git in ``cwd`` and return the completed process (never raises).

    A timeout (and DEVNULL stdin plus prompt/pager suppression) keeps a
    hung or credential-prompting git from blocking a prune forever, and
    output is normalised to text so callers can always ``.strip()`` it.
    """
    try:
        result = subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True, text=True, check=False,
            timeout=_GIT_TIMEOUT_SECONDS, stdin=subprocess.DEVNULL,
            env=_git_env(),
        )
    except subprocess.SubprocessError as exc:  # includes TimeoutExpired
        return subprocess.CompletedProcess(["git", *args], 124, "", str(exc))
    except (OSError, ValueError) as exc:  # git not on PATH, embedded NUL, ...
        return subprocess.CompletedProcess(["git", *args], 127, "", str(exc))
    result.stdout = _as_text(result.stdout)
    result.stderr = _as_text(result.stderr)
    return result


def _git_toplevel(path):
    """Repository toplevel containing ``path``, or None if there is none."""
    result = _run_git(path, "rev-parse", "--show-toplevel")
    text = _as_text(result.stdout).strip()
    if result.returncode == 0 and text:
        return Path(text).expanduser().absolute()
    return None


def _safe_exists(path):
    """``path.exists()`` as False instead of a raise for un-stat-able paths.

    Python < 3.13 ``pathlib`` predicates only suppress ENOENT/ENOTDIR, so
    a name-too-long (ENAMETOOLONG) path raised OSError -- and the test
    runner's Python 3.12 raised it where a newer interpreter returns
    False. Messy listing input must never abort a prune that way.
    """
    try:
        return path.exists()
    except (OSError, ValueError):
        return False


def _safe_is_dir(path):
    """``path.is_dir()`` as False instead of a raise (see _safe_exists)."""
    try:
        return path.is_dir()
    except (OSError, ValueError):
        return False


def _safe_is_symlink(path):
    """``path.is_symlink()`` as False instead of a raise (see _safe_exists).

    False on error is safe here: a path that cannot even be stat'ed
    cannot be an existing worktree, and the existence/inside-root
    checks that follow still decide whether it is skipped.
    """
    try:
        return path.is_symlink()
    except (OSError, ValueError):
        return False


def _find_repo(root):
    """Return ``(given_absolute, repo_toplevel)`` for ``root``.

    ``root`` may be a repository root (or any directory inside one), or a
    workspace directory holding the repository as an immediate child.
    Raises ValueError when no repository can be found that way.
    """
    try:
        raw = os.fspath(root)
    except (TypeError, ValueError, RuntimeError, OSError):
        raise ValueError(
            "root must be a path string, not %s" % (type(root).__name__,)
        ) from None
    if isinstance(raw, bytes) or not isinstance(raw, str) or not raw.strip():
        # An empty root must never silently mean the current directory.
        raise ValueError("root does not exist: %s" % (root,))
    try:
        given = Path(raw).expanduser().absolute()
    except (ValueError, RuntimeError, OSError):
        raise ValueError("root does not exist: %s" % (root,)) from None
    if not _safe_exists(given):
        raise ValueError("root does not exist: %s" % (root,))
    toplevel = _git_toplevel(given)
    if toplevel is not None:
        return given, toplevel
    if _safe_is_dir(given):
        try:
            children = sorted(given.iterdir())
        except (OSError, ValueError):  # unreadable workspace: no repo below
            children = []
        for child in children:
            # Never look inside a linked directory for the repository.
            if _safe_is_symlink(child) or not _safe_is_dir(child):
                continue
            if _safe_exists(child / ".git"):
                toplevel = _git_toplevel(child)
                if toplevel is not None:
                    return given, toplevel
    raise ValueError(
        "not a git repository (or a directory holding one): %s" % (root,)
    )


def _branch_name(raw):
    """Short branch name from a porcelain ref such as ``refs/heads/x``."""
    if raw is None:
        return None
    branch = _as_text(raw).strip()
    if branch.startswith("refs/heads/"):
        branch = branch[len("refs/heads/"):]
    return branch or None


def _record_path(value):
    """A record's path as a string, or None when missing or unusable."""
    if value is None:
        return None
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    if not isinstance(value, (str, os.PathLike)):
        return None
    try:
        raw = os.fspath(value)
    except (TypeError, ValueError, RuntimeError, OSError):
        return None
    if isinstance(raw, bytes):
        return raw.decode("utf-8", errors="replace")
    return raw


def _normalise_record(record):
    """One worktree record as ``{path, branch, bare, detached, locked}``."""
    if isinstance(record, (str, bytes, os.PathLike)):
        path = _record_path(record)
        if not path or path == ".":
            return None
        return {"path": path, "branch": None}
    if isinstance(record, dict):
        raw_path = (
            record.get("worktree") or record.get("path")
            or record.get("worktree_path") or record.get("dir")
        )
        path = _record_path(raw_path)
        if not path or path == ".":
            return None
        return {
            "path": path,
            "branch": _branch_name(record.get("branch")),
            "bare": bool(record.get("bare")),
            "detached": bool(record.get("detached")),
            "locked": bool(record.get("locked")),
        }
    path = _record_path(
        getattr(record, "path", None) or getattr(record, "worktree", None)
    )
    if not path or path == ".":
        return None
    return {
        "path": path,
        "branch": _branch_name(getattr(record, "branch", None)),
        "bare": bool(getattr(record, "bare", False)),
        "detached": bool(getattr(record, "detached", False)),
        "locked": bool(getattr(record, "locked", False)),
    }


def _parse_porcelain(text):
    """Parse ``git worktree list --porcelain`` output into records."""
    records = []
    current = {}
    for line in _as_text(text).splitlines():
        if line == "":
            if current:
                records.append(current)
                current = {}
            continue
        key, sep, value = line.partition(" ")
        current[key] = value if sep else ""
    if current:
        records.append(current)
    return [rec for rec in (_normalise_record(r) for r in records) if rec]


def _list_worktrees(repo_root):
    """Every worktree of ``repo_root``, via row 1 if landed, else git itself."""
    if _worktree is not None:
        list_fn = getattr(_worktree, "list_worktrees", None)
        if callable(list_fn):
            try:
                listed = list_fn(str(repo_root)) or []
                if isinstance(listed, (str, bytes, dict)):
                    listed = []
                records = [
                    rec
                    for rec in (_normalise_record(r) for r in listed)
                    if rec
                ]
            except Exception:
                records = []
            if records:
                return records
    result = _run_git(repo_root, "worktree", "list", "--porcelain")
    if result.returncode != 0:
        return []
    return _parse_porcelain(result.stdout)


def _inside(path, root):
    """True when resolved ``path`` is ``root`` itself or below it."""
    try:
        path.relative_to(root)
    except ValueError:
        return False
    return True


def _is_safe_worktree(path, roots_resolved, roots_lexical):
    """True when ``path`` may be handed to ``git worktree remove``.

    The final component must not be a link, no component below a trusted
    root may be a link, and the resolved path must stay inside a trusted
    root. Ancestors *above* the root are deliberately not inspected: a
    temporary directory reached through a link (common on some systems)
    must not condemn every legitimate worktree below the root, and the
    resolved-path comparison already covers escapes.
    """
    if _safe_is_symlink(path):
        return False
    try:
        resolved = path.resolve(strict=False)
    except (OSError, RuntimeError, ValueError):
        return False
    if not any(_inside(resolved, root) for root in roots_resolved):
        return False
    absolute = path.absolute()
    for root in roots_lexical:
        try:
            relative = absolute.relative_to(root)
        except ValueError:
            continue
        current = root
        linked = False
        for part in relative.parts:
            current = current / part
            if _safe_is_symlink(current):
                linked = True
                break
        if linked:
            return False
        break
    return True


def _is_merged(repo_root, branch, main_branch):
    """True when ``branch`` is an ancestor of ``main_branch``."""
    if not isinstance(branch, str) or not isinstance(main_branch, str):
        return False
    if not branch or branch.startswith("-") or main_branch.startswith("-"):
        return False
    result = _run_git(repo_root, "merge-base", "--is-ancestor", branch, main_branch)
    return result.returncode == 0


def _is_dirty(worktree_path):
    """True when the worktree has uncommitted or untracked changes.

    Unknown status (git fails) counts as dirty: when in doubt, keep.
    ``superleader.clean`` is the authority on what counts as dirty when
    it is available.
    """
    result = _run_git(worktree_path, "status", "--porcelain")
    stdout = _as_text(result.stdout)
    if result.returncode != 0:
        return True
    if stdout.strip():
        return True
    if _clean is not None and hasattr(_clean, "verdict"):
        try:
            verdict = _clean.verdict(stdout, [], time.time())
        except Exception:
            return False
        if isinstance(verdict, dict):
            return not bool(verdict.get("ok", True))
    return False


def _passes_cleanup_guard(repo_root, worktree_path):
    """Row 2's dirty verdict for one worktree, consulted without deleting.

    ``worktree_clean.cleanup`` is asked for ``dry_run=True`` *and*
    ``remove=False``: this module only wants row 2's verdict, never its
    removal, and a prune in dry-run mode must be unable to delete a
    worktree through a guard call even if a cleanup implementation
    honours only one of those flags. Its age limit is raised so that a
    merged branch's age alone does not block pruning -- dirty is the
    guard that matters here, and link safety has already been enforced
    by :func:`_is_safe_worktree` (its own root walk also inspects
    ancestors above the root, which is stricter than this module's
    policy). Any failure to consult row 2 falls back to the porcelain
    check in :func:`_is_dirty`.
    """
    if _worktree_clean is None:
        return True
    fn = getattr(_worktree_clean, "cleanup", None) or getattr(
        _worktree_clean, "clean", None
    )
    if not callable(fn):
        return True
    result = None
    for kwargs in (
        {"dry_run": True, "remove": False, "max_age_days": 36500},
        {"dry_run": True, "remove": False},
        {"dry_run": True},
    ):
        try:
            result = fn(repo_root, [worktree_path], **kwargs)
            break
        except TypeError:
            continue
        except Exception:
            return True
    if result is None:
        return True
    results = getattr(result, "results", None)
    if isinstance(results, (list, tuple)) and results:
        first = results[0]
        if isinstance(first, dict) and "ok" in first:
            return bool(first["ok"])
    return True


def _validate_main_branch(value):
    """``value`` as a usable main-branch short name, or raise ValueError.

    Surrounding whitespace and a ``refs/heads/`` prefix are stripped, so
    the name compared against porcelain branch names is the short one;
    an empty, non-string, dash-led or whitespace/control-bearing name
    could otherwise be handed to git or crash the comparison.
    """
    if isinstance(value, bytes) or not isinstance(value, str):
        raise ValueError(
            "main_branch must be a string, not %s" % (type(value).__name__,)
        )
    cleaned = _branch_name(value.strip())
    if (
        cleaned is None
        or cleaned.startswith("-")
        or ".." in cleaned
        or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in cleaned)
    ):
        raise ValueError("invalid main_branch: %r" % (value,))
    return cleaned


def prune(root, main_branch="main", *, dry_run=False):
    """Remove worktrees under ``root`` whose branch has merged.

    ``root`` is a repository root (or a directory inside one), or a
    workspace directory holding the repository as an immediate child.
    Worktrees whose branch is an ancestor of ``main_branch`` are removed
    with ``git worktree remove`` unless they are dirty (clean guard) or
    their path fails the link/outside-root safety check; those are kept
    or skipped respectively and reported as such. With ``dry_run=True``
    nothing is removed and merged worktrees are only reported in
    ``removed``. Raises ValueError if ``root`` holds no repository, or
    if ``root``/``main_branch`` are not usable path/name values.
    """
    main_branch = _validate_main_branch(main_branch)
    given, repo_root = _find_repo(root)
    roots_lexical = []
    for candidate in (given, repo_root):
        if candidate not in roots_lexical:
            roots_lexical.append(candidate)
    roots_resolved = []
    for candidate in roots_lexical:
        try:
            resolved = candidate.resolve(strict=False)
        except (OSError, RuntimeError, ValueError):
            resolved = candidate.absolute()
        if resolved not in roots_resolved:
            roots_resolved.append(resolved)
    try:
        repo_resolved = repo_root.resolve(strict=False)
    except (OSError, RuntimeError, ValueError):
        repo_resolved = repo_root.absolute()

    result = PruneResult(
        dry_run=bool(dry_run),
        root=str(given),
        repo=str(repo_root),
        main_branch=main_branch,
    )

    for raw_entry in _list_worktrees(repo_root):
        entry = _normalise_record(raw_entry)
        if entry is None:
            continue
        path = Path(entry["path"])
        path_str = str(path)

        if entry.get("bare"):
            result.skipped.append(path_str)
            continue
        # The main worktree is never removed, even though its branch is
        # trivially an ancestor of itself. A linked path to it is unsafe
        # rather than the main tree, so the link check comes first there:
        # is_symlink on the listed path decides.
        if _safe_is_symlink(path) or not _is_safe_worktree(
            path, roots_resolved, roots_lexical
        ):
            result.skipped.append(path_str)
            continue
        try:
            is_main = path.resolve(strict=False) == repo_resolved
        except (OSError, RuntimeError, ValueError):
            is_main = False
        if is_main:
            result.kept.append(path_str)
            continue
        if not _safe_exists(path) or not _safe_is_dir(path):
            # Missing (or no longer a directory): there is nothing safe
            # to remove; git forgets such entries on its own.
            result.skipped.append(path_str)
            continue

        branch = entry.get("branch")
        if entry.get("detached") or not branch or branch == main_branch:
            result.kept.append(path_str)
            continue
        if entry.get("locked") or not _is_merged(repo_root, branch, main_branch):
            result.kept.append(path_str)
            continue
        if _is_dirty(path) or not _passes_cleanup_guard(repo_root, path):
            result.kept.append(path_str)
            continue

        if dry_run:
            result.removed.append(path_str)
            continue

        # Re-check immediately before removal: the path must still be the
        # safe directory the guards approved, not a swapped-in link.
        if _safe_is_symlink(path) or not _is_safe_worktree(
            path, roots_resolved, roots_lexical
        ):
            result.skipped.append(path_str)
            continue
        removal = _run_git(repo_root, "worktree", "remove", path_str)
        if removal.returncode == 0:
            result.removed.append(path_str)
        else:
            detail = (_as_text(removal.stderr) or _as_text(removal.stdout)).strip()
            result.errors.append("%s: %s" % (path_str, detail))
            result.kept.append(path_str)

    return result


# Natural aliases for callers that name the operation by its effect.
prune_merged_worktrees = prune
prune_merged = prune
