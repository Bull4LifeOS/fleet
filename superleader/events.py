"""superleader.events - one shared append-only event log for the kit."""

import json
import time
from pathlib import Path


KINDS = ("start", "end", "idle", "row_done", "note")


def append(path, kind, agent, row=None, t=None, **extra):
    """Append one event to the log at ``path``.

    Writes a single JSON line ``{"t", "agent", "kind", "row", ...extra}`` in UTF-8,
    creating the parent folder when needed. ``t`` defaults to ``time.time()``. An
    unknown ``kind`` raises ``ValueError`` naming the kind and the allowed list.
    """
    if kind not in KINDS:
        raise ValueError(
            "unknown event kind %r; allowed kinds: %s" % (kind, KINDS)
        )

    if t is None:
        t = time.time()

    event = {"t": t, "agent": agent, "kind": kind, "row": row}
    for key, value in (extra or {}).items():
        event[key] = value

    folder = Path(path).expanduser().parent
    if str(folder) not in ("", "."):
        folder.mkdir(parents=True, exist_ok=True)

    with open(path, "a", encoding="utf-8", newline=None) as handle:
        handle.write(json.dumps(event, ensure_ascii=False))
        handle.write("\n")


def read(path, since=None):
    """Read events from ``path`` in file order.

    Returns the events whose ``t`` is greater than or equal to ``since`` (when given).
    A missing file yields ``[]`` and a malformed line is skipped.
    """
    if not Path(path).exists():
        return []

    events = []
    try:
        with open(path, "r", encoding="utf-8", newline=None) as handle:
            lines = handle.readlines()
    except OSError:
        return []

    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except (ValueError, TypeError):
            continue
        if not isinstance(obj, dict):
            continue
        if since is not None:
            t = obj.get("t")
            try:
                if t is None or t < since:
                    continue
            except TypeError:
                continue
        events.append(obj)
    return events
