"""superleader.scope_lease - an atomic, expiring path-scope lease at dispatch.

This implements the ``Take first`` mechanism in ``docs/research/sl-q3.md``:
before two builders edit the same paths, one of them leases those paths
atomically and the other waits. It copies Source 1 (StackEvolve: an
expiring atomic ``(area, path-glob)`` claim lease that overlapping live
claims cannot collide on), Source 4 (Kith v0.2.1: a session-fenced
generation token; overlapping locks use per-agent fencing tokens and stale
tokens are rejected; renewal preserves locks the session still owns) and
Source 5 (sea-lite v0.6.0: an overlapping successor waits for the held
ticket or lease expiry instead of failing or sleep-polling).

The store is one JSON file, published with os.replace so a crash mid-write
leaves either the old store or the new one. Path and glob normalisation is
delegated to :func:`superleader.files_disjoint.overlaps` - there is never a
second normalizer. ``expire(now)`` reclaims dead holders; ``check`` then
refuses their generation. Pure standard library, no network.

Its measure is :func:`counters`: ``granted`` (leases granted), ``waits``
(dispatches that waited on an overlapping live lease), ``refused``
(collisions refused at check - a path outside the lease or a stale
generation), and ``expired`` (leases reclaimed from dead holders).
:func:`reset_counters` starts a new measurement window.
"""

from collections import Counter
import json
import os
import tempfile

from . import files_disjoint as _fd

__all__ = [
    "lease", "renew", "release", "expire", "check", "counters", "reset_counters",
]

_COUNTER_NAMES = ("granted", "waits", "refused", "expired")
_COUNTERS = Counter()


def counters():
    """Return an independent, zero-filled snapshot so callers can measure refusals."""
    return {name: _COUNTERS[name] for name in _COUNTER_NAMES}


def reset_counters():
    """Clear the measurement window without changing any existing lease."""
    _COUNTERS.clear()


def _empty():
    """A new empty store: no leases, next fencing token 1."""
    return {"leases": [], "next_generation": 1}


def _load(store):
    """Read the store; a missing file is an empty store (nothing leased yet)."""
    path = os.fspath(store)
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        return _empty()
    if not isinstance(data, dict):
        raise ValueError("scope_lease store %s is not a JSON object" % path)
    data.setdefault("leases", [])
    data.setdefault("next_generation", 1)
    if not isinstance(data["leases"], list):
        raise ValueError("scope_lease store %s has no lease list" % path)
    return data


def _write(store, data):
    """Publish the store atomically: temp file in its own directory, then os.replace."""
    path = os.fspath(store)
    directory = os.path.dirname(os.path.abspath(path))
    if directory and not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(
        prefix=os.path.basename(path) + ".", suffix=".tmp", dir=directory
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, default=str)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def _live(lease, now):
    """True when ``lease`` has not yet expired at ``now``."""
    return lease.get("expires_at", 0) > now


def _paths_overlap(new_paths, held_paths):
    """True when files_disjoint sees a shared normalised path between the two sets."""
    pairs = _fd.overlaps([
        {"id": "request", "files": list(new_paths or [])},
        {"id": "held", "files": list(held_paths or [])},
    ])
    return bool(pairs)


def _find(store_data, row, holder, generation):
    """Return the live lease matching (row, holder, generation), or None."""
    for lease in store_data.get("leases", []):
        if (lease.get("row") == row
                and lease.get("holder") == holder
                and lease.get("generation") == generation):
            return lease
    return None


def lease(store, row, holder, paths, now, ttl_s):
    """Grant a lease on ``paths`` when no live lease overlaps them.

    Returns ``(True, generation)`` on grant, or ``(False, conflicting_lease)``
    when a live lease overlaps the requested paths (the caller waits).
    """
    data = _load(store)
    request = list(paths or [])
    for existing in data.get("leases", []):
        if not _live(existing, now):
            continue
        if _paths_overlap(request, existing.get("paths", [])):
            _COUNTERS["waits"] += 1
            return (False, existing)
    generation = data.get("next_generation", 1)
    record = {
        "row": row,
        "holder": holder,
        "paths": request,
        "generation": generation,
        "granted_at": now,
        "expires_at": now + ttl_s,
    }
    data.setdefault("leases", []).append(record)
    data["next_generation"] = generation + 1
    _write(store, data)
    _COUNTERS["granted"] += 1
    return (True, generation)


def renew(store, row, holder, generation, now, ttl_s):
    """Extend a still-owned, still-live lease. Returns True on success."""
    data = _load(store)
    existing = _find(data, row, holder, generation)
    if existing is None or not _live(existing, now):
        return False
    existing["expires_at"] = now + ttl_s
    existing["granted_at"] = now
    _write(store, data)
    return True


def release(store, row, holder, generation):
    """Release a lease only when holder and generation still match. Returns True on success."""
    data = _load(store)
    before = len(data.get("leases", []))
    data["leases"] = [
        lease for lease in data.get("leases", [])
        if not (
            lease.get("row") == row
            and lease.get("holder") == holder
            and lease.get("generation") == generation
        )
    ]
    if len(data["leases"]) == before:
        return False
    _write(store, data)
    return True


def expire(store, now):
    """Reclaim leases whose holders are dead (expires_at <= now). Returns the count reclaimed."""
    data = _load(store)
    before = len(data.get("leases", []))
    data["leases"] = [lease for lease in data.get("leases", []) if _live(lease, now)]
    reclaimed = before - len(data["leases"])
    if reclaimed:
        _write(store, data)
        _COUNTERS["expired"] += reclaimed
    return reclaimed


def check(store, row, holder, generation, changed_paths):
    """Refuse a path outside the lease or a stale generation before a write or landing."""
    data = _load(store)
    existing = _find(data, row, holder, generation)
    if existing is None:
        _COUNTERS["refused"] += 1
        return False
    for path in changed_paths or []:
        if not _paths_overlap([path], existing.get("paths", [])):
            _COUNTERS["refused"] += 1
            return False
    return True
