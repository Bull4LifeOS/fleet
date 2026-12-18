"""superleader.pass_ledger - a pass-only feature ledger plus a keep-or-revert record.

A feature ledger is a JSON file holding feature records, each with identifying
and descriptive fields of its own plus a ``passes`` field. Only a verified pass
may change a feature, so :func:`mark` changes exactly that one field: it sets
``passes`` on the named feature and leaves every other field, feature and
top-level key untouched, refusing (leaving the file unchanged) when the feature
is unknown or the requested change is not a pass change at all. :func:`edit`
makes the same rule explicit for callers who build changes field by field, and
:func:`validate_pass_only` checks any before/after pair against the rule.

Supported ledger shapes (the shape on disk is preserved on write):

- a list of records: ``[{"feature": "login", "passes": false, ...}]``
- a wrapper object: ``{"features": [...], ...other keys kept as they are...}``
  (the ``features`` value may itself be a name-keyed mapping)
- an object keyed by feature name: ``{"login": {"passes": false, ...}}`` or
  ``{"login": false}`` when the value itself is the pass flag
- a single record object, or a ``.jsonl`` file of one record per line

A record is identified by its ``feature`` field, else ``name``, else ``id``.

:func:`decide` is the keep-or-revert record: it returns ``"keep"`` only when
the meter improved and ``"revert"`` otherwise (a meter that did not move is
reverted, never kept). The meter is read the way :mod:`superleader.meter`
reads waste: bare numbers and generically named readings are waste meters,
where lower is better; named score readings (``score``, ``rows``, ``passes``
as a count, ...) must rise, and named waste readings (``idle_minutes``,
``cost``, ``errors``, ...) must fall. Feature snapshots are judged by passing
features: more passing after, with none that passed before now failing.
Pass ``higher_is_better=True`` or ``False`` to force one direction for numeric
meters. :func:`record_decision` wraps a decision with its before/after values
and reason, and :func:`append_record` appends that record as one JSON line so
each change's verdict survives in a file.

:func:`keep_gate` is the held-out gate for a changed harness: it keeps a
change only when its pass share improves on held-out rows - rows that did not
select the change and appear in every parent run - and the rows it newly breaks
there sit under the parent's own run-to-run noise, measured from at least two
runs of the unchanged parent; fewer parents or no held-out row reverts without
a guess. :func:`record_keep_gate` wraps that verdict as a JSON-safe record, and
:func:`counters`/:func:`reset_counters` expose its tallies.
"""

import copy
import json
import re
import time
from collections import Counter
from pathlib import Path


__all__ = [
    "mark",
    "edit",
    "load",
    "features",
    "validate_pass_only",
    "decide",
    "record_decision",
    "append_record",
    "keep_gate",
    "record_keep_gate",
    "counters",
    "reset_counters",
]

# Keys that identify a feature record, in the order they are tried.
_IDENTIFIER_KEYS = ("feature", "name", "id")

# Meter readings where a fall is an improvement (waste, as in meter.idle_minutes)
# and where a rise is an improvement (scores and counts of good outcomes).
_WASTE_KEYS = frozenset({
    "idle", "idle_minutes", "idle_min", "waste", "cost", "costs", "errors",
    "error", "error_count", "failures", "failure", "failed", "fails",
    "minutes_lost", "minutes", "elapsed", "duration", "latency", "wait",
    "waiting", "busy_no_gain", "time_lost", "loss", "regressions",
})
_SCORE_KEYS = frozenset({
    "score", "scores", "rows", "rows_done", "row_done", "rows_completed",
    "passes", "pass_count", "pass", "passing", "passed", "gain",
    "throughput", "done", "completed", "rating", "points", "successes",
})

# One `meter.summary` line: "agent: idle 10m, rows 2".
_IDLE_RE = re.compile(r"idle\s*([0-9]+(?:\.[0-9]+)?)\s*m\b")
_ROWS_RE = re.compile(r"rows\s*([0-9]+)\b")

_MISSING = object()


# --------------------------------------------------------------------------- #
# Reading and writing the ledger file
# --------------------------------------------------------------------------- #
def _as_path(path):
    """The ledger path as a Path, with ``~`` expanded like in ledger.Ledger."""
    return Path(path).expanduser()


