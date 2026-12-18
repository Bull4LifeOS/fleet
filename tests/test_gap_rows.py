"""SL-H: self-mined rows need live grounding, disjoint scope, and a real control."""

import importlib


_COUNTER_NAMES = {
    "mined",
    "no_grounding",
    "artifact_passes",
    "scope_overlap",
    "known_bad_accepted",
    "claims_refused",
}


def _module():
    """Import lazily so the pre-implementation red names the missing module."""
    return importlib.import_module("superleader.gap_rows")


def _done_check(candidate):
    """Pass only a repaired candidate, so the untouched known-bad case refuses."""
    return bool(candidate.get("fixed"))


def _known_bad():
    """Return one frozen DONE WHEN control in the kit's established case shape."""
    return {
        "id": "untouched-candidate",
        "input": {"args": [{"fixed": False}], "kwargs": {}},
        "expect": "refuse",
    }


def _gap(name, artifact=None, files=None, **changes):
    """Build one complete proposal, leaving artifact absent when none is supplied."""
    gap = {
        "title": name,
        "intent": "Repair the measured gap named by " + name,
        "done_when": ["The grounding artifact fails before and passes after repair"],
        "files": list(files or [name + ".py"]),
        "check": _done_check,
        "known_bad": _known_bad(),
    }
    if artifact is not None:
        gap["artifact"] = artifact
    gap.update(changes)
    return gap


def test_propose_admits_three_of_fifteen_grounded_gaps_and_refuses_the_rest_with_reasons():
    """The quality gate keeps only the three live, grounded, disjoint candidates."""
    gap_rows = _module()
    gap_rows.reset_counters()
    ungrounded = [_gap("ungrounded-%d" % index) for index in range(5)]
    passing = [
        _gap("passing-%d" % index, artifact=lambda: True)
        for index in range(4)
    ]
    overlapping = [
        _gap(
            "overlap-%d" % index,
            artifact=lambda: False,
            files=["./occupied.py", "overlap-%d.py" % index],
        )
        for index in range(3)
    ]
    grounded = [
        _gap("grounded-%d" % index, artifact=lambda: False)
        for index in range(3)
    ]
    groups = [ungrounded, passing, overlapping, grounded]
    gaps = [gap for group in groups for gap in group]
    open_rows = [{"id": "already-open", "files": ["occupied.py (new)"]}]

    results = [gap_rows.propose(gap, open_rows=open_rows, now=100) for gap in gaps]

    assert [result["refusal"] for result in results] == (
        ["no_grounding"] * 5
        + ["artifact_passes"] * 4
        + ["scope_overlap"] * 3
        + [None] * 3
    )
    assert sum(result["row"] is not None for result in results) == 3
    assert all(result["row"] is None for result in results[:12])
    for gap, result in zip(grounded, results[12:]):
        row = result["row"]
        assert result == {"row": row, "refusal": None}
        assert row["title"] == gap["title"]
        assert row["intent"] == gap["intent"]
        assert row["done_when"] == gap["done_when"]
        assert row["files"] == gap["files"]
        assert row["check"] is gap["check"]
        assert row["known_bad"] == gap["known_bad"]
        assert row["grounding"] is gap["artifact"]
    assert gap_rows.counters() == {
        "mined": 3,
        "no_grounding": 5,
        "artifact_passes": 4,
        "scope_overlap": 3,
        "known_bad_accepted": 0,
        "claims_refused": 0,
    }


def test_claimable_rechecks_the_artifact_and_refuses_once_it_passes():
    """A row minted on red evidence cannot be claimed after that evidence turns green."""
    gap_rows = _module()
    gap_rows.reset_counters()
    state = {"repaired": False}

    def artifact():
        """Read live repair state rather than freezing the proposal-time verdict."""
        return state["repaired"]

    row = gap_rows.propose(_gap("live", artifact=artifact))["row"]
    assert gap_rows.claimable(row, now=101) == {"claimable": True, "reason": None}

    state["repaired"] = True
    assert gap_rows.claimable(row, now=102) == {
        "claimable": False,
        "reason": "artifact_passes",
    }
    assert gap_rows.counters()["artifact_passes"] == 1
    assert gap_rows.counters()["claims_refused"] == 1


