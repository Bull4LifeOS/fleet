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


def _run_git(cwd, *args):
    """Run git in ``cwd`` and return the completed process (never raises)."""
    try:
        return subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True, text=True, check=False,
        )
    except OSError as exc:  # e.g. git not on PATH
        return subprocess.CompletedProcess(["git", *args], 127, "", str(exc))


def _git_toplevel(path):
    """Repository toplevel containing ``path``, or None if there is none."""
    result = _run_git(path, "rev-parse", "--show-toplevel")
    if result.returncode == 0 and result.stdout.strip():
        return Path(result.stdout.strip())
    return None


def _find_repo(root):
    """Return ``(given_absolute, repo_toplevel)`` for ``root``.

    ``root`` may be a repository root (or any directory inside one), or a
    workspace directory holding the repository as an immediate child.
    Raises ValueError when no repository can be found that way.
    """
    given = Path(root).expanduser().absolute()
    if not given.exists():
        raise ValueError("root does not exist: %s" % (root,))
    toplevel = _git_toplevel(given)
    if toplevel is not None:
        return given, toplevel
    if given.is_dir():
        for child in sorted(given.iterdir()):
            # Never look inside a linked directory for the repository.
            if child.is_symlink() or not child.is_dir():
                continue
            if (child / ".git").exists():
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
    branch = str(raw).strip()
    if branch.startswith("refs/heads/"):
        branch = branch[len("refs/heads/"):]
    return branch or None


def _normalise_record(record):
    """One worktree record as ``{path, branch, bare, detached, locked}``."""
    if isinstance(record, (str, Path)):
        return {"path": str(record), "branch": None}
    if isinstance(record, dict):
        path = (
            record.get("worktree") or record.get("path")
            or record.get("worktree_path") or record.get("dir")
        )
        if path is None:
            return None
        return {
            "path": str(path),
            "branch": _branch_name(record.get("branch")),
            "bare": bool(record.get("bare")),
            "detached": bool(record.get("detached")),
            "locked": bool(record.get("locked")),
        }
    path = getattr(record, "path", None) or getattr(record, "worktree", None)
    if path is None:
        return None
    return {
        "path": str(path),
        "branch": _branch_name(getattr(record, "branch", None)),
        "bare": bool(getattr(record, "bare", False)),
        "detached": bool(getattr(record, "detached", False)),
        "locked": bool(getattr(record, "locked", False)),
    }


def _parse_porcelain(text):
    """Parse ``git worktree list --porcelain`` output into records."""
    records = []
    current = {}
    for line in (text or "").splitlines():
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
                records = [
                    rec
                    for rec in (
                        _normalise_record(r) for r in (list_fn(str(repo_root)) or [])
                    )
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
    if path.is_symlink():
        return False
    try:
        resolved = path.resolve(strict=False)
    except (OSError, RuntimeError):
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
            if current.is_symlink():
                linked = True
                break
        if linked:
            return False
        break
    return True


def _is_merged(repo_root, branch, main_branch):
    """True when ``branch`` is an ancestor of ``main_branch``."""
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
    if result.returncode != 0:
        return True
    if result.stdout.strip():
        return True
    if _clean is not None and hasattr(_clean, "verdict"):
        try:
            verdict = _clean.verdict(result.stdout, [], time.time())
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


def prune(root, main_branch="main", *, dry_run=False):
    """Remove worktrees under ``root`` whose branch has merged.

    ``root`` is a repository root (or a directory inside one), or a
    workspace directory holding the repository as an immediate child.
    Worktrees whose branch is an ancestor of ``main_branch`` are removed
    with ``git worktree remove`` unless they are dirty (clean guard) or
    their path fails the link/outside-root safety check; those are kept
    or skipped respectively and reported as such. With ``dry_run=True``
    nothing is removed and merged worktrees are only reported in
    ``removed``. Raises ValueError if ``root`` holds no repository.
    """
    given, repo_root = _find_repo(root)
    roots_lexical = []
    for candidate in (given, repo_root):
        if candidate not in roots_lexical:
            roots_lexical.append(candidate)
    roots_resolved = []
    for candidate in roots_lexical:
        resolved = candidate.resolve(strict=False)
        if resolved not in roots_resolved:
            roots_resolved.append(resolved)
    repo_resolved = repo_root.resolve(strict=False)

    result = PruneResult(
        dry_run=bool(dry_run),
        root=str(given),
        repo=str(repo_root),
        main_branch=main_branch,
    )

    for entry in _list_worktrees(repo_root):
        path = Path(entry["path"])
        path_str = str(path)

        if entry.get("bare"):
            result.skipped.append(path_str)
            continue
        # The main worktree is never removed, even though its branch is
        # trivially an ancestor of itself. A linked path to it is unsafe
        # rather than the main tree, so the link check comes first there:
        # is_symlink on the listed path decides.
        if path.is_symlink() or not _is_safe_worktree(
            path, roots_resolved, roots_lexical
        ):
            result.skipped.append(path_str)
            continue
        try:
            is_main = path.resolve(strict=False) == repo_resolved
        except (OSError, RuntimeError):
            is_main = False
        if is_main:
            result.kept.append(path_str)
            continue
        if not path.exists() or not path.is_dir():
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
        if path.is_symlink() or not _is_safe_worktree(
            path, roots_resolved, roots_lexical
        ):
            result.skipped.append(path_str)
            continue
        removal = _run_git(repo_root, "worktree", "remove", path_str)
        if removal.returncode == 0:
            result.removed.append(path_str)
        else:
            detail = (removal.stderr or removal.stdout or "").strip()
            result.errors.append("%s: %s" % (path_str, detail))
            result.kept.append(path_str)

    return result


# Natural aliases for callers that name the operation by its effect.
prune_merged_worktrees = prune
prune_merged = prune