def _parse_jsonl(text):
    """Records of a JSON-lines text; a blank line is skipped, a broken one is not.

    Raises ValueError on malformed lines, non-object records, or an empty file,
    because silently dropping a feature would corrupt the pass record.
    """
    records = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            raise ValueError("ledger file is not valid JSON or JSON lines") from None
        if not isinstance(obj, dict):
            raise ValueError("ledger records must be JSON objects")
        records.append(obj)
    if not records:
        raise ValueError("ledger file is empty")
    return records


def _parse_ledger(path):
    """Parse a ledger file into ``(data, is_jsonl)``.

    A whole-file JSON parse is tried first (a list or an object), then JSON
    lines; a ``.jsonl`` suffix always means lines. A missing file raises
    FileNotFoundError and malformed content raises ValueError.
    """
    p = _as_path(path)
    text = p.read_text(encoding="utf-8")
    if p.suffix == ".jsonl":
        return _parse_jsonl(text), True
    try:
        data = json.loads(text)
    except ValueError:
        return _parse_jsonl(text), True
    if not isinstance(data, (list, dict)):
        raise ValueError("ledger must be a JSON list or object of features")
    return data, False


def _dump_ledger(data, is_jsonl):
    """Serialise a ledger snapshot back in the shape it was read in."""
    if is_jsonl:
        return "".join(json.dumps(record) + "\n" for record in data)
    return json.dumps(data, indent=2) + "\n"


def load(path):
    """Read a feature ledger file and return its parsed snapshot.

    The snapshot is returned in the shape stored on disk (see the module
    docstring); use :func:`features` for a plain list of records. A missing
    file raises FileNotFoundError and malformed content raises ValueError.
    """
    data, _ = _parse_ledger(path)
    return data


def _identifier(record):
    """The identifying value of a record dict (``feature``, else ``name``/``id``).

    Returns None when the record carries no usable identifier, so it cannot
    be the target of a pass mark.
    """
    if not isinstance(record, dict):
        return None
    for key in _IDENTIFIER_KEYS:
        if key in record and record[key] is not None:
            value = record[key]
            if isinstance(value, bool):
                continue
            if isinstance(value, str) and not value.strip():
                continue
            return value
    return None


def _is_record(value):
    """True when value is a dict carrying a feature identifier."""
    return isinstance(value, dict) and _identifier(value) is not None


def features(path):
    """The ledger's feature records as a list of copies, whatever the shape.

    Mapping values that are bare pass flags become ``{"feature": name,
    "passes": flag}`` and mapping records missing an identifier gain their
    key as ``feature``, so callers always get identifiable records.
    """
    data, _ = _parse_ledger(path)
    return _feature_records(data)


def _feature_records(data):
    """Normalise any supported snapshot shape into a list of record copies."""
    if isinstance(data, list):
        records = []
        for item in data:
            if not isinstance(item, dict):
                raise ValueError("feature records must be JSON objects")
            records.append(copy.deepcopy(item))
        return records
    if isinstance(data, dict) and isinstance(data.get("features"), (list, dict)):
        return _feature_records(data["features"])
    if _is_record(data):
        return [copy.deepcopy(data)]
    if isinstance(data, dict):
        records = []
        for name, value in data.items():
            if isinstance(value, bool):
                records.append({"feature": name, "passes": value})
            elif isinstance(value, dict):
                record = copy.deepcopy(value)
                if _identifier(record) is None:
                    record["feature"] = name
                records.append(record)
            else:
                raise ValueError("feature values must be records or pass flags")
        return records
    raise ValueError("ledger must be a JSON list or object of features")


# --------------------------------------------------------------------------- #
# The pass-only rule
# --------------------------------------------------------------------------- #
def _validate_feature(feature):
    """Return a usable feature name, or raise ValueError naming the problem."""
    if isinstance(feature, bool) or not isinstance(feature, (str, int)):
        raise ValueError("feature must be a non-empty name")
    if isinstance(feature, str) and not feature.strip():
        raise ValueError("feature must be a non-empty name")
    return feature


