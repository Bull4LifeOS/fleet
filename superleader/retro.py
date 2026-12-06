"""superleader.retro - rank a retro's repeated faults so the costliest become checks first.

A record is a dict: {'rule': str, 'minutes_lost': float, 'ignored': bool (the rule was shown and still broken),
'check': str or ''}. A retro groups records by rule, sums the minutes lost and counts the records, then picks an action:
enforce with a hook when a shown rule was still broken, else point at an existing check, else propose a new check.
The groups are ranked by minutes lost (costliest first), so the worst faults are fixed first.
"""


def _coerce_minutes(value):
    try:
        return float(value) if value is not None else 0.0
    except (TypeError, ValueError):
        try:
            return float(str(value).strip())
        except (TypeError, ValueError):
            return 0.0


def _group(records):
    groups = {}
    for r in (records or []):
        if not isinstance(r, dict):
            r = {}
        rule = r.get('rule')
        g = groups.setdefault(rule, {'rule': rule, 'minutes': 0.0, 'count': 0, '_records': []})
        g['minutes'] += _coerce_minutes(r.get('minutes_lost'))
        # ``or 0.0`` would drop a legitimate zero, but minutes_lost of 0 adds 0 anyway.
        g['count'] += 1
        g['_records'].append(r)
    return groups


def _has_check(record):
    check = record.get('check') if isinstance(record, dict) else None
    if isinstance(check, str):
        return bool(check.strip())
    return bool(check)


def _action(records):
    if any(bool(r.get('ignored')) if isinstance(r, dict) else False for r in (records or [])):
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
                                     (c['rule'] is None, '' if c['rule'] is None else str(c['rule']))))


def top(records, n=3):
    """the first n candidates (defaults to 3)"""
    return candidates(records)[:n]
