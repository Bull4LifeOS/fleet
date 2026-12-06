"""superleader.routing - route a row to the cheapest seat strong enough for it.

A seat is a dict: {'name': str, 'rating': int, 'cost': float (per hour), 'busy': bool}.
A row is a dict: {'id': str, 'need': int (the rating it needs), 'pinned': name or None}.

The rule keeps strong seats free for hard rows: among the seats that can do a row, pick the
cheapest, and on a cost tie the weakest that still fits, then the name. A pinned row goes
to its pinned seat when that seat is free. ``route_all`` assigns rows highest-need first so
a hard row is never left without a seat a softer row took.
"""


def _free(seat):
    if not isinstance(seat, dict):
        return False
    return not bool(seat.get('busy'))


def _fits(seat, need):
    if not isinstance(seat, dict):
        return False
    try:
        need = int(need) if need is not None else 0
    except (TypeError, ValueError):
        need = 0
    return _free(seat) and int(seat.get('rating', 0) or 0) >= need


def route(row, seats):
    """Return the seat name for ``row`` from ``seats``, or None when nothing fits.

    The pinned seat is used when it is free. Otherwise, among free seats whose rating
    is at least the row's need, pick the lowest cost, then the lowest rating (so the
    strong seats stay free for harder rows), then the name. Returns None if no free
    seat fits.
    """
    if not isinstance(row, dict):
        row = {} if row is None else {"id": row}
    if not seats:
        return None
    seats = list(seats)

    try:
        need = int(row.get('need', 0) or 0)
    except (TypeError, ValueError):
        need = 0
    pinned = row.get('pinned')

    if pinned is not None:
        for seat in seats:
            if isinstance(seat, dict) and seat.get('name') == pinned and _free(seat):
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
    if not seats:
        seats = []
    if not rows:
        rows = []
    working = [dict(s) for s in seats if isinstance(s, dict)]
    result = {}
    ordered = sorted(rows, key=lambda r: -int((r.get('need', 0) if isinstance(r, dict) else 0) or 0))
    for row in ordered:
        name = route(row, working)
        rid = row.get('id') if isinstance(row, dict) else row
        result[rid] = name
        if name is not None:
            for seat in working:
                if seat.get('name') == name:
                    seat['busy'] = True
    return result
