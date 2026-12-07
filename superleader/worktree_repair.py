"""superleader.worktree_repair - forget worktree registrations that vanished.

A builder that crashes (or a worktree removed by hand with ``rm -rf``)
leaves a registration behind in ``.git/worktrees/``: ``git worktree list``
still shows a directory that no longer exists, confusing every later
listing. This module finds those ghosts and forgets them with the one
sanctioned tool for the job, ``git worktree prune --expire now``.

It complements the two sibling cleanups without changing them:
``worktree_prune`` removes worktrees whose branch merged, and
``worktree_clean`` removes worktrees that are clean -- both act on
worktrees that still exist. Repair acts only on registrations whose
worktree directory has vanished, and it *never deletes a directory
itself*: the only mutating command it can run is the prune above, which
removes git's own administrative files, never worktree contents.

Safety classification, decided before anything is pruned:

* the main worktree is always ``kept``;
* a bare entry is ``skipped`` (there is no working tree to lose);
* a path whose final component is a symlink is ``skipped`` -- a link is
  never handed to any deletion step and its target is never followed;
* a locked entry is ``kept`` while its directory exists and ``skipped``
  when it has vanished (git's prune also respects locked entries, so the
  registration survives either way);
* anything else whose directory is gone (or that git itself marks
  ``prunable`` because its ``gitdir`` link is broken) is ``missing``.

With ``dry_run=True`` (the default) nothing is forgotten: candidates are
reported in ``would_prune``. With ``dry_run=False`` the prune runs --
and only when at least one safe candidate exists, so a repository whose
only oddities are locked or symlinked entries is left completely alone --
and candidates git no longer lists afterwards are reported in ``pruned``.
"""

import subprocess
from dataclasses import dataclass, field
from pathlib import Path

__all__ = ["repair", "RepairResult", "Result"]


@dataclass
class RepairResult:
    """Outcome of one :func:`repair` run; paths are strings as git listed them.

    ``missing`` holds every vanished registration that is safe to forget,
    in both modes. ``would_prune`` mirrors ``missing`` in a dry run (what
    a prune *would* forget) and is empty when the run actually prunes;
    ``pruned`` is the dual: populated only by an applying run, and only
    with candidates verified gone from a fresh ``git worktree list``.
    """

    missing: list[str] = field(default_factory=list)
    would_prune: list[str] = field(default_factory=list)
    pruned: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    kept: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    dry_run: bool = True
    root: str = ""
    repo: str = ""

    def to_dict(self):
        """Plain-dict view of the result, for reports and JSON logs."""
        return {
            "missing": list(self.missing),
            "would_prune": list(self.would_prune),
            "pruned": list(self.pruned),
            "skipped": list(self.skipped),
            "kept": list(self.kept),
            "errors": list(self.errors),
            "dry_run": self.dry_run,
            "root": self.root,
            "repo": self.repo,
        }

    def __getitem__(self, key):
        """Dict-style access to the :meth:`to_dict` view (``result["missing"]``)."""
        return self.to_dict()[key]

    def get(self, key, default=None):
        """Dict-style lookup with a default, like ``dict.get``."""
        return self.to_dict().get(key, default)


# Short alias, matching the naming style of the sibling result types.
Result = RepairResult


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
    # A bare repository has no working tree, so --show-toplevel fails
    # there; the repository root is then the git dir itself.
    if _run_git(given, "rev-parse", "--git-dir").returncode == 0:
        return given, given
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


def _parse_porcelain(text):
    """Parse ``git worktree list --porcelain`` output into records.

    Each record keeps the flags repair needs: ``bare``, ``locked``,
    ``prunable`` (the key itself, whose value is git's reason string),
    and ``path`` exactly as git spelled it.
    """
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
    parsed = []
    for record in records:
        path = record.get("worktree")
        if path is None:
            continue
        parsed.append({
            "path": path,
            "bare": "bare" in record,
            "locked": "locked" in record,
            "prunable": "prunable" in record,
        })
    return parsed


def _list_worktrees(repo_root):
    """Every worktree record of ``repo_root``, or None if git cannot list."""
    result = _run_git(repo_root, "worktree", "list", "--porcelain")
    if result.returncode != 0:
        return None
    return _parse_porcelain(result.stdout)


def _resolved(path):
    """Resolved string for ``path`` (which may not exist), or None."""
    try:
        return str(Path(path).resolve(strict=False))
    except (OSError, RuntimeError):
        return None


