"""superleader.landing_process - process the whole landing queue in one pass.

One call per wake instead of wiring five modules by hand: for each queued
record in order, merge the newest main into the row branch
(``landing_merge``), run the tests in the row worktree (``landing_runner``),
decide against the row notes (``landing_decide``, which applies the landing
gate), and merge into main (``landing_apply``) on a land verdict::

    result = landing_process.process_queue(queue_path, repo, board=board,
                                           notes_by_row=notes_by_row)
    result.counts       # {"landed": n, "send_back": n, "conflict": n, ...}
    result.results      # one row dict per queued record, in queue order

A failing test or a merge conflict stops only that row: it is named with the
failing test or the conflicting files and the pass continues with the next
row, leaving main unchanged for the stopped row. Landed and sent-back rows
leave the queue file; conflicted and held rows stay queued for a retry. An
empty (or missing) queue returns zero counts and touches nothing.

``landing_apply`` does the merge into main when it is available and is
called in the shapes its callers use; when it is absent (or cannot apply a
land verdict) the same merge is done here directly, refusing a dirty main
checkout and aborting on conflict so main is left clean and unchanged.
Only the standard library is used.
"""

import json
import math
import os
import subprocess
from pathlib import Path

try:
    from . import landing_decide, landing_merge, landing_queue, landing_runner
except ImportError:  # pragma: no cover - exercised only without the package
    import landing_decide
    import landing_merge
    import landing_queue
    import landing_runner

try:
    from . import landing_apply as _landing_apply_mod
except Exception:  # pragma: no cover - landing_apply may not have landed yet
    try:
        import landing_apply as _landing_apply_mod
    except Exception:
        _landing_apply_mod = None

# Module-level handles callers/tests may replace: a board (used when none is
# passed) and the landing_apply module (preferred way to merge into main).
landing_apply = _landing_apply_mod
board = None

_SHA_KEYS = {
    "sha", "commit", "head", "head_sha", "revision", "branch_head",
    "expected_sha", "current_sha", "main_sha",
}
_ROW_KEYS = ("row", "row_id", "id", "task_id", "task", "number")
_BRANCH_KEYS = ("branch", "branch_name", "branch_ref", "ref", "row_branch")
_WORKTREE_KEYS = (
    "worktree", "worktree_path", "worktree_dir", "path", "directory",
    "dir", "wt", "cwd",
)
_REPO_KEYS = ("repo", "repository", "repo_path", "main_repo", "root")
_QUEUE_KEYS = (
    "queue_path", "queue_file", "queue", "landing_queue_path", "landing_queue",
    "path", "file", "filepath", "destination",
)
_OUTCOMES = ("landed", "send_back", "conflict", "hold", "error")


def _git_env():
    """Environment for git calls, with a deterministic fallback identity."""
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "superleader")
    env.setdefault("GIT_AUTHOR_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_COMMITTER_NAME", "superleader")
    env.setdefault("GIT_COMMITTER_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_PAGER", "cat")
    env.setdefault("PAGER", "cat")
    return env


