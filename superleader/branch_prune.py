"""superleader.branch_prune - delete local row branches already merged into main.

Landed work leaves a stale branch behind: ``worktree_prune`` removes the
worktree of a merged row but deliberately keeps its branch, so one branch
per row piles up in a burst with no safe cleanup path. This module closes
that gap by deleting the branches whose commits are already reachable from
the main branch, and nothing else.

A branch is deleted only when all of these hold:

* it is not the main branch itself,
* it is not checked out in any worktree (as recorded by
  ``superleader.worktree`` when it has landed, else by
  ``git worktree list --porcelain``),
* it is an ancestor of ``main_branch`` (``git merge-base --is-ancestor``),
  and ``git branch -d`` still accepts the deletion.

Only the safe ``-d`` delete is ever used: ``git branch -D`` would throw away
work, so a name git refuses to delete safely stays and is reported instead.
Branches come from ``git for-each-ref`` over ``refs/heads``, so remote-tracking
refs are never touched, and a name starting with ``-`` is skipped defensively
rather than handed to git. The entry point mirrors
``superleader.worktree_prune.prune``: same root handling, same ValueError for a
root that holds no repository, same result shape.
"""

import os
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

try:
    from . import worktree as _worktree
except ImportError:  # pragma: no cover - flat layout fallback
    try:
        import worktree as _worktree
    except ImportError:
        _worktree = None

__all__ = ["prune", "PruneResult"]


@dataclass
class PruneResult:
    """Outcome of one :func:`prune` run; branches are git's short names."""

    deleted: list[str] = field(default_factory=list)
    kept: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    dry_run: bool = False
    root: str = ""
    main_branch: str = "main"

    def to_dict(self):
        """Plain-dict view of the result, for reports and JSON logs."""
        return {
            "deleted": list(self.deleted),
            "kept": list(self.kept),
            "skipped": list(self.skipped),
            "errors": list(self.errors),
            "dry_run": self.dry_run,
            "root": self.root,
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
    a name-too-long path raised OSError where a newer interpreter returns
    False. Root handling must never abort a prune that way.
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

    A path that cannot even be stat'ed is not an existing repository, and
    the existence check that follows still decides the outcome.
    """
    try:
        return path.is_symlink()
    except (OSError, ValueError):
        return False


def _find_repo(root):
    """Return ``(given_absolute, repo_toplevel)`` for ``root``.

    ``root`` may be a repository root (or any directory inside one), or a
    workspace directory holding the repository as an immediate child.
    Raises ValueError when no repository can be found that way, exactly as
    :func:`superleader.worktree_prune.prune` does.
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


def _short_branch(ref):
    """Short branch name from a ref such as ``refs/heads/x``, else None."""
    if ref is None:
        return None
    branch = _as_text(ref).strip()
    if branch.startswith("refs/heads/"):
        branch = branch[len("refs/heads/"):]
    return branch or None


def _record_branch(record):
    """Short branch name of one worktree record, or None when absent.

    Row 1's records are dicts (with the branch already short, or a full
    ref); the porcelain fallback yields dicts too. Both spellings are
    accepted so a record never has to be reshaped for this module.
    """
    if isinstance(record, dict):
        value = record.get("branch")
    else:
        value = getattr(record, "branch", None)
    return _short_branch(value)


def _list_branches(repo_root):
    """``(error_detail, names)``: local branches via ``git for-each-ref``.

    ``refs/heads`` is the pattern, so remote-tracking refs are never
    listed and never deleted. A failed listing returns an error detail and
    no names: with nothing listed there is nothing safe to delete.
    """
    result = _run_git(
        repo_root, "for-each-ref", "--format=%(refname)", "refs/heads"
    )
    if result.returncode != 0:
        detail = (_as_text(result.stderr) or _as_text(result.stdout)).strip()
        return "git for-each-ref failed: %s" % (detail or "unknown error"), []
    names = []
    for line in _as_text(result.stdout).splitlines():
        branch = _short_branch(line.strip())
        if branch:
            names.append(branch)
    return None, names


def _checked_out_branches(repo_root):
    """Branch names checked out in some worktree of ``repo_root``.

    Row 1's ``list_worktrees`` is the authority when it has landed; the
    porcelain listing is the fallback, so this module works on its own.
    A worktree whose git data cannot be read counts as checking out
    nothing -- ``git branch -d`` still refuses a branch that is in use,
    which is the backstop that makes that safe.
    """
    if _worktree is not None:
        list_fn = getattr(_worktree, "list_worktrees", None)
        if callable(list_fn):
            try:
                listed = list_fn(str(repo_root)) or []
            except Exception:
                listed = []
            if not isinstance(listed, (str, bytes, dict)):
                return {
                    name
                    for name in (_record_branch(rec) for rec in listed)
                    if name
                }
    result = _run_git(repo_root, "worktree", "list", "--porcelain")
    if result.returncode != 0:
        return set()
    checked_out = set()
    for line in _as_text(result.stdout).splitlines():
        if not line.startswith("branch "):
            continue
        branch = _short_branch(line[len("branch "):])
        if branch:
            checked_out.add(branch)
    return checked_out


def _is_ancestor(repo_root, branch, main_branch):
    """True when ``branch`` is an ancestor of ``main_branch``."""
    if not isinstance(branch, str) or not isinstance(main_branch, str):
        return False
    if not branch or not main_branch:
        return False
    if branch.startswith("-") or main_branch.startswith("-"):
        return False
    result = _run_git(
        repo_root, "merge-base", "--is-ancestor", branch, main_branch
    )
    return result.returncode == 0


def _validate_main_branch(value):
    """``value`` as a usable main-branch short name, or raise ValueError.

    Surrounding whitespace and a ``refs/heads/`` prefix are stripped, so
    the name compared against listed branches is the short one; an empty,
    non-string, dash-led or whitespace/control-bearing name could
    otherwise be handed to git or crash the comparison.
    """
    if isinstance(value, bytes) or not isinstance(value, str):
        raise ValueError(
            "main_branch must be a string, not %s" % (type(value).__name__,)
        )
    cleaned = _short_branch(value.strip())
    if (
        cleaned is None
        or cleaned.startswith("-")
        or ".." in cleaned
        or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in cleaned)
    ):
        raise ValueError("invalid main_branch: %r" % (value,))
    return cleaned


