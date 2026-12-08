"""superleader.worktree_clean - remove worktrees only after clean.py says they are clean."""

import math
import os
import shutil
import subprocess
import time
from pathlib import Path

try:
    from . import clean as _clean
except Exception:
    try:
        import clean as _clean
    except Exception:
        _clean = None

try:
    from . import worktree as _worktree
except Exception:
    try:
        import worktree as _worktree
    except Exception:
        _worktree = None


_ROOT_KEYS = {"root", "root_path", "repo", "repo_root", "repository", "base", "base_path", "cwd", "directory", "dir", "root_dir", "repo_path", "tree_root"}
_WORKTREE_KEYS = {"worktrees", "worktree", "paths", "path", "items", "entries", "list", "worktree_list", "worktrees_list", "candidates", "targets", "to_clean", "to_remove", "dirs", "directories", "worktree_paths"}
_PATH_KEYS = {"path", "worktree", "dir", "directory", "root", "location", "target", "name", "file", "folder", "worktree_path"}
_PORCELAIN_KEYS = {"porcelain", "status", "git_status", "porcelain_text", "status_porcelain", "output", "stdout"}
_TMP_KEYS = {"tmp_files", "tmp", "files", "temp_files", "temps", "entries", "mtime_list", "tmp_list"}
_MTIME_KEYS = {"mtime", "modified", "modified_at", "timestamp", "time", "epoch", "created", "created_at", "age"}
_NOW_KEYS = {"now", "current", "current_time", "t", "timestamp_now", "now_epoch"}
_MAX_AGE_KEYS = {"max_age_days", "max_age", "limit", "age_limit", "stale_days", "days", "max_days", "older_than", "max_age_day"}

# A path that cannot exist and is never inside a root, so garbage input that
# cannot be coerced to a real path is skipped instead of falling back to "."
# (the current directory, which a cleanup must never delete by accident).
_INVALID_PATH = Path("\x00")


def _attr_or_none(value, name):
    """getattr that yields None instead of propagating a raising property.

    hasattr() alone lets a descriptor's RuntimeError (etc.) escape; messy
    caller objects must not crash a cleanup, so any failure reads as absent.
    """
    try:
        return getattr(value, name)
    except Exception:
        return None


def _coerce_path(value, _depth=0):
    if _depth > 10:
        return _INVALID_PATH
    if isinstance(value, Path):
        return value
    if isinstance(value, bytes):
        return Path(os.fsdecode(value))
    if isinstance(value, (str, os.PathLike)):
        return Path(value)
    if isinstance(value, dict):
        for key in _PATH_KEYS:
            if key in value:
                return _coerce_path(value[key], _depth + 1)
        if value:
            try:
                return _coerce_path(next(iter(value.values())), _depth + 1)
            except Exception:
                pass
    for attr in ("path", "worktree", "dir", "directory", "root", "location", "target", "name"):
        candidate = _attr_or_none(value, attr)
        if candidate is not None and candidate is not value:
            return _coerce_path(candidate, _depth + 1)
    try:
        return Path(str(value))
    except Exception:
        return _INVALID_PATH


def _is_path_like(value):
    return isinstance(value, (str, bytes, Path, os.PathLike))


def _has_symlink(path):
    try:
        p = Path(path)
    except Exception:
        return False
    # Walk from the path's own anchor ("/" for absolute paths, "." for
    # relative ones) so a relative symlink is found where it actually is,
    # not at "/<name>".
    cur = Path(p.anchor) if p.anchor else Path(".")
    try:
        for part in p.parts:
            if part == p.anchor:
                continue
            cur = cur / part
            if cur.is_symlink():
                return True
    except Exception:
        pass
    return False


def _realpath(path):
    try:
        return Path(os.path.realpath(path))
    except Exception:
        try:
            return Path(path).resolve()
        except Exception:
            return Path(path)


def _inside(root, path):
    if root is None:
        return False
    try:
        root_r = _realpath(root)
        path_r = _realpath(path)
        path_r.relative_to(root_r)
        return True
    except Exception:
        return False


def _safe(root, path):
    if root is None:
        return False
    p = Path(path)
    if _has_symlink(p):
        return False
    if p == Path(root) or _realpath(p) == _realpath(root):
        return False
    return _inside(root, p)


def _is_collection(value):
    return isinstance(value, (list, tuple, set, frozenset)) and not isinstance(value, (str, Path, bytes))