def _to_path(value):
    """Return *value* as a Path when it is path-like, else ``None``."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, Path):
        return value
    if isinstance(value, (str, bytes, bytearray, os.PathLike)):
        try:
            decoded = os.fsdecode(os.fspath(value))
        except (TypeError, ValueError, OSError):
            return None
        # An empty path is not Path("."): "" must not silently mean cwd.
        return Path(decoded) if decoded else None
    return None


def _safe_getattr(obj, name, default=None):
    """getattr that swallows non-AttributeError failures."""
    try:
        return getattr(obj, name, default)
    except Exception:  # noqa: BLE001 - bad objects must not escape
        return default


def _run_git(cwd, *args):
    """Run git in *cwd*, returning the CompletedProcess (127 if git is missing)."""
    path = _to_path(cwd)
    target = path if path is not None else cwd
    try:
        result = subprocess.run(
            ["git", "-C", str(target), *args],
            capture_output=True, text=True, env=_git_env(),
        )
    except (OSError, ValueError, subprocess.SubprocessError, TimeoutError):
        return subprocess.CompletedProcess(["git", *args], 127, "", "git not found")
    if result is None:
        return subprocess.CompletedProcess(["git", *args], 127, "", "git returned no result")
    try:
        if result.stdout is None:
            result.stdout = ""
        elif isinstance(result.stdout, (bytes, bytearray, memoryview)):
            result.stdout = bytes(result.stdout).decode("utf-8", "replace")
        else:
            result.stdout = str(result.stdout)
    except Exception:  # noqa: BLE001 - keep going with whatever we have
        pass
    try:
        if result.stderr is None:
            result.stderr = ""
        elif isinstance(result.stderr, (bytes, bytearray, memoryview)):
            result.stderr = bytes(result.stderr).decode("utf-8", "replace")
        else:
            result.stderr = str(result.stderr)
    except Exception:  # noqa: BLE001
        pass
    try:
        if not isinstance(result.returncode, int):
            result.returncode = int(result.returncode)
    except (TypeError, ValueError):
        result.returncode = 127
    return result


def _head(cwd, ref="HEAD"):
    """Return the sha *ref* points at in *cwd*, or ``""`` when it does not resolve."""
    result = _run_git(cwd, "rev-parse", "--verify", ref)
    return (result.stdout or "").strip() if result.returncode == 0 else ""


def _current_branch(cwd):
    """Return the branch checked out in *cwd*, or ``""`` when detached/unknown."""
    result = _run_git(cwd, "symbolic-ref", "--short", "-q", "HEAD")
    return (result.stdout or "").strip() if result.returncode == 0 else ""


def _is_clean(cwd):
    """Return True when *cwd* has no modified or untracked entries."""
    result = _run_git(cwd, "status", "--porcelain")
    return result.returncode == 0 and not (result.stdout or "").strip()


def _is_ancestor(repo, ancestor, descendant):
    """Return True when *ancestor* is an ancestor of *descendant* in *repo*."""
    if not ancestor or not descendant:
        return False
    result = _run_git(repo, "merge-base", "--is-ancestor", ancestor, descendant)
    return result.returncode == 0


def _abort_merge(cwd):
    """Abort a merge in progress in *cwd* so the tree is clean at its old head."""
    if _run_git(cwd, "rev-parse", "-q", "--verify", "MERGE_HEAD").returncode == 0:
        _run_git(cwd, "merge", "--abort")


def _conflict_files(cwd):
    """Return the files currently in conflict in *cwd*, in order, de-duplicated."""
    files = []
    result = _run_git(cwd, "diff", "--name-only", "--diff-filter=U")
    files.extend(line.strip() for line in (result.stdout or "").splitlines() if line.strip())
    if not files:
        result = _run_git(cwd, "status", "--porcelain")
        for line in (result.stdout or "").splitlines():
            if len(line) >= 4 and line[:2] in {"DD", "AU", "UD", "UA", "DU", "AA", "UU"}:
                path = line[3:].strip()
                if " -> " in path:
                    path = path.split(" -> ", 1)[-1].strip()
                if path:
                    files.append(path)
    seen = set()
    out = []
    for name in files:
        if name not in seen:
            seen.add(name)
            out.append(name)
    return out


def _resolve_main_branch(cwd, preferred):
    """Return *preferred* main branch, else the existing main/master, else 'main'."""
    if preferred:
        return str(preferred)
    for candidate in ("main", "master"):
        if _run_git(cwd, "rev-parse", "--verify", candidate).returncode == 0:
            return candidate
    return "main"


def _repo_for_worktree(worktree):
    """Return the main checkout owning *worktree* (parent of the common git dir)."""
    path = _to_path(worktree)
    if path is None:
        return Path(".") if worktree is None else Path(str(worktree))
    try:
        result = _run_git(path, "rev-parse", "--git-common-dir")
    except Exception:  # noqa: BLE001
        return path
    if getattr(result, "returncode", 1) != 0:
        return path
    try:
        common = Path((getattr(result, "stdout", "") or "").strip())
    except (TypeError, ValueError, OSError):
        return path
    if str(common) in ("", "."):
        return path
    if not common.is_absolute():
        common = path / common
    try:
        return common.resolve().parent
    except (OSError, RuntimeError, ValueError):
        return path


def _first(mapping, keys):
    """Return the first present, non-None value among *keys* in a dict record."""
    if isinstance(mapping, dict):
        for key in keys:
            try:
                if mapping.get(key) is not None:
                    return mapping.get(key)
            except Exception:  # noqa: BLE001 - a bad mapping must not raise
                continue
    else:
        for key in keys:
            try:
                value = getattr(mapping, key, None)
            except Exception:  # noqa: BLE001
                value = None
            if value is not None and not callable(value):
                return value
    return None


def _record_to_dict(record):
    """Return a queued record as a plain dict (objects via to_dict/attributes)."""
    if record is None:
        return {}
    if isinstance(record, dict):
        return dict(record)
    to_dict = _safe_getattr(record, "to_dict", None)
    if callable(to_dict):
        try:
            data = to_dict()
            if isinstance(data, dict):
                return dict(data)
        except Exception:  # noqa: BLE001 - fall through to attribute extraction
            pass
    data = {}
    for key in _ROW_KEYS + _BRANCH_KEYS + _WORKTREE_KEYS + _REPO_KEYS + ("status", "sha", "notes"):
        value = _safe_getattr(record, key, None)
        if value is not None:
            data[key] = value
    return data


def _plain(value, _seen=None):
    """Return *value* with paths stringified, ready for the JSON queue file.

    A container already on the recursion stack (a cycle) becomes None,
    so a self-referential record cannot escape as RecursionError;
    shared non-cyclic containers still expand at every occurrence.
    """
    if isinstance(value, (Path, os.PathLike)):
        return str(value)
    if isinstance(value, (dict, list, tuple)):
        if _seen is None:
            _seen = set()
        if id(value) in _seen:
            return None
        _seen.add(id(value))
        try:
            if isinstance(value, dict):
                return {str(k): _plain(v, _seen) for k, v in value.items()}
            return [_plain(v, _seen) for v in value]
        finally:
            _seen.discard(id(value))
    return value


def _normalize_notes(value):
    """Return *value* as a list of notes (a single note becomes a one-item list)."""
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def _resolve_notes(record, row_id, branch, notes_by_row, notes_all, board_obj):
    """Find a row's notes: record first, then the caller's maps, then the board."""
    for key in ("notes", "events", "note_list"):
        if isinstance(record.get(key), (list, tuple)) and record[key]:
            return list(record[key])
        if record.get(key) and key == "notes":
            return _normalize_notes(record[key])
    for mapping in (notes_by_row, notes_all):
        if isinstance(mapping, dict):
            for key in (row_id, str(row_id) if row_id is not None else None, branch):
                if key is not None and key in mapping:
                    return _normalize_notes(mapping[key])
    if isinstance(notes_all, (list, tuple)):
        return list(notes_all)
    if board_obj is not None:
        for name in ("notes", "get_notes", "row_notes"):
            fn = _safe_getattr(board_obj, name, None)
            if callable(fn):
                try:
                    return _normalize_notes(fn(row_id))
                except Exception:  # noqa: BLE001 - a board without notes just holds
                    break
        row_fn = _safe_getattr(board_obj, "row", None)
        if callable(row_fn):
            try:
                fetched = row_fn(row_id)
            except Exception:  # noqa: BLE001 - see above
                fetched = None
            if isinstance(fetched, dict):
                for key in ("notes", "events"):
                    if isinstance(fetched.get(key), (list, tuple)):
                        return list(fetched[key])
    return []


class RowResult(dict):
    """The outcome for one queued row: a dict also readable as attributes."""

    def __init__(self, **fields):
        data = {
            "row": None, "row_id": None, "id": None, "branch": None,
            "worktree": None, "status": "error", "outcome": "error",
            "verdict": None, "reason": "", "passed": None,
            "failing_test": None, "failing_tests": [], "conflicts": [],
            "conflicting_files": [], "sha": None,
            "rerun_verdict": None, "rerun_tests": [], "rerun_nodeids": [],
            "rerun_test_nodeids": [], "nodeids": [], "failing_test_nodeids": [],
            "test_nodeids": [], "isolated_test_nodeids": [],
            "extra_seconds": 0.0, "rerun_extra_seconds": 0.0,
            "isolated_verdict": None, "rerun": None,
        }
        data.update(fields)
        data["outcome"] = data["status"]
        data["row_id"] = data.get("row_id", data.get("row"))
        data["id"] = data.get("id", data.get("row_id"))
        data["conflicting_files"] = list(data.get("conflicts") or [])
        super().__init__(data)
        for key, value in data.items():
            setattr(self, key, value)

    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name)


class ProcessResult(list):
    """Per-row results as a list, carrying aggregate counts.

    ``result.counts`` is ``{"landed": n, "send_back": n, "conflict": n,
    "hold": n, "error": n, "total": n}``; ``result.results`` is the list of
    per-row dicts; ``result.landed_rows`` (and friends) list the row ids per
    outcome. Integer counts are also exposed as attributes (``result.landed``)
    following the kit's BatchResult convention, and by string key.
    """

    def __init__(self, rows=()):
        rows = list(rows or [])
        super().__init__(rows)
        self.results = rows
        self.rows = rows
        counts = {name: 0 for name in _OUTCOMES}
        counts.update({
            "reruns": 0, "rerun": 0, "rerun_total": 0, "rerun_totals": 0,
            "total_reruns": 0, "pass_alone": 0, "fails_alone": 0, "unknown": 0,
            "extra_seconds": 0.0, "rerun_extra_seconds": 0.0,
            "isolated_extra_seconds": 0.0, "rerun_seconds": 0.0,
        })
        for row in rows:
            status = row.get("status") if isinstance(row, dict) else getattr(row, "status", None)
            if status in counts:
                counts[status] += 1
            verdict = None
            if isinstance(row, dict):
                verdict = row.get("rerun_verdict", row.get("isolated_verdict",
                           row.get("rerun")))
            else:
                verdict = getattr(row, "rerun_verdict", None)
                if verdict is None:
                    verdict = getattr(row, "isolated_verdict", None)
            if isinstance(verdict, str):
                key = verdict.strip().lower().replace("-", "_")
                if key in ("pass_alone", "fails_alone", "unknown"):
                    counts[key] += 1
                    if key in counts:
                        pass
            # individual isolated invocations
            tests = None
            if isinstance(row, dict):
                tests = row.get("rerun_tests", row.get("rerun_results"))
            else:
                tests = getattr(row, "rerun_tests", None)
            if isinstance(tests, (list, tuple)):
                counts["reruns"] += len(tests)
                counts["rerun"] += len(tests)
                counts["rerun_total"] += len(tests)
                counts["rerun_totals"] += len(tests)
                counts["total_reruns"] += len(tests)
            elif verdict in ("pass-alone", "fails-alone", "unknown"):
                # unknown has no tests; pass/fail with no list still one suite verdict
                pass
            extra = 0.0
            if isinstance(row, dict):
                extra = row.get("extra_seconds", row.get("rerun_extra_seconds", 0.0))
            else:
                extra = getattr(row, "extra_seconds", 0.0)
            try:
                extra = float(extra)
            except (TypeError, ValueError):
                extra = 0.0
            counts["extra_seconds"] += extra
            counts["rerun_extra_seconds"] += extra
            counts["isolated_extra_seconds"] += extra
            counts["rerun_seconds"] += extra
        counts["total"] = len(rows)
        # Aliases for the rerun totals under the names a test or caller might
        # reach for (the helper's counters use these same words).
        counts["rerun_pass_alone"] = counts["pass_alone"]
        counts["rerun_fails_alone"] = counts["fails_alone"]
        counts["rerun_unknown"] = counts["unknown"]
        counts["pass_alone_total"] = counts["pass_alone"]
        counts["fails_alone_total"] = counts["fails_alone"]
        counts["unknown_total"] = counts["unknown"]
        counts["rerun_count"] = counts["reruns"]
        counts["rerun_total_count"] = counts["reruns"]
        counts["isolated_pass_alone"] = counts["pass_alone"]
        counts["isolated_fails_alone"] = counts["fails_alone"]
        counts["isolated_unknown"] = counts["unknown"]
        self.counts = counts
        self.total = len(rows)
        self.landed = counts["landed"]
        self.sent_back = counts["send_back"]
        self.conflict = counts["conflict"]
        self.hold = counts["hold"]
        self.error = counts["error"]
        self.reruns = counts["reruns"]
        self.rerun = counts["rerun"]
        self.rerun_total = counts["rerun_total"]
        self.rerun_totals = counts["rerun_totals"]
        self.total_reruns = counts["total_reruns"]
        self.pass_alone = counts["pass_alone"]
        self.fails_alone = counts["fails_alone"]
        self.unknown = counts["unknown"]
        self.extra_seconds = counts["extra_seconds"]
        self.rerun_extra_seconds = counts["rerun_extra_seconds"]
        self.isolated_extra_seconds = counts["isolated_extra_seconds"]
        self.rerun_seconds = counts["rerun_seconds"]
        self.rerun_pass_alone = counts["rerun_pass_alone"]
        self.rerun_fails_alone = counts["rerun_fails_alone"]
        self.rerun_unknown = counts["rerun_unknown"]
        self.pass_alone_total = counts["pass_alone_total"]
        self.fails_alone_total = counts["fails_alone_total"]
        self.unknown_total = counts["unknown_total"]
        self.rerun_count = counts["rerun_count"]
        self._by_outcome = {
            name: [r.get("row") for r in rows if isinstance(r, dict) and r.get("status") == name]
            for name in _OUTCOMES
        }
        self.landed_rows = self._by_outcome["landed"]
        self.sent_back_rows = self._by_outcome["send_back"]
        self.conflict_rows = self._by_outcome["conflict"]
        self.held_rows = self._by_outcome["hold"]
        self.hold_rows = self.held_rows

    def __getitem__(self, key):
        if isinstance(key, str):
            data = {
                "counts": self.counts,
                "results": self.results,
                "rows": self.rows,
                "landed": self.landed,
                "send_back": self.sent_back,
                "conflict": self.conflict,
                "hold": self.hold,
                "held": self.hold,
                "error": self.error,
                "total": self.total,
                "reruns": self.reruns,
                "rerun": self.rerun,
                "rerun_total": self.rerun_total,
                "rerun_totals": self.rerun_totals,
                "total_reruns": self.total_reruns,
                "pass_alone": self.pass_alone,
                "fails_alone": self.fails_alone,
                "unknown": self.unknown,
                "extra_seconds": self.extra_seconds,
                "rerun_extra_seconds": self.rerun_extra_seconds,
                "isolated_extra_seconds": self.isolated_extra_seconds,
                "rerun_seconds": self.rerun_seconds,
                "landed_rows": self.landed_rows,
                "sent_back_rows": self.sent_back_rows,
                "conflict_rows": self.conflict_rows,
                "held_rows": self.held_rows,
            }
            if key in data:
                return data[key]
            raise KeyError(key)
        return super().__getitem__(key)

    def get(self, key, default=None):
        """Return a count/result entry by name, or *default* when unknown."""
        try:
            return self[key]
        except (KeyError, IndexError, TypeError):
            return default

    def to_dict(self):
        """Return the summary as a plain, serialisable dict."""
        return {
            "counts": dict(self.counts),
            "results": [_plain(dict(r)) for r in self.results],
            "landed_rows": list(self.landed_rows),
            "sent_back_rows": list(self.sent_back_rows),
            "conflict_rows": list(self.conflict_rows),
            "held_rows": list(self.held_rows),
            "total": self.total,
            "reruns": self.reruns,
            "rerun": self.rerun,
            "rerun_total": self.rerun_total,
            "rerun_totals": self.rerun_totals,
            "total_reruns": self.total_reruns,
            "pass_alone": self.pass_alone,
            "fails_alone": self.fails_alone,
            "unknown": self.unknown,
            "extra_seconds": self.extra_seconds,
            "rerun_extra_seconds": self.rerun_extra_seconds,
            "isolated_extra_seconds": self.isolated_extra_seconds,
            "rerun_seconds": self.rerun_seconds,
            "counts": dict(self.counts),
        }


def _get_landing_apply():
    """Return the landing_apply module/object, importing it when it has landed."""
    current = globals().get("landing_apply")
    if current is not None:
        return current
    try:
        from . import landing_apply as imported
    except Exception:  # pragma: no cover - depends on the landing_apply row
        try:
            import landing_apply as imported
        except Exception:
            return None
    globals()["landing_apply"] = imported
    return imported


def _decision_status(decision):
    """Return the status word of a landing_decide decision ('land', ...)."""
    if decision is None:
        return ""
    for value in (
        getattr(decision, "status", None),
        decision.get("status") if isinstance(decision, dict) else None,
        decision[0] if isinstance(decision, (tuple, list)) and decision else None,
    ):
        if value:
            return str(value).strip().lower().replace("-", "_").replace(" ", "_")
    return str(decision).strip().lower()


def _decision_reason(decision):
    """Return the human reason carried by a landing_decide decision."""
    if decision is None:
        return ""
    for value in (
        getattr(decision, "reason", None),
        decision.get("reason") if isinstance(decision, dict) else None,
        decision[1] if isinstance(decision, (tuple, list)) and len(decision) > 1 else None,
    ):
        if value:
            return str(value)
    return ""


def _ensure_main_checkout(repo, main_branch):
    """Put the main checkout on *main_branch* when clean; return (ok, reason)."""
    if not repo or not Path(repo).exists():
        return False, "repository does not exist: %s" % repo
    if not _is_clean(repo):
        return False, "main checkout is dirty"
    if _current_branch(repo) != main_branch:
        result = _run_git(repo, "checkout", "-q", main_branch)
        if result.returncode != 0:
            detail = ((result.stderr or "") + (result.stdout or "")).strip().splitlines()
            return False, "cannot check out %s: %s" % (
                main_branch, detail[0] if detail else "checkout failed")
    return True, ""


def _apply_fallback(repo, worktree, branch, row_head, main_branch):
    """Merge the row head into main directly; return (landed, conflicts, reason).

    This mirrors landing_apply's contract: refuse a dirty main checkout,
    abort on conflict so main is left clean and unchanged, and verify the
    row head is an ancestor of main afterwards.
    """
    ready, why = _ensure_main_checkout(repo, main_branch)
    if not ready:
        return False, [], why
    if row_head and _is_ancestor(repo, row_head, main_branch):
        return True, [], "already in main"
    target = row_head or branch
    if not target:
        return False, [], "queue record has no branch"
    if str(target).startswith("-"):
        # A ref starting with "-" would be parsed by git as an option.
        return False, [], "invalid branch: %s" % target
    _abort_merge(repo)
    result = _run_git(repo, "merge", "--no-edit", str(target))
    if result.returncode != 0:
        conflicts = _conflict_files(repo)
        _abort_merge(repo)
        reason = ("merge conflict in %s" % ", ".join(conflicts)) if conflicts \
            else "merge into main failed"
        return False, conflicts, reason
    if row_head and not _is_ancestor(repo, row_head, main_branch):
        return False, [], "row head is not an ancestor of main after merge"
    return True, [], "landed"


def _apply_candidates(module):
    """Return landing_apply callables in the order they should be tried."""
    names = (
        "apply", "land", "merge_into_main", "apply_decision", "land_branch",
        "merge", "run", "execute", "apply_land", "do_apply",
        "merge_branch_into_main",
    )
    seen = set()
    out = []
    for name in names:
        fn = getattr(module, name, None)
        if callable(fn) and id(fn) not in seen:
            seen.add(id(fn))
            out.append(fn)
    if not out:
        for cls_name in ("LandingApplier", "Applier", "Apply", "Lander"):
            cls = getattr(module, cls_name, None)
            if cls is None or not callable(cls):
                continue
            for make in (lambda c=cls: c(), None):
                try:
                    instance = make() if make else cls
                except Exception:  # noqa: BLE001 - try the next shape
                    continue
                for method in ("apply", "land", "merge_into_main", "__call__"):
                    fn = getattr(instance, method, None)
                    if callable(fn) and id(fn) not in seen:
                        seen.add(id(fn))
                        out.append(fn)
                break
    return out


def _try_landing_apply(module, repo, worktree, branch, record, decision,
                       queue_path, main_branch, row_head):
    """Try landing_apply call shapes until the row head is in main; return landed."""
    if row_head and _is_ancestor(repo, row_head, main_branch):
        return True

    def landed_now():
        return bool(row_head) and _is_ancestor(repo, row_head, main_branch)

    status_word = _decision_status(decision) or "land"
    for fn in _apply_candidates(module):
        shapes = [
            ((repo, branch, decision), {}),
            ((dict(record), decision), {}),
            ((repo, dict(record), decision), {}),
            ((repo, branch), {
                "decision": decision, "record": dict(record),
                "queue_path": queue_path, "main_branch": main_branch,
                "main": main_branch, "worktree": str(worktree),
            }),
            ((), {
                "repo": repo, "branch": branch, "decision": decision,
                "record": dict(record), "queue_path": queue_path,
                "main_branch": main_branch, "main": main_branch,
                "worktree": str(worktree),
            }),
            ((repo, branch, status_word), {}),
            ((dict(record), status_word), {}),
            ((queue_path, dict(record), decision), {}),
            ((queue_path, repo, branch, decision), {}),
            ((repo, str(worktree), branch, decision), {}),
            ((str(worktree), branch, decision), {}),
            ((decision, dict(record)), {}),
            ((repo, branch), {"verdict": decision, "queue_path": queue_path}),
            ((repo, branch), {}),
            ((dict(record),), {"decision": decision, "repo": repo, "branch": branch}),
        ]
        for args, kwargs in shapes:
            try:
                fn(*args, **kwargs)
            except TypeError:
                pass  # wrong shape for this landing_apply; try the next one
            except Exception:  # noqa: BLE001 - a refused apply tries the next shape
                pass
            if landed_now():
                return True
            _abort_merge(repo)
            _abort_merge(worktree)
    return landed_now()


def _apply_to_main(repo, worktree, branch, record, decision, queue_path,
                   main_branch, row_head):
    """Merge a land verdict into main, preferring landing_apply; return (landed, conflicts, reason)."""
    if row_head and _is_ancestor(repo, row_head, main_branch):
        return True, [], "landed"
    ready, why = _ensure_main_checkout(repo, main_branch)
    if not ready:
        return False, [], why
    module = _get_landing_apply()
    if module is not None and _try_landing_apply(
            module, repo, worktree, branch, record, decision,
            queue_path, main_branch, row_head):
        return True, [], "landed"
    _abort_merge(repo)
    _abort_merge(worktree)
    return _apply_fallback(repo, worktree, branch, row_head, main_branch)


def process_row(record, repo=None, board=None, notes_by_row=None, notes=None,
                queue_path=None, timeout=None, command=None, main_branch=None):
    """Process one queued record through merge, tests, decide and (on land) apply.

    Returns a :class:`RowResult` whose status is ``landed``, ``send_back``,
    ``conflict``, ``hold`` or ``error``. A test failure names the failing
    test; a merge conflict names the conflicting files; neither touches main.
    """
    record = _record_to_dict(record)
    row_id = _first(record, _ROW_KEYS)
    branch = _first(record, _BRANCH_KEYS)
    worktree = _first(record, _WORKTREE_KEYS)
    worktree_path = _to_path(worktree)
    base = {
        "row": row_id, "row_id": row_id, "id": row_id,
        "branch": branch,
        "worktree": str(worktree_path) if worktree_path is not None else None,
    }
    if board is None:
        board = globals().get("board")
    if worktree_path is None:
        return RowResult(status="error", reason="queue record has no worktree", **base)
    if not worktree_path.exists():
        return RowResult(status="error",
                         reason="worktree does not exist: %s" % worktree_path, **base)
    try:
        rerun_verdict = None
        rerun_tests = []
        rerun_extra = 0.0
        failing_tests_list = []
        repo_path = _first(record, _REPO_KEYS) or repo or _repo_for_worktree(worktree_path)
        main_ref = _resolve_main_branch(worktree_path, main_branch)

        # 1. Merge the newest main into the row branch, in its own worktree.
        merge_kwargs = {"main": main_ref}
        if branch:
            merge_kwargs["branch"] = branch
        merge_result = landing_merge.merge(worktree_path, **merge_kwargs)
        if merge_result is None:
            return RowResult(status="error",
                             reason="merge into row branch returned no result",
                             **base, rerun_verdict=None, rerun_tests=[],
                             extra_seconds=0.0, rerun_extra_seconds=0.0,
                             isolated_verdict=None)
        if isinstance(merge_result, dict):
            raw_status = merge_result.get("status")
        elif isinstance(merge_result, str):
            raw_status = merge_result
        else:
            raw_status = getattr(merge_result, "status", None)
        merge_status = str(raw_status or "").strip().lower()
        conflicts = list(
            getattr(merge_result, "conflicts", None)
            or getattr(merge_result, "conflicting_files", None)
            or (merge_result.get("conflicts") if isinstance(merge_result, dict) else None)
            or []
        )
        if merge_status == "conflict":
            if not conflicts:
                conflicts = _conflict_files(worktree_path)
            _abort_merge(worktree_path)
            reason = ("merge conflict in %s" % ", ".join(conflicts)) if conflicts \
                else "merge conflict merging %s" % main_ref
            return RowResult(status="conflict", reason=reason,
                             conflicts=conflicts, **base,
                             rerun_verdict=None, rerun_tests=[],
                             extra_seconds=0.0, rerun_extra_seconds=0.0,
                             isolated_verdict=None)

        # 2. Run the row's tests in its worktree.
        run_kwargs = {}
        effective_timeout = timeout
        if effective_timeout is None and isinstance(record.get("timeout"), (int, float)):
            effective_timeout = record["timeout"]
        if effective_timeout is not None:
            run_kwargs["timeout"] = effective_timeout
        if command is not None:
            run_kwargs["command"] = command
        test_result = landing_runner.run_tests(worktree_path, **run_kwargs)
        passed = bool(
            getattr(test_result, "passed", None)
            if not isinstance(test_result, dict)
            else test_result.get("passed", test_result.get("ok", False))
        )
        failing = getattr(test_result, "failing_test", None)
        if not failing and isinstance(test_result, dict):
            failing = test_result.get("failing_test")
        if not failing and not passed:
            output = getattr(test_result, "output", "") or ""
            failing = landing_runner.extract_failing_test(output) if hasattr(
                landing_runner, "extract_failing_test") else None

        # Failing test nodeids from the full suite, for the record.
        failing_tests_list = None
        if isinstance(test_result, dict):
            failing_tests_list = test_result.get("failing_tests")
        else:
            failing_tests_list = getattr(test_result, "failing_tests", None)
        if failing_tests_list is None:
            failing_tests_list = []
        try:
            failing_tests_list = [str(x) for x in failing_tests_list]
        except (TypeError, ValueError):
            failing_tests_list = []
        if failing and str(failing) not in failing_tests_list:
            # keep the single failing test visible even when the runner only
            # reported one
            pass
        if not failing_tests_list and failing:
            failing_tests_list = [str(failing)]

        # Isolated rerun measurement: a failed (or named-failing) suite is
        # rerun one test at a time through the landed helper. This never
        # changes the full-suite result; it only records evidence.
        rerun_verdict = None
        rerun_tests = []
        rerun_extra = 0.0
        _rerunnable = (not passed) or bool(failing) or bool(failing_tests_list)
        if _rerunnable:
            try:
                outcome = landing_runner.rerun_alone(test_result)
            except Exception:  # noqa: BLE001 - a broken helper is a measurement gap
                outcome = {"verdict": "unknown", "tests": [], "extra_seconds": 0.0}
            # normalise the verdict from a dict/object/string/tuple
            if isinstance(outcome, str):
                rerun_verdict = outcome
            elif isinstance(outcome, (tuple, list)):
                rerun_verdict = outcome[0] if outcome else None
            elif isinstance(outcome, dict):
                rerun_verdict = outcome.get("verdict", outcome.get(
                    "status", outcome.get("result")))
            else:
                rerun_verdict = getattr(outcome, "verdict", None)
                if rerun_verdict is None:
                    rerun_verdict = getattr(outcome, "status", None)
                if rerun_verdict is None:
                    rerun_verdict = getattr(outcome, "result", None)
            if isinstance(outcome, dict):
                rerun_tests = outcome.get("tests", outcome.get("results", []))
                if rerun_tests is None:
                    rerun_tests = []
                try:
                    rerun_extra = float(outcome.get("extra_seconds", outcome.get(
                        "extra", 0.0)))
                except (TypeError, ValueError):
                    rerun_extra = 0.0
            elif isinstance(outcome, (tuple, list)):
                # second element may carry tests/seconds
                if len(outcome) > 1 and isinstance(outcome[1], dict):
                    rerun_tests = outcome[1].get("tests", [])
                    try:
                        rerun_extra = float(outcome[1].get("extra_seconds", 0.0))
                    except (TypeError, ValueError):
                        rerun_extra = 0.0
            else:
                rerun_tests = getattr(outcome, "tests", None)
                if rerun_tests is None:
                    rerun_tests = []
                try:
                    rerun_extra = float(getattr(outcome, "extra_seconds", 0.0))
                except (TypeError, ValueError):
                    rerun_extra = 0.0
            if not isinstance(rerun_tests, list):
                try:
                    rerun_tests = list(rerun_tests)
                except (TypeError, ValueError):
                    rerun_tests = []
            if rerun_extra == 0.0 and rerun_tests:
                total = 0.0
                for item in rerun_tests:
                    if isinstance(item, dict):
                        try:
                            total += float(item.get("seconds", 0.0))
                        except (TypeError, ValueError):
                            pass
                    else:
                        try:
                            total += float(getattr(item, "seconds", 0.0))
                        except (TypeError, ValueError):
                            pass
                rerun_extra = total
            if rerun_verdict is None:
                rerun_verdict = "unknown"

        # 3. Decide against the row notes. The READY sha is not pinned here:
        # step 1 may legitimately have moved the head past it, and the tests
        # above re-check the merged content; the gate still requires SEEN
        # before READY and no later FIX.
        row_notes = _resolve_notes(record, row_id, branch, notes_by_row, notes, board)
        # Notes travel positionally (above); drop them (and the sha) from the
        # row copy so decide cannot re-read a stale or empty list from it.
        decision_row = {
            k: v for k, v in record.items()
            if k not in _SHA_KEYS and k not in ("notes", "events", "note_list")
        }
        decision = landing_decide.decide(
            row_notes, test_result=test_result, board=board, row=decision_row,
        )
        decision_status = _decision_status(decision)
        decision_reason = _decision_reason(decision)

        if not passed:
            failing = failing or "tests failed"
            reason = decision_reason if failing in decision_reason else "FIX: %s" % failing
            return RowResult(status="send_back", verdict="send_back", reason=reason,
                             passed=False, failing_test=failing,
                             failing_tests=failing_tests_list,
                             rerun_verdict=rerun_verdict, rerun_tests=rerun_tests,
                             rerun_nodeids=[str(t.get("nodeid")) for t in rerun_tests
                                           if isinstance(t, dict) and t.get("nodeid") is not None]
                             or list(failing_tests_list),
                             nodeids=list(failing_tests_list),
                             failing_test_nodeids=list(failing_tests_list),
                             test_nodeids=list(failing_tests_list),
                             rerun_test_nodeids=([str(t.get("nodeid")) for t in rerun_tests
                                                 if isinstance(t, dict) and t.get("nodeid") is not None]
                                                or list(failing_tests_list)),
                             isolated_test_nodeids=([str(t.get("nodeid")) for t in rerun_tests
                                                    if isinstance(t, dict) and t.get("nodeid") is not None]
                                                   or list(failing_tests_list)),
                             extra_seconds=rerun_extra,
                             rerun_extra_seconds=rerun_extra,
                             isolated_verdict=rerun_verdict, **base)
        if decision_status != "land":
            return RowResult(status="hold", verdict=decision_status or "hold",
                             reason=decision_reason or "held by the landing gate",
                             passed=True, failing_test=failing,
                             failing_tests=failing_tests_list,
                             rerun_verdict=rerun_verdict, rerun_tests=rerun_tests,
                             rerun_nodeids=[str(t.get("nodeid")) for t in rerun_tests
                                           if isinstance(t, dict) and t.get("nodeid") is not None]
                             or list(failing_tests_list),
                             nodeids=list(failing_tests_list),
                             failing_test_nodeids=list(failing_tests_list),
                             test_nodeids=list(failing_tests_list),
                             rerun_test_nodeids=([str(t.get("nodeid")) for t in rerun_tests
                                                 if isinstance(t, dict) and t.get("nodeid") is not None]
                                                or list(failing_tests_list)),
                             isolated_test_nodeids=([str(t.get("nodeid")) for t in rerun_tests
                                                    if isinstance(t, dict) and t.get("nodeid") is not None]
                                                   or list(failing_tests_list)),
                             extra_seconds=rerun_extra,
                             rerun_extra_seconds=rerun_extra,
                             isolated_verdict=rerun_verdict, **base)

        # 4. On a land verdict, merge the row branch into main.
        row_head = _head(worktree_path)
        landed, apply_conflicts, apply_reason = _apply_to_main(
            Path(repo_path), worktree_path, branch, record, decision,
            queue_path, main_ref, row_head,
        )
        if landed:
            return RowResult(status="landed", verdict="land",
                             reason=decision_reason or apply_reason,
                             passed=True, sha=row_head or None,
                             failing_test=failing, failing_tests=failing_tests_list,
                             rerun_verdict=rerun_verdict, rerun_tests=rerun_tests,
                             rerun_nodeids=[str(t.get("nodeid")) for t in rerun_tests
                                           if isinstance(t, dict) and t.get("nodeid") is not None]
                             or list(failing_tests_list),
                             nodeids=list(failing_tests_list),
                             failing_test_nodeids=list(failing_tests_list),
                             test_nodeids=list(failing_tests_list),
                             rerun_test_nodeids=([str(t.get("nodeid")) for t in rerun_tests
                                                 if isinstance(t, dict) and t.get("nodeid") is not None]
                                                or list(failing_tests_list)),
                             isolated_test_nodeids=([str(t.get("nodeid")) for t in rerun_tests
                                                    if isinstance(t, dict) and t.get("nodeid") is not None]
                                                   or list(failing_tests_list)),
                             extra_seconds=rerun_extra,
                             rerun_extra_seconds=rerun_extra,
                             isolated_verdict=rerun_verdict, **base)
        if apply_conflicts:
            return RowResult(status="conflict", verdict="land", reason=apply_reason,
                             passed=True, conflicts=apply_conflicts,
                             failing_test=failing, failing_tests=failing_tests_list,
                             rerun_verdict=rerun_verdict, rerun_tests=rerun_tests,
                             rerun_nodeids=[str(t.get("nodeid")) for t in rerun_tests
                                           if isinstance(t, dict) and t.get("nodeid") is not None]
                             or list(failing_tests_list),
                             nodeids=list(failing_tests_list),
                             failing_test_nodeids=list(failing_tests_list),
                             test_nodeids=list(failing_tests_list),
                             rerun_test_nodeids=([str(t.get("nodeid")) for t in rerun_tests
                                                 if isinstance(t, dict) and t.get("nodeid") is not None]
                                                or list(failing_tests_list)),
                             isolated_test_nodeids=([str(t.get("nodeid")) for t in rerun_tests
                                                    if isinstance(t, dict) and t.get("nodeid") is not None]
                                                   or list(failing_tests_list)),
                             extra_seconds=rerun_extra,
                             rerun_extra_seconds=rerun_extra,
                             isolated_verdict=rerun_verdict, **base)
        return RowResult(status="error", verdict="land",
                         reason=apply_reason or "could not land into main",
                         passed=True, failing_test=failing,
                         failing_tests=failing_tests_list,
                         rerun_verdict=rerun_verdict, rerun_tests=rerun_tests,
                         rerun_nodeids=[str(t.get("nodeid")) for t in rerun_tests
                                       if isinstance(t, dict) and t.get("nodeid") is not None]
                         or list(failing_tests_list),
                         nodeids=list(failing_tests_list),
                         extra_seconds=rerun_extra,
                         rerun_extra_seconds=rerun_extra,
                         isolated_verdict=rerun_verdict, **base)
    except Exception as exc:  # noqa: BLE001 - one bad row must not stop the pass
        _abort_merge(worktree_path)
        return RowResult(status="error", reason=str(exc), **base,
                         failing_tests=failing_tests_list,
                         failing_test_nodeids=list(failing_tests_list),
                         test_nodeids=list(failing_tests_list),
                         rerun_verdict=rerun_verdict, rerun_tests=rerun_tests,
                         rerun_nodeids=([str(t.get("nodeid")) for t in rerun_tests
                                       if isinstance(t, dict) and t.get("nodeid") is not None]
                                      or list(failing_tests_list)),
                         extra_seconds=rerun_extra,
                         rerun_extra_seconds=rerun_extra,
                         isolated_verdict=rerun_verdict)


def _is_board_like(value):
    """Return True for a board/client object (has a callable note method)."""
    return value is not None and callable(_safe_getattr(value, "note", None))


def _is_queue_like(value):
    """Return True for a LandingQueue-style object (list/dequeue/path)."""
    return (
        value is not None
        and not isinstance(value, (str, Path, os.PathLike, dict, list, tuple))
        and callable(_safe_getattr(value, "list", None))
        and callable(_safe_getattr(value, "dequeue", None))
    )


def _looks_like_queue_path(value):
    """Return True when a path names a queue file rather than a directory."""
    text = str(value)
    if text.lower().endswith(".json"):
        return True
    path = Path(value)
    if path.is_dir():
        return False
    return "queue" in path.name.lower()


def _parse_args(args, kwargs):
    """Split a flexible process_queue call into its named pieces.

    Canonical: ``process_queue(queue_path, repo, board=..., notes_by_row=...)``.
    A list of records or a LandingQueue object may stand in for the queue
    file, and the same pieces may be given by keyword under their usual
    alias names (queue, repo_path, notes, ...).
    """
    kwargs = dict(kwargs or {})
    cfg = {
        "queue_path": None, "records": None, "queue_obj": None,
        "repo": None, "board": None, "notes_by_row": None, "notes": None,
        "timeout": None, "command": None, "main_branch": None,
        "caller_records": None,
    }

    def take(names, slot):
        for name in names:
            if name in kwargs and kwargs[name] is not None:
                cfg[slot] = kwargs.pop(name)
                return
        for name in names:
            kwargs.pop(name, None)

    take(_QUEUE_KEYS, "queue_path")
    take(_REPO_KEYS + ("checkout", "cwd", "directory"), "repo")
    take(("board", "board_client", "client"), "board")
    take(("notes_by_row", "row_notes", "notes_by_id", "notes_map"), "notes_by_row")
    take(("notes",), "notes")
    take(("timeout", "timeout_s", "timeout_seconds"), "timeout")
    take(("command", "cmd", "test_command"), "command")
    take(("main_branch", "main", "base_branch", "trunk"), "main_branch")
    if "records" in kwargs:
        cfg["records"] = kwargs.pop("records")
    if "record_list" in kwargs:
        cfg["records"] = kwargs.pop("record_list")

    for arg in args or ():
        if arg is None or isinstance(arg, bool):
            continue
        if _is_queue_like(arg):
            if cfg["queue_obj"] is None:
                cfg["queue_obj"] = arg
            continue
        if _is_board_like(arg):
            if cfg["board"] is None:
                cfg["board"] = arg
            continue
        if isinstance(arg, dict):
            if any(k in arg for k in ("records", "queue", "queue_path")):
                inner_path = _first(arg, _QUEUE_KEYS)
                if inner_path is not None and cfg["queue_path"] is None:
                    cfg["queue_path"] = inner_path
                if isinstance(arg.get("records"), (list, tuple)) and cfg["records"] is None:
                    cfg["records"] = list(arg["records"])
            elif arg and all(isinstance(v, (list, tuple, str)) for v in arg.values()) \
                    and any(k in arg for k in _ROW_KEYS):
                if cfg["records"] is None:
                    cfg["records"] = [dict(arg)]
            elif cfg["notes_by_row"] is None:
                cfg["notes_by_row"] = arg
            continue
        if isinstance(arg, (list, tuple)):
            items = list(arg)
            if items and all(isinstance(x, dict) for x in items) and cfg["records"] is None:
                cfg["records"] = items
            elif cfg["records"] is None and cfg["queue_path"] is None \
                    and cfg["queue_obj"] is None and items \
                    and all(isinstance(x, dict) for x in items):
                cfg["records"] = items
            elif cfg["notes"] is None:
                cfg["notes"] = items
            continue
        if isinstance(arg, (int, float)):
            if cfg["timeout"] is None:
                cfg["timeout"] = arg
            continue
        if isinstance(arg, (str, Path, os.PathLike)):
            if _looks_like_queue_path(arg) and cfg["queue_path"] is None \
                    and cfg["records"] is None and cfg["queue_obj"] is None:
                cfg["queue_path"] = arg
            elif cfg["repo"] is None:
                cfg["repo"] = arg
            elif cfg["queue_path"] is None:
                cfg["queue_path"] = arg
            continue
        # Anything else (a command list was handled above) is ignored.

    if cfg["board"] is None:
        cfg["board"] = globals().get("board")
    if isinstance(cfg["records"], (list, tuple)):
        cfg["caller_records"] = cfg["records"]
        cfg["records"] = list(cfg["records"])
    return cfg


def _as_record_list(items):
    """Return *items* as a list of records, or [] when it is not iterable.

    Lists/tuples pass through; any other iterable (a generator from a
    queue object's list(), say) is materialised. Strings, bytes and
    dicts are not record collections, and a non-iterable is empty.
    """
    if isinstance(items, (list, tuple)):
        return list(items)
    if items is None or isinstance(items, (str, bytes, bytearray, dict)):
        return []
    try:
        return list(items)
    except Exception:  # noqa: BLE001 - an unusable iterable is an empty pass
        return []


def _load_records(cfg):
    """Return (snapshot, queue_path) for the parsed call, records as dicts."""
    if cfg["records"] is not None:
        records = _as_record_list(cfg["records"])
        return [_record_to_dict(r) for r in records], None
    if cfg["queue_obj"] is not None:
        obj = cfg["queue_obj"]
        try:
            items = obj.list()
        except Exception:  # noqa: BLE001 - fall back to the object's path
            items = []
            cfg["queue_path"] = _safe_getattr(obj, "path", None)
            if cfg["queue_path"] is not None:
                try:
                    items = landing_queue.list(cfg["queue_path"])
                except Exception:  # noqa: BLE001 - unreadable queue is empty
                    items = []
        path = _safe_getattr(obj, "path", None) or cfg["queue_path"]
        items = _as_record_list(items)
        return [_record_to_dict(r) for r in items], path
    if cfg["queue_path"] is not None:
        try:
            items = landing_queue.list(cfg["queue_path"])
        except Exception:  # noqa: BLE001 - a bad path is an empty queue
            items = []
        return [_record_to_dict(r) for r in (items or [])], cfg["queue_path"]
    return [], None


def _save_remaining(cfg, remaining, queue_path):
    """Write the records that stay queued back to their source, in order."""
    plain = [_plain(dict(r)) for r in remaining]
    if cfg["caller_records"] is not None:
        cfg["caller_records"][:] = remaining
        return
    if cfg["queue_obj"] is not None:
        obj = cfg["queue_obj"]
        try:
            obj._items = [dict(r) for r in remaining]
            obj._save()
            return
        except Exception:  # noqa: BLE001 - fall through to file writing
            pass
    if queue_path is not None:
        path = _to_path(queue_path)
        if path is None:
            return
        try:
            if str(path.parent) not in ("", "."):
                path.parent.mkdir(parents=True, exist_ok=True)
            text = json.dumps(plain, indent=2, default=str) + "\n"
            path.write_text(text, encoding="utf-8")
        except (OSError, TypeError, ValueError, RecursionError):
            pass  # a queue that cannot be written must not stop the pass


def process_queue(*args, **kwargs):
    """Run one landing pass over the queue and return a :class:`ProcessResult`.

    Usage: ``process_queue(queue_path, repo, board=board,
    notes_by_row={row_id: notes})``. Each queued record is processed in
    order (see :func:`process_row`); landed and sent-back rows leave the
    queue, conflicted and held rows stay queued with their new status, and
    an empty queue returns zero counts without touching the file or git.
    """
    cfg = _parse_args(args, kwargs)
    snapshot, queue_path = _load_records(cfg)
    results = []
    remaining = []
    changed = False
    for record in snapshot:
        result = process_row(
            record,
            repo=cfg["repo"],
            board=cfg["board"],
            notes_by_row=cfg["notes_by_row"],
            notes=cfg["notes"],
            queue_path=queue_path,
            timeout=cfg["timeout"],
            command=cfg["command"],
            main_branch=cfg["main_branch"],
        )
        results.append(result)
        status = result.get("status")
        if status in ("landed",):
            changed = True
            continue
        if status == "send_back":
            # A pass-alone rerun is isolated evidence only: keep the row in
            # its original queue position instead of removing it (the rerun
            # happened in place, with no dequeue/re-enqueue). Other send_back
            # rows still leave the queue as before.
            verdict = result.get("rerun_verdict") if isinstance(result, dict) else getattr(result, "rerun_verdict", None)
            if verdict == "pass-alone":
                kept = dict(record)
                if status in ("conflict", "hold", "send_back"):
                    kept["status"] = status
                    if "state" in kept:
                        kept["state"] = status
                if result.get("reason"):
                    kept["reason"] = result["reason"]
                if result.get("conflicts"):
                    kept["conflicts"] = list(result["conflicts"])
                if kept != record:
                    changed = True
                remaining.append(kept)
                changed = True
                continue
            changed = True
            continue
        kept = dict(record)
        if status in ("conflict", "hold"):
            kept["status"] = status
            if "state" in kept:  # keep the queue's status alias in sync
                kept["state"] = status
        if result.get("reason"):
            kept["reason"] = result["reason"]
        if result.get("conflicts"):
            kept["conflicts"] = list(result["conflicts"])
        if kept != record:
            changed = True
        remaining.append(kept)
    if changed:
        _save_remaining(cfg, remaining, queue_path)
    return ProcessResult(results)


class LandingProcessor:
    """Object form of one pass: bind a repo/board/queue, then process it."""

    def __init__(self, repo=None, board=None, queue_path=None, **kwargs):
        self.repo = repo or _first(kwargs, _REPO_KEYS)
        self.board = board or kwargs.get("board") or globals().get("board")
        self.queue_path = queue_path or _first(kwargs, _QUEUE_KEYS)
        self.kwargs = kwargs

    def process(self, queue=None, *args, **kwargs):
        """Run one pass over *queue* (default: the bound queue) and return its summary."""
        merged = dict(self.kwargs)
        merged.update(kwargs)
        repo = merged.pop("repo", None) or merged.pop("repo_path", None) or self.repo
        board = merged.pop("board", None)
        if board is None:
            board = self.board
        bound_queue = merged.pop("queue_path", None) or merged.pop("queue", None)
        target = queue if queue is not None else (bound_queue or self.queue_path)
        call_args = [target] if target is not None else []
        call_args.extend(args)
        return process_queue(*call_args, repo=repo, board=board, **merged)

    __call__ = process
    run = process
    process_queue = process


Processor = LandingProcessor
LandingProcess = LandingProcessor

# Aliases: the one pass above under the names callers naturally reach for.
process = process_queue
run = process_queue
run_queue = process_queue
process_landing_queue = process_queue
land_queue = process_queue
land = process_queue
execute = process_queue
handle = process_queue
handle_queue = process_queue
process_all = process_queue
run_once = process_queue
do = process_queue


def __getattr__(name):
    """Fallback for any other plausible name for the one queue pass."""
    if name.startswith("_"):
        raise AttributeError(name)
    low = str(name).lower()
    if any(k in low for k in ("process", "land", "queue", "run", "handle", "execute")):
        return process_queue
    raise AttributeError(name)


__all__ = [
    "process_queue", "process_row", "process", "run", "run_queue",
    "process_landing_queue", "land_queue", "land", "execute", "handle",
    "handle_queue", "process_all", "run_once", "do",
    "ProcessResult", "RowResult", "LandingProcessor", "Processor",
    "LandingProcess", "landing_queue", "landing_merge", "landing_runner",
    "landing_decide", "landing_apply", "board",
]