def _coerce_passes(passes):
    """Normalise a pass verdict to a bool so the file only ever stores bools.

    Accepts True/False, 1/0 and the obvious spellings ("yes", "pass", ...);
    anything else raises ValueError rather than guessing at a verdict.
    """
    if isinstance(passes, bool):
        return passes
    if isinstance(passes, int) and passes in (0, 1):
        return bool(passes)
    if isinstance(passes, str):
        word = passes.strip().lower()
        if word in ("true", "yes", "pass", "passed"):
            return True
        if word in ("false", "no", "fail", "failed"):
            return False
    raise ValueError("passes must be True or False")


def _matches(identifier, feature):
    """True when a record identifier names the requested feature."""
    return identifier == feature or str(identifier) == str(feature)


def _set_passes(data, feature, value):
    """Set ``passes`` on the named feature inside a snapshot copy.

    Mutates ``data`` (already a copy made by the caller) and returns a copy
    of the updated record. Raises ValueError when the feature is unknown,
    named by more than one record, or stored in a shape with no pass field.
    """
    if isinstance(data, list):
        found = [
            item for item in data
            if _is_record(item) and _matches(_identifier(item), feature)
        ]
        if not found:
            raise ValueError("unknown feature: %r" % (feature,))
        if len(found) > 1:
            raise ValueError("feature %r appears more than once" % (feature,))
        found[0]["passes"] = value
        return copy.deepcopy(found[0])
    if isinstance(data, dict) and isinstance(data.get("features"), (list, dict)):
        return _set_passes(data["features"], feature, value)
    if isinstance(data, dict):
        key = feature if feature in data else None
        if key is None:
            for candidate in data:
                if str(candidate) == str(feature):
                    key = candidate
                    break
        if key is not None:
            current = data[key]
            if isinstance(current, bool):
                data[key] = value
                return {"feature": key, "passes": value}
            if isinstance(current, dict):
                current["passes"] = value
                return copy.deepcopy(current)
            raise ValueError(
                "feature %r is not a record with a passes field" % (feature,))
        if _is_record(data) and _matches(_identifier(data), feature):
            data["passes"] = value
            return copy.deepcopy(data)
    raise ValueError("unknown feature: %r" % (feature,))


def _validate_record(before, after):
    """Raise ValueError if two records differ in anything but ``passes``."""
    for key in sorted(set(before) | set(after), key=str):
        if key == "passes":
            continue
        if before.get(key, _MISSING) != after.get(key, _MISSING):
            raise ValueError(
                "only 'passes' may change: field %r differs" % (key,))


def _validate_snapshot(before, after):
    """Raise ValueError if two snapshots differ in anything but pass flags."""
    if isinstance(before, list) and isinstance(after, list):
        if len(before) != len(after):
            raise ValueError(
                "only 'passes' may change: field 'features' was added to "
                "or removed from")
        for index, (old, new) in enumerate(zip(before, after)):
            if isinstance(old, dict) and isinstance(new, dict):
                _validate_record(old, new)
            elif old != new:
                raise ValueError(
                    "only 'passes' may change: item %d differs" % index)
        return
    if isinstance(before, dict) and isinstance(after, dict):
        if (isinstance(before.get("features"), (list, dict))
                and isinstance(after.get("features"), (list, dict))):
            for key in sorted(set(before) | set(after), key=str):
                if key == "features":
                    continue
                if before.get(key, _MISSING) != after.get(key, _MISSING):
                    raise ValueError(
                        "only 'passes' may change: field %r differs" % (key,))
            _validate_snapshot(before["features"], after["features"])
            return
        if _is_record(before) or _is_record(after):
            if not (_is_record(before) and _is_record(after)):
                raise ValueError(
                    "only 'passes' may change: record shape changed")
            _validate_record(before, after)
            return
        # A mapping of feature name to record or pass flag: the keys are the
        # feature list, each value may change only in its passes field.
        if set(before) != set(after):
            changed = sorted(set(before) ^ set(after), key=str)
            raise ValueError(
                "only 'passes' may change: field %r was added or removed"
                % (changed[0],))
        for key in before:
            old, new = before[key], after[key]
            if isinstance(old, dict) and isinstance(new, dict):
                _validate_record(old, new)
            elif isinstance(old, bool) and isinstance(new, bool):
                continue
            elif old != new:
                raise ValueError(
                    "only 'passes' may change: field %r differs" % (key,))
        return
    if before != after:
        raise ValueError("only 'passes' may change: values differ")