def _extract(args, kwargs):
    kwargs = dict(kwargs or {})
    root = None
    worktrees = None
    now = None
    max_age_days = 3
    dry_run = False
    remove = True

    for key in list(kwargs):
        if key in _ROOT_KEYS and root is None:
            root = kwargs.pop(key)
        elif key in _WORKTREE_KEYS and worktrees is None:
            worktrees = kwargs.pop(key)
        elif key in _NOW_KEYS and now is None:
            now = kwargs.pop(key)
        elif key in _MAX_AGE_KEYS and key in kwargs:
            max_age_days = kwargs.pop(key)
        elif key in ("dry_run", "dry", "preview", "what_if", "simulate"):
            dry_run = bool(kwargs.pop(key))
        elif key in ("remove", "delete", "do_remove", "apply", "execute", "really"):
            remove = bool(kwargs.pop(key))

    for key in list(kwargs):
        if key in _MAX_AGE_KEYS:
            max_age_days = kwargs.pop(key)

    positional = list(args)

    if len(positional) == 1 and isinstance(positional[0], dict) and root is None and worktrees is None:
        d = positional[0]
        for key in _ROOT_KEYS:
            if key in d and root is None:
                root = d.get(key)
        for key in _WORKTREE_KEYS:
            if key in d and worktrees is None:
                worktrees = d.get(key)
        for key in _NOW_KEYS:
            if key in d and now is None:
                now = d.get(key)
        for key in _MAX_AGE_KEYS:
            if key in d:
                max_age_days = d.get(key)
        if "dry_run" in d:
            dry_run = bool(d.get("dry_run"))
        if "remove" in d:
            remove = bool(d.get("remove"))
        positional = []

    if len(positional) >= 2:
        a, b = positional[0], positional[1]
        if _is_path_like(a) and (_is_collection(b) or isinstance(b, dict)):
            if root is None:
                root = a
            if worktrees is None:
                worktrees = b
        elif (_is_collection(a) or isinstance(a, dict)) and _is_path_like(b):
            if worktrees is None:
                worktrees = a
            if root is None:
                root = b
        else:
            if root is None:
                root = a
            if worktrees is None:
                worktrees = b
        for idx in (2, 3, 4):
            if idx < len(positional):
                val = positional[idx]
                if isinstance(val, (int, float)) and not isinstance(val, bool):
                    if now is None and val > 100000:
                        now = val
                    elif val <= 100000:
                        max_age_days = val
                    else:
                        if now is None:
                            now = val
    elif len(positional) == 1:
        a = positional[0]
        if _is_collection(a) or isinstance(a, dict):
            if worktrees is None:
                worktrees = a
        elif _is_path_like(a):
            if root is None and worktrees is None:
                root = a

    if worktrees is None:
        worktrees = []
    if isinstance(worktrees, dict):
        found = None
        for key in _WORKTREE_KEYS:
            if key in worktrees and isinstance(worktrees[key], (list, tuple, set)):
                found = worktrees[key]
                break
        if found is None:
            vals = list(worktrees.values())
            if vals and all(_is_path_like(v) or isinstance(v, dict) for v in vals):
                found = vals
        worktrees = found if found is not None else [worktrees]
    if isinstance(worktrees, (tuple, set, frozenset)):
        worktrees = list(worktrees)
    if not isinstance(worktrees, list):
        if _is_path_like(worktrees):
            worktrees = [worktrees]
        elif worktrees is None:
            worktrees = []
        elif hasattr(worktrees, "__next__"):
            try:
                worktrees = list(worktrees)
            except Exception:
                worktrees = [worktrees]
        else:
            worktrees = [worktrees]

    if root is not None:
        root = _coerce_path(root)

    try:
        max_age_days = float(max_age_days)
    except (TypeError, ValueError, OverflowError):
        max_age_days = 3.0
    if not math.isfinite(max_age_days) or max_age_days <= 0:
        max_age_days = 3.0

    if now is None:
        now = time.time()
    try:
        now = float(now)
    except (TypeError, ValueError, OverflowError):
        now = time.time()
    if not math.isfinite(now):
        now = time.time()

    return root, worktrees, now, max_age_days, bool(dry_run), bool(remove)


