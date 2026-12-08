"""superleader.worktree_changes - tracked changes in a worktree, by state.

``superleader.clean`` (and therefore ``superleader.worktree_status``) answers
only one question: are there untracked or stale temporary files? A worktree
with staged or unstaged edits to tracked files therefore still reports clean.
This module answers the fuller question the lead needs: what has changed, and
in which state -- staged, unstaged, untracked, deleted, renamed or
conflicted -- by parsing ``git status --porcelain=v1`` XY codes.

The semantics of the older modules are deliberately left unchanged, because
other callers rely on them. The path guard is reused from
``superleader.worktree_status`` and the untracked list from
``superleader.clean``, so those answers stay consistent with this one.
"""

import ntpath
import os
import subprocess

try:
    from . import clean as _clean
    from .worktree_status import inside_root
except ImportError:  # pragma: no cover - flat layout fallback
    import clean as _clean
    from worktree_status import inside_root


def _unquote(path):
    """Unquote a git porcelain path if it was C-style quoted."""
    if hasattr(_clean, "_unquote"):
        return _clean._unquote(path)
    path = path.strip()
    if len(path) >= 2 and path.startswith('"') and path.endswith('"'):
        return path[1:-1]
    return path


def _porcelain(worktree):
    """Return ``git status --porcelain=v1`` output for ``worktree``."""
    result = subprocess.run(
        ["git", "status", "--porcelain=v1"],
        cwd=str(worktree),
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise ValueError("not a git worktree: %s" % (worktree,))
    return result.stdout


def _categorize(porcelain_text):
    """Split porcelain v1 lines into path lists by their XY codes.

    X describes the index (staged) state and Y the worktree (unstaged) state;
    a space means unmodified on that side. A path can appear in more than one
    list: ``MM`` is both staged and unstaged, a staged deletion is also
    staged, and an unmerged path is conflicted as well as carrying its X/Y
    codes. Renames are recorded as ``old -> new`` text in ``renamed`` while
    the other lists name the new path. Untracked entries are delegated to
    ``superleader.clean.untracked`` so the two agree exactly.
    """
    staged = []
    unstaged = []
    deleted = []
    renamed = []
    conflicted = []

    for line in porcelain_text.splitlines():
        if len(line) < 3:
            continue
        x, y = line[0], line[1]
        xy = line[:2]
        if xy in ("??", "!!"):
            # Untracked is handled by clean.untracked below; ignored
            # files are not changes at all.
            continue
        raw = line[3:]

        rename_text = None
        if ("R" in xy or "C" in xy) and " -> " in raw:
            old_raw, new_raw = raw.split(" -> ", 1)
            old = _unquote(old_raw)
            new = _unquote(new_raw)
            entry_path = new
            rename_text = "%s -> %s" % (old, new)
        else:
            entry_path = _unquote(raw)

        if x not in (" ", "?", "!"):
            staged.append(entry_path)
        if y not in (" ", "?", "!"):
            unstaged.append(entry_path)
        if x == "D" or y == "D":
            deleted.append(entry_path)
        if "R" in xy:
            renamed.append(rename_text if rename_text is not None else entry_path)
        if x == "U" or y == "U" or xy in ("AA", "DD"):
            conflicted.append(entry_path)

    return {
        "staged": sorted(staged),
        "unstaged": sorted(unstaged),
        "untracked": _clean.untracked(porcelain_text),
        "deleted": sorted(deleted),
        "renamed": sorted(renamed),
        "conflicted": sorted(conflicted),
    }


def changes(root, worktree):
    """Categorize the changes in ``worktree`` (inside ``root``) by state.

    Returns a dict with ``path`` (the worktree path as a string), ``clean``
    and ``dirty`` booleans, and sorted ``staged``, ``unstaged``,
    ``untracked``, ``deleted``, ``renamed`` and ``conflicted`` lists parsed
    from ``git status --porcelain=v1``. ``clean`` is true only when every
    list is empty, so tracked edits and staged work count as dirty even
    though ``superleader.clean`` would call the tree clean. Raises
    ValueError when ``worktree`` is outside ``root``.
    """
    if not inside_root(root, worktree):
        raise ValueError("worktree path escapes the repository tree")
    categorized = _categorize(_porcelain(worktree))
    dirty = any(categorized[key] for key in (
        "staged", "unstaged", "untracked", "deleted", "renamed", "conflicted",
    ))
    return {
        "path": str(worktree),
        "clean": not dirty,
        "dirty": dirty,
        "staged": categorized["staged"],
        "unstaged": categorized["unstaged"],
        "untracked": categorized["untracked"],
        "deleted": categorized["deleted"],
        "renamed": categorized["renamed"],
        "conflicted": categorized["conflicted"],
    }


__all__ = ["changes"]
