"""Admit current non-git state, or quarantine it before it can steer work.

This implements the read-time envelope from ``docs/research/sl-q9.md``'s
"Take first": a hold, cooldown, pin, or cache entry carries an owner, fencing
generation, observation/expiry times, dependency versions, and a precondition.
It copies the executable-recheck mechanism of "Selective skill maintenance"
(https://arxiv.org/abs/2611.22525), the fail-closed evidence/version gate of
GATE-DT (https://arxiv.org/html/2611.38067v1), the dependent invalidation of
Material-support provenance (https://arxiv.org/abs/2611.35443) behind
:func:`supersede`, the commit-time dependency revalidation of REVISE v2
(https://arxiv.org/html/2609.00643v2) behind :func:`recheck`, and the
archive-late-writes-as-history isolation of VENOM (https://arxiv.org/html/2612.18131v1)
behind :func:`late_write`. Validation is selective: only this entry is refused;
no unrelated state is flushed.

``versions`` supplies current evidence as ``{"owner": name, "generation":
integer, "deps": {name: version}}``. The injected ``check`` executes the
entry's precondition token and returns whether it holds. Keeping execution
outside this module makes admission deterministic, stdlib-only, and testable
without I/O. All malformed or unavailable evidence fails closed.

The measure is :func:`counters`: admissions plus quarantines by reason
(``missing``, ``expired``, ``superseded``, and ``unverifiable``). A safe caller
can therefore show that stale-state quarantines rise without counting them as
legitimate route admissions. :func:`reset_counters` starts a measurement window.
"""

from collections import Counter
import math


_REQUIRED = ("owner", "generation", "observed_at", "expires_at", "deps", "precondition")
_COUNTER_NAMES = ("admitted", "missing", "expired", "superseded", "unverifiable", "rechecks", "late_writes_archived")
_COUNTERS = Counter()


def counters():
    """Return an independent counter snapshot, including zero-valued reasons.

    Callers get stable keys for telemetry while being unable to mutate the
    module's measurement window through the returned dictionary.
    """
    return {name: _COUNTERS[name] for name in _COUNTER_NAMES}


def reset_counters():
    """Reset admission measurements when a caller starts a new reporting window."""
    _COUNTERS.clear()


def _refuse(reason):
    """Record and return one quarantine verdict; only admitted entries bypass this."""
    _COUNTERS[reason] += 1
    return False, reason


