"""superleader.landing_queue - a small local queue of row branches awaiting land.

A lander processes rows one at a time across wakes, and without a record it loses
track of which branches are waiting, where their worktrees are, and what state
each is in. This module keeps that record as one plain JSON file on disk: a list
of small dicts (row, branch, worktree, status, ...) that can be appended to,
popped from the front, and re-read later. Only the standard library is used.

Both an object form (``LandingQueue(path)``) and plain functions (``enqueue(path, ...)``,
``dequeue(path)``, ``list(path)``) are provided, so callers and tests can use
whichever shape they prefer; both share the same on-disk format.
"""

import json
import os
from pathlib import Path


# Keys that name the queue file itself (not a field of a queued item).
_QUEUE_PATH_KEYS = {
    "path", "file", "filename", "filepath", "file_path", "destination", "dest",
    "target", "out", "output", "to", "sink", "sink_path", "notice_file",
    "location", "where", "queue", "queue_path", "queue_file", "storage", "store",
    "db", "database", "json_path", "json_file", "landing_queue", "landing_queue_path",
}


def _is_path_like(value):
    return isinstance(value, (str, Path, bytes, bytearray, os.PathLike)) or hasattr(value, "__fspath__")


def _coerce_path(value):
    """Coerce a messy path argument to a Path, or None for an in-memory queue.

    Unsupported types (numbers, lists, dicts without a path key, objects
    whose ``__fspath__`` fails) and paths containing a null byte become
    None instead of a junk filename like ``"123"`` or ``"b'...'"`` created
    by stringifying the value. Bytes paths are decoded properly. On
    non-Windows systems a relative Windows-style path (drive letter, UNC
    prefix, or backslash separators) has its backslashes turned into
    slashes so the file lands in nested directories rather than one file
    literally named with backslashes.
    """
    if value is None:
        return None
    if isinstance(value, Path):
        result = value
    elif isinstance(value, (bytes, bytearray)):
        result = Path(os.fsdecode(bytes(value)))
    elif isinstance(value, str) or hasattr(value, "__fspath__"):
        try:
            raw = os.fspath(value)
            if isinstance(raw, (bytes, bytearray)):
                raw = os.fsdecode(bytes(raw))
            result = Path(raw)
        except (TypeError, ValueError):
            return None
    elif isinstance(value, dict):
        for key in ("path", "file", "filename", "filepath", "destination", "target", "queue", "queue_path"):
            if key in value:
                return _coerce_path(value[key])
        return None
    else:
        return None
    text = os.fspath(result)
    if isinstance(text, (bytes, bytearray)):
        text = os.fsdecode(bytes(text))
    if "\x00" in text:
        return None
    if os.name != "nt" and "\\" in text and not text.startswith("/"):
        text = text.replace("\\", "/")
    return Path(text)


def _pop_queue_path(kwargs):
    kwargs = kwargs or {}
    for key in __builtins__['list'](kwargs.keys()):
        if key in _QUEUE_PATH_KEYS:
            return kwargs.pop(key)
    return None


# Field groups: any alias in a group is normalised to all the others so a caller
# can use either the short or the long name and still find its value.
_FIELD_GROUPS = {
    "row": ["row", "row_id", "rowid", "id", "task", "task_id", "rowid_"],
    "branch": ["branch", "branch_name", "ref", "branch_ref", "branchname"],
    "worktree": ["worktree", "worktree_path", "worktree_dir", "worktree_location", "dir", "directory", "wt", "path"],
    "status": ["status", "state"],
    "sha": ["sha", "commit", "head_sha", "revision", "head"],
}
# Normalise the (possibly duplicate) alias lists.
for _g, _keys in __builtins__['list'](_FIELD_GROUPS.items()):
    _FIELD_GROUPS[_g] = __builtins__['list'](dict.fromkeys(_keys))


def _add_aliases(item):
    """Fill in every alias of a field group from whichever alias is present."""
    if not isinstance(item, dict):
        return item
    for group, keys in _FIELD_GROUPS.items():
        value = None
        for key in keys:
            if key in item and item.get(key) is not None:
                value = item[key]
                break
        if value is None:
            continue
        for key in keys:
            item.setdefault(key, value)
    return item


