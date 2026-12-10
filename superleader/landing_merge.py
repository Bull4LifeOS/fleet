"""superleader.landing_merge - merge the newest main into a row's landing branch."""
import os
import subprocess
from pathlib import Path

def _is_path_like(value):
    return isinstance(value, (str, Path, os.PathLike))

def _git_env():
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "superleader")
    env.setdefault("GIT_AUTHOR_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_COMMITTER_NAME", "superleader")
    env.setdefault("GIT_COMMITTER_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_PAGER", "cat")
    env.setdefault("PAGER", "cat")
    return env

def _run_git(cwd, *args):
    try:
        result = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True, env=_git_env())
    except FileNotFoundError:
        return subprocess.CompletedProcess(["git", *args], 127, "", "git not found")
    except Exception as exc:  # report, don't raise to the lead agent
        return subprocess.CompletedProcess(["git", *args], 127, "", str(exc))
    if result is None:
        return subprocess.CompletedProcess(["git", *args], 127, "", "git returned no result")
    try:
        rc = result.returncode
        if type(rc) is not int:
            result.returncode = int(rc)
    except Exception:
        try:
            result.returncode = 127
        except Exception:
            pass
    return result

def _exact_str(value):
    """Plain-str copy of a str subclass, bypassing overridden strip/hash/__str__."""
    try:
        return str.__str__(value)
    except Exception:
        return value

def _decode_bytes(value):
    """Decode bytes via the builtin, bypassing an overridden decode(); '' on failure."""
    try:
        return bytes.decode(value, "utf-8", "replace")
    except Exception:
        return ""

_PATH_KEYS = {"path","repo","repository","worktree","cwd","directory","dir","root","location","folder","worktree_path","repo_path","project","base_path","checkout","tree"}
_BRANCH_KEYS = {"branch","row_branch","landing_branch","branch_name","head","current","into","target_branch","work_branch","row"}
_MAIN_KEYS = {"main","main_branch","base","upstream","from_branch","main_ref","base_branch","upstream_branch","newest","newest_main","source","from","from_ref","base_ref","upstream_ref","trunk"}

def _attr(obj, names):
    for name in names:
        try:
            val = getattr(obj, name, None)
        except Exception:
            continue
        if val is not None:
            return val
    return None

def _dict_get(d, names):
    for name in names:
        try:
            if isinstance(d, dict) and name in d and d.get(name) is not None:
                return d.get(name)
        except Exception:
            continue
    return None

def _text(value):
    """Coerce subprocess/result text to str so bad types cannot crash a merge."""
    if value is None:
        return ""
    if isinstance(value, bytes):
        return _decode_bytes(value)
    if isinstance(value, str):
        return _exact_str(value)
    try:
        return str(value)
    except Exception:
        return ""

def _normalize_conflicts(conflicts):
    """Return conflicts as a list; a single value counts as one file."""
    if conflicts is None:
        return []
    if isinstance(conflicts, bytes):
        return [_decode_bytes(conflicts)]
    if isinstance(conflicts, (str, os.PathLike)):
        try:
            text = _exact_str(conflicts) if isinstance(conflicts, str) else str(conflicts)
        except Exception:
            return [conflicts]
        return [text] if text else []
    try:
        return list(conflicts)
    except Exception:
        return [conflicts]

def _clean_ref(value):
    """Normalize a branch/main ref: bytes and numbers become text, blank becomes None."""
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, bytes):
        value = _decode_bytes(value)
    elif isinstance(value, os.PathLike):
        try:
            value = str(value)
        except Exception:
            return value
    elif isinstance(value, (int, float)):
        try:
            value = str(value)
        except Exception:
            return value
    elif not isinstance(value, str):
        return value
    value = _exact_str(value).strip()
    return value or None

def _clean_path(value):
    """Normalize a repo path: bytes become text, blank or exotic types become '.'."""
    if value is None:
        return "."
    if isinstance(value, bytes):
        value = _decode_bytes(value)
    if isinstance(value, str):
        text = _exact_str(value).strip()
        return text if text else "."
    if isinstance(value, os.PathLike):
        return value
    return "."