def _time(value):
    """Return a finite numeric timestamp, or None for unknown/unreadable time evidence."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    try:
        value = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return value if math.isfinite(value) else None


def admit(entry, now, versions, check):
    """Return ``(True, "admitted")`` only for current, verified ``entry`` evidence.

    ``now`` is a numeric timestamp on the same clock as the envelope. Expiry is
    closed (``now >= expires_at`` refuses), a generation older than current is
    superseded, and a future generation is unverifiable. Dependency mismatches
    are superseded; absent current values, bad types, false preconditions, and
    checker failures are unverifiable. Every refusal increments exactly one
    reason counter and no precondition runs after an earlier refusal.
    """
    try:
        if entry is None:
            return _refuse("missing")
        if not isinstance(entry, dict):
            return _refuse("unverifiable")
        if any(field not in entry for field in _REQUIRED):
            return _refuse("missing")

        owner = entry["owner"]
        generation = entry["generation"]
        deps = entry["deps"]
        if not isinstance(owner, str) or not owner.strip():
            return _refuse("unverifiable")
        if type(generation) is not int or generation < 0:
            return _refuse("unverifiable")
        if not isinstance(deps, dict) or entry["precondition"] is None:
            return _refuse("unverifiable")

        observed_at = _time(entry["observed_at"])
        expires_at = _time(entry["expires_at"])
        moment = _time(now)
        if observed_at is None or expires_at is None or moment is None:
            return _refuse("unverifiable")
        if observed_at > moment or expires_at < observed_at:
            return _refuse("unverifiable")
        if moment >= expires_at:
            return _refuse("expired")

        if not isinstance(versions, dict):
            return _refuse("unverifiable")
        if "owner" not in versions or "generation" not in versions:
            return _refuse("unverifiable")
        current_owner = versions["owner"]
        current_generation = versions["generation"]
        if not isinstance(current_owner, str) or not current_owner.strip():
            return _refuse("unverifiable")
        if type(current_generation) is not int or current_generation < 0:
            return _refuse("unverifiable")
        if current_owner != owner or generation < current_generation:
            return _refuse("superseded")
        if generation > current_generation:
            return _refuse("unverifiable")

        current_deps = versions.get("deps", {})
        if not isinstance(current_deps, dict):
            return _refuse("unverifiable")
        for name, version in deps.items():
            if name not in current_deps:
                return _refuse("unverifiable")
            if current_deps[name] != version:
                return _refuse("superseded")

        if not callable(check):
            return _refuse("unverifiable")
        if not check(entry["precondition"]):
            return _refuse("unverifiable")
    except Exception:
        # Lazy mappings and user-supplied checks are evidence reads: any failure
        # makes the entry unverifiable, never a routing exception or an admission.
        return _refuse("unverifiable")

    _COUNTERS["admitted"] += 1
    return True, "admitted"


def _entry_id(entry):
    """Best-effort stable identifier for an entry used by depends_on links."""
    if not isinstance(entry, dict):
        return id(entry)
    for key in ("id", "name", "key", "ref"):
        if key in entry and entry[key] is not None:
            return entry[key]
    return id(entry)


def _depends_on(entry):
    """Return the raw depends_on links declared by an entry, as a list."""
    if not isinstance(entry, dict):
        return []
    value = entry.get("depends_on", [])
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def _older(left, right):
    """Return whether ``left`` is strictly older than ``right``."""
    if left == right:
        return False
    try:
        return left < right
    except Exception:
        return left != right


def _resolve_link(link, entries):
    """Resolve one depends_on link to an entry object in ``entries``."""
    if isinstance(link, int) and not isinstance(link, bool):
        if 0 <= link < len(entries):
            return entries[link]
        return None
    if isinstance(link, str):
        for entry in entries:
            if _entry_id(entry) == link:
                return entry
        return None
    if isinstance(link, dict):
        for entry in entries:
            if entry is link:
                return entry
        link_id = _entry_id(link)
        for entry in entries:
            if _entry_id(entry) == link_id:
                return entry
        return None
    for entry in entries:
        if entry is link:
            return entry
    return None


def supersede(entries, changed, now):
    """Selectively invalidate entries touched by a dependency version change.

    ``changed`` is a ``{dep: version}`` map of dependencies that moved. Every
    entry whose recorded dependency version is older than the changed version is
    stale, together with every entry that transitively depends on a stale entry
    through ``depends_on`` links. Entries that no changed dependency touches
    remain admitted. Stale entries are counted under the ``superseded`` reason.
    ``now`` is accepted for call-site uniformity; admission-by-time is not part
    of this selective invalidation.
    """
    if isinstance(entries, dict):
        materialized = []
        for key, value in entries.items():
            if isinstance(value, dict):
                item = dict(value)
            else:
                item = {"value": value}
            if "id" not in item and "name" not in item and "key" not in item and "ref" not in item:
                item["id"] = key
            materialized.append(item)
        entries = materialized
    else:
        entries = list(entries) if entries is not None else []

    changed = changed if isinstance(changed, dict) else {}

    # Directly stale: an entry recording an older version of a changed dep.
    directly_stale = set()
    for entry in entries:
        deps = entry.get("deps", {}) if isinstance(entry, dict) else {}
        if not isinstance(deps, dict):
            deps = {}
        for dep, new_version in changed.items():
            if dep in deps and _older(deps[dep], new_version):
                directly_stale.add(id(entry))
                break

    # Build dependent (descendant) edges from depends_on links.
    dependents = {id(entry): [] for entry in entries}
    for entry in entries:
        for link in _depends_on(entry):
            parent = _resolve_link(link, entries)
            if parent is not None and parent is not entry:
                dependents.setdefault(id(parent), []).append(entry)

    # Transitive closure over dependents.
    stale_ids = set(directly_stale)
    queue = [entry for entry in entries if id(entry) in directly_stale]
    while queue:
        current = queue.pop()
        for child in dependents.get(id(current), []):
            if id(child) not in stale_ids:
                stale_ids.add(id(child))
                queue.append(child)

    stale = []
    admitted = []
    for entry in entries:
        if id(entry) in stale_ids:
            if isinstance(entry, dict):
                entry["reason"] = "superseded"
            stale.append(entry)
        else:
            admitted.append(entry)

    _COUNTERS["superseded"] += len(stale)
    return stale, admitted


def _live_owner_generation(live):
    """Validate live owner/generation evidence, returning (owner, generation) or None."""
    if not isinstance(live, dict):
        return None
    owner = live.get("owner")
    generation = live.get("generation")
    if not isinstance(owner, str) or not owner.strip():
        return None
    if type(generation) is not int or generation < 0:
        return None
    return owner, generation


def _deps_from_versions(versions):
    """Extract a dependency map from either a full versions dict or a bare dep map."""
    if not isinstance(versions, dict):
        return None
    if "deps" in versions:
        deps = versions["deps"]
        if not isinstance(deps, dict):
            return None
        return deps
    # Treat as a full versions envelope only when owner and generation are
    # present with the right types; otherwise a bare dep map may legitimately
    # use those keys.
    if ("owner" in versions and "generation" in versions
            and isinstance(versions.get("owner"), str)
            and type(versions.get("generation")) is int):
        if "deps" not in versions:
            return {}
    # Treat as a bare dependency map.
    return versions


def recheck(entry, live, now, versions, check):
    """Re-run the admission gate immediately before dispatch or commit.

    Owner and generation are taken from ``live`` (the values at that moment);
    dependency versions come from ``versions``. Returns ``(True, "admitted")``
    only when every gate holds. Refusals are counted in the ``rechecks``
    counter and classified as ``superseded`` or ``unverifiable`` (with
    ``missing``/``expired`` retained for parity with :func:`admit` where the
    brief's restricted return set does not forbid them).
    """
    def refuse(reason):
        _COUNTERS["rechecks"] += 1
        return False, reason

    try:
        # Basic entry shape and required fields.
        if entry is None:
            return refuse("unverifiable")
        if not isinstance(entry, dict):
            return refuse("unverifiable")
        if any(field not in entry for field in _REQUIRED):
            return refuse("unverifiable")

        owner = entry["owner"]
        generation = entry["generation"]
        deps = entry["deps"]
        if not isinstance(owner, str) or not owner.strip():
            return refuse("unverifiable")
        if type(generation) is not int or generation < 0:
            return refuse("unverifiable")
        if not isinstance(deps, dict) or entry["precondition"] is None:
            return refuse("unverifiable")

        observed_at = _time(entry["observed_at"])
        expires_at = _time(entry["expires_at"])
        moment = _time(now)
        if observed_at is None or expires_at is None or moment is None:
            return refuse("unverifiable")
        if observed_at > moment or expires_at < observed_at:
            return refuse("unverifiable")
        if moment >= expires_at:
            return refuse("unverifiable")

        # Live owner/generation evidence.
        live_info = _live_owner_generation(live)
        if live_info is None:
            return refuse("unverifiable")
        current_owner, current_generation = live_info
        if current_owner != owner or generation < current_generation:
            return refuse("superseded")
        if generation > current_generation:
            return refuse("unverifiable")

        # Dependency versions.
        current_deps = _deps_from_versions(versions)
        if current_deps is None:
            return refuse("unverifiable")
        for name, version in deps.items():
            if name not in current_deps:
                return refuse("unverifiable")
            if current_deps[name] != version:
                return refuse("superseded")

        # Precondition.
        if not callable(check):
            return refuse("unverifiable")
        if not check(entry["precondition"]):
            return refuse("unverifiable")
    except Exception:
        return refuse("unverifiable")

    return True, "admitted"


def late_write(entry, payload, now, source):
    """Archive a late write as history without rewinding the admitted value.

    Appends one record ``{"at": now, "generation": <entry generation>,
    "source": source, "payload": payload}`` to the entry's history list and
    returns that list. The admitted value is never mutated; the
    ``late_writes_archived`` counter rises.
    """
    if isinstance(entry, dict):
        generation = entry.get("generation")
        if not isinstance(generation, int) or isinstance(generation, bool):
            generation = entry.get("generation")
        history = entry.get("history")
        if not isinstance(history, list):
            history = []
            entry["history"] = history
    else:
        generation = getattr(entry, "generation", None)
        history = getattr(entry, "history", None)
        if not isinstance(history, list):
            history = []
            try:
                setattr(entry, "history", history)
            except Exception:
                pass

    record = {
        "at": now,
        "generation": generation,
        "source": source,
        "payload": payload,
    }
    history.append(record)
    if isinstance(entry, dict):
        entry["history"] = history
    _COUNTERS["late_writes_archived"] += 1
    return history