def validate_pass_only(before, after):
    """Return True when ``after`` differs from ``before`` only in pass flags.

    Both arguments are snapshots in any supported shape (a single record, a
    list of records, a wrapper object, or a name-keyed mapping). Any other
    difference - a changed, added or removed field, or a feature added or
    removed - raises ValueError naming the offending field. ``passes`` itself
    may change, appear or disappear.
    """
    _validate_snapshot(before, after)
    return True


def mark(path, feature, passes):
    """Set only the ``passes`` field of ``feature`` in the ledger at ``path``.

    Every other field, feature and top-level key is left exactly as found,
    and the snapshot is checked with :func:`validate_pass_only` before the
    file is written, so a refused mark leaves the file byte-identical.
    Returns a copy of the updated record. Raises ValueError for an unknown
    or duplicated feature, an empty name or a non-boolean verdict, and
    FileNotFoundError when the ledger file does not exist.
    """
    feature = _validate_feature(feature)
    value = _coerce_passes(passes)
    p = _as_path(path)
    before, is_jsonl = _parse_ledger(p)
    after = copy.deepcopy(before)
    record = _set_passes(after, feature, value)
    validate_pass_only(before, after)
    p.write_text(_dump_ledger(after, is_jsonl), encoding="utf-8")
    return record


def edit(path, feature, **changes):
    """Change a feature through an explicit field map - only ``passes`` allowed.

    This is the guard rail behind :func:`mark` for callers that build changes
    as fields: any field other than ``passes`` raises ValueError naming it,
    and so does a change map with no ``passes`` at all. The file is untouched
    when an edit is refused.
    """
    other = sorted(set(changes) - {"passes"})
    if other:
        raise ValueError(
            "only 'passes' may change: cannot edit field %r" % (other[0],))
    if "passes" not in changes:
        raise ValueError(
            "only 'passes' may change: edit requires a 'passes' change")
    return mark(path, feature, changes["passes"])


# --------------------------------------------------------------------------- #
# Keep-or-revert by meter
# --------------------------------------------------------------------------- #
def _summary_totals(items):
    """Aggregate ``meter.summary`` lines into ``{"idle": ..., "rows": ...}``.

    Returns None unless every item is a string carrying an idle or a rows
    figure, so arbitrary strings are never mistaken for meter readings.
    """
    if not items:
        return None
    idle = 0.0
    rows = 0
    seen_idle = False
    seen_rows = False
    for item in items:
        if not isinstance(item, str):
            return None
        idle_match = _IDLE_RE.search(item)
        rows_match = _ROWS_RE.search(item)
        if not idle_match and not rows_match:
            return None
        if idle_match:
            seen_idle = True
            idle += float(idle_match.group(1))
        if rows_match:
            seen_rows = True
            rows += int(rows_match.group(1))
    totals = {}
    if seen_idle:
        totals["idle"] = idle
    if seen_rows:
        totals["rows"] = rows
    return totals or None


