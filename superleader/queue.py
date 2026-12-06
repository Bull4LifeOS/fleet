"""superleader.queue - rank a lead's open work by gain per cost.

An item is a dict: {'id': str, 'score': float (the expected gain, any one unit), 'cost': float (hours, tokens or money, one
unit), 'blocked': bool, 'age_h': float}. A lead takes the biggest gain per cost first, never the busiest work: a queue sorted
by score alone sends the strongest seat to expensive rows that a cheap seat could finish.
"""


def value(item):
    """gain per cost of one item; an item with no cost counts its score over a cost of 1, an unscored item 0"""
    score = float(item.get('score') or 0.0)
    cost = float(item.get('cost') or 0.0)
    return score / cost if cost > 0 else score


def rank(items):
    """the unblocked items, the highest gain per cost first; ties: the older first, then by id"""
    live = [i for i in items if not i.get('blocked')]
    return sorted(live, key=lambda i: (-value(i), -float(i.get('age_h') or 0.0), str(i.get('id'))))


def biggest(items):
    """the one item to take now, or None when every item is blocked"""
    r = rank(items)
    return r[0] if r else None