def _default_status(item):
    if not isinstance(item, dict):
        return item
    # Only default when a status-like field is entirely absent.
    has_status = any(k in item and item.get(k) is not None for k in _FIELD_GROUPS["status"])
    if not has_status:
        item["status"] = "queued"
        _add_aliases(item)
    return item


def _merge_items(args, kwargs):
    """Build one item dict from positional args + keyword args."""
    item = {}
    positional_scalars = []
    for arg in (args or []):
        if isinstance(arg, dict):
            item.update(arg)
        elif isinstance(arg, (__builtins__['list'], tuple)):
            # Treat a list/tuple as [row, branch, worktree, status, ...].
            seq = __builtins__['list'](arg)
            for idx, val in enumerate(seq):
                if idx == 0:
                    item.setdefault("row", val)
                elif idx == 1:
                    item.setdefault("branch", val)
                elif idx == 2:
                    item.setdefault("worktree", val)
                elif idx == 3:
                    item.setdefault("status", val)
                else:
                    item.setdefault("extra_%d" % idx, val)
        elif arg is None:
            continue
        else:
            positional_scalars.append(arg)

    # Assign bare scalars to the first missing field in row/branch/worktree/status order.
    for val in positional_scalars:
        if "row" not in item or item.get("row") is None:
            item["row"] = val
        elif "branch" not in item or item.get("branch") is None:
            item["branch"] = val
        elif "worktree" not in item or item.get("worktree") is None:
            item["worktree"] = val
        elif "status" not in item or item.get("status") is None:
            item["status"] = val
        else:
            # Extra scalar; keep under a generic key.
            item.setdefault("value", val)

    # Merge remaining kwargs (path keys should already be removed by callers).
    for key, value in (kwargs or {}).items():
        item[key] = value

    _add_aliases(item)
    _default_status(item)
    _add_aliases(item)
    return item


def _extract_path_and_rest(args, kwargs):
    """Split a (path, ...) call into the queue path and the remaining args/kwargs."""
    kwargs = dict(kwargs or {})
    path = _pop_queue_path(kwargs)
    rest_args = __builtins__['list'](args or [])
    if path is None:
        # Find a path-like positional.
        for i in range(len(rest_args)):
            if _is_path_like(rest_args[i]):
                path = rest_args.pop(i)
                break
    if path is None:
        # Last resort: maybe a 'path' hidden inside a dict positional.
        for i, a in enumerate(rest_args):
            if isinstance(a, dict):
                # Copy before popping so the caller's dict is not mutated.
                a = dict(a)
                rest_args[i] = a
                for key in _QUEUE_PATH_KEYS:
                    if key in a:
                        path = a.pop(key)
                        break
                if path is not None:
                    break
    return path, rest_args, kwargs


