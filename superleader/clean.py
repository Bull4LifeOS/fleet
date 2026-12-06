"""superleader.clean - the check a builder runs before it says done.

A clean tree has no untracked files of its own and no stale temporary files. This
module reads the porcelain output of ``git status`` and a list of temporary files
with their modification times, and reports what is still dirty.
"""


import ast

_DAY = 24 * 60 * 60


def _unquote(path):
    """Unquote a git porcelain path if it was C-style quoted."""
    path = path.strip()
    if len(path) >= 2 and path.startswith('"') and path.endswith('"'):
        try:
            return ast.literal_eval(path)
        except (ValueError, SyntaxError):
            return path[1:-1]
    return path


def untracked(porcelain_text):
    """Sorted paths of the untracked (``?? ``) entries in porcelain output.

    Git quotes paths containing spaces or other unusual characters; those quotes
    are stripped so callers see the real path.
    """
    if porcelain_text is None:
        porcelain_text = ""
    if not isinstance(porcelain_text, str):
        porcelain_text = str(porcelain_text)
    out = []
    for line in porcelain_text.splitlines():
        if line.startswith("?? "):
            out.append(_unquote(line[3:]))
    return sorted(out)


def _mtime_of(item):
    """Extract (path, epoch) from a tmp_files entry in any supported shape."""
    if isinstance(item, (tuple, list)):
        if len(item) == 0:
            return None, 0
        path = item[0]
        epoch = item[1] if len(item) > 1 else 0
        return path, epoch
    if isinstance(item, dict):
        path = item.get("path", item.get("name", item.get("file")))
        epoch = item.get("mtime", item.get("epoch", item.get("modified")))
        if epoch is None:
            epoch = 0
        return path, epoch
    if item is None:
        return None, 0
    # Fall back to (path, now?) - a bare string has no mtime; treat as 0.
    return item, 0


def stale(paths_with_mtime, now, max_age_days=3):
    """Paths whose modification time is older than ``max_age_days`` days.

    ``paths_with_mtime`` is a list of ``(path, epoch)`` pairs (dicts with
    ``path``/``mtime`` keys are also accepted). A file is stale when
    ``now - mtime`` is strictly greater than the limit.
    """
    limit = max_age_days * _DAY
    out = []
    for item in (paths_with_mtime or []):
        path, epoch = _mtime_of(item)
        if path is None:
            continue
        try:
            age = float(now) - float(epoch)
        except (TypeError, ValueError, IndexError, AttributeError, KeyError):
            continue
        if age > limit:
            out.append(path)
    return sorted(out)


def verdict(porcelain_text, tmp_files, now):
    """Combine the untracked and stale checks into one answer.

    Returns ``{"ok": bool, "untracked": [...], "stale": [...], "why": str}``.
    ``ok`` is true only when both lists are empty; ``why`` names the counts or
    says ``"clean"``.
    """
    untracked_paths = untracked(porcelain_text)
    stale_paths = stale(tmp_files, now)
    ok = not untracked_paths and not stale_paths
    if ok:
        why = "clean"
    else:
        why = "{} untracked, {} stale".format(len(untracked_paths), len(stale_paths))
    return {"ok": ok, "untracked": untracked_paths, "stale": stale_paths, "why": why}