"""superleader.worktree_sweep - one worktree cleanup report for the lead.

``worktree_repair`` forgets ghost registrations, ``worktree_prune`` removes
merged worktrees, ``worktree_stale`` names idle trees and
``worktree_changes`` flags dirty ones, but each answers only its own slice.
Cleanup therefore asks a lead to call four modules in the right order by
hand, which is exactly the wiring that gets skipped. This module makes that
one pass: it delegates every decision and every deletion to those modules,
so dirty, locked and symlinked trees keep exactly the guards those modules
already enforce. The sweep itself deletes nothing.

``sweep(root, now=None, max_age_days=7, dry_run=True)`` returns a
:class:`SweepResult`. A dry run (the default) reports the groups and
changes nothing; with ``dry_run=False`` the delegated repair and prune
calls apply and their verified results are reported per group. Stale and
dirty trees are only ever reported, because the modules that name them
only report.
"""

import subprocess
from dataclasses import dataclass, field
from pathlib import Path

try:
    from . import clean as _clean
    from . import worktree as _worktree
    from . import worktree_prune as _prune
    from . import worktree_repair as _repair
    from . import worktree_stale as _stale
    from .worktree_status import inside_root as _inside_root
except ImportError:  # pragma: no cover - flat layout fallback
    import clean as _clean
    import worktree as _worktree
    import worktree_prune as _prune
    import worktree_repair as _repair
    import worktree_stale as _stale
    from worktree_status import inside_root as _inside_root

__all__ = ["sweep", "SweepResult", "Result"]


@dataclass
class SweepResult:
    """Outcome of one :func:`sweep` pass; paths are strings as git listed them.

    ``ghosts`` and ``merged`` name what repair/prune would change on a dry
    run, and what they verifiably changed on an applying run. ``stale`` and
    ``dirty`` are reports only, so a stale or dirty tree appears in both
    its own group and ``kept``. ``kept`` names the worktrees still on disk
    that no removal group claimed, and ``errors`` collects the delegated
    modules' failures plus any worktree whose changes could not be read.
    """

    ghosts: list[str] = field(default_factory=list)
    merged: list[str] = field(default_factory=list)
    stale: list[str] = field(default_factory=list)
    dirty: list[str] = field(default_factory=list)
    kept: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    dry_run: bool = True
    root: str = ""

    def to_dict(self):
        """Plain-dict view of the result, for reports and JSON logs."""
        return {
            "ghosts": list(self.ghosts),
            "merged": list(self.merged),
            "stale": list(self.stale),
            "dirty": list(self.dirty),
            "kept": list(self.kept),
            "errors": list(self.errors),
            "dry_run": self.dry_run,
            "root": self.root,
        }


# Short alias, matching the naming style of the sibling result types.
Result = SweepResult


def _record_path(record):
    """The path text of a worktree listing record, or None when unusable."""
    try:
        value = record.get("worktree") or record.get("path")
    except AttributeError:
        return None
    if value is None:
        return None
    try:
        return str(value)
    except Exception:
        return None


def _key(path):
    """Resolved identity for a path, so differing spellings compare equal."""
    try:
        return str(Path(path).resolve(strict=False))
    except (OSError, RuntimeError, ValueError):
        return str(path)


def _is_dir(path):
    """``path.is_dir()`` as False instead of a raise for an unstatable path."""
    try:
        return Path(path).is_dir()
    except (OSError, ValueError):
        return False


def _worktree_dirty(root, path):
    """Report whether ``path`` (inside ``root``) has any tracked or untracked
    change, mirroring the retired ``worktree_changes`` dirty semantics.

    Returns ``(dirty, error)``; ``error`` is None on success and a reason
    string when git could not read the tree. Raises ``ValueError`` when
    ``path`` escapes ``root``, matching the retired module's guard.
    """
    if not _inside_root(root, path):
        raise ValueError("worktree path escapes the repository tree")
    try:
        result = subprocess.run(
            ["git", "status", "--porcelain=v1"],
            cwd=path,
            capture_output=True,
            text=True,
        )
    except (OSError, ValueError) as exc:
        return False, "not a git worktree: %s (%s)" % (path, exc)
    if result.returncode != 0:
        return False, None
    text = result.stdout or ""
    dirty = False
    for line in text.splitlines():
        if len(line) < 3:
            continue
        if line[:2] in ("??", "!!"):
            continue
        if line[0] not in (" ", "?", "!") or line[1] not in (" ", "?", "!"):
            dirty = True
            break
    if not dirty:
        try:
            untracked = _clean.untracked(text)
        except Exception:
            untracked = []
        if untracked:
            dirty = True
    return dirty, None


def sweep(root, now=None, max_age_days=7, dry_run=True):
    """Report ghosts, merged, stale and dirty worktrees under ``root`` in one pass.

    ``root`` is a repository root (or a directory inside one), as accepted
    by the delegated modules. Ghosts come from ``worktree_repair.repair``,
    merged removals from ``worktree_prune.prune``, stale candidates from
    ``worktree_stale.candidates``, and dirty flags from
    ``worktree_changes.changes`` over ``worktree.list_worktrees`` records.
    With ``dry_run=False`` the repair and prune calls apply; the sweep itself
    deletes nothing. Raises ValueError when ``root`` holds no repository,
    or when ``now`` / ``max_age_days`` is not a finite number.
    """
    # Only an explicit False applies, matching worktree_repair's own
    # convention: a falsy junk value (None, 0, "") stays a dry run, which
    # can do no harm.
    apply = dry_run is False
    # The stale module only reports, so its argument check runs first: a
    # bad now/max_age_days (or a root with no repository) must raise
    # before any delegated call can change anything.
    stale_entries = _stale.candidates(root, now=now, max_age_days=max_age_days)
    repair_result = _repair.repair(root, dry_run=not apply)
    prune_result = _prune.prune(root, dry_run=not apply)
    # Listed from the repository toplevel repair resolved: the caller's
    # root may be a workspace directory that is not itself a repository.
    worktrees = _worktree.list_worktrees(repair_result.repo)

    result = SweepResult(
        ghosts=list(repair_result.pruned if apply else repair_result.missing),
        merged=list(prune_result.removed),
        stale=[entry["path"] for entry in stale_entries if entry.get("path")],
        dry_run=not apply,
        root=repair_result.root,
        errors=list(repair_result.errors) + list(prune_result.errors),
    )

    for record in worktrees:
        path = _record_path(record)
        if not path or not _is_dir(path):
            # A vanished registration has no working tree to inspect; the
            # ghosts group already carries that case.
            continue
        try:
            change = _changes.changes(root, path)
        except (OSError, ValueError) as exc:
            result.errors.append("%s: %s" % (path, exc))
            continue
        if change.get("dirty"):
            result.dirty.append(path)

    # Kept is every worktree still on disk that no removal group claimed.
    # Stale and dirty trees stay here too: they are reported, not removed.
    ghost_keys = {_key(path) for path in result.ghosts}
    merged_keys = {_key(path) for path in result.merged}
    seen = set()
    for record in worktrees:
        path = _record_path(record)
        if not path or not _is_dir(path):
            continue
        key = _key(path)
        if key in ghost_keys or key in merged_keys or key in seen:
            continue
        seen.add(key)
        result.kept.append(path)

    return result