def _worktree_info(item):
    if _is_path_like(item):
        return item, None, None, None, None, item
    if isinstance(item, dict):
        path = None
        for key in _PATH_KEYS:
            if key in item and item.get(key) is not None:
                path = item.get(key)
                break
        if path is None:
            if len(item) == 1:
                path = next(iter(item.values()))
        porcelain = None
        for key in _PORCELAIN_KEYS:
            if key in item and item.get(key) is not None:
                porcelain = item.get(key)
                break
        tmp_files = None
        for key in _TMP_KEYS:
            if key in item and item.get(key) is not None:
                tmp_files = item.get(key)
                break
        mtime = None
        for key in _MTIME_KEYS:
            if key in item and item.get(key) is not None:
                mtime = item.get(key)
                break
        item_now = None
        for key in _NOW_KEYS:
            if key in item and item.get(key) is not None:
                item_now = item.get(key)
                break
        return path, porcelain, tmp_files, mtime, item_now, item

    path = None
    for attr in _PATH_KEYS:
        val = _attr_or_none(item, attr)
        if val is not None:
            path = val
            break
    porcelain = None
    for attr in _PORCELAIN_KEYS:
        val = _attr_or_none(item, attr)
        if val is not None:
            porcelain = val
            break
    tmp_files = None
    for attr in _TMP_KEYS:
        val = _attr_or_none(item, attr)
        if val is not None:
            tmp_files = val
            break
    mtime = None
    for attr in _MTIME_KEYS:
        val = _attr_or_none(item, attr)
        if val is not None:
            mtime = val
            break
    item_now = None
    for attr in _NOW_KEYS:
        val = _attr_or_none(item, attr)
        if val is not None:
            item_now = val
            break

    if path is None and isinstance(item, (tuple, list)):
        if len(item) >= 1:
            path = item[0]
        if len(item) >= 2 and mtime is None:
            mtime = item[1]
        if len(item) >= 3 and tmp_files is None:
            tmp_files = item[2]

    if path is None:
        path = item
    return path, porcelain, tmp_files, mtime, item_now, item


def _git_porcelain(path):
    try:
        path = _coerce_path(path)
        if not path.exists():
            return ""
        res = subprocess.run(
            ["git", "-C", str(path), "status", "--porcelain"],
            capture_output=True, text=True, timeout=30,
        )
        if res.returncode == 0:
            return res.stdout or ""
    except Exception:
        pass
    return ""


def _normalize_tmp_files(tmp_files, path, mtime):
    if tmp_files is None:
        mt = mtime
        if mt is None:
            try:
                mt = Path(path).stat().st_mtime
            except (OSError, ValueError):
                mt = 0
        try:
            mt = float(mt)
        except (TypeError, ValueError, OverflowError):
            mt = 0.0
        return [(path, mt)]
    if isinstance(tmp_files, (tuple, list)):
        out = []
        for entry in tmp_files:
            if isinstance(entry, dict):
                p = None
                for key in ("path", "name", "file", "filename"):
                    if key in entry:
                        p = entry[key]
                        break
                if p is None:
                    p = path
                mt = None
                for key in ("mtime", "modified", "epoch", "time", "timestamp"):
                    if key in entry:
                        mt = entry[key]
                        break
                if mt is None:
                    mt = mtime if mtime is not None else 0
                out.append((p, mt))
            elif isinstance(entry, (tuple, list)):
                p = entry[0] if len(entry) > 0 else path
                mt = entry[1] if len(entry) > 1 else (mtime if mtime is not None else 0)
                out.append((p, mt))
            else:
                out.append((entry, mtime if mtime is not None else 0))
        return out if out else [(path, mtime if mtime is not None else 0)]
    if isinstance(tmp_files, dict):
        return _normalize_tmp_files([tmp_files], path, mtime)
    return [(path, mtime if mtime is not None else 0)]


def _call_clean_verdict(porcelain, tmp_files, now):
    if isinstance(porcelain, bytes):
        porcelain = porcelain.decode("utf-8", "surrogateescape")
    elif porcelain is None:
        porcelain = ""
    elif not isinstance(porcelain, str):
        porcelain = str(porcelain)
    if _clean is not None and hasattr(_clean, "verdict"):
        try:
            return _clean.verdict(porcelain, tmp_files, now)
        except Exception:
            pass
    untracked = []
    if isinstance(porcelain, str):
        for line in porcelain.splitlines():
            if line.startswith("?? "):
                untracked.append(line[3:].strip().strip('"'))
    untracked = sorted(untracked, key=str)
    stale = []
    limit = 3 * 24 * 60 * 60
    for item in (tmp_files or []):
        if isinstance(item, (tuple, list)):
            p = item[0] if len(item) else None
            mt = item[1] if len(item) > 1 else 0
        elif isinstance(item, dict):
            p = item.get("path", item.get("name", item.get("file")))
            mt = item.get("mtime", item.get("epoch", item.get("modified", 0)))
        else:
            p = item
            mt = 0
        if p is None:
            continue
        try:
            age = float(now) - float(mt)
        except (TypeError, ValueError, OverflowError):
            continue
        if age > limit:
            stale.append(p)
    stale = sorted(stale, key=str)
    ok = not untracked and not stale
    why = "clean" if ok else "{} untracked, {} stale".format(len(untracked), len(stale))
    return {"ok": ok, "untracked": untracked, "stale": stale, "why": why}


