"""superleader.retro - rank a retro's repeated faults so the costliest become checks first.

A record is a dict: {'rule': str, 'minutes_lost': float, 'ignored': bool (the rule was shown and still broken),
'check': str or ''}. A retro groups records by rule, sums the minutes lost and counts the records, then picks an action:
enforce with a hook when a shown rule was still broken, else point at an existing check, else propose a new check.
The groups are ranked by minutes lost (costliest first), so the worst faults are fixed first.
"""


def _group(records):
    groups = {}
    for r in records:
        rule = r.get('rule')
        g = groups.setdefault(rule, {'rule': rule, 'minutes': 0.0, 'count': 0, '_records': []})
        g['minutes'] += float(r.get('minutes_lost') or 0.0)
        g['count'] += 1
        g['_records'].append(r)
    return groups


def _action(records):
    if any(bool(r.get('ignored')) for r in records):
        return 'hook'
    if not any(r.get('check') for r in records):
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
    return sorted(out, key=lambda c: (-c['minutes'], -c['count'], c['rule']))


def top(records, n=3):
    """the first n candidates (defaults to 3)"""
    return candidates(records)[:n]