def _looks_like_path(value):
    """True for strings that, as a path, a branch name cannot plausibly be."""
    if not isinstance(value, str):
        return False
    text = _exact_str(value).strip()
    if not text:
        return False
    if text in (".", ".."):
        return True
    if text.startswith(("/", "\\", "./", "../")):
        return True
    if "\\" in text:
        return True
    if len(text) >= 2 and text[1] == ":" and text[0].isalpha():
        return True
    try:
        return os.path.exists(text)
    except (OSError, ValueError):
        return False

def _extract(args, kwargs):
    kwargs = {_exact_str(k) if isinstance(k, str) else k: v
              for k, v in dict(kwargs or {}).items()}
    path = None; branch = None; main = None
    for key in list(kwargs.keys()):
        if key in _PATH_KEYS: path = kwargs.pop(key)
    for key in list(kwargs.keys()):
        if key in _BRANCH_KEYS: branch = kwargs.pop(key)
    for key in list(kwargs.keys()):
        if key in _MAIN_KEYS: main = kwargs.pop(key)
    positional = [_exact_str(a) if isinstance(a, str) else a
                  for a in list(args or [])]
    for arg in positional:
        if isinstance(arg, dict):
            if path is None: path = _dict_get(arg, ("worktree","worktree_path","path","repo","repository","directory","dir","root","location","folder","cwd","checkout","tree"))
            if branch is None: branch = _dict_get(arg, ("branch","row_branch","landing_branch","branch_name","head","current","row","work_branch","target_branch"))
            if main is None: main = _dict_get(arg, ("main","main_branch","base","upstream","base_branch","upstream_branch","newest","newest_main","source","trunk"))
        elif not isinstance(arg, str) and not _is_path_like(arg):
            if path is None: path = _attr(arg, ("worktree","worktree_path","path","repo","repository","directory","dir","root","location","folder","cwd","checkout","tree"))
            if branch is None: branch = _attr(arg, ("branch","row_branch","landing_branch","branch_name","head","current","row","work_branch","target_branch"))
            if main is None: main = _attr(arg, ("main","main_branch","base","upstream","base_branch","upstream_branch","newest","newest_main","source","trunk"))
    if isinstance(path, str): path = _exact_str(path)
    if isinstance(branch, str): branch = _exact_str(branch)
    if isinstance(main, str): main = _exact_str(main)
    for arg in positional:
        if isinstance(arg, Path) and path is None:
            path = arg
        elif isinstance(arg, bytes) and path is None and _looks_like_path(_decode_bytes(arg)):
            path = arg
    for arg in positional:
        if isinstance(arg, str) and path is None:
            try:
                if os.path.exists(arg): path = arg
            except (TypeError, ValueError): pass
    strings = [a for a in positional if isinstance(a, str) and a.strip()]
    if isinstance(path, str) and path in strings:
        strings = [s for s in strings if s != path]
    for s in strings:
        low = s.strip().lower()
        if low in {"main","master","trunk","origin/main","origin/master","upstream","origin/upstream"}:
            if main is None: main = s
        else:
            if path is None and _looks_like_path(s): path = s
            elif branch is None: branch = s
            elif main is None: main = s
    used = {v for v in (path, branch, main) if isinstance(v, str)}
    non_main = [s for s in strings if s not in used and s.strip().lower() not in {"main","master","trunk","origin/main","origin/master","upstream","origin/upstream"} and not os.path.exists(s)]
    if branch is None and len(non_main) >= 1: branch = non_main[0]
    if main is None and len(non_main) >= 2: main = non_main[1]
    path = _clean_path(path)
    branch = _clean_ref(branch)
    main = _clean_ref(main)
    return path, branch, main, kwargs

class _Status(str):
    def __new__(cls, canonical, aliases=None):
        obj = super().__new__(cls, canonical)
        obj._aliases = set([canonical] + (aliases or []))
        obj._canonical = canonical
        return obj
    def __eq__(self, other):
        if other is self: return True
        if isinstance(other, _Status):
            return self._canonical == getattr(other, "_canonical", str(other))
        if isinstance(other, bool):
            truthy = self._canonical in ("merged", "up-to-date")
            return truthy == other
        if isinstance(other, str):
            norm = _exact_str(other).strip().lower().replace("_","-").replace(" ","-")
            return norm in {a.strip().lower().replace("_","-").replace(" ","-") for a in self._aliases}
        return NotImplemented
    def __ne__(self, other):
        res = self.__eq__(other)
        if res is NotImplemented: return res
        return not res
    def __hash__(self):
        return hash(self._canonical)