def test_claimable_refuses_a_done_when_check_that_accepts_known_bad():
    """A vacuous acceptance check makes the row unclaimable even while its artifact fails."""
    gap_rows = _module()
    gap_rows.reset_counters()
    row = gap_rows.propose(
        _gap("vacuous", artifact=lambda: False, check=lambda candidate: True)
    )["row"]

    assert gap_rows.claimable(row) == {
        "claimable": False,
        "reason": "known_bad_accepted",
    }
    assert gap_rows.counters()["known_bad_accepted"] == 1
    assert gap_rows.counters()["claims_refused"] == 1
    assert gap_rows.counters()["artifact_passes"] == 0


def test_claimable_fails_closed_when_the_done_when_check_errors():
    """A broken control is not proof that DONE WHEN can refuse known-bad work."""
    gap_rows = _module()
    gap_rows.reset_counters()

    def broken(candidate):
        """Simulate a check whose own failure prevents a trustworthy verdict."""
        raise RuntimeError("broken control")

    row = gap_rows.propose(_gap("broken", artifact=lambda: False, check=broken))["row"]
    assert gap_rows.claimable(row)["reason"] == "known_bad_accepted"


def test_gate_spec_grounding_replays_frozen_input_on_every_claim():
    """A module/function artifact remains executable without a callable in the row."""
    gap_rows = _module()
    gap_rows.reset_counters()
    gate = {"module": "zombie", "function": "gate"}
    artifact = {
        "gate": gate,
        "input": {
            "args": [{"state": "idle", "open_rows": 1, "now": 1}],
            "kwargs": {},
        },
    }
    row = gap_rows.propose(_gap("spec", artifact=artifact))["row"]

    assert row["grounding"] == gate
    assert row["grounding_input"] == artifact["input"]
    assert gap_rows.claimable(row, now=2)["claimable"] is True

    row["grounding_input"]["args"][0]["state"] = "working"
    assert gap_rows.claimable(row, now=3) == {
        "claimable": False,
        "reason": "artifact_passes",
    }


def test_now_is_forwarded_only_to_a_callable_that_declares_it():
    """Clock-aware artifacts receive the caller's clock; zero-argument checks still run."""
    gap_rows = _module()
    gap_rows.reset_counters()
    seen = []

    def artifact(now=None):
        """Record the injected clock while continuing to ground a live failure."""
        seen.append(now)
        return False

    row = gap_rows.propose(_gap("clock", artifact=artifact), now=123)["row"]
    assert seen == [123]
    assert gap_rows.claimable(row, now=456)["claimable"] is True
    assert seen == [123, 456]


def test_done_alias_and_explicit_done_check_are_preserved_for_claims():
    """Parsed brief fields and a separate board CHECK string still yield a live row."""
    gap_rows = _module()
    gap_rows.reset_counters()
    gap = _gap("aliases", artifact=lambda: False, check="python -m pytest -q")
    gap["done"] = gap.pop("done_when")
    gap["done_check"] = _done_check

    row = gap_rows.propose(gap)["row"]

    assert row["done_when"] == gap["done"]
    assert row["check"] == "python -m pytest -q"
    assert row["done_check"] is _done_check
    assert gap_rows.claimable(row)["claimable"] is True


def test_malformed_gate_specs_and_unexecutable_artifacts_have_no_grounding():
    """A partial spec or prose artifact is not an executable failing artifact."""
    gap_rows = _module()
    gap_rows.reset_counters()
    for artifact in ({"module": "zombie"}, {"function": "gate"}, "failing log"):
        assert gap_rows.propose(_gap("bad-spec", artifact=artifact)) == {
            "row": None,
            "refusal": "no_grounding",
        }
    assert gap_rows.counters()["no_grounding"] == 3
    assert gap_rows.counters()["mined"] == 0


def test_counters_are_zero_filled_independent_and_resettable():
    """Telemetry exposes every reason without letting callers edit module state."""
    gap_rows = _module()
    gap_rows.reset_counters()
    empty = gap_rows.counters()
    assert set(empty) == _COUNTER_NAMES
    assert all(value == 0 for value in empty.values())

    gap_rows.propose(_gap("one", artifact=lambda: False))
    snapshot = gap_rows.counters()
    snapshot["mined"] = 99
    assert gap_rows.counters()["mined"] == 1

    gap_rows.reset_counters()
    assert gap_rows.counters() == empty
