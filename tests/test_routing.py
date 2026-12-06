from superleader import routing


def _seat(name, rating, cost, busy=False):
    return {"name": name, "rating": rating, "cost": cost, "busy": busy}


def test_pinned_seat_used_when_free():
    row = {"id": "r1", "need": 5, "pinned": "b"}
    seats = [_seat("a", 5, 1.0), _seat("b", 5, 10.0)]
    assert routing.route(row, seats) == "b"


def test_pinned_seat_busy_falls_through():
    row = {"id": "r1", "need": 5, "pinned": "b"}
    seats = [_seat("a", 5, 1.0), _seat("b", 5, 10.0, busy=True)]
    assert routing.route(row, seats) == "a"


def test_lowest_cost_among_free_fitting():
    row = {"id": "r1", "need": 5, "pinned": None}
    seats = [_seat("a", 5, 5.0), _seat("b", 5, 2.0)]
    assert routing.route(row, seats) == "b"


def test_tie_cost_picks_lowest_rating():
    row = {"id": "r1", "need": 5, "pinned": None}
    seats = [_seat("a", 5, 3.0), _seat("b", 9, 3.0)]
    assert routing.route(row, seats) == "a"


def test_tie_cost_and_rating_picks_name():
    row = {"id": "r1", "need": 5, "pinned": None}
    seats = [_seat("b", 5, 3.0), _seat("a", 5, 3.0)]
    assert routing.route(row, seats) == "a"


def test_none_when_no_free_seat_fits():
    row = {"id": "r1", "need": 5, "pinned": None}
    seats = [_seat("a", 3, 1.0), _seat("b", 5, 1.0, busy=True)]
    assert routing.route(row, seats) is None


def test_route_all_highest_need_first():
    rows = [
        {"id": "low", "need": 1, "pinned": None},
        {"id": "high", "need": 9, "pinned": None},
    ]
    seats = [_seat("strong", 9, 1.0), _seat("weak", 1, 5.0)]
    result = routing.route_all(rows, seats)
    assert result == {"high": "strong", "low": "weak"}


def test_route_all_each_seat_at_most_once():
    rows = [
        {"id": "r1", "need": 1, "pinned": None},
        {"id": "r2", "need": 1, "pinned": None},
    ]
    seats = [_seat("a", 5, 1.0)]
    result = routing.route_all(rows, seats)
    assert list(result.values()).count("a") == 1
    assert None in result.values()
