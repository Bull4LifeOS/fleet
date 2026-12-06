"""superleader.routing - route a row to the cheapest seat strong enough for it.

A seat is a dict: {'name': str, 'rating': int, 'cost': float (per hour), 'busy': bool}.
A row is a dict: {'id': str, 'need': int (the rating it needs), 'pinned': name or None}.

The rule keeps strong seats free for hard rows: among the seats that can do a row, pick the
cheapest, and on a cost tie the weakest that still fits, then the name. A pinned row goes
to its pinned seat when that seat is free. ``route_all`` assigns rows highest-need first so
a hard row is never left without a seat a softer row took.
"""


def _free(seat):
    return not bool(seat.get('busy'))


def _fits(seat, need):
    return _free(seat) and int(seat.get('rating', 0)) >= int(need)


def route(row, seats):
    """Return the seat name for ``row`` from ``seats``, or None when nothing fits.

    The pinned seat is used when it is free. Otherwise, among free seats whose rating
    is at least the row's need, pick the lowest cost, then the lowest rating (so the
    strong seats stay free for harder rows), then the name. Returns None if no free
    seat fits.
    """
    need = int(row.get('need', 0) or 0)
    pinned = row.get('pinned')

    if pinned is not None:
        for seat in seats:
            if seat.get('name') == pinned and _free(seat):
                return pinned

    candidates = [s for s in seats if _fits(s, need)]
    if not candidates:
        return None
    chosen = min(candidates, key=lambda s: (
        float(s.get('cost', 0.0) or 0.0),
        int(s.get('rating', 0) or 0),
        str(s.get('name', '')),
    ))
    return chosen.get('name')


def route_all(rows, seats):
    """Map each row id to a seat name (or None), highest need first, one seat per row."""
    working = [dict(s) for s in seats]
    result = {}
    ordered = sorted(rows, key=lambda r: -int(r.get('need', 0) or 0))
    for row in ordered:
        name = route(row, working)
        result[row.get('id')] = name
        if name is not None:
            for seat in working:
                if seat.get('name') == name:
                    seat['busy'] = True
    return result