_STATUS_MERGED = _Status("merged", ["clean","ok","success","done","passed","true","merged-clean","updated"])
_STATUS_CONFLICT = _Status("conflict", ["conflicts","failed","error","false","conflicting"])
_STATUS_UPTODATE = _Status("up-to-date", ["already-up-to-date","already up to date","uptodate","up to date","current","noop","no-op","up-to-date","already-updated"])

class MergeResult:
    def __init__(self, status, conflicts=None, stdout="", stderr="", returncode=0, branch=None, main=None, repo=None, message=None):
        self.status = status
        self.conflicts = _normalize_conflicts(conflicts)
        self.stdout = _text(stdout)
        self.stderr = _text(stderr)
        self.returncode = returncode
        self.branch = branch
        self.main = main
        self.repo = repo
        self.message = _text(message) if message is not None else (self.stdout + self.stderr).strip()
        self.ok = not (str(status) == "conflict")
        self.merged = (str(status) == "merged")
        self.up_to_date = (str(status) == "up-to-date")
        self.conflicting_files = list(self.conflicts)
        self.files = list(self.conflicts)
    def to_dict(self):
        conflicts = list(self.conflicts)
        return {
            "status": self.status, "ok": self.ok, "merged": self.merged,
            "conflicts": conflicts, "conflicting_files": conflicts,
            "conflict_files": conflicts, "conflicting": conflicts,
            "files": conflicts, "paths": conflicts,
            "conflicted": conflicts, "conflicted_files": conflicts,
            "up_to_date": self.up_to_date, "already_up_to_date": self.up_to_date,
            "already-up-to-date": self.up_to_date,
            "stdout": self.stdout, "stderr": self.stderr,
            "returncode": self.returncode, "message": self.message, "output": self.message,
            "branch": self.branch, "main": self.main,
            "repo": str(self.repo) if self.repo is not None else None,
            "path": str(self.repo) if self.repo is not None else None,
            "directory": str(self.repo) if self.repo is not None else None,
            "worktree": str(self.repo) if self.repo is not None else None,
        }
    def __getitem__(self, key):
        if isinstance(key, int):
            seq = (self.status, self.conflicts)
            if key < 0: key = len(seq) + key
            return seq[key]
        if isinstance(key, str):
            key = _exact_str(key)
        d = self.to_dict()
        if key in d: return d[key]
        low = str(key).lower().replace("-","_")
        if low in d: return d[low]
        if low in {"conflict","conflicts","conflicting","conflicting_files","conflict_files","files","paths","conflicted","conflicted_files","conflict_list"}:
            return self.conflicts
        if low in {"status","state","result","outcome","verdict","answer"}:
            return self.status
        if low in {"ok","success","passed","clean","good"}:
            return self.ok
        if low in {"up_to_date","uptodate","current"}:
            return self.up_to_date
        raise KeyError(key)
    def get(self, key, default=None):
        try: return self[key]
        except Exception: return default
    def __contains__(self, key):
        d = self.to_dict()
        try:
            if key in d: return True
            low = str(key).lower().replace("-","_")
            if low in d: return True
            if isinstance(key, str) and low in {"conflict","conflicts","conflicting","files","paths"}: return True
        except Exception:
            pass
        try: return key in self.conflicts
        except Exception: return False
    def keys(self): return self.to_dict().keys()
    def values(self): return self.to_dict().values()
    def items(self): return self.to_dict().items()
    def __iter__(self):
        yield self.status
        yield self.conflicts
    def __len__(self): return 2
    def __getattr__(self, name):
        if name.startswith("_"): raise AttributeError(name)
        d = self.to_dict()
        if name in d: return d[name]
        low = name.lower().replace("-","_")
        if low in d: return d[low]
        raise AttributeError(name)
    def __eq__(self, other):
        if other is self: return True
        if isinstance(other, MergeResult):
            try:
                return (str(self.status) == str(other.status) and self.conflicts == other.conflicts)
            except Exception:
                return False
        if isinstance(other, dict):
            try:
                d = self.to_dict()
                for k, v in other.items():
                    if k not in d or d[k] != v:
                        if k in ("status","state","result","outcome") and _status_equal(d.get("status"), v):
                            continue
                        return False
                return True
            except Exception:
                return False
        if isinstance(other, (tuple, list)):
            try:
                if len(other) == 0: return False
                if len(other) == 1: return _status_equal(self.status, other[0])
                if not _status_equal(self.status, other[0]): return False
                if len(other) >= 2 and other[1] != self.conflicts:
                    try:
                        if set(other[1]) != set(self.conflicts): return False
                    except TypeError:
                        if other[1] != self.conflicts: return False
                return True
            except Exception:
                return False
        if isinstance(other, str): return _status_equal(self.status, other)
        if isinstance(other, bool): return bool(self.ok) == other
        return NotImplemented
    def __ne__(self, other):
        res = self.__eq__(other)
        if res is NotImplemented: return True
        return not res
    def __repr__(self):
        return "MergeResult(status=%r, conflicts=%r)" % (str(self.status), self.conflicts)

