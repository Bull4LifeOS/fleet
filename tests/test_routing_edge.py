"""Edge-case tests for superleader.routing: messy input must route, never crash.

The module ships to new users feeding it real repositories: empty boards, missing keys,
wrong types, unicode titles, Windows-style paths, a board read that fails. A test that
pinned a bug found while hardening says so in its docstring.
"""

from superleader import routing


def _seat(name, rating, cost, busy=False):
    return {"name": name, "rating": rating, "cost": cost, "busy": busy}


class UnreadableBoard:
    """A seats collection that fails while it is read, the way a failed fetch of a
    board would; stands in for an I/O or network blow-up with no real network."""

    def __iter__(self):
        raise RuntimeError("i/o failed reading the board")


class UnreadableSeat(dict):
    """A seat whose every field read fails, the way a lazy seat whose blob read is down does."""

    def get(self, key, default=None):
        raise RuntimeError("i/o failed reading the seat")


class UnreadableCostSeat(dict):
    """A seat that reads fine except its cost, which fails like an unavailable blob."""

    def get(self, key, default=None):
        if key == "cost":
            raise RuntimeError("i/o failed reading the cost")
        return dict.get(self, key, default)


def test_empty_and_missing_inputs_route_no_one():
    row = {"id": "r", "need": 1, "pinned": None}
    assert routing.route(row, []) is None
    assert routing.route(row, None) is None
    assert routing.route(row, ()) is None
    assert routing.route(None, None) is None
    assert routing.route({}, []) is None
    assert routing.route_all([], None) == {}
    assert routing.route_all(None, []) == {}
    assert routing.route_all(None, None) == {}
    assert routing.route_all({}, {}) == {}
    # an empty board still routes every row to nobody, never crashing
    assert routing.route_all([row], []) == {"r": None}


def test_wrong_row_types_become_id_only_rows():
    seats = [_seat("a", 5, 1.0), _seat("b", 5, 2.0)]
    assert routing.route("r1", seats) == "a"
    assert routing.route(7, seats) == "a"
    assert routing.route_all(["x", 7], [seats[0]]) == {"x": "a", 7: None}


def test_seat_with_unreadable_rating_is_treated_as_unfit():
    """FOUND BUG: a seat with a junk rating (``rating: "expert"``) raised ValueError out
    of ``int()``; now an unreadable rating counts as 0, so the seat cannot take a row."""
    row = {"id": "r", "need": 1, "pinned": None}
    assert routing.route(row, [_seat("junk", "expert", 1.0)]) is None
    assert routing.route(row, [_seat("list", [5], 1.0)]) is None
    # a good seat beside the junk one still gets the row
    assert routing.route(row, [_seat("junk", {"r": 5}, 1.0), _seat("good", 5, 2.0)]) == "good"


def test_seat_with_unreadable_cost_ranks_unknown_not_cheapest():
    """FOUND BUG: a seat with a junk cost (``cost: "cheap!"``) raised ValueError out of
    ``float()``, crashing the routing; an unreadable cost is unknown, so that seat sorts
    last and never wins a row by accident."""
    row = {"id": "r", "need": 5, "pinned": None}
    seats = [_seat("junk", 5, "cheap!"), _seat("known", 5, 2.0)]
    assert routing.route(row, seats) == "known"
    assert routing.route(row, [_seat("list", 5, [1.0]), _seat("known", 5, 2.0)]) == "known"
    # the only seat on the board is still used when its cost cannot be read
    assert routing.route(row, [_seat("only", 5, "cheap!")]) == "only"


def test_missing_or_none_cost_still_means_free():
    """Reading kept: a missing or None cost is 0.0, so such a seat is the cheapest."""
    row = {"id": "r", "need": 5, "pinned": None}
    assert routing.route(row, [_seat("none", 5, None), _seat("priced", 5, 2.0)]) == "none"
    assert routing.route(row, [{"name": "absent", "rating": 5, "busy": False}, _seat("priced", 5, 2.0)]) == "absent"


def test_infinite_need_and_rating_do_not_overflow():
    """FOUND BUG: ``need: float('inf')`` (and an infinite rating) raised OverflowError
    out of ``int()``, which is not a ValueError; an unreadable number now follows the
    module's convention of counting as 0."""
    assert routing.route({"id": "r", "need": float("inf")}, [_seat("a", 5, 1.0)]) == "a"
    assert routing.route({"id": "r", "need": 0}, [_seat("a", float("inf"), 1.0)]) == "a"
    assert routing.route_all([{"id": "r", "need": float("inf")}], [_seat("a", 5, 1.0)]) == {"r": "a"}


