"""Close the loop from every review finding to its evidence-backed outcome.

This implements the ``Take first`` in ``docs/research/sl-q18.md`` and copies the
finding-outcome and cost accounting of its source 1, "What does it cost an AI
reviewer to find a bug?" (arXiv:2612.25690). Stable, line-independent ids let a
finding survive moved lines; one JSON store holds each finding once, its final
fate, and later silent misses. Atomic ``os.replace`` publication prevents a
partially written ledger. Per-rule metrics expose precision, silent-miss rate,
and cost per verified finding.

The measure is :func:`counters`: ``recorded``, ``seen_again``, ``fates_set``,
``fates_refused``, and ``misses``. Pure Python standard library, no network.
"""

import hashlib
import json
import os
from pathlib import Path
import tempfile


_COUNTER_NAMES = ("recorded", "seen_again", "fates_set", "fates_refused", "misses")
_FATES = ("verified", "refuted", "withdrawn", "duplicate")


def _require_evidence(evidence):
    """Reject empty evidence so every closed outcome remains auditable."""
    if not isinstance(evidence, str) or not evidence.strip():
        raise ValueError("evidence is required")
    return evidence


def _empty():
    """Return a new zeroed ledger so a missing store has no implicit history."""
    return {"findings": [], "misses": [], "counters": {name: 0 for name in _COUNTER_NAMES}}


def _load(path):
    """Read the current JSON document, treating only absence as an empty ledger."""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return _empty()
    return json.loads(text)


def _save(path, state):
    """Write beside the destination and atomically replace the prior ledger."""
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (json.dumps(
        state, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False,
    ) + "\n").encode("utf-8")
    descriptor, temporary = tempfile.mkstemp(prefix="." + path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(data)
            handle.flush()
            try:
                os.fsync(handle.fileno())
            except OSError:
                pass
        os.replace(temporary, path)
    finally:
        try:
            os.remove(temporary)
        except OSError:
            pass


def finding_id(finding):
    """Return a stable id from file, rule, and stripped text, excluding the line.

    NUL separators make the three input fields unambiguous; omitting the line is
    what lets later reviews match the same finding after lines above it move.
    """
    identity = "\0".join((
        finding["file"],
        finding["rule"],
        finding["text"].strip(),
    ))
    return "F" + hashlib.sha1(identity.encode("utf-8")).hexdigest()[:10]


def record(store, findings, row, cost_s=None):
    """Record each distinct finding once and count every repeated observation.

    The first row and review cost remain attached to a finding; a repeat only
    increments ``seen_again`` so moved lines cannot create extra entries or cost.
    """
    path = Path(store)
    state = _load(path)
    by_id = {item["id"]: item for item in state["findings"]}
    for finding in findings:
        fid = finding_id(finding)
        if fid in by_id:
            state["counters"]["seen_again"] += 1
            continue
        item = {
            "id": fid,
            "file": finding["file"],
            "line": finding["line"],
            "rule": finding["rule"],
            "text": finding["text"],
            "row": row,
            "cost_s": cost_s,
            "fate": None,
            "evidence": None,
        }
        state["findings"].append(item)
        by_id[fid] = item
        state["counters"]["recorded"] += 1
    _save(path, state)


def fate(store, fid, fate, evidence):
    """Set one finding's final fate, or refuse and count a later attempt.

    ``True`` means the fate was recorded. ``False`` means the existing fate and
    evidence won; an unknown id raises ``KeyError`` rather than inventing a finding.
    """
    path = Path(store)
    state = _load(path)
    item = next((entry for entry in state["findings"] if entry["id"] == fid), None)
    if item is None:
        raise KeyError(fid)
    if item["fate"] is not None:
        state["counters"]["fates_refused"] += 1
        _save(path, state)
        return False
    if fate not in _FATES:
        raise ValueError("unknown finding fate")
    item["fate"] = fate
    item["evidence"] = _require_evidence(evidence)
    state["counters"]["fates_set"] += 1
    _save(path, state)
    return True


def miss(store, rule, row, evidence):
    """Record an evidenced fault that review did not report for this rule."""
    path = Path(store)
    state = _load(path)
    state["misses"].append({
        "rule": rule,
        "row": row,
        "evidence": _require_evidence(evidence),
    })
    state["counters"]["misses"] += 1
    _save(path, state)


def metrics(store):
    """Return per-rule outcome counts, quality ratios, and verified-find cost.

    A zero denominator yields ``None`` rather than a misleading 0 or 1. Costs
    from every finding of a rule, including open and rejected ones, are charged
    to that rule's verified findings.
    """
    state = _load(Path(store))
    rules = {item["rule"] for item in state["findings"]}
    rules.update(item["rule"] for item in state["misses"])
    result = {}
    for rule in sorted(rules):
        entries = [item for item in state["findings"] if item["rule"] == rule]
        outcomes = {
            name: sum(item["fate"] == name for item in entries)
            for name in _FATES
        }
        verified = outcomes["verified"]
        refuted = outcomes["refuted"]
        misses = sum(item["rule"] == rule for item in state["misses"])
        total_cost = sum(item["cost_s"] or 0 for item in entries)
        result[rule] = {
            "found": len(entries),
            **outcomes,
            "open": sum(item["fate"] is None for item in entries),
            "misses": misses,
            "precision": verified / (verified + refuted) if verified + refuted else None,
            "silent_miss_rate": misses / (verified + misses) if verified + misses else None,
            "cost_per_verified": total_cost / verified if verified else None,
        }
    return result


def counters(store):
    """Return an independent snapshot of the five ledger event counters."""
    state = _load(Path(store))
    return {name: state["counters"][name] for name in _COUNTER_NAMES}