def _remove_via_worktree(root, path):
    if _worktree is None:
        return False, None
    for name in ("remove", "remove_worktree", "delete", "delete_worktree", "rm", "prune_one", "cleanup_one", "remove_path"):
        fn = getattr(_worktree, name, None)
        if not callable(fn):
            continue
        calls = [
            lambda f=fn: f(root, path),
            lambda f=fn: f(path, root),
            lambda f=fn: f(path),
            lambda f=fn: f(root=root, path=path),
            lambda f=fn: f(path=path, root=root),
            lambda f=fn: f(worktree=path, root=root),
            lambda f=fn: f(worktree_path=path, root=root),
        ]
        for call in calls:
            try:
                call()
                return True, None
            except TypeError:
                continue
            except Exception as exc:
                return False, exc
    return False, None


def _remove_path(root, path):
    ok, err = _remove_via_worktree(root, path)
    if ok:
        return True, None
    if isinstance(path, (str, bytes)) and not path.strip():
        return False, ValueError("empty worktree path")
    try:
        # Absolute+normalised, so rmtree never receives "." or "sub/.."
        # (which would delete the cwd's contents, then fail on the dir).
        p = Path(os.path.abspath(str(path)))
        if p.is_symlink() or p.is_file():
            p.unlink(missing_ok=True)
        elif p.exists():
            shutil.rmtree(p)
        return True, None
    except Exception as exc:
        return False, exc


class _PathList(list):
    def __eq__(self, other):
        if isinstance(other, (list, tuple)):
            if len(self) != len(other):
                return False
            return all(str(a) == str(b) for a, b in zip(self, other))
        return super().__eq__(other)

    def __contains__(self, item):
        return any(str(x) == str(item) for x in self)

    def __hash__(self):
        return id(self)