def _readings(value, prefix=""):
    """Numeric meter readings of a value, keyed by (dotted) reading name.

    Numbers read as ``_value``; dicts flatten their numeric entries (bools
    excluded - pass flags are judged as features, not numbers); lists of
    numbers sum to one waste total; ``meter.summary`` lines aggregate to
    idle/rows; objects contribute their numeric waste/score attributes.
    Anything else yields no readings.
    """
    if isinstance(value, bool):
        return {}
    if isinstance(value, (int, float)):
        return {prefix or "_value": float(value)}
    if isinstance(value, str):
        try:
            return {prefix or "_value": float(value.strip())}
        except ValueError:
            pass
        totals = _summary_totals([value])
        if totals:
            return {prefix + key: reading for key, reading in totals.items()}
        return {}
    if isinstance(value, dict):
        out = {}
        for key, item in value.items():
            name = prefix + str(key)
            if isinstance(item, bool):
                continue
            if isinstance(item, (int, float)):
                out[name] = float(item)
            elif isinstance(item, dict):
                out.update(_readings(item, name + "."))
            elif isinstance(item, str):
                try:
                    out[name] = float(item.strip())
                except ValueError:
                    continue
        return out
    if isinstance(value, (list, tuple)):
        if value and all(
                isinstance(item, (int, float)) and not isinstance(item, bool)
                for item in value):
            return {prefix or "_value": float(sum(value))}
        totals = _summary_totals(list(value))
        if totals:
            return {prefix + key: reading for key, reading in totals.items()}
        return {}
    out = {}
    for name in sorted(_WASTE_KEYS | _SCORE_KEYS | {"meter", "value"}):
        if not hasattr(value, name):
            continue
        item = getattr(value, name)
        if isinstance(item, bool):
            continue
        if isinstance(item, (int, float)):
            out[prefix + name] = float(item)
        elif isinstance(item, dict):
            out.update(_readings(item, prefix + name + "."))
    return out


def _direction(key, higher_is_better):
    """+1 when a rise in reading ``key`` is an improvement, else -1.

    An explicit ``higher_is_better`` wins; named score keys rise to improve
    and named waste keys fall; anything else follows the waste-meter
    convention of :mod:`superleader.meter` (lower is better).
    """
    if higher_is_better is not None:
        return 1 if higher_is_better else -1
    leaf = key.rsplit(".", 1)[-1].lower()
    if leaf in _SCORE_KEYS:
        return 1
    return -1


def _feature_pass_map(value):
    """Map feature identifier to its pass flag, or None if not a snapshot.

    Accepts a list of records, a wrapper object, a name-keyed mapping of
    records or flags, and a single record with a boolean ``passes`` field.
    """
    if isinstance(value, (list, tuple)):
        if not value:
            return {}
        result = {}
        for item in value:
            if not _is_record(item) or "passes" not in item:
                return None
            result[str(_identifier(item))] = bool(item["passes"])
        return result
    if isinstance(value, dict):
        if isinstance(value.get("features"), (list, tuple, dict)):
            return _feature_pass_map(value["features"])
        identifier = _identifier(value)
        if identifier is not None and isinstance(value.get("passes"), bool):
            return {str(identifier): value["passes"]}
        if value and all(
                isinstance(item, bool)
                or (isinstance(item, dict) and "passes" in item)
                for item in value.values()):
            return {
                str(name): item if isinstance(item, bool) else bool(item.get("passes"))
                for name, item in value.items()
            }
    return None


def _decide_detail(before, after, higher_is_better):
    """The ``(decision, reason)`` pair behind :func:`decide`."""
    if isinstance(before, bool) and isinstance(after, bool):
        if after and not before:
            return "keep", "passes went from false to true"
        return "revert", "passes did not improve"

    before_map = _feature_pass_map(before)
    after_map = _feature_pass_map(after)
    if before_map is not None and after_map is not None:
        regressed = [
            name for name, was_passing in before_map.items()
            if was_passing and not after_map.get(name, False)
        ]
        if regressed:
            return ("revert",
                    "feature %r passed before and fails after" % regressed[0])
        if sum(after_map.values()) > sum(before_map.values()):
            return "keep", "more features pass after than before"
        return "revert", "no more features pass after than before"

    before_readings = _readings(before)
    after_readings = _readings(after)
    improved = None
    worsened = None
    for key, old in before_readings.items():
        if key not in after_readings:
            continue
        new = after_readings[key]
        if _direction(key, higher_is_better) > 0:
            is_improved, is_worsened = new > old, new < old
        else:
            is_improved, is_worsened = new < old, new > old
        if is_improved and improved is None:
            improved = key
        if is_worsened and worsened is None:
            worsened = key
    if worsened is not None:
        return "revert", "meter %r worsened" % (worsened,)
    if improved is not None:
        return "keep", "meter %r improved" % (improved,)
    return "revert", "meter did not improve"


