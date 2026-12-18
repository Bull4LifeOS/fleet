"""superleader.routing - route a row to the cheapest seat strong enough for it.

A seat is a dict: {'name': str, 'rating': int, 'cost': float (per hour), 'busy': bool}.
A row is a dict: {'id': str, 'need': int (the rating it needs), 'pinned': name or None}.

The rule keeps strong seats free for hard rows: among the seats that can do a row, pick the
cheapest, and on a cost tie the weakest that still fits, then the name. A pinned row goes
to its pinned seat when that seat is free. ``route_all`` assigns rows highest-need first so
a hard row is never left without a seat a softer row took.

Messy input is treated as absent, never fatal: a lead agent routing a user's repository
meets empty boards, wrong types, unparseable numbers and collections that cannot be read,
and must route (or route no one) instead of crashing on them.
An optional ``row['envelope']`` is validated by :mod:`superleader.state_admission`
before its pin can steer routing. A quarantined envelope falls through to normal
candidate ranking; a bare pin without an envelope keeps the legacy behavior.
"""

import time

from superleader import state_admission


def _as_int(value, default=0):
    """``value`` as an int, or ``default`` when it cannot be read: None, junk, a float out of int range."""
    try:
        return int(value) if value is not None else default
    except (TypeError, ValueError, OverflowError):
        return default


def _as_float(value, default=0.0):
    """``value`` as a float, or ``default`` when it cannot be read: None, junk, a number out of float range."""
    try:
        return float(value) if value is not None else default
    except (TypeError, ValueError, OverflowError):
        return default


def _as_list(value):
    """``value`` copied into a list, or [] when it is None or cannot be iterated.

    A seats collection that is not iterable at all, or a lazy one that fails while it is
    read (a board fetch that dies mid-stream), counts as no seats: routing to a half-read
    board is worse than routing to none, and neither may crash the run.
    """
    if value is None:
        return []
    try:
        return list(value)
    except Exception:
        return []


def _free(seat):
    if not isinstance(seat, dict):
        return False
    return not bool(seat.get('busy'))


def _fits(seat, need):
    if not isinstance(seat, dict):
        return False
    return _free(seat) and _as_int(seat.get('rating', 0)) >= _as_int(need)


def _seat_key(seat):
    """(cost, rating, name) ranking key for one candidate seat.

    A missing or None cost means free (0.0), the cheap-first reading unchanged; a cost
    that cannot be read as a number is unknown, so the seat sorts last instead of winning
    by accident or crashing. A seat whose fields cannot be read at all also sorts last.
    """
    try:
        raw = seat.get('cost', 0.0)
        cost = 0.0 if raw is None else _as_float(raw, default=float('inf'))
        return (cost, _as_int(seat.get('rating', 0)), str(seat.get('name', '')))
    except Exception:
        return (float('inf'), 0, '')


def _admitted_pin(row, now, versions, check):
    """Return a usable pin, or None when its optional envelope is quarantined.

    No envelope is the legacy bare-pin path and performs no admission work. An
    envelope uses the caller's dispatch-time evidence; ``time.time()`` supplies
    the read time only when the caller did not inject one.
    """
    pinned = row.get('pinned')
    if pinned is None or 'envelope' not in row:
        return pinned
    read_at = time.time() if now is None else now
    ok, _why = state_admission.admit(row.get('envelope'), read_at, versions, check)
    return pinned if ok else None


def _route(row, seats, pinned):
    """Rank seats using an already-admitted pin, shared by route and verdict."""
    need = _as_int(row.get('need', 0))
    if pinned is not None:
        for seat in seats:
            try:
                if (isinstance(seat, dict) and seat.get('name') == pinned
                        and _free(seat)
                        and _as_int(seat.get('rating', 0)) >= need):
                    return pinned
            except Exception:
                continue

    candidates = []
    for seat in seats:
        try:
            if _fits(seat, need):
                candidates.append(seat)
        except Exception:
            continue
    if not candidates:
        return None
    chosen = min(candidates, key=_seat_key)
    return chosen.get('name')


