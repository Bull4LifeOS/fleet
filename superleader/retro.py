"""superleader.retro - rank a retro's repeated faults so the costliest become checks first.

A record is a dict: {'rule': str, 'minutes_lost': float, 'ignored': bool (the rule was shown and still broken),
'check': str or ''}. A retro groups records by rule, sums the minutes lost and counts the records, then picks an action:
enforce with a hook when a shown rule was still broken, else point at an existing check, else propose a new check.
The groups are ranked by minutes lost (costliest first), so the worst faults are fixed first. A retro's records are
read from a user's file, so the ranker never raises on them: a record that is not a record, a rule that will not
hash, minutes that are not a finite number, a total that overflows when summed and a limit that is not a number
each fall back to a defined value. The module makes no I/O, subprocess or network call: it only ranks what it is
handed, so it cannot hang or dial out on a user's repository.
"""

import math
import sys
from collections.abc import Mapping

# A key stand-in for a rule that will not hash (a list or a dict from JSON); no
# caller can build this tuple, so it can never collide with a real rule.
_UNHASHABLE = object()


def _coerce_minutes(value):
    """minutes_lost as a finite float; any other value is 0.0, so a bad number,
    a nan or an inf cannot poison a group total or the ranking order."""
    try:
        minutes = float(value)
    except Exception:  # noqa: BLE001 - junk in a user's file must not raise
        # A value that will not convert may still stringify to a number.
        try:
            minutes = float(str(value).strip())
        except Exception:  # noqa: BLE001 - junk in a user's file must not raise
            return 0.0
    return minutes if math.isfinite(minutes) else 0.0


def _text(value):
    """a string for sorting; a value that will not stringify sorts first
    instead of raising."""
    try:
        return str(value)
    except Exception:  # noqa: BLE001 - junk in a user's file must not raise
        return ""


def _rule_key(rule):
    """a hashable grouping key for a rule: a rule that will not hash groups by
    its text instead of raising TypeError, and a nan rule, which never equals
    itself and would split into one group per record, groups by its text too."""
    if isinstance(rule, float) and math.isnan(rule):
        return _text(rule)
    try:
        hash(rule)
    except TypeError:
        return (_UNHASHABLE, _text(rule))
    return rule


def _as_records(records):
    """records as a list of rows: a single mapping is one record, anything that
    is not a collection of rows (a bare number, a string, nothing) is no rows,
    and a collection that fails part-way keeps the rows read before the failure,
    so a broken feed yields the faults found so far rather than no retro."""
    if records is None:
        return []
    if isinstance(records, Mapping):
        return [records] if records else []
    if isinstance(records, (str, bytes, bytearray)):
        return []
    try:
        iterator = iter(records)
    except Exception:  # noqa: BLE001 - junk in a user's file must not raise
        return []
    rows = []
    try:
        for row in iterator:
            rows.append(row)
    except Exception:  # noqa: BLE001 - keep what a broken feed already read
        return rows
    return rows


def _as_record(record):
    """a row as a Mapping; a row that is not one is an empty row, so junk still
    counts once as an unruled record instead of vanishing."""
    return record if isinstance(record, Mapping) else {}


def _limit(n):
    """how many candidates to take: None takes all, and a limit that is not a
    number or is negative takes none, never a slice off the end."""
    if n is None:
        return None
    try:
        limit = int(n)
    except Exception:  # noqa: BLE001 - junk in a user's file must not raise
        try:
            limit = int(float(n))
        except Exception:  # noqa: BLE001 - junk in a user's file must not raise
            return 0
    return limit if limit > 0 else 0


def _group(records):
    groups = {}
    for row in _as_records(records):
        r = _as_record(row)
        rule = r.get('rule')
        g = groups.setdefault(_rule_key(rule),
                              {'rule': rule, 'minutes': 0.0, 'count': 0, '_records': []})
        total = g['minutes'] + _coerce_minutes(r.get('minutes_lost'))
        # Each minutes value is finite, but a sum of them can still overflow;
        # clamp instead of ranking or printing an infinity.
        g['minutes'] = total if math.isfinite(total) else math.copysign(sys.float_info.max, total)
        # ``or 0.0`` would drop a legitimate zero, but minutes_lost of 0 adds 0 anyway.
        g['count'] += 1
        g['_records'].append(r)
    return groups


def _has_check(record):
    check = record.get('check') if isinstance(record, Mapping) else None
    if isinstance(check, str):
        return bool(check.strip())
    return bool(check)


def _action(records):
    if any(bool(r.get('ignored')) if isinstance(r, Mapping) else False for r in (records or [])):
        return 'hook'
    if not any(_has_check(r) for r in (records or [])):
        return 'check'
    return 'pointer'


def candidates(records):
    """ranked list of {'rule', 'minutes', 'count', 'action'} groups, costliest first"""
    groups = _group(records)
    out = []
    for g in groups.values():
        out.append({
            'rule': g['rule'],
            'minutes': g['minutes'],
            'count': g['count'],
            'action': _action(g['_records']),
        })
    return sorted(out, key=lambda c: (-c['minutes'], -c['count'],
                                      (c['rule'] is None, '' if c['rule'] is None else _text(c['rule']))))


def top(records, n=3):
    """the first n candidates (defaults to 3)"""
    limit = _limit(n)
    out = candidates(records)
    return out if limit is None else out[:limit]