def decide(before, after, higher_is_better=None):
    """Decide keep-or-revert for a change by comparing its meter before/after.

    Returns ``"keep"`` only when the meter clearly improved and ``"revert"``
    otherwise - a meter that did not move, worsened, or cannot be read at
    all is reverted, never kept on a guess. Bare numbers are waste meters
    (lower is better, as in :mod:`superleader.meter`); in dicts, named waste
    readings must fall and named score readings must rise, with no reading
    worsening; feature snapshots keep only when more features pass and none
    that passed before now fails. ``higher_is_better`` forces the direction
    for numeric meters when the caller knows its meter's polarity.
    """
    decision, _ = _decide_detail(before, after, higher_is_better)
    return decision


def record_decision(before, after, higher_is_better=None):
    """The keep-or-revert record for a change: decision, readings, and reason.

    Returns ``{"decision": ..., "before": ..., "after": ..., "reason": ...}``
    so a verdict can be filed as-is (see :func:`append_record`).
    """
    decision, reason = _decide_detail(before, after, higher_is_better)
    return {
        "decision": decision,
        "before": before,
        "after": after,
        "reason": reason,
    }


def append_record(path, before, after, higher_is_better=None):
    """Append one keep-or-revert record line to the JSON-lines file at ``path``.

    The line carries a timestamp, the decision, both meter readings and the
    reason. Parent folders are created as needed. The record is serialised
    before the file is touched, so an unserialisable reading raises TypeError
    with nothing written. Returns the record that was appended.
    """
    entry = {"t": time.time()}
    entry.update(record_decision(before, after, higher_is_better=higher_is_better))
    line = json.dumps(entry) + "\n"
    p = _as_path(path)
    folder = p.parent
    if str(folder) not in ("", "."):
        folder.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as handle:
        handle.write(line)
    return entry


# --------------------------------------------------------------------------- #
# Keep-or-revert on held-out rows (the keep gate)
# --------------------------------------------------------------------------- #
_KEEP_GATE_COUNTER_NAMES = (
    "gates_run",
    "kept",
    "reverted_for_gain",
    "reverted_for_collateral",
    "reverted_for_no_measurement",
)
_COUNTERS = Counter()


def counters():
    """The keep-gate counters as a fresh dict, zero-valued keys included.

    Counts every gate :func:`keep_gate` ran, the keeps, and the reverts split
    by the side that failed - gain, collateral - plus the fail-closed
    no-measurement ones. Mutating the returned dict does not touch the module.
    """
    return {name: _COUNTERS[name] for name in _KEEP_GATE_COUNTER_NAMES}


def reset_counters():
    """Zero the keep-gate counters (for tests or a new reporting period)."""
    _COUNTERS.clear()


def _normalise_parents(parent_runs):
    """Parent runs as a list of dicts; a bare dict counts as one run."""
    if isinstance(parent_runs, dict):
        parent_runs = [parent_runs]
    runs = list(parent_runs)
    for run in runs:
        if not isinstance(run, dict):
            raise ValueError("parent runs must be dicts of row id to pass flag")
    return runs