def test_non_iterable_seats_and_rows_are_treated_as_empty():
    """FOUND BUG: ``route(row, 42)`` and ``route_all(rows, 42)`` raised TypeError out of
    ``list()``/``sorted()``; a seats or rows value of the wrong type is no seats/rows,
    so every row routes to nobody instead of the whole mapping being lost."""
    row = {"id": "r", "need": 1, "pinned": None}
    assert routing.route(row, 42) is None
    assert routing.route(row, 3.5) is None
    assert routing.route_all([row], 42) == {"r": None}
    assert routing.route_all(42, [_seat("a", 5, 1.0)]) == {}
    assert routing.route_all(42, 42) == {}


def test_route_all_row_with_unreadable_need_does_not_break_the_sort():
    """FOUND BUG: a row like ``{"id": "a", "need": "high"}`` raised ValueError inside the
    ``sorted()`` key; an unreadable need counts as 0 and the rows still route."""
    rows = [{"id": "hard", "need": "high"}, {"id": "soft", "need": 1}]
    result = routing.route_all(rows, [_seat("strong", 9, 1.0), _seat("weak", 1, 5.0)])
    assert result == {"soft": "strong", "hard": "weak"}


def test_route_all_unhashable_row_id_is_keyed_by_its_text():
    """FOUND BUG: a row that is not a dict and not hashable (a bare list) raised
    ``TypeError: unhashable type`` when keying the result; such an id is keyed by its
    text so the row is still routed."""
    result = routing.route_all([["weird"], "ok"], [_seat("a", 5, 1.0)])
    assert set(result) == {"['weird']", "ok"}
    assert result["['weird']"] == "a"
    assert result["ok"] is None
    # a dict row whose id is itself a list is keyed the same way
    nested = routing.route_all([{"id": ["n"], "need": 1}], [_seat("a", 5, 1.0)])
    assert nested == {"['n']": "a"}


def test_board_that_fails_while_read_counts_as_no_seats():
    """FOUND BUG: a seats collection whose iteration raised (here ``RuntimeError("i/o
    failed reading the board")`` faking a failed board read, no real network) propagated
    out of ``route``/``route_all``; a board that cannot be read is no board."""
    row = {"id": "r", "need": 1, "pinned": None}
    assert routing.route(row, UnreadableBoard()) is None
    assert routing.route_all([row], UnreadableBoard()) == {"r": None}
    # a board that dies mid-stream is discarded whole, not trusted half-read
    def half_board():
        yield _seat("a", 5, 1.0)
        raise RuntimeError("i/o failed reading the board")

    assert routing.route(row, half_board()) is None
    assert routing.route_all([row], half_board()) == {"r": None}


def test_seat_whose_fields_fail_to_read_is_skipped():
    """FOUND BUG: a seat whose field read raised propagated out of ``route`` (from the
    pinned check, from ``_fits`` and from the ranking key); such a seat is skipped or
    ranks last, and a healthy seat beside it still gets the row."""
    row = {"id": "r", "need": 5, "pinned": None}
    healthy = _seat("healthy", 5, 2.0)
    assert routing.route(row, [UnreadableSeat(name="x", rating=5, busy=False), healthy]) == "healthy"
    assert routing.route({"id": "r", "need": 5, "pinned": "x"}, [UnreadableSeat(name="x", rating=5, busy=False), healthy]) == "healthy"
    assert routing.route(row, [UnreadableSeat(name="x", rating=5, busy=False)]) is None
    # a seat that reads fine except its cost is kept, but ranks last
    assert routing.route(row, [UnreadableCostSeat(name="unknown-cost", rating=5, busy=False), healthy]) == "healthy"


def test_unicode_row_ids_and_seat_names_round_trip():
    row = {"id": "行-1", "need": 1, "pinned": "座席-á"}
    seats = [_seat("座席-b", 1, 1.0), _seat("座席-á", 1, 1.0)]
    assert routing.route(row, seats) == "座席-á"
    result = routing.route_all([row], [_seat("座席-b", 1, 1.0)])
    assert list(result) == ["行-1"]
    # a tie on cost and rating still breaks by name, by code point: 'b' (U+0062) before 'á' (U+00E1)
    tie = [_seat("á", 1, 1.0), _seat("b", 1, 1.0)]
    assert routing.route({"id": "行-2", "need": 1, "pinned": None}, tie) == "b"
    # a busy pinned unicode seat hands the row to the tie-break winner instead
    assert routing.route(row, [_seat("座席-á", 1, 1.0, busy=True), _seat("座席-b", 1, 1.0)]) == "座席-b"


