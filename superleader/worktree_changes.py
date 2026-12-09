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


_LISTS = ("staged", "unstaged", "untracked", "deleted", "renamed", "conflicted")


def _coerce_text(value):
    """Coerce porcelain input to text without ever raising.

    ``clean._coerce_text`` already handles None, bytes and line lists; the
    local copy is a fallback for a flat layout where that helper is absent.
    """
    helper = getattr(_clean, "_coerce_text", None)
    if helper is not None:
        try:
            return helper(value)
        except Exception:
            pass
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace")
    try:
        return str(value)
    except Exception:
        return ""


def _path_text(value):
    """Return a path argument as text, or ``None`` when it cannot be one.

    Strings pass through, bytes decode as UTF-8, and path-like objects use
    ``os.fspath``. Numbers, ``None`` and objects that refuse both fail closed
    so ``changes`` can report them instead of crashing.
    """
    if value is None:
        return None
    if isinstance(value, (bytes, bytearray)):
        text = bytes(value).decode("utf-8", "replace")
    else:
        try:
            raw = os.fspath(value)
        except Exception:
            return None
        if isinstance(raw, (bytes, bytearray)):
            text = bytes(raw).decode("utf-8", "replace")
        elif isinstance(raw, str):
            text = raw
        else:
            return None
    return text or None


def _result(path, categorized=None, error=None):
    """Build the return dict; an error is never reported as clean."""
    data = categorized if categorized is not None else {key: [] for key in _LISTS}
    dirty = any(data[key] for key in _LISTS)
    result = {
        "path": path,
        "clean": not dirty and not error,
        "dirty": dirty,
    }
    for key in _LISTS:
        result[key] = data[key]
    result["error"] = error
    return result


def _fallback_untracked(text):
    out = []
    for line in text.splitlines():
        if line.startswith("?? "):
            path = _unquote(line[3:])
            if path:
                out.append(path)
    return sorted(out)


def _porcelain(worktree):
    """Return ``git status --porcelain=v1`` output for ``worktree``."""
    result = subprocess.run(
        ["git", "status", "--porcelain=v1"],
        cwd=worktree,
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
    text = (_coerce_text(porcelain_text)
            if isinstance(porcelain_text, (str, bytes, bytearray, list, tuple))
            else "")

    for line in text.splitlines():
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
        if not entry_path:
            continue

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

    try:
        untracked = _clean.untracked(text)
    except Exception:
        untracked = _fallback_untracked(text)

    return {
        "staged": sorted(staged),
        "unstaged": sorted(unstaged),
        "untracked": untracked,
        "deleted": sorted(deleted),
        "renamed": sorted(renamed),
        "conflicted": sorted(conflicted),
    }


def changes(root, worktree):
    """Categorize the changes in ``worktree`` (inside ``root``) by state.

    Returns a dict with ``path`` (the worktree path as a string), ``clean``
    and ``dirty`` booleans, ``error`` (``None`` on success, else a reason),
    and sorted ``staged``, ``unstaged``, ``untracked``, ``deleted``,
    ``renamed`` and ``conflicted`` lists parsed from
    ``git status --porcelain=v1``. ``clean`` is true only when there is no
    error and every list is empty, so tracked edits and staged work count as
    dirty even though ``superleader.clean`` would call the tree clean.

    Invalid, missing and non-directory arguments return an error result
    instead of raising, because leads and builders pass unchecked board data.
    A path that exists but escapes ``root`` still raises ``ValueError``.
    """
    root_path = _path_text(root)
    wt_path = _path_text(worktree)
    if root_path is None or wt_path is None:
        return _result(wt_path or "", error="invalid root or worktree path")
    if not os.path.isdir(root_path):
        return _result(
            wt_path, error="root is missing or not a directory: %s" % root_path)
    if not os.path.isdir(wt_path):
        return _result(
            wt_path,
            error="worktree is missing or not a directory: %s" % wt_path)
    if not inside_root(root_path, wt_path):
        raise ValueError("worktree path escapes the repository tree")
    try:
        categorized = _categorize(_porcelain(wt_path))
    except Exception as exc:
        return _result(
            wt_path,
            error="not a git worktree: %s (%s)" % (wt_path, exc))
    return _result(wt_path, categorized)


__all__ = ["changes"]