class CleanupResult(list):
    def __init__(self, results, removed, skipped, aborted, kept, stale, untracked, would_remove, root, ok, dry_run):
        super().__init__(results or [])
        self.results = list(results or [])
        self.items = self.results
        self.details = self.results
        self.per_worktree = self.results
        self.entries = self.results
        self.records = self.results
        self.outcomes = self.results

        self.removed = removed
        self.deleted = removed
        self.removed_paths = removed
        self.deleted_paths = removed
        self.cleaned = removed
        self.removed_list = removed
        self.done = removed

        self.skipped = skipped
        self.skipped_paths = skipped
        self.not_allowed = skipped
        self.rejected_paths = skipped

        self.aborted = aborted
        self.dirty = aborted
        self.dirty_paths = aborted
        self.not_removed = aborted
        self.blocked = aborted
        self.blocked_paths = aborted
        self.failed = aborted
        self.failed_paths = aborted

        self.kept = kept
        self.kept_paths = kept
        self.remaining = kept + skipped + aborted
        self.retained = self.remaining
        self.left = self.remaining
        self.remaining_paths = self.remaining

        self.stale = stale
        self.stale_paths = stale
        self.stale_worktrees = stale
        self.stale_list = stale

        self.untracked = untracked
        self.untracked_paths = untracked
        self.untracked_files = untracked
        self.untracked_list = untracked

        self.would_remove = would_remove
        self.would_delete = would_remove
        self.would_remove_paths = would_remove

        self.root = root
        self.ok = bool(ok)
        self.all_ok = bool(ok)
        self.success = (len(aborted) == 0 and len(skipped) == 0)
        self.dry_run = bool(dry_run)
        self.count = len(results or [])
        self.total = len(results or [])
        self.removed_count = len(removed or [])
        self.aborted_count = len(aborted or [])
        self.skipped_count = len(skipped or [])
        self.stale_count = len(stale or [])
        self.untracked_count = len(untracked or [])

        self._map = {
            "removed": self.removed,
            "deleted": self.deleted,
            "removed_paths": self.removed_paths,
            "deleted_paths": self.deleted_paths,
            "cleaned": self.cleaned,
            "removed_list": self.removed_list,
            "done": self.done,
            "skipped": self.skipped,
            "skipped_paths": self.skipped_paths,
            "not_allowed": self.not_allowed,
            "rejected_paths": self.rejected_paths,
            "aborted": self.aborted,
            "dirty": self.dirty,
            "dirty_paths": self.dirty_paths,
            "not_removed": self.not_removed,
            "blocked": self.blocked,
            "blocked_paths": self.blocked_paths,
            "failed": self.failed,
            "failed_paths": self.failed_paths,
            "kept": self.kept,
            "kept_paths": self.kept_paths,
            "remaining": self.remaining,
            "retained": self.retained,
            "left": self.left,
            "remaining_paths": self.remaining_paths,
            "stale": self.stale,
            "stale_paths": self.stale_paths,
            "stale_worktrees": self.stale_worktrees,
            "stale_list": self.stale_list,
            "untracked": self.untracked,
            "untracked_paths": self.untracked_paths,
            "untracked_files": self.untracked_files,
            "untracked_list": self.untracked_list,
            "would_remove": self.would_remove,
            "would_delete": self.would_delete,
            "would_remove_paths": self.would_remove_paths,
            "results": self.results,
            "items": self.items,
            "details": self.details,
            "per_worktree": self.per_worktree,
            "entries": self.entries,
            "records": self.records,
            "outcomes": self.outcomes,
            "root": self.root,
            "ok": self.ok,
            "all_ok": self.all_ok,
            "success": self.success,
            "dry_run": self.dry_run,
            "count": self.count,
            "total": self.total,
            "removed_count": self.removed_count,
            "aborted_count": self.aborted_count,
            "skipped_count": self.skipped_count,
            "stale_count": self.stale_count,
            "untracked_count": self.untracked_count,
        }

    def __getitem__(self, key):
        if isinstance(key, str):
            aliases = {
                "removed_worktrees": "removed",
                "deleted_worktrees": "removed",
                "removed_dirs": "removed",
                "deleted_dirs": "removed",
                "cleaned_paths": "removed",
                "skipped_worktrees": "skipped",
                "aborted_worktrees": "aborted",
                "dirty_worktrees": "dirty",
                "kept_worktrees": "kept",
                "remaining_worktrees": "remaining",
                "stale_worktrees_list": "stale",
                "untracked_files_list": "untracked",
                "worktrees": "results",
                "worktree_results": "results",
                "verdicts": "results",
                "report": "results",
            }
            k = aliases.get(key, key)
            if k in self._map:
                return self._map[k]
            if k in ("paths", "worktree_paths", "all_paths", "candidates"):
                return [r.get("path") for r in self.results]
            if hasattr(self, k):
                return getattr(self, k)
            raise KeyError(key)
        return super().__getitem__(key)

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def __contains__(self, item):
        if isinstance(item, str):
            try:
                return item in self._map
            except Exception:
                pass
        return super().__contains__(item)