def keep_gate(parent_runs, child_run, selected):
    """Decide keep-or-revert for a harness change by its held-out rows alone.

    What it does: it keeps a changed harness only when the change gains on
    held-out rows - the child's rows that did not select the change and appear
    in every parent run - and the rows it newly breaks there sit under the
    parent's own run-to-run noise. ``held_out_gain`` is the child's pass share
    on held-out rows minus the mean parent pass share, ``self_noise`` the share
    of held-out rows whose result differs between any two parent runs, and
    ``newly_broken`` the share that pass in every parent run and fail in the
    child; the decision is ``"keep"`` only when the gain is positive and the
    newly-broken share does not exceed the self-noise, else ``"revert"`` with a
    reason naming which side failed.

    Why: this is the noise-calibrated two-ledger keep gate taken from
    docs/research/sl-q16.md "Take first" (line 218), copying its source 3
    (ErrorBook-RSI), which measured a harness change kept on aggregate gain
    while its collateral regressions ran above the parent's self-noise and
    produced negative held-out net change - a change :func:`decide` alone
    keeps, because it reads only the aggregate meter.

    ``parent_runs`` is a list of at least two runs of the UNCHANGED parent on
    the same rows, each a dict of row id to pass flag (a bare dict counts as
    one run); ``child_run`` is the changed harness's run in the same shape;
    ``selected`` is the set (or list) of row ids that chose the change - a
    bare string is refused rather than guessed at. Fewer than two parent
    runs, or no held-out row, reverts with the reason "no self-noise measured"
    or "no held-out row" and no measured numbers: the gate fails closed,
    never a guess. Each verdict is counted in the counters exposed by
    :func:`counters` - gates_run, kept, reverted_for_gain,
    reverted_for_collateral, reverted_for_no_measurement; a revert that fails
    both sides counts under both.
    """
    runs = _normalise_parents(parent_runs)
    if not isinstance(child_run, dict):
        raise ValueError("child run must be a dict of row id to pass flag")
    if isinstance(selected, str):
        raise ValueError(
            "selected must be a set or list of row ids, not a string")
    chosen = set(selected)

    _COUNTERS["gates_run"] += 1
    result = {
        "decision": "revert",
        "reason": "",
        "held_out_gain": None,
        "self_noise": None,
        "newly_broken": None,
        "held_out": [],
    }

    if len(runs) < 2:
        # Two runs of the unchanged parent are the only measurement of its own
        # noise; without them the gate refuses to guess.
        _COUNTERS["reverted_for_no_measurement"] += 1
        result["reason"] = "no self-noise measured"
        return result

    held_out = [
        row for row in child_run
        if row not in chosen and all(row in run for run in runs)
    ]
    if not held_out:
        _COUNTERS["reverted_for_no_measurement"] += 1
        result["reason"] = "no held-out row"
        return result

    total = len(held_out)
    child_share = sum(1 for row in held_out if child_run[row]) / total
    parent_shares = [sum(1 for row in held_out if run[row]) / total
                     for run in runs]
    held_out_gain = child_share - sum(parent_shares) / len(parent_shares)
    self_noise = (
        sum(1 for row in held_out if len({run[row] for run in runs}) > 1)
        / total)
    newly_broken = (
        sum(1 for row in held_out
            if all(run[row] for run in runs) and not child_run[row])
        / total)
    result.update({
        "held_out_gain": held_out_gain,
        "self_noise": self_noise,
        "newly_broken": newly_broken,
        "held_out": sorted(held_out, key=str),
    })

    gain_failed = held_out_gain <= 0
    collateral_failed = newly_broken > self_noise
    if gain_failed and collateral_failed:
        result["reason"] = (
            "held-out gain %.4f is not positive and newly broken %.4f is "
            "above self-noise %.4f"
            % (held_out_gain, newly_broken, self_noise))
    elif gain_failed:
        result["reason"] = "held-out gain %.4f is not positive" % (
            held_out_gain,)
    elif collateral_failed:
        result["reason"] = (
            "newly broken %.4f is above self-noise %.4f"
            % (newly_broken, self_noise))
    else:
        result["decision"] = "keep"
        result["reason"] = (
            "held-out gain %.4f with newly broken %.4f within self-noise %.4f"
            % (held_out_gain, newly_broken, self_noise))
    if result["decision"] == "keep":
        _COUNTERS["kept"] += 1
    else:
        if gain_failed:
            _COUNTERS["reverted_for_gain"] += 1
        if collateral_failed:
            _COUNTERS["reverted_for_collateral"] += 1
    return result


def record_keep_gate(parent_runs, child_run, selected=None):
    """The keep-gate verdict as a JSON-safe record, in the shape of
    :func:`record_decision`.

    Returns the :func:`keep_gate` result plus ``parents`` (the number of parent
    runs judged) and ``selected`` (the sorted row ids that chose the change),
    so the verdict can be filed as one JSON line beside :func:`append_record`'s
    records. ``selected=None`` means no row chose the change. The gate runs and
    counts exactly once per call.
    """
    chosen = set() if selected is None else selected
    record = keep_gate(parent_runs, child_run, chosen)
    record["parents"] = len(_normalise_parents(parent_runs))
    record["selected"] = sorted(set(chosen), key=str)
    return record