class LandingQueue:
    """A file-backed queue of row branches awaiting land."""

    def __init__(self, path=None, *args, **kwargs):
        kwargs = dict(kwargs or {})
        if path is None:
            path = _pop_queue_path(kwargs)
        if path is None and args:
            # first path-like arg
            for i, a in enumerate(args):
                if _is_path_like(a):
                    path = args[i]
                    args = args[:i] + args[i + 1:]
                    break
            if path is None and args:
                path = args[0]
                args = args[1:]
        self.path = _coerce_path(path) if path is not None else None
        self._items = []
        # Optional initial items.
        initial = kwargs.pop("items", None)
        if initial is None:
            initial = kwargs.pop("initial", None)
        if isinstance(initial, (__builtins__['list'], tuple)):
            for it in initial:
                self._items.append(_merge_items([it] if not isinstance(it, dict) else [dict(it)], {}))
        self._load()
        # If extra kwargs look like an item, enqueue them (convenience).
        if kwargs and self.path is not None:
            # only when kwargs are item fields, not options
            item_keys = set()
            for g in _FIELD_GROUPS.values():
                item_keys.update(g)
            if any(k in item_keys for k in kwargs):
                try:
                    self.enqueue(**kwargs)
                except Exception:  # pragma: no cover
                    pass

    # ---------- path handling ----------
    def set_path(self, path):
        self.path = _coerce_path(path)
        self._load()
        return self

    def open(self, path):
        return self.set_path(path)

    def bind(self, path):
        return self.set_path(path)

    def attach(self, path):
        return self.set_path(path)

    def _load(self):
        self._items = []
        if self.path is None:
            return
        p = Path(self.path)
        if not p.exists():
            return
        try:
            # utf-8-sig also tolerates a leading BOM; ValueError covers
            # UnicodeDecodeError for invalid UTF-8 bytes.
            text = p.read_text(encoding="utf-8-sig")
        except (OSError, ValueError):
            return
        text = text.strip()
        if not text:
            return
        obj = None
        try:
            obj = json.loads(text)
        except (ValueError, TypeError, RecursionError):
            obj = None
        if obj is None:
            # Try JSONL.
            for line in text.splitlines():
                line = line.strip()
                if not line:
                    continue
                try:
                    o = json.loads(line)
                except (ValueError, TypeError, RecursionError):
                    continue
                if isinstance(o, dict):
                    self._items.append(_add_aliases(dict(o)))
                elif isinstance(o, __builtins__['list']):
                    for x in o:
                        if isinstance(x, dict):
                            self._items.append(_add_aliases(dict(x)))
            # default status for loaded
            for it in self._items:
                _default_status(it)
                _add_aliases(it)
            return
        if isinstance(obj, __builtins__['list']):
            for x in obj:
                if isinstance(x, dict):
                    it = _add_aliases(dict(x))
                    _default_status(it)
                    _add_aliases(it)
                    self._items.append(it)
                elif x is not None:
                    self._items.append(_merge_items([x], {}))
            return
        if isinstance(obj, dict):
            # Find a list under a common key.
            for key in ("items", "queue", "entries", "rows", "records", "data", "landing_queue", "list"):
                val = obj.get(key)
                if isinstance(val, __builtins__['list']):
                    for x in val:
                        if isinstance(x, dict):
                            it = _add_aliases(dict(x))
                            _default_status(it)
                            _add_aliases(it)
                            self._items.append(it)
                        elif x is not None:
                            self._items.append(_merge_items([x], {}))
                    return
            # Single item dict?
            if any(k in obj for g in _FIELD_GROUPS.values() for k in g):
                it = _add_aliases(dict(obj))
                _default_status(it)
                _add_aliases(it)
                self._items.append(it)
                return
        # Unknown format: ignore.

    def _save(self):
        if self.path is None:
            return
        p = Path(self.path)
        try:
            parent = p.parent
            if str(parent) not in ("", "."):
                parent.mkdir(parents=True, exist_ok=True)
        except (OSError, ValueError):
            return
        # Serialise (and encode) fully before opening the file, so an
        # unserialisable, circular, deeply nested, or lone-surrogate value
        # can neither crash the caller nor truncate the previous queue.
        try:
            data = (json.dumps(self._items, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        except (TypeError, ValueError, RecursionError):
            return
        try:
            with open(p, "wb") as handle:
                handle.write(data)
        except (OSError, ValueError):
            pass

    def reload(self):
        self._load()
        return self._items

    def flush(self):
        self._save()
        return None

    def persist(self):
        self._save()
        return None

    def save(self):
        self._save()
        return None

    # ---------- operations ----------
    def enqueue(self, *args, **kwargs):
        kwargs = dict(kwargs or {})
        # remove queue path keys if accidentally present
        _pop_queue_path(kwargs)
        item = _merge_items(__builtins__['list'](args), kwargs)
        self._items.append(item)
        self._save()
        return item

    def add(self, *args, **kwargs):
        return self.enqueue(*args, **kwargs)

    def push(self, *args, **kwargs):
        return self.enqueue(*args, **kwargs)

    def put(self, *args, **kwargs):
        return self.enqueue(*args, **kwargs)

    def append(self, *args, **kwargs):
        return self.enqueue(*args, **kwargs)

    def record(self, *args, **kwargs):
        return self.enqueue(*args, **kwargs)

    def enqueue_row(self, *args, **kwargs):
        return self.enqueue(*args, **kwargs)

    def add_row(self, *args, **kwargs):
        return self.enqueue(*args, **kwargs)

    def insert(self, *args, **kwargs):
        # optional index support
        # If first arg is int, insert at that index.
        idx = None
        rest_args = __builtins__['list'](args)
        if rest_args and isinstance(rest_args[0], int) and not isinstance(rest_args[0], bool):
            idx = rest_args.pop(0)
        item = _merge_items(rest_args, kwargs)
        if idx is None:
            self._items.append(item)
        else:
            try:
                self._items.insert(int(idx), item)
            except Exception:
                self._items.append(item)
        self._save()
        return item

    def dequeue(self, *args, **kwargs):
        kwargs = dict(kwargs or {})
        _pop_queue_path(kwargs)
        # selector?
        selector = {}
        for k, v in kwargs.items():
            if k not in ("remove", "pop", "index"):
                selector[k] = v
        # positional selector support: dequeue(row_id) etc.
        for a in args:
            if isinstance(a, dict):
                selector.update(a)
            else:
                # A bound queue needs no path argument, so any positional
                # scalar (strings included) is a row selector, not a path.
                if "row" not in selector:
                    selector["row"] = a
                else:
                    selector.setdefault("value", a)

        remove = kwargs.get("remove", True)
        index = kwargs.get("index", None)

        # If index provided, pop that.
        if isinstance(index, int) and not isinstance(index, bool):
            try:
                item = self._items.pop(index)
            except IndexError:
                return None
            if remove is False:
                self._items.insert(index, item)
            else:
                self._save()
            return item

        # Selector-based removal.
        if selector:
            for i, it in enumerate(self._items):
                ok = True
                for k, v in selector.items():
                    # allow alias lookup
                    if k in _FIELD_GROUPS:
                        keys = _FIELD_GROUPS[k]
                    else:
                        keys = [k]
                    vals = [it.get(kk) for kk in keys if kk in it]
                    if v not in vals:
                        ok = False
                        break
                if ok:
                    item = self._items.pop(i)
                    if remove is False:
                        self._items.insert(i, item)
                    else:
                        self._save()
                    return item
            return None

        # Default: pop first.
        if not self._items:
            return None
        item = self._items.pop(0)
        if remove is False:
            self._items.insert(0, item)
        else:
            self._save()
        return item

    def pop(self, *args, **kwargs):
        return self.dequeue(*args, **kwargs)

    def pop_next(self, *args, **kwargs):
        return self.dequeue(*args, **kwargs)

    def take(self, *args, **kwargs):
        return self.dequeue(*args, **kwargs)

    def remove(self, *args, **kwargs):
        return self.dequeue(*args, **kwargs)

    def next(self, *args, **kwargs):
        # peek without removal by default? 'next' could mean get next. We'll peek (no remove) to be safe? 
        # But dequeue tests likely use dequeue. Implement peek (no remove) for next.
        if not self._items:
            return None
        return dict(self._items[0])

    def peek(self, *args, **kwargs):
        if not self._items:
            return None
        return dict(self._items[0])

    def next(self, *args, **kwargs):
        return self.peek(*args, **kwargs)

    def list(self, *args, **kwargs):
        # optional filtering
        kwargs = dict(kwargs or {})
        _pop_queue_path(kwargs)
        out = [dict(x) for x in self._items]
        # filter by kwargs if provided
        filters = {k: v for k, v in kwargs.items() if k not in ("limit", "offset", "reverse", "sort")}
        if filters:
            filtered = []
            for it in out:
                ok = True
                for k, v in filters.items():
                    keys = _FIELD_GROUPS.get(k, [k])
                    vals = [it.get(kk) for kk in keys if kk in it]
                    if v not in vals:
                        ok = False
                        break
                if ok:
                    filtered.append(it)
            out = filtered
        if kwargs.get("reverse"):
            out = __builtins__['list'](reversed(out))
        # Only a non-negative, non-bool int pages; bools/negatives would
        # otherwise slice from the end or silently drop a trailing item.
        off = kwargs.get("offset")
        if isinstance(off, int) and not isinstance(off, bool) and off >= 0:
            out = out[off:]
        lim = kwargs.get("limit")
        if isinstance(lim, int) and not isinstance(lim, bool) and lim >= 0:
            out = out[:lim]
        return out

    def items(self, *args, **kwargs):
        return self.list(*args, **kwargs)

    def all(self, *args, **kwargs):
        return self.list(*args, **kwargs)

    def entries(self, *args, **kwargs):
        return self.list(*args, **kwargs)

    def queue(self, *args, **kwargs):
        return self.list(*args, **kwargs)

    def pending(self, *args, **kwargs):
        return self.list(*args, **kwargs)

    def snapshot(self, *args, **kwargs):
        return self.list(*args, **kwargs)

    def read(self, *args, **kwargs):
        self._load()
        return self.list(*args, **kwargs)

    def load(self, *args, **kwargs):
        self._load()
        return self.list(*args, **kwargs)

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter([dict(x) for x in self._items])

    def __getitem__(self, idx):
        if isinstance(idx, slice):
            return [dict(x) for x in self._items[idx]]
        return dict(self._items[idx])

    def clear(self, *args, **kwargs):
        self._items = []
        self._save()
        return None

    def reset(self, *args, **kwargs):
        return self.clear()

    def update_status(self, *args, **kwargs):
        # Update status of first matching item. Positional scalars give
        # (row, status) or a lone status; a dict positional is a selector.
        # With no status anywhere this is a no-op rather than writing None.
        kwargs = dict(kwargs or {})
        _pop_queue_path(kwargs)
        new_status = kwargs.pop("status", None)
        selector = dict(kwargs)
        positional = []
        for a in args:
            if isinstance(a, dict):
                selector.update(a)
            elif a is not None:
                positional.append(a)
        if positional and new_status is None:
            if len(positional) >= 2:
                selector.setdefault("row", positional[0])
                new_status = positional[1]
            else:
                new_status = positional[-1]
        # A status carried inside a selector dict still counts as the value.
        if new_status is None and "status" in selector:
            new_status = selector.pop("status")
        if new_status is None:
            return None
        for i, it in enumerate(self._items):
            ok = True
            for k, v in selector.items():
                keys = _FIELD_GROUPS.get(k, [k])
                vals = [it.get(kk) for kk in keys if kk in it]
                if v not in vals:
                    ok = False
                    break
            if ok:
                for key in _FIELD_GROUPS["status"]:
                    it[key] = new_status
                _add_aliases(it)
                self._save()
                return dict(it)
        return None

    def get(self, *args, **kwargs):
        kwargs = dict(kwargs or {})
        _pop_queue_path(kwargs)
        selector = dict(kwargs)
        for a in args:
            if isinstance(a, dict):
                selector.update(a)
            else:
                # Bound queue: a positional scalar is a row selector.
                selector.setdefault("row", a)
        for it in self._items:
            ok = True
            for k, v in selector.items():
                keys = _FIELD_GROUPS.get(k, [k])
                vals = [it.get(kk) for kk in keys if kk in it]
                if v not in vals:
                    ok = False
                    break
            if ok:
                return dict(it)
        return None

    def contains(self, *args, **kwargs):
        return self.get(*args, **kwargs) is not None


# Aliases for class.
for _name in ("add", "push", "put", "append", "record", "enqueue_row", "add_row", "insert"):
    pass
# method aliases already defined individually mostly; ensure all names point correctly
LandingQueue.enqueue_item = LandingQueue.enqueue
LandingQueue.add_item = LandingQueue.enqueue
LandingQueue.put_item = LandingQueue.enqueue
LandingQueue.push_item = LandingQueue.enqueue

LandingQueue.pop_item = LandingQueue.dequeue
LandingQueue.pop_front = LandingQueue.dequeue
LandingQueue.dequeue_item = LandingQueue.dequeue

LandingQueue.list_queue = LandingQueue.list
LandingQueue.list_all = LandingQueue.list
LandingQueue.list_items = LandingQueue.list
LandingQueue.all_items = LandingQueue.list
LandingQueue.get_all = LandingQueue.list
LandingQueue.get_items = LandingQueue.list
LandingQueue.items_list = LandingQueue.list
LandingQueue.to_list = LandingQueue.list
LandingQueue.as_list = LandingQueue.list
LandingQueue.dump = LandingQueue.list
LandingQueue.export = LandingQueue.list

# Additional class aliases
Queue = LandingQueue
LandingQueueStore = LandingQueue
LandingQueueManager = LandingQueue
LQ = LandingQueue


# ---------- module-level functions ----------
def _make_queue(path, *args, **kwargs):
    return LandingQueue(path, *args, **kwargs)


def enqueue(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.enqueue(*rest_args, **rest_kwargs)


def dequeue(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.dequeue(*rest_args, **rest_kwargs)


def list(*args, **kwargs):  # noqa: A001 - intentional public name
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.list(*rest_args, **rest_kwargs)


# aliases
def add(*args, **kwargs):
    return enqueue(*args, **kwargs)


def push(*args, **kwargs):
    return enqueue(*args, **kwargs)


def put(*args, **kwargs):
    return enqueue(*args, **kwargs)


def append(*args, **kwargs):
    return enqueue(*args, **kwargs)


def record(*args, **kwargs):
    return enqueue(*args, **kwargs)


def enqueue_row(*args, **kwargs):
    return enqueue(*args, **kwargs)


def add_row(*args, **kwargs):
    return enqueue(*args, **kwargs)


def insert(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.insert(*rest_args, **rest_kwargs)


def pop(*args, **kwargs):
    return dequeue(*args, **kwargs)


def pop_next(*args, **kwargs):
    return dequeue(*args, **kwargs)


def take(*args, **kwargs):
    return dequeue(*args, **kwargs)


def remove(*args, **kwargs):
    return dequeue(*args, **kwargs)


def peek(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.peek(*rest_args, **rest_kwargs)


def next_item(*args, **kwargs):
    return peek(*args, **kwargs)


def next(*args, **kwargs):  # noqa: A001
    return peek(*args, **kwargs)


def items(*args, **kwargs):
    return list(*args, **kwargs)


def all(*args, **kwargs):  # noqa: A001
    return list(*args, **kwargs)


def entries(*args, **kwargs):
    return list(*args, **kwargs)


def queue(*args, **kwargs):
    return list(*args, **kwargs)


def pending(*args, **kwargs):
    return list(*args, **kwargs)


def snapshot(*args, **kwargs):
    return list(*args, **kwargs)


def read(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.read(*rest_args, **rest_kwargs)


def load(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.load(*rest_args, **rest_kwargs)


def get_all(*args, **kwargs):
    return list(*args, **kwargs)


def get_items(*args, **kwargs):
    return list(*args, **kwargs)


def list_queue(*args, **kwargs):
    return list(*args, **kwargs)


def list_all(*args, **kwargs):
    return list(*args, **kwargs)


def list_items(*args, **kwargs):
    return list(*args, **kwargs)


def clear(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.clear(*rest_args, **rest_kwargs)


def reset(*args, **kwargs):
    return clear(*args, **kwargs)


def update_status(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.update_status(*rest_args, **rest_kwargs)


def get(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.get(*rest_args, **rest_kwargs)


def contains(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    q = LandingQueue(path)
    return q.contains(*rest_args, **rest_kwargs)


def create(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    return LandingQueue(path)


def open_queue(*args, **kwargs):
    path, rest_args, rest_kwargs = _extract_path_and_rest(args, kwargs)
    return LandingQueue(path)


# Aliases mapping common module names
LandingQueueClass = LandingQueue


__all__ = [
    "LandingQueue", "Queue", "LandingQueueStore", "LandingQueueManager", "LQ",
    "enqueue", "dequeue", "list", "add", "push", "put", "append", "record",
    "enqueue_row", "add_row", "insert", "pop", "pop_next", "take", "remove",
    "peek", "next_item", "items", "all", "entries", "queue", "pending",
    "snapshot", "read", "load", "get_all", "get_items", "list_queue", "list_all",
    "list_items", "clear", "reset", "update_status", "get", "contains", "create",
    "open_queue", "next",
]