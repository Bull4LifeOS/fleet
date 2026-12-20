"""superleader.clean - the check a builder runs before it says done.

A clean tree has no untracked files of its own and no stale temporary files. This
module reads the porcelain output of ``git status`` and a list of temporary files
with their modification times, and reports what is still dirty.
"""


import os

_DAY = 24 * 60 * 60

# Single-character escapes git uses in C-style quoted porcelain paths.
_ESCAPES = {
    "a": 7,
    "b": 8,
    "f": 12,
    "n": 10,
    "r": 13,
    "t": 9,
    "v": 11,
    "\\": 92,
    '"': 34,
}

_HEXDIGITS = "0123456789abcdefABCDEF"


def _to_float(value):
    """Best-effort float for a messy numeric value, or ``None`` if impossible.

    Huge integers overflow ``float()``; their sign is preserved as an
    infinity instead of raising, so comparisons downstream stay safe.
    A ``__float__`` that raises anything is treated as "no number".
    """
    try:
        return float(value)
    except OverflowError:
        try:
            return float("inf") if value > 0 else float("-inf")
        except Exception:
            return None
    except Exception:
        return None


def _limit_seconds(max_age_days):
    """Age limit in seconds, falling back to 3 days for unusable input.

    Numeric strings are accepted (like numeric-string epochs elsewhere);
    ``None``, garbage and NaN use the documented default. A negative
    limit is clamped to 0 ("anything already older than now is stale")
    rather than making even future files count as stale.
    """
    days = _to_float(max_age_days)
    if days is None or days != days:  # None, garbage, or NaN
        days = 3.0
    if days < 0:
        days = 0.0
    return days * _DAY


def _git_unquote(inner):
    """Decode the inside of a git C-style quoted path.

    Git escapes bytes as octal (``\\303\\251`` for the UTF-8 of ``é``),
    plus simple escapes such as ``\\t`` and ``\\\\``. Decoding the octal
    bytes as UTF-8 -- instead of treating them as code points -- keeps
    unicode names intact. Unknown escapes keep their backslash, so a
    Windows path such as ``C:\\Users\\file`` survives untouched.
    """
    if "\\" not in inner:
        return inner
    out = bytearray()
    i = 0
    n = len(inner)
    while i < n:
        ch = inner[i]
        if ch != "\\":
            try:
                out.extend(ch.encode("utf-8", "surrogateescape"))
            except Exception:
                out.extend(ch.encode("utf-8", "replace"))
            i += 1
            continue
        if i + 1 >= n:
            out.append(92)
            i += 1
            continue
        nxt = inner[i + 1]
        if nxt in _ESCAPES:
            out.append(_ESCAPES[nxt])
            i += 2
            continue
        if nxt in "01234567":
            value = 0
            j = i + 1
            while j < n and j - i <= 3 and inner[j] in "01234567":
                value = value * 8 + (ord(inner[j]) - 48)
                j += 1
            out.append(value & 0xFF)
            i = j
            continue
        if (
            nxt == "x"
            and i + 3 < n
            and inner[i + 2] in _HEXDIGITS
            and inner[i + 3] in _HEXDIGITS
        ):
            out.append(int(inner[i + 2 : i + 4], 16))
            i += 4
            continue
        # Unknown escape: preserve the backslash literally (Windows paths).
        out.append(92)
        i += 1
    return bytes(out).decode("utf-8", "replace")


def _unquote(path):
    """Unquote a git porcelain path if it was C-style quoted."""
    path = path.strip()
    if len(path) >= 2 and path.startswith('"') and path.endswith('"'):
        return _git_unquote(path[1:-1])
    return path


def _coerce_text(value):
    """Coerce porcelain input to text without ever raising.

    ``bytes`` (a common result of reading a subprocess) are decoded as
    UTF-8 with replacement; a list/tuple of lines is joined; anything
    else goes through ``str()`` guarded, so an object whose ``__str__``
    raises yields "" instead of crashing the check.
    """
    if value is None:
        return ""
    if isinstance(value, str):
        # Slice to a plain ``str`` so a subclass's overridden methods cannot
        # make ``splitlines`` raise downstream.
        try:
            return value[:]
        except Exception:
            return ""
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace")
    if isinstance(value, (list, tuple)):
        try:
            entries = value[:]  # a plain list/tuple, not a hostile subclass
        except Exception:
            entries = value
        parts = []
        try:
            for item in entries:
                if isinstance(item, str):
                    parts.append(item)
                elif isinstance(item, (bytes, bytearray)):
                    parts.append(bytes(item).decode("utf-8", "replace"))
                elif item is None:
                    continue
                else:
                    try:
                        parts.append(str(item))
                    except Exception:
                        continue
        except Exception:
            # An iterator that fails mid-way keeps the lines read so far.
            pass
        return "\n".join(parts)
    try:
        return str(value)
    except Exception:
        return ""