def test_very_long_strings_round_trip_without_truncation():
    long_name = "seat-" + "x" * 100_000
    long_id = "row-" + "y" * 100_000
    row = {"id": long_id, "need": 1, "pinned": None}
    seats = [_seat(long_name, 5, 1.0)]
    assert routing.route(row, seats) == long_name
    assert routing.route_all([row], seats) == {long_id: long_name}
    # a pinned long name still matches, and a busy one still falls through
    pinned_row = {"id": long_id, "need": 1, "pinned": long_name}
    assert routing.route(pinned_row, seats) == long_name
    assert routing.route(pinned_row, [_seat(long_name, 5, 1.0, busy=True), _seat("short", 5, 1.0)]) == "short"


def test_windows_style_paths_are_opaque_strings():
    row_id = "C:\\burst\\work\\t_261208053339da5613"
    seat_name = "D:\\seats\\git19\\strong"
    pinned = "\\\\fileserver\\share\\seats\\git19"
    row = {"id": row_id, "need": 5, "pinned": pinned}
    seats = [_seat(seat_name, 5, 1.0), _seat(pinned, 9, 3.0)]
    # a pinned seat named like a UNC path is found, win or lose, with backslashes intact
    assert routing.route(row, seats) == pinned
    assert routing.route(row, [_seat(pinned, 9, 3.0, busy=True), _seat(seat_name, 5, 1.0)]) == seat_name
    # paths round-trip as ids and names; nothing is normalised or split on the backslash
    result = routing.route_all([{"id": row_id, "need": 1, "pinned": None}], [_seat(seat_name, 5, 1.0)])
    assert result == {row_id: seat_name}
    assert "\\" in routing.route({"id": "r", "need": 1}, [_seat("..\\a", 1, 1.0), _seat("..\\b", 1, 1.0)])


def test_boundary_rating_and_truthy_busy_values():
    row0 = {"id": "r", "need": 0, "pinned": None}
    assert routing.route(row0, [_seat("zero", 0, 1.0)]) == "zero"
    assert routing.route({"id": "r", "need": 5, "pinned": None}, [_seat("exact", 5, 1.0)]) == "exact"
    assert routing.route({"id": "r", "need": 5, "pinned": None}, [_seat("short", 4, 1.0)]) is None
    row1 = {"id": "r", "need": 1, "pinned": None}
    assert routing.route(row1, [_seat("busy_text", 1, 1.0, busy="yes")]) is None
    assert routing.route(row1, [_seat("busy_count", 1, 1.0, busy=7)]) is None
    assert routing.route(row1, [_seat("idle_text", 1, 1.0, busy="")]) == "idle_text"
    assert routing.route(row1, [_seat("idle_empty_list", 1, 1.0, busy=[])]) == "idle_empty_list"


def test_blank_or_absent_pin_falls_through_to_candidates():
    seats = [_seat("a", 5, 1.0), _seat("b", 5, 2.0)]
    assert routing.route({"id": "r", "need": 5, "pinned": ""}, seats) == "a"
    assert routing.route({"id": "r", "need": 5, "pinned": "ghost"}, seats) == "a"
    assert routing.route({"id": "r", "need": 5, "pinned": None}, seats) == "a"


def test_seats_list_with_junk_entries_ignores_them():
    row = {"id": "r", "need": 5, "pinned": None}
    junk = [None, 7, "seat", ["name", 5], {"no": "name"}]
    assert routing.route(row, junk) is None
    assert routing.route(row, junk + [_seat("good", 5, 1.0)]) == "good"
    assert routing.route_all([row], junk) == {"r": None}
    assert routing.route_all([row], junk + [_seat("good", 5, 1.0)]) == {"r": "good"}


def test_string_and_bool_numbers_are_read_as_numbers():
    row = {"id": "r", "need": 5, "pinned": None}
    assert routing.route(row, [_seat("text_rating", "5", 1.0)]) == "text_rating"
    # a fractional rating still floors: int(4.7) == 4 is one short of need 5
    assert routing.route(row, [_seat("float_rating", 4.7, 1.0)]) is None
    assert routing.route({"id": "r", "need": 4, "pinned": None}, [_seat("float_rating", 4.7, 1.0)]) == "float_rating"
    # a bool cost is 1.0, and bool needs and ratings are 0 or 1
    assert routing.route({"id": "r", "need": 1, "pinned": None}, [_seat("bool_cost", 5, True), _seat("half", 5, 0.5)]) == "half"
    assert routing.route({"id": "r", "need": True, "pinned": None}, [_seat("one", 1, 1.0), _seat("zero", 0, 0.5)]) == "one"