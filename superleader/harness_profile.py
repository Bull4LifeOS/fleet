"""superleader.harness_profile - every recorded score carries its harness.

What this does: builds the five-field harness profile the study names, stamps a
score record with it, and answers whether two records may be compared at all. A
pick is only ever made inside one profile: two records stamped with different
profile keys are not comparable, an unstamped record is reported (counted),
never ranked, and a model scored under two different keys is the only bridge a
harness move may rest on.

Research file and source it copies: docs/research/sl-q12.md
(HARNESS-PER-MODEL). Source 3 (the harness-adapters-at-scale study,
published 20 Nov 2026): identical frozen weights scored 39.1 / 46.0 / 44.8 % under three
harnesses on the same 89 Terminal-Bench 2.1 tasks, and the authors' own caveat
that results cannot be compared across different harnesses but are fair to
compare within one harness. Source 2 (arXiv:2611.41619, 30 Nov 2026): the model
carries 81% to 91% of the ability variance and the scaffold 5% to 14%, so a
score is a model+harness measurement, not a property of the weights.

Counters exposed as its measure: ``stamped`` (records stamped by stamp()),
``unstamped_seen`` (records seen without a profile key),
``cross_profile_refused`` (candidates dropped for carrying another key),
``bridges_found`` (models scored under two or more different keys).
"""
from __future__ import annotations

FIELDS = ("tools_n", "compaction_trigger", "token_cap", "stop_rule", "subagents")

counters = {
    "stamped": 0,
    "unstamped_seen": 0,
    "cross_profile_refused": 0,
    "bridges_found": 0,
}


def reset_counters():
    """Zero the exposed counters (a fresh measurement window, or a test)."""
    for name in counters:
        counters[name] = 0


def _norm(value):
    """One stable textual form per value, so equal profiles share a key."""
    if isinstance(value, bool):
        return "1" if value else "0"
    if value is None:
        return ""
    return str(value).strip().lower()


def profile(tools_n, compaction_trigger, token_cap, stop_rule, subagents):
    """Return the five study fields plus a stable short 'key'.

    Same five values -> same key, in a fixed field order; any one value changed
    -> another key. A profile is the harness the score was measured under:
    prompt and tools (tools_n), the compaction policy (compaction_trigger), the
    per-call or per-run token cap (token_cap), the stop rule (stop_rule), and
    whether sub-agents are allowed (subagents).
    """
    values = {
        "tools_n": tools_n,
        "compaction_trigger": compaction_trigger,
        "token_cap": token_cap,
        "stop_rule": stop_rule,
        "subagents": subagents,
    }
    key = "|".join(_norm(values[field]) for field in FIELDS)
    out = dict(values)
    out["key"] = key
    return out


def stamp(record, prof):
    """Return a copy of a score record with 'harness' set to the profile.

    Every other key of the record is left untouched: the score, its cost, its
    task and its model name are never rewritten by stamping.
    """
    counters["stamped"] += 1
    out = dict(record)
    out["harness"] = prof
    return out


def key_of(record):
    """The profile key a record was measured under, or None when unstamped."""
    if not isinstance(record, dict):
        return None
    harness = record.get("harness")
    if isinstance(harness, dict):
        key = harness.get("key")
        if isinstance(key, str) and key.strip():
            return key.strip()
        return None
    if isinstance(harness, str) and harness.strip():
        return harness.strip()
    return None


def comparable(a, b):
    """True only when both records carry the same profile key.

    A comparison between two different harnesses is never allowed: the study's
    identical-weights spread (39.1 / 46.0 / 44.8 %) is a harness effect, not a
    model effect. Two unstamped records are not comparable either - an unknown
    harness is not the same harness as another unknown one.
    """
    ka, kb = key_of(a), key_of(b)
    if ka is None or kb is None:
        counters["unstamped_seen"] += 1
        return False
    return ka == kb


def model_of(record):
    """The model a record is about, for the per-model bridge table."""
    for key in ("model", "name", "model_name", "model_id", "id", "slug"):
        if isinstance(record, dict) and record.get(key) is not None:
            return record.get(key)
    return None


def bridges(records):
    """Per model, the profile keys it has a score under.

    A model scored under two different keys is a bridge: the only pair a harness
    move may rest on, because both numbers then belong to the same weights.
    """
    out = {}
    for record in records or []:
        key = key_of(record)
        if key is None:
            counters["unstamped_seen"] += 1
            continue
        out.setdefault(model_of(record), []).append(key)
    counters["bridges_found"] += sum(1 for keys in out.values() if len(set(keys)) >= 2)
    return out


def rank(records, key):
    """Rank models only among records stamped with this profile key.

    An unstamped record is reported in the returned 'unstamped' count and never
    ranked: ranking it would pretend it belongs to a harness it never declared.
    """
    stamped = [r for r in (records or []) if key_of(r) == key]
    unstamped = [r for r in (records or []) if key_of(r) is None]
    counters["unstamped_seen"] += len(unstamped)

    def _score(record):
        value = record.get("score")
        try:
            return -float(value)
        except (TypeError, ValueError, OverflowError):
            return 0.0

    ordered = sorted(stamped, key=_score)
    return {"ranked": ordered, "unstamped": len(unstamped)}


def filter_for_harness(candidates, key):
    """The pick() rule, shared with superleader/model_pick.py.

    A candidate stamped with another key is dropped before picking (counted as
    refused across profiles). An unstamped candidate is kept only when no
    candidate stamped with this key exists, so a stamped measurement always
    beats an undeclared one rather than being averaged with it.
    """
    matching, refused, unstamped = [], [], []
    for candidate in candidates or []:
        candidate_key = key_of(candidate)
        if candidate_key is None:
            unstamped.append(candidate)
        elif candidate_key == key:
            matching.append(candidate)
        else:
            refused.append(candidate)
    counters["cross_profile_refused"] += len(refused)
    if matching:
        return matching
    return unstamped