def _main_worktree_paths(repo_root):
    """Resolved strings naming the main worktree, however git spells the root.

    Three spellings can denote it: the repository toplevel of ``repo_root``
    itself, and the parent of the common dir when that dir is a ``.git``
    directory (which identifies the main tree even when ``repo_root`` is a
    linked worktree). The first-listed entry is handled by the caller.
    """
    candidates = []
    toplevel = _git_toplevel(repo_root)
    if toplevel is not None:
        resolved = _resolved(toplevel)
        if resolved:
            candidates.append(resolved)
    result = _run_git(repo_root, "rev-parse", "--git-common-dir")
    if result.returncode == 0 and result.stdout.strip():
        common = Path(result.stdout.strip())
        if not common.is_absolute():
            common = Path(repo_root) / common
        if common.name == ".git":
            resolved = _resolved(common.parent)
            if resolved and resolved not in candidates:
                candidates.append(resolved)
    return candidates


def repair(root, dry_run=True):
    """Forget registrations under ``root`` whose worktree directory vanished.

    ``root`` is a repository root (or a directory inside one), or a
    workspace directory holding the repository as an immediate child.
    Returns a :class:`RepairResult`: vanished-but-safe registrations in
    ``missing`` (mirrored into ``would_prune`` on a dry run, verified
    into ``pruned`` on an applying run), healthy entries in ``kept``,
    and bare / locked-vanished / symlink entries in ``skipped``.

    The only command that can change anything is
    ``git worktree prune --expire now``, run at most once and only when
    not ``dry_run`` and at least one safe candidate exists. This function
    never deletes a directory. Raises ValueError if ``root`` holds no
    repository or git cannot list its worktrees.
    """
    given, repo_root = _find_repo(root)
    entries = _list_worktrees(repo_root)
    if entries is None:
        raise ValueError("cannot list worktrees for repository: %s" % (root,))

    result = RepairResult(
        dry_run=bool(dry_run),
        root=str(given),
        repo=str(repo_root),
    )
    main_paths = _main_worktree_paths(repo_root)

    for index, entry in enumerate(entries):
        path_str = entry["path"]
        path = Path(path_str)

        if entry["bare"]:
            result.skipped.append(path_str)
            continue
        # A link is never the main worktree and never a prune candidate,
        # whatever it points at -- not even at the repository itself.
        if path.is_symlink():
            result.skipped.append(path_str)
            continue
        resolved = _resolved(path)
        if index == 0 or (resolved is not None and resolved in main_paths):
            # Git lists the main worktree first; the resolved spellings
            # cover being handed a linked worktree as the root.
            result.kept.append(path_str)
            continue
        if entry["locked"]:
            # Locked registrations survive pruning by design, vanished
            # or not; report which state they are in so callers can tell
            # a healthy lock from a ghost they must unlock by hand.
            if path.is_dir():
                result.kept.append(path_str)
            else:
                result.skipped.append(path_str)
            continue
        if not path.is_dir() or entry["prunable"]:
            # The directory is gone (or replaced), or git says its
            # gitdir link is broken: a ghost registration, safe for
            # ``git worktree prune`` to forget. We delete nothing here;
            # a leftover directory or file at this path stays untouched.
            result.missing.append(path_str)
            continue
        result.kept.append(path_str)

    if dry_run:
        result.would_prune = list(result.missing)
        return result

    # Re-check immediately before the one mutating step: a candidate
    # swapped for a symlink since listing is skipped, never pruned.
    candidates = []
    still_missing = []
    for path_str in result.missing:
        if Path(path_str).is_symlink():
            result.skipped.append(path_str)
        else:
            candidates.append(path_str)
            still_missing.append(path_str)
    result.missing = still_missing
    if not candidates:
        return result

    prune_result = _run_git(repo_root, "worktree", "prune", "--expire", "now")
    if prune_result.returncode != 0:
        detail = (prune_result.stderr or prune_result.stdout or "").strip()
        result.errors.append("git worktree prune: %s" % (detail,))

    after = _list_worktrees(repo_root)
    if after is None:
        result.errors.append("cannot re-list worktrees after prune")
        result.skipped.extend(candidates)
        return result
    listed_after = {_resolved(e["path"]) for e in after}
    for path_str in candidates:
        if _resolved(path_str) in listed_after:
            # Git kept it (something changed under us, e.g. a fresh
            # lock): report it as skipped rather than claiming a prune
            # that did not happen.
            result.skipped.append(path_str)
        else:
            result.pruned.append(path_str)
    return result