def route(row, seats, now=None, versions=None, check=None):
    """Return the seat name for ``row`` from ``seats``, or None when nothing fits.

    The pinned seat is used when it is free, strong enough, and—when an envelope
    is present—currently admitted with ``now``, ``versions`` and ``check``.
    Otherwise, among free seats whose rating is at least the row's need, pick the
    lowest cost, then the lowest rating (so the strong seats stay free for harder
    rows), then the name. Returns None if no free seat fits, and also when the
    seats cannot be read at all; one unreadable seat is skipped, not fatal.
    """
    if not isinstance(row, dict):
        row = {} if row is None else {"id": row}
    seats = _as_list(seats)
    if not seats:
        return None
    pinned = _admitted_pin(row, now, versions, check)
    return _route(row, seats, pinned)


def verdict(row, seats, now=None, versions=None, check=None):
    """Gate a route decision: (status, reason) for ``row`` over ``seats``.

    Routes with the same optional envelope evidence as :func:`route` and refuses
    when the chosen seat is rated under the row's need while some free seat fits
    (a weak route: "below need: <name>"); otherwise passes. An admitted pinned
    seat that is free but rated under the need counts as such a weak route even
    though :func:`route` refuses to honour it, so a past weak pin is still caught.
    A quarantined pin cannot trigger that refusal. Returns ``("pass", "")`` when
    nothing fits (no seat to refuse) or the chosen seat is strong enough.
    """
    if not isinstance(row, dict):
        row = {} if row is None else {"id": row}
    seats_list = _as_list(seats)
    if not seats_list:
        return ("pass", "")
    need = _as_int(row.get('need', 0))
    pinned = _admitted_pin(row, now, versions, check)
    choice = _route(row, seats_list, pinned)

    # A free pinned seat rated under the need is a weak route when a fitting
    # free seat exists, even though route() no longer honours that pin.
    pinned_seat = None
    if pinned is not None:
        for seat in seats_list:
            try:
                if isinstance(seat, dict) and seat.get('name') == pinned and _free(seat):
                    pinned_seat = seat
                    break
            except Exception:
                continue
    if pinned_seat is not None:
        try:
            pinned_rating = _as_int(pinned_seat.get('rating', 0))
        except Exception:
            pinned_rating = 0
        if pinned_rating < need:
            for seat in seats_list:
                try:
                    if (isinstance(seat, dict) and _free(seat)
                            and _as_int(seat.get('rating', 0)) >= need):
                        return ("refuse", "below need: %s" % pinned)
                except Exception:
                    continue

    # The chosen seat itself rated under the need while a fitting free seat
    # exists (covers routes that still land on a weak seat).
    if choice is not None:
        chosen_rating = None
        for seat in seats_list:
            try:
                if isinstance(seat, dict) and seat.get('name') == choice:
                    chosen_rating = _as_int(seat.get('rating', 0))
                    break
            except Exception:
                continue
        if chosen_rating is not None and chosen_rating < need:
            for seat in seats_list:
                try:
                    if (isinstance(seat, dict) and _free(seat)
                            and _as_int(seat.get('rating', 0)) >= need):
                        return ("refuse", "below need: %s" % choice)
                except Exception:
                    continue

    return ("pass", "")


def route_all(rows, seats, now=None, versions=None, check=None):
    """Map each row id to a seat name (or None), highest need first, one seat per row.

    Optional envelope evidence is applied independently to every row. A row whose
    need cannot be read counts as need 0, and an id that cannot key a dict is keyed
    by its text: an odd row is still routed, not fatal.
    """
    working = [dict(s) for s in _as_list(seats) if isinstance(s, dict)]
    result = {}
    ordered = sorted(
        _as_list(rows),
        key=lambda r: -_as_int(r.get('need', 0) if isinstance(r, dict) else 0),
    )
    for row in ordered:
        name = route(row, working, now=now, versions=versions, check=check)
        rid = row.get('id') if isinstance(row, dict) else row
        try:
            result[rid] = name
        except TypeError:  # an id that cannot key a dict (wrong type) is keyed by its text
            result[str(rid)] = name
        if name is not None:
            for seat in working:
                if seat.get('name') == name:
                    seat['busy'] = True
    return result
