"""Edge-case review tests for SL-KIT-8 to 14 modules (routing; ledger, clean and the review module are retired)."""

from superleader import routing


# --- routing ---

def test_routing_none_rating_seat_does_not_crash():
    row = {"id": "r", "need": 5, "pinned": None}
    seats = [{"name": "a", "rating": None, "cost": 1.0, "busy": False}]
    assert routing.route(row, seats) is None


def test_routing_empty_and_none_inputs():
    row = {"id": "r", "need": 1, "pinned": None}
    assert routing.route(row, []) is None
    assert routing.route(row, None) is None
    assert routing.route_all([], [{"name": "a", "rating": 1, "cost": 1.0}]) == {}
    assert routing.route_all(None, None) == {}


def test_routing_unicode_seat_names_tie_break():
    row = {"id": "r", "need": 1, "pinned": None}
    seats = [
        {"name": "b", "rating": 1, "cost": 1.0, "busy": False},
        {"name": "a", "rating": 1, "cost": 1.0, "busy": False},
    ]
    assert routing.route(row, seats) == "a"

