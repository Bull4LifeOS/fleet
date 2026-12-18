"""Admit current non-git state, or quarantine it before it can steer work.

This implements the read-time envelope from ``docs/research/sl-q9.md``'s
"Take first": a hold, cooldown, pin, or cache entry carries an owner, fencing
generation, observation/expiry times, dependency versions, and a precondition.
It copies the executable-recheck mechanism of "Selective skill maintenance"
(https://arxiv.org/abs/2611.22525) and the fail-closed evidence/version gate of
GATE-DT (https://arxiv.org/html/2611.38067v1). Validation is selective: only
this entry is refused; no unrelated state is flushed.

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
_COUNTER_NAMES = ("admitted", "missing", "expired", "superseded", "unverifiable")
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
