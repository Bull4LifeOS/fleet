"""K4 area shards: coordinator span, silent-lead fallback, and shard measures."""

import math

import pytest

from superleader.board import BoardError
from superleader.shards import Shard


def _row(number, area="engine", score=None, files=None):
    """Make one ranked row with a unique, explicit write scope by default."""
    return {
        "id": "row-%02d" % number,
        "area": area,
        "score": number if score is None else score,
        "cost": 1,
        "files": files or ["area/row-%02d.py" % number],
    }


def _board_claims():
    """Return an in-memory exclusive-claim adapter and its authoritative state."""
    claims = {}

    def claim(row_id, builder):
        if row_id in claims:
            raise BoardError(409, "already claimed")
        claims[row_id] = builder
        return {"id": row_id, "claimed_by": builder}

    return claims, claim


def _mark_claimed(rows, assignment):
    """Reflect a successful adapter call in the board snapshot used by the next call."""
    for row in rows:
        if row["id"] == assignment["id"]:
            row["claimed_by"] = assignment["builder"]
            row["status"] = "claimed"


def test_span_eight_overflow_self_dispatches_all_twenty_rows_without_idle():
    """The research red-first case: rows 9-20 leave the silent coordinator's span."""
    shard = Shard("engine", timeout=5)
    rows = [_row(number, score=100 - number) for number in range(20)]
    claims, claim = _board_claims()

    coordinated = shard.coordinate(
        rows, ["builder-%02d" % number for number in range(20)], claim
    )
    assert [assignment["id"] for assignment in coordinated] == [
        "row-%02d" % number for number in range(8)
    ]
    assert all(assignment["via"] == "coordinator" for assignment in coordinated)
    for assignment in coordinated:
        _mark_claimed(rows, assignment)

    overflow = []
    for number in range(8, 20):
        assignment = shard.self_dispatch(
            rows,
            "builder-%02d" % number,
            now=10,
            coordinator_answered_at=4,
            claim=claim,
        )
        assert assignment is not None
        assert assignment["via"] == "self"
        overflow.append(assignment)
        _mark_claimed(rows, assignment)

    assert [assignment["id"] for assignment in overflow] == [
        "row-%02d" % number for number in range(8, 20)
    ]
    assert len(claims) == 20
    assert shard.counters() == {
        "idle_waits": 0,
        "duplicate_claims": 0,
        "overlapping_scopes": 0,
    }


def test_coordinator_span_is_configurable():
    """A measured shard can choose a smaller span without changing the default."""
    shard = Shard("engine", span=2)
    rows = [_row(1), _row(2), _row(3)]
    claims, claim = _board_claims()

    assignments = shard.coordinate(rows, ["a", "b", "c"], claim)

    assert [assignment["id"] for assignment in assignments] == ["row-03", "row-02"]
    assert len(claims) == 2


def test_self_dispatch_waits_until_timeout_then_takes_top_ranked_row_in_its_area():
    """A live coordinator keeps builders waiting; silence releases only local ranked work."""
    shard = Shard("engine", timeout=5)
    rows = [
        _row(1, score=1),
        _row(2, score=9),
        _row(3, area="docs", score=1000),
        dict(_row(4, score=100), blocked=True),
    ]
    claims, claim = _board_claims()

    early = shard.self_dispatch(
        rows, "builder", now=5, coordinator_answered_at=1, claim=claim
    )
    assert early is None
    assert claims == {}
    assert shard.counters()["idle_waits"] == 1

    assignment = shard.self_dispatch(
        rows, "builder", now=6, coordinator_answered_at=1, claim=claim
    )
    assert assignment == {"id": "row-02", "builder": "builder", "via": "self"}


def test_no_coordinator_answer_is_already_a_fallback_condition():
    """A coordinator that has never answered must not strand an idle builder."""
    shard = Shard("docs", timeout=60)
    claims, claim = _board_claims()

    assignment = shard.self_dispatch(
        [_row(1, area="docs")],
        "builder",
        now=0,
        coordinator_answered_at=None,
        claim=claim,
    )

    assert assignment["id"] == "row-01"
    assert assignment["via"] == "self"