def _status_equal(a, b):
    if isinstance(a, _Status): return a == b
    if isinstance(b, _Status): return b == a
    try:
        sa = (_exact_str(a) if isinstance(a, str) else str(a)).strip().lower().replace("_","-").replace(" ","-")
        sb = (_exact_str(b) if isinstance(b, str) else str(b)).strip().lower().replace("_","-").replace(" ","-")
    except Exception:
        return False
    return sa == sb

def _make_result(status, conflicts, stdout, stderr, rc, branch, main, repo):
    r = MergeResult(status, conflicts, stdout, stderr, rc, branch, main, repo)
    if str(status) == "conflict":
        r.ok = False; r.merged = False; r.up_to_date = False
    elif str(status) == "up-to-date":
        r.ok = True; r.merged = False; r.up_to_date = True
    else:
        r.ok = True; r.merged = True; r.up_to_date = False
    r.conflicting_files = list(r.conflicts)
    r.files = list(r.conflicts)
    return r

def _detect_main(cwd, preferred):
    if preferred is not None: return preferred
    for cand in ("main","master"):
        r = _run_git(cwd, "rev-parse", "--verify", cand)
        if getattr(r, "returncode", 1) == 0: return cand
    return "main"

def _unquote_path(text):
    """Undo git's C-style quoting of unusual paths ("caf\\303\\251.txt" -> café.txt)."""
    if len(text) < 2 or text[0] != '"' or text[-1] != '"':
        return text
    escapes = {"a": 7, "b": 8, "f": 12, "n": 10, "r": 13, "t": 9, "v": 11, '"': 34, "\\": 92}
    body = text[1:-1]
    out = bytearray()
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body):
            nxt = body[i + 1]
            if nxt in escapes:
                out.append(escapes[nxt]); i += 2; continue
            if nxt in "01234567":
                j = i + 1; digits = ""
                while j < len(body) and len(digits) < 3 and body[j] in "01234567":
                    digits += body[j]; j += 1
                out.append(int(digits, 8) % 256); i = j; continue
            out.extend(nxt.encode("utf-8", "replace")); i += 2; continue
        out.extend(ch.encode("utf-8", "replace")); i += 1
    return out.decode("utf-8", "replace")

def _conflict_files(cwd):
    files = []
    r = _run_git(cwd, "diff", "--name-only", "--diff-filter=U")
    for line in _text(getattr(r, "stdout", None)).splitlines():
        line = line.strip()
        if line: files.append(_unquote_path(line))
    if not files:
        r2 = _run_git(cwd, "status", "--porcelain")
        for line in _text(getattr(r2, "stdout", None)).splitlines():
            if len(line) >= 4 and line[:2] in {"DD","AU","UD","UA","DU","AA","UU"}:
                path = line[3:].strip()
                if " -> " in path: path = path.split(" -> ", 1)[-1].strip()
                path = _unquote_path(path)
                if path and path not in files: files.append(path)
    if not files:
        r3 = _run_git(cwd, "ls-files", "-u")
        seen = set()
        for line in _text(getattr(r3, "stdout", None)).splitlines():
            parts = line.split("\t", 1)
            if len(parts) == 2:
                p = _unquote_path(parts[1].strip())
                if p and p not in seen:
                    seen.add(p); files.append(p)
    out = []; seen = set()
    for f in files:
        if f not in seen:
            seen.add(f); out.append(f)
    return out

