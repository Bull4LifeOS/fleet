"""superleader.queue - rank a lead's open work by gain per cost.

An item is a dict: {'id': str, 'score': float (the expected gain, any one unit), 'cost': float (hours, tokens or money, one
unit), 'blocked': bool, 'age_h': float}. A lead takes the biggest gain per cost first, never the busiest work: a queue sorted
by score alone sends the strongest seat to expensive rows that a cheap seat could finish.
"""

import math


def _getter(item):
    """item's ``get`` callable, or None when item has none; duck-typing keeps dicts and mapping proxies working while junk rows are recognised without isinstance."""
    try:
        get = getattr(item, 'get', None)
    except Exception:
        return None
    return get if callable(get) else None


def _get(item, key):
    """``item.get(key)``, or None when the item or that read fails; one unreadable field must not sink the whole ranking."""
    get = _getter(item)
    if get is None:
        return None
    try:
        return get(key)
    except Exception:
        return None


def _num(raw):
    """finite ``float(raw)``, or 0.0 when raw is missing, unparseable, non-finite or too large; counts-as-missing keeps every sort key finite and totally ordered."""
    try:
        number = float(raw or 0.0)
    except Exception:
        return 0.0
    return number if math.isfinite(number) else 0.0


def _id(item):
    """``str(item['id'])``, or '' when str() itself fails; the id tie-break must never crash a ranking."""
    try:
        return str(_get(item, 'id'))
    except Exception:
        return ''


def _collect(items):
    """the mapping rows in items, as a list; None/str/bytes/non-iterable input is no board at all, a single mapping is one row, non-mapping entries are skipped, and rows read before a failing iterable are kept."""
    if items is None or isinstance(items, (str, bytes)):
        return []
    if _getter(items) is not None:
        return [items]
    try:
        iterator = iter(items)
    except Exception:
        return []
    rows = []
    while True:
        try:
            item = next(iterator)
        except StopIteration:
            break
        except Exception:
            break
        if _getter(item) is not None:
            rows.append(item)
    return rows


def value(item):
    """gain per cost of one item; an item with no cost counts its score over a cost of 1, an unscored item 0"""
    score = _num(_get(item, 'score'))
    cost = _num(_get(item, 'cost'))
    result = score / cost if cost > 0 else score
    return result if math.isfinite(result) else 0.0


def rank(items):
    """the unblocked items, the highest gain per cost first; ties: the older first, then by id"""
    live = []
    for item in _collect(items):
        try:
            if item.get('blocked'):
                continue
        except Exception:
            continue
        live.append(item)
    return sorted(live, key=lambda i: (-value(i), -_num(_get(i, 'age_h')), _id(i)))


def biggest(items):
    """the one item to take now, or None when every item is blocked"""
    r = rank(items)
    return r[0] if r else None