def test_stale_second_claim_is_refused_and_counted_once():
    """Two builders reading one stale snapshot exercise the board's atomic claim verdict."""
    shard = Shard("engine", timeout=0)
    rows = [_row(1)]
    claims, claim = _board_claims()

    first = shard.self_dispatch(
        rows, "first", now=1, coordinator_answered_at=None, claim=claim
    )
    second = shard.self_dispatch(
        rows, "second", now=1, coordinator_answered_at=None, claim=claim
    )

    assert first["id"] == "row-01"
    assert second is None
    assert claims == {"row-01": "first"}
    assert shard.counters()["duplicate_claims"] == 1
    assert shard.counters()["idle_waits"] == 0


def test_non_duplicate_board_failure_is_not_misreported_as_a_duplicate():
    """Only an exclusive-claim conflict increments the duplicate measure."""
    shard = Shard("engine", timeout=0)

    def unavailable(_row_id, _builder):
        raise BoardError(503, "unavailable")

    with pytest.raises(BoardError):
        shard.self_dispatch(
            [_row(1)], "builder", now=1, coordinator_answered_at=None, claim=unavailable
        )
    assert shard.counters()["duplicate_claims"] == 0


def test_self_dispatch_serializes_an_overlapping_top_ranked_scope():
    """The top row waits rather than letting a lower row bypass its file conflict."""
    shard = Shard("engine", timeout=0)
    active = dict(_row(1, files=["engine/shared.py"]), claimed_by="holder")
    conflicting = _row(2, score=20, files=["engine/shared.py"])
    disjoint = _row(3, score=10, files=["engine/other.py"])
    claims, claim = _board_claims()

    assignment = shard.self_dispatch(
        [active, conflicting, disjoint],
        "builder",
        now=1,
        coordinator_answered_at=None,
        claim=claim,
    )

    assert assignment is None
    assert claims == {}
    assert shard.counters() == {
        "idle_waits": 1,
        "duplicate_claims": 0,
        "overlapping_scopes": 1,
    }


def test_coordinator_skips_overlap_and_dispatches_next_disjoint_scope():
    """A coordinator batch runs disjoint work while leaving the conflicting row queued."""
    shard = Shard("engine")
    active = dict(_row(1, files=["engine/shared.py"]), claimed_by="holder")
    conflicting = _row(2, score=20, files=["./engine/shared.py"])
    disjoint = _row(3, score=10, files=["engine/other.py"])
    claims, claim = _board_claims()

    assignments = shard.coordinate([active, conflicting, disjoint], ["builder"], claim)

    assert [assignment["id"] for assignment in assignments] == ["row-03"]
    assert claims == {"row-03": "builder"}
    assert shard.counters()["overlapping_scopes"] == 1


def test_empty_shard_counts_an_idle_wait_without_a_claim():
    """No unclaimed local row is an idle wait, never a fabricated dispatch."""
    shard = Shard("engine", timeout=0)
    claims, claim = _board_claims()
    other_area = _row(1, area="site")

    assignment = shard.self_dispatch(
        [other_area], "builder", now=1, coordinator_answered_at=None, claim=claim
    )

    assert assignment is None
    assert claims == {}
    assert shard.counters()["idle_waits"] == 1


def test_counter_snapshots_are_independent_per_area_shard():
    """One area's conflicts cannot contaminate another area's measurements."""
    engine = Shard("engine", timeout=0)
    docs = Shard("docs", timeout=0)
    claims, claim = _board_claims()
    engine.self_dispatch(
        [], "builder", now=1, coordinator_answered_at=None, claim=claim
    )

    snapshot = engine.counters()
    snapshot["idle_waits"] = 99

    assert engine.counters()["idle_waits"] == 1
    assert docs.counters() == {
        "idle_waits": 0,
        "duplicate_claims": 0,
        "overlapping_scopes": 0,
    }


@pytest.mark.parametrize("span", [0, -1, 1.5, True, "8", math.inf])
def test_span_must_be_a_positive_finite_integer(span):
    """Invalid span configuration fails explicitly instead of silently uncapping a lead."""
    with pytest.raises(ValueError):
        Shard("engine", span=span)


@pytest.mark.parametrize("timeout", [-1, math.nan, math.inf, "5"])
def test_timeout_must_be_a_finite_nonnegative_number(timeout):
    """The silence window is numeric so its boundary is deterministic."""
    with pytest.raises(ValueError):
        Shard("engine", timeout=timeout)
