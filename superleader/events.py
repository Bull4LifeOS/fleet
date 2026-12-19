"""superleader.events - one shared append-only event log for the kit."""

import json
import math
import os
import time
from pathlib import Path


KINDS = ("start", "end", "idle", "row_done", "note")


def _coerce_path(path):
    """Return ``path`` as an expanded :class:`~pathlib.Path`, or raise clearly.

    Accepts a ``str`` or an ``os.PathLike`` returning a ``str`` (so ``bytes``
    paths are rejected with ``TypeError``, as ``Path`` itself rejects them).
    An empty string or one containing a NUL byte raises ``ValueError`` instead
    of the obscure ``FileNotFoundError``/silent "missing file" those used to
    produce. ``~`` expansion happens here, once, so :func:`append` and
    :func:`read` always interpret the same path the same way (append used to
    expand only when creating the parent folder, then open the literal "~"
    path, while read never expanded at all).
    """
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError(
            "path must be a str or os.PathLike, got %s" % type(path).__name__
        )
    value = os.fspath(path)
    if not isinstance(value, str):
        raise TypeError(
            "path must be a str or os.PathLike returning a str, got %s"
            % type(value).__name__
        )
    if not value:
        raise ValueError("path must not be empty")
    if "\x00" in value:
        raise ValueError("path must not contain a NUL byte")
    return Path(value).expanduser()


def _check_timestamp(value, name):
    """Return ``value`` if it is a usable timestamp, else raise.

    A timestamp must be an ``int`` or ``float`` and finite: booleans are
    rejected even though ``bool`` subclasses ``int`` (``True`` is not an
    epoch), other types raise ``TypeError``, and NaN/infinities raise
    ``ValueError`` because comparisons and JSON output on them are silently
    meaningless. Integers are always finite and are never converted to
    ``float``, so very large ints stay exact instead of overflowing.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            "%s must be an int or float, got %s" % (name, type(value).__name__)
        )
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("%s must be finite, got %r" % (name, value))
    return value


def _usable_timestamp(value):
    """True when a ``t`` read back from a log can be compared with ``since``.

    Same rules as :func:`_check_timestamp` but without raising: a damaged
    log line (missing, boolean, string, NaN/infinite ``t``) is simply
    skipped by the ``since`` filter instead of passing it by accident
    (``NaN < since`` is always ``False``, so NaN used to slip through).
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return not isinstance(value, float) or math.isfinite(value)


def append(path, kind, agent, row=None, t=None, **extra):
    """Append one event to the log at ``path``.

    Writes a single JSON line ``{"t", "agent", "kind", "row", ...extra}`` in UTF-8,
    creating the parent folder when needed. ``t`` defaults to ``time.time()``. An
    unknown ``kind`` raises ``ValueError`` naming the kind and the allowed list.

    ``t`` must be a finite ``int``/``float`` (``TypeError``/``ValueError``
    otherwise). The event is fully serialized and checked as UTF-8 before
    any folder or file is touched, so an unserializable, circular, or
    non-finite value raises without leaving an empty file behind. Genuine
    I/O failures (unwritable folder, full disk) propagate as ``OSError``:
    the caller must know the event was not recorded.
    """
    if not isinstance(kind, str) or kind not in KINDS:
        raise ValueError(
            "unknown event kind %r; allowed kinds: %s" % (kind, KINDS)
        )

    if t is None:
        t = time.time()
    t = _check_timestamp(t, "t")

    target = _coerce_path(path)
    # SURROGATE-PATH (engine 12-19): Linux refuses a path that is not valid UTF-8 (a lone surrogate) at open(), but
    # Windows takes it: the laptop's suite wrote "\ud800.jsonl" into the working folder (the repo root, twice on 12-19)
    # and test_unencodable_path_reads_empty_but_append_raises failed there. Checked here, every platform refuses the
    # same path before any folder or file is touched.
    try:
        str(target).encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("path is not encodable as UTF-8: %s" % (exc,)) from exc

    event = {"t": t, "agent": agent, "kind": kind, "row": row}
    for key, value in extra.items():
        event[key] = value

    # Serialize before touching the filesystem: allow_nan=False keeps
    # NaN/Infinity tokens (invalid JSON) out of the log, and encoding to
    # UTF-8 here catches lone surrogates that json.dumps would pass through.
    line = json.dumps(event, ensure_ascii=False, allow_nan=False)
    try:
        (line + "\n").encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("event is not encodable as UTF-8: %s" % (exc,)) from exc

    folder = target.parent
    if str(folder) not in ("", "."):
        folder.mkdir(parents=True, exist_ok=True)

    with open(target, "a", encoding="utf-8", newline=None) as handle:
        handle.write(line + "\n")


def read(path, since=None):
    """Read events from ``path`` in file order.

    Returns the events whose ``t`` is greater than or equal to ``since`` (when given).
    A missing file yields ``[]`` and a malformed line is skipped.

    ``since`` must be a finite ``int``/``float`` when given (``TypeError`` /
    ``ValueError`` otherwise) rather than silently matching everything or
    nothing. The log is decoded as UTF-8 (a leading BOM is tolerated, as
    Windows editors add one) with undecodable bytes replaced, so one
    damaged line is skipped instead of aborting the whole read. Events
    whose ``t`` cannot be compared with ``since`` are skipped when a
    ``since`` filter is given, and kept verbatim when it is not.
    """
    target = _coerce_path(path)
    if since is not None:
        since = _check_timestamp(since, "since")

    events = []
    try:
        with open(
            target, "r", encoding="utf-8-sig", errors="replace", newline=None
        ) as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except (ValueError, TypeError, RecursionError):
                    continue
                if not isinstance(obj, dict):
                    continue
                if since is not None:
                    t = obj.get("t")
                    if not _usable_timestamp(t) or t < since:
                        continue
                events.append(obj)
    except (OSError, UnicodeError):
        # UnicodeError covers paths that cannot even be encoded for the
        # filesystem (e.g. lone surrogates): unreadable log, hence [].
        return []
    return events