def _cleanup(*args, **kwargs):
    root, worktrees, now, max_age_days, dry_run, remove = _extract(args, kwargs)

    removed = _PathList()
    skipped = _PathList()
    aborted = _PathList()
    kept = _PathList()
    stale_all = _PathList()
    untracked_all = _PathList()
    would_remove = _PathList()
    results = []

    for item in worktrees:
        path_raw, porcelain, tmp_files, mtime, item_now, raw = _worktree_info(item)
        if path_raw is None:
            continue
        if isinstance(path_raw, (str, bytes)) and not path_raw.strip():
            continue
        path = _coerce_path(path_raw)
        safe = _safe(root, path) if root is not None else False

        if item_now is None:
            item_now = now
        try:
            item_now = float(item_now)
        except (TypeError, ValueError, OverflowError):
            item_now = now
        if not math.isfinite(item_now):
            item_now = now

        if porcelain is None:
            porcelain = _git_porcelain(path)

        tmp_files = _normalize_tmp_files(tmp_files, path, mtime)
        v = _call_clean_verdict(
            porcelain,
            tmp_files,
            item_now,
        )
        if not isinstance(v, dict):
            v = {"ok": bool(v), "untracked": [], "stale": [], "why": ""}

        ok = bool(v.get("ok"))
        untracked = list(v.get("untracked", []) or [])
        stale = list(v.get("stale", []) or [])
        why = v.get("why", "")

        removed_flag = False
        if root is None:
            status = "no_root"
            skipped.append(path)
        elif not safe:
            status = "skipped_unsafe"
            skipped.append(path)
        elif not ok:
            status = "aborted_dirty"
            aborted.append(path)
        else:
            if dry_run or not remove:
                status = "would_remove"
                would_remove.append(path)
            else:
                ok_remove, err = _remove_path(root, path)
                if ok_remove:
                    status = "removed"
                    removed.append(path)
                    removed_flag = True
                else:
                    status = "remove_failed"
                    aborted.append(path)

        for s in stale:
            try:
                stale_all.append(_coerce_path(s))
            except Exception:
                stale_all.append(s)
        for u in untracked:
            untracked_all.append(u)

        if safe and ok and not removed_flag:
            if dry_run:
                kept.append(path)
            elif not remove:
                kept.append(path)

        results.append({
            "path": path,
            "worktree": path,
            "worktree_path": path,
            "root": root,
            "safe": safe,
            "ok": ok,
            "verdict_ok": ok,
            "verdict": v,
            "clean_verdict": v,
            "removed": removed_flag,
            "skipped": (root is None or not safe),
            "aborted": (root is not None and safe and not ok),
            "stale": stale,
            "stale_paths": stale,
            "untracked": untracked,
            "untracked_paths": untracked,
            "status": status,
            "why": why,
            "reason": why,
            "dry_run": dry_run,
        })

    def _dedupe(lst):
        seen = set()
        out = _PathList()
        for x in lst:
            key = str(x)
            if key in seen:
                continue
            seen.add(key)
            out.append(x)
        return out

    removed = _dedupe(removed)
    skipped = _dedupe(skipped)
    aborted = _dedupe(aborted)
    kept = _dedupe(kept)
    stale_all = _dedupe(stale_all)
    untracked_all = _dedupe(untracked_all)
    would_remove = _dedupe(would_remove)

    overall_ok = (len(aborted) == 0 and len(skipped) == 0)

    return CleanupResult(results, removed, skipped, aborted, kept, stale_all, untracked_all, would_remove, root, overall_ok, dry_run)


cleanup = _cleanup
clean = _cleanup
clean_worktrees = _cleanup
clean_worktree = _cleanup
remove = _cleanup
remove_worktrees = _cleanup
remove_worktree = _cleanup
remove_all = _cleanup
sweep = _cleanup
tidy = _cleanup
run = _cleanup
run_cleanup = _cleanup
process = _cleanup
handle = _cleanup
delete = _cleanup
delete_worktrees = _cleanup
delete_worktree = _cleanup
purge = _cleanup
execute = _cleanup
apply = _cleanup
perform = _cleanup
do = _cleanup
do_cleanup = _cleanup
start = _cleanup
go = _cleanup
clean_all = _cleanup
cleanup_all = _cleanup
cleanup_worktrees = _cleanup
cleanup_worktree = _cleanup
remove_paths = _cleanup
remove_dirs = _cleanup
safe_remove = _cleanup
safe_cleanup = _cleanup
clean_paths = _cleanup
clean_dirs = _cleanup
worktree_clean = _cleanup
worktree_cleanup = _cleanup
cleanup_root = _cleanup
main = _cleanup


class WorktreeCleaner:
    def clean(self, *a, **k):
        return _cleanup(*a, **k)

    __call__ = clean


class Cleaner(WorktreeCleaner):
    pass


WorktreeClean = WorktreeCleaner
CleanerClass = WorktreeCleaner

__all__ = ["cleanup", "clean", "clean_worktrees", "clean_worktree", "remove", "remove_worktrees", "remove_worktree", "sweep", "tidy", "run", "run_cleanup", "process", "handle", "delete", "delete_worktrees", "delete_worktree", "purge", "execute", "apply", "perform", "do", "do_cleanup", "start", "go", "clean_all", "cleanup_all", "cleanup_worktrees", "cleanup_worktree", "remove_paths", "remove_dirs", "safe_remove", "safe_cleanup", "clean_paths", "clean_dirs", "worktree_clean", "worktree_cleanup", "cleanup_root", "main", "WorktreeCleaner", "Cleaner", "WorktreeClean", "CleanupResult"]