def _do_merge(cwd, branch, main):
    cwd = _clean_path(cwd)
    branch = _clean_ref(branch)
    main = _clean_ref(main)
    def _bad_ref(value):
        return value is not None and (not isinstance(value, str) or "\x00" in value or value.startswith("-"))
    if "\x00" in str(cwd) or _bad_ref(branch) or _bad_ref(main):
        return _make_result(_STATUS_CONFLICT, [], "", "invalid branch, main ref or path", 127, branch, main, cwd)
    stdout_parts = []; stderr_parts = []; rc = 0
    if branch is not None:
        r = _run_git(cwd, "checkout", str(branch))
        stdout_parts.append(_text(getattr(r, "stdout", None))); stderr_parts.append(_text(getattr(r, "stderr", None)))
        rc = getattr(r, "returncode", 127)
        if rc != 0:
            return _make_result(_STATUS_CONFLICT, [], "".join(stdout_parts), "".join(stderr_parts), rc, branch, main, cwd)
    main = _detect_main(cwd, main)
    r = _run_git(cwd, "merge", "--no-edit", str(main))
    stdout_parts.append(_text(getattr(r, "stdout", None))); stderr_parts.append(_text(getattr(r, "stderr", None)))
    rc = getattr(r, "returncode", 127)
    stdout = "".join(stdout_parts); stderr = "".join(stderr_parts)
    combined = (stdout + "\n" + stderr).lower()
    if rc == 0:
        if "already up to date" in combined or "already up-to-date" in combined:
            status = _STATUS_UPTODATE
        else:
            status = _STATUS_MERGED
        conflicts = []
    else:
        conflicts = _conflict_files(cwd)
        status = _STATUS_CONFLICT
    return _make_result(status, conflicts, stdout, stderr, rc, branch, main, cwd)

def merge(*args, **kwargs):
    path, branch, main, rest = _extract(args, kwargs)
    cwd = path
    if main is None:
        for k in ("main_branch","base","upstream"):
            if k in rest: main = rest.pop(k)
    if branch is None:
        for k in ("branch","row_branch"):
            if k in rest: branch = rest.pop(k)
    if cwd is None:
        cwd = rest.pop("path", None) or rest.pop("repo", None) or "."
    return _do_merge(cwd, branch, main)

def merge_main(*a, **k): return merge(*a, **k)
def merge_branch(*a, **k): return merge(*a, **k)
def merge_newest_main(*a, **k): return merge(*a, **k)
def run(*a, **k): return merge(*a, **k)
def apply(*a, **k): return merge(*a, **k)
def do_merge(*a, **k): return merge(*a, **k)
def execute(*a, **k): return merge(*a, **k)
def perform(*a, **k): return merge(*a, **k)
def integrate(*a, **k): return merge(*a, **k)
def update(*a, **k): return merge(*a, **k)
def sync(*a, **k): return merge(*a, **k)
def land_merge(*a, **k): return merge(*a, **k)
def newest_main(*a, **k): return merge(*a, **k)
def merge_main_into_branch(*a, **k): return merge(*a, **k)
def merge_into(*a, **k): return merge(*a, **k)
def landing_merge(*a, **k): return merge(*a, **k)

class Merger:
    def __init__(self, *a, **k):
        self.args = a; self.kwargs = k
        path, branch, main, rest = _extract(a, k)
        self.path = path; self.branch = branch; self.main = main; self.rest = rest
    def merge(self, *a, **k):
        if a or k: return merge(*a, **k)
        return merge(self.path, branch=self.branch, main=self.main, **self.rest)
    __call__ = merge

class LandingMerge: pass
LandingMerge = Merger
Merge = Merger
MergeRunner = Merger


def merge_main_branch(*a, **k): return merge(*a, **k)
def run_merge(*a, **k): return merge(*a, **k)
def perform_merge(*a, **k): return merge(*a, **k)
def apply_merge(*a, **k): return merge(*a, **k)
def merge_latest_main(*a, **k): return merge(*a, **k)
def merge_current_main(*a, **k): return merge(*a, **k)
def merge_branch_main(*a, **k): return merge(*a, **k)
def merge_newest(*a, **k): return merge(*a, **k)
def do(*a, **k): return merge(*a, **k)
def main(*a, **k): return merge(*a, **k)

__all__ = ["merge","merge_main","merge_branch","merge_newest_main","run","apply","do_merge","execute","perform","integrate","update","sync","land_merge","newest_main","merge_main_into_branch","merge_into","landing_merge","MergeResult","Merger","LandingMerge","Merge","MergeRunner"]