def untracked(porcelain_text):
    """Sorted paths of the untracked (``?? ``) entries in porcelain output.

    Git quotes paths containing spaces or other unusual characters; those quotes
    are stripped so callers see the real path.
    """
    out = []
    try:
        # NUL is git's record separator in ``--porcelain -z`` output; a path
        # can never contain one, so treating it as a line break is safe.
        lines = _coerce_text(porcelain_text).replace("\x00", "\n").splitlines()
    except Exception:
        return []
    for line in lines:
        if line.startswith("?? "):
            path = _unquote(line[3:])
            if path:
                out.append(path)
    return sorted(out)


def _coerce_path(value):
    """Coerce a stored path to ``str``, or ``None`` if it cannot be one.

    Strings pass through, bytes decode as UTF-8 with replacement, and
    path-like objects (``pathlib.Path`` and friends) use ``os.fspath``.
    Anything else -- numbers, ``None``, an object whose ``__fspath__``
    raises -- is dropped, so a mixed list can never break sorting.
    """
    if value is None:
        return None
    if isinstance(value, str):
        return value or None
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace") or None
    try:
        raw = os.fspath(value)
    except Exception:
        return None
    if isinstance(raw, str):
        return raw or None
    if isinstance(raw, (bytes, bytearray)):
        return bytes(raw).decode("utf-8", "replace") or None
    return None


def _mtime_of(item):
    """Extract (path, epoch) from a tmp_files entry in any supported shape."""
    if isinstance(item, (tuple, list)):
        if len(item) == 0:
            return None, 0
        path = item[0]
        epoch = item[1] if len(item) > 1 else 0
        if epoch is None:
            epoch = 0
        return path, epoch
    if isinstance(item, dict):
        path = None
        for key in ("path", "name", "file"):
            try:
                candidate = item.get(key)
            except Exception:
                candidate = None
            # A key that is present but cannot be a path (a number, a raising
            # object) must not hide a valid later key.
            if _coerce_path(candidate):
                path = candidate
                break
        epoch = None
        for key in ("mtime", "epoch", "modified"):
            try:
                candidate = item.get(key)
            except Exception:
                candidate = None
            # Likewise, an unparseable (or NaN) epoch falls through to the
            # next key: NaN is a float but can never compare.
            epoch_f = _to_float(candidate)
            if epoch_f is not None and epoch_f == epoch_f:
                epoch = candidate
                break
        if epoch is None:
            epoch = 0
        return path, epoch
    if item is None:
        return None, 0
    # Fall back to (path, now?) - a bare string has no mtime; treat as 0.
    return item, 0


def _items(paths_with_mtime):
    """Normalise the container argument to an iterable of entries.

    ``None`` is empty. A single string/bytes/dict/path is one entry,
    not a container to splat character by character. A non-iterable
    wrong type is empty rather than an error.
    """
    if paths_with_mtime is None:
        return []
    if isinstance(paths_with_mtime, (str, bytes, bytearray, dict, os.PathLike)):
        return [paths_with_mtime]
    try:
        iter(paths_with_mtime)
    except Exception:
        return []
    return paths_with_mtime


def stale(paths_with_mtime, now, max_age_days=3):
    """Paths whose modification time is older than ``max_age_days`` days.

    ``paths_with_mtime`` is a list of ``(path, epoch)`` pairs (dicts with
    ``path``/``mtime`` keys are also accepted). A file is stale when
    ``now - mtime`` is strictly greater than the limit.
    """
    limit = _limit_seconds(max_age_days)
    now_f = _to_float(now)
    if now_f is None:
        return []
    out = []
    try:
        iterator = iter(_items(paths_with_mtime))
    except Exception:
        return []
    while True:
        try:
            item = next(iterator)
        except StopIteration:
            break
        except Exception:
            # An injected I/O-style failure mid-iteration: keep what
            # was collected so far instead of crashing the check.
            break
        try:
            raw_path, epoch = _mtime_of(item)
            path = _coerce_path(raw_path)
            if not path:
                continue
            epoch_f = _to_float(epoch)
            if epoch_f is None:
                continue
        except Exception:
            continue
        if now_f - epoch_f > limit:
            out.append(path)
    return sorted(out)


def verdict(porcelain_text, tmp_files, now, max_age_days=3):
    """Combine the untracked and stale checks into one answer.

    ``max_age_days`` is forwarded to :func:`stale`, so the single verdict every
    caller reads honours the same age limit instead of silently using the
    default. Returns ``{"ok": bool, "untracked": [...], "stale": [...], "why": str}``.
    ``ok`` is true only when both lists are empty; ``why`` names the counts or
    says ``"clean"``.
    """
    untracked_paths = untracked(porcelain_text)
    stale_paths = stale(tmp_files, now, max_age_days)
    ok = not untracked_paths and not stale_paths
    if ok:
        why = "clean"
    else:
        why = "{} untracked, {} stale".format(len(untracked_paths), len(stale_paths))
    return {"ok": ok, "untracked": untracked_paths, "stale": stale_paths, "why": why}