def prune(root, main_branch="main", *, dry_run=False):
    """Delete the repository's local branches whose commits are in main.

    ``root`` is a repository root (or a directory inside one), or a
    workspace directory holding the repository as an immediate child.
    Every branch listed by ``git for-each-ref`` over ``refs/heads`` is
    deleted with the safe ``git branch -d`` when it is neither the main
    branch nor checked out in a worktree and it is an ancestor of
    ``main_branch``; anything git refuses to delete safely is kept and
    reported in ``errors``. With ``dry_run=True`` nothing is deleted and
    the branches that would go are reported in ``deleted``. Raises
    ValueError if ``root`` holds no repository or ``main_branch`` is not a
    usable branch name.
    """
    main_branch = _validate_main_branch(main_branch)
    given, repo_root = _find_repo(root)
    result = PruneResult(
        dry_run=bool(dry_run),
        root=str(given),
        main_branch=main_branch,
    )

    listing_error, branches = _list_branches(repo_root)
    if listing_error:
        result.errors.append(listing_error)
        return result
    checked_out = _checked_out_branches(repo_root)

    for name in branches:
        if name.startswith("-"):
            # Defensive: git would read such a name as an option.
            result.skipped.append(name)
            continue
        if name == main_branch or name in checked_out:
            result.kept.append(name)
            continue
        if not _is_ancestor(repo_root, name, main_branch):
            result.kept.append(name)
            continue
        if dry_run:
            result.deleted.append(name)
            continue
        deletion = _run_git(repo_root, "branch", "-d", name)
        if deletion.returncode == 0:
            result.deleted.append(name)
            continue
        detail = (_as_text(deletion.stderr) or _as_text(deletion.stdout)).strip()
        result.errors.append("%s: %s" % (name, detail))
        result.kept.append(name)

    return result