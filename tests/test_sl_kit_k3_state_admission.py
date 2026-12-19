"""K3: invalid non-git state is quarantined instead of steering routing."""

from superleader import routing
from superleader import state_admission


def _seat(name, cost, rating=5):
    return {"name": name, "rating": rating, "cost": cost, "busy": False}


def _entry(**changes):
    entry = {
        "owner": "lane-a",
        "generation": 3,
        "observed_at": 10,
        "expires_at": 20,
        "deps": {"policy": 7},
        "precondition": "seat-is-eligible",
    }
    entry.update(changes)
    return entry


def _versions(**changes):
    versions = {
        "owner": "lane-a",
        "generation": 3,
        "deps": {"policy": 7},
    }
    versions.update(changes)
    return versions


def _admit(entry, **kwargs):
    args = {
        "now": 15,
        "versions": _versions(),
        "check": lambda precondition: True,
    }
    args.update(kwargs)
    return state_admission.admit(entry, **args)


def test_expired_pin_envelope_falls_back_to_cheapest_seat():
    """Removing the expiry gate makes this fail by returning the expensive pin."""
    row = {
        "id": "r",
        "need": 5,
        "pinned": "expensive",
        "envelope": _entry(observed_at=0, expires_at=1, deps={}),
    }
    seats = [_seat("cheap", 1.0), _seat("expensive", 10.0)]

    assert routing.route(row, seats) == "cheap"


def test_admit_accepts_a_current_verified_envelope():
    """Treating valid evidence as unverifiable makes this fail on the result."""
    state_admission.reset_counters()
    seen = []

    def check(precondition):
        seen.append(precondition)
        return True

    result = _admit(_entry(), check=check)

    assert result == (True, "admitted")
    assert seen == ["seat-is-eligible"]
    assert state_admission.counters()["admitted"] == 1


def test_missing_entry_and_each_required_field_are_quarantined():
    """Defaulting absent evidence would turn these quarantines into admissions."""
    state_admission.reset_counters()
    fields = ("owner", "generation", "observed_at", "expires_at", "deps", "precondition")
    entries = [None]
    for field in fields:
        entry = _entry()
        del entry[field]
        entries.append(entry)

    assert [_admit(entry) for entry in entries] == [(False, "missing")] * 7
    assert state_admission.counters()["missing"] == 7
    assert state_admission.counters()["admitted"] == 0


def test_malformed_envelope_fields_are_unverifiable():
    """Coercing malformed evidence would admit entries whose meaning is unknown."""
    bad_entries = [
        [],
        _entry(owner=""),
        _entry(generation=True),
        _entry(generation=-1),
        _entry(observed_at="10"),
        _entry(expires_at=float("nan")),
        _entry(deps=[]),
        _entry(precondition=None),
    ]

    assert [_admit(entry) for entry in bad_entries] == [(False, "unverifiable")] * len(bad_entries)


def test_impossible_times_and_now_are_unverifiable():
    """Ignoring time ordering would let future or inverted observations pass."""
    assert _admit(_entry(observed_at=16)) == (False, "unverifiable")
    assert _admit(_entry(observed_at=10, expires_at=9)) == (False, "unverifiable")
    assert _admit(_entry(), now=float("inf")) == (False, "unverifiable")
    assert _admit(_entry(), versions=None) == (False, "unverifiable")


def test_expiry_is_closed_at_expires_at_and_skips_the_precondition():
    """Using a strict-greater expiry comparison would admit at the expiry instant."""
    state_admission.reset_counters()

    def check(precondition):
        raise AssertionError("an expired precondition must not execute")

    assert _admit(_entry(), now=20, check=check) == (False, "expired")
    assert state_admission.counters()["expired"] == 1
    assert state_admission.counters()["admitted"] == 0


def test_owner_generation_and_dependency_changes_are_superseded():
    """Checking only expiry would admit all three forms of stale state."""
    state_admission.reset_counters()
    calls = []

    def check(precondition):
        calls.append(precondition)
        return True

    results = [
        _admit(_entry(), versions=_versions(owner="lane-b"), check=check),
        _admit(_entry(), versions=_versions(generation=4), check=check),
        _admit(_entry(), versions=_versions(deps={"policy": 8}), check=check),
    ]

    assert results == [(False, "superseded")] * 3
    assert calls == []
    assert state_admission.counters()["superseded"] == 3


def test_future_generation_is_unverifiable_not_superseded():
    """Treating every generation mismatch as old would trust state from the future."""
    assert _admit(_entry(), versions=_versions(generation=2)) == (False, "unverifiable")


def test_absent_current_owner_generation_or_dependency_is_unverifiable():
    """Skipping comparisons when current evidence is absent would fail open."""
    missing_owner = _versions()
    del missing_owner["owner"]
    missing_generation = _versions()
    del missing_generation["generation"]

    assert _admit(_entry(), versions=missing_owner) == (False, "unverifiable")
    assert _admit(_entry(), versions=missing_generation) == (False, "unverifiable")
    assert _admit(_entry(), versions=_versions(deps={})) == (False, "unverifiable")


def test_false_broken_or_missing_precondition_checks_are_unverifiable():
    """Ignoring checker outcomes would admit state whose precondition is not proven."""
    state_admission.reset_counters()

    def broken(precondition):
        raise RuntimeError("cannot read precondition")

    assert _admit(_entry(), check=lambda precondition: False) == (False, "unverifiable")
    assert _admit(_entry(), check=broken) == (False, "unverifiable")
    assert _admit(_entry(), check=None) == (False, "unverifiable")
    assert state_admission.counters()["unverifiable"] == 3


def test_counter_snapshot_is_complete_and_reset_starts_a_new_window():
    """Omitting zero reasons or retaining old counts would corrupt the measure."""
    state_admission.reset_counters()
    expected = {
        "admitted": 0,
        "missing": 0,
        "expired": 0,
        "superseded": 0,
        "unverifiable": 0,
        "rechecks": 0,
        "late_writes_archived": 0,
    }
    assert state_admission.counters() == expected

    _admit(None)
    _admit(_entry(), now=20)
    _admit(_entry())
    assert state_admission.counters() == {
        "admitted": 1,
        "missing": 1,
        "expired": 1,
        "superseded": 0,
        "unverifiable": 0,
        "rechecks": 0,
        "late_writes_archived": 0,
    }

    snapshot = state_admission.counters()
    snapshot["admitted"] = 99
    assert state_admission.counters()["admitted"] == 1
    state_admission.reset_counters()
    assert state_admission.counters() == expected


def test_valid_pin_envelope_is_honored_at_dispatch():
    """Dropping all enveloped pins instead of validating them would lose valid pins."""
    state_admission.reset_counters()
    row = {"id": "r", "need": 5, "pinned": "expensive", "envelope": _entry()}
    seats = [_seat("cheap", 1.0), _seat("expensive", 10.0)]

    chosen = routing.route(row, seats, now=15, versions=_versions(), check=lambda item: True)

    assert chosen == "expensive"
    assert state_admission.counters()["admitted"] == 1


def test_failed_pin_precondition_falls_back_without_mutating_row():
    """Using the pin before its precondition finishes would route on stale state."""
    row = {"id": "r", "need": 5, "pinned": "expensive", "envelope": _entry()}
    original = dict(row)
    seats = [_seat("cheap", 1.0), _seat("expensive", 10.0)]

    chosen = routing.route(row, seats, now=15, versions=_versions(), check=lambda item: False)

    assert chosen == "cheap"
    assert row == original


def test_bare_pin_keeps_legacy_behavior_without_admission_calls():
    """Requiring envelopes for old rows would break the existing public contract."""
    state_admission.reset_counters()
    row = {"id": "r", "need": 5, "pinned": "expensive"}

    def check(precondition):
        raise AssertionError("a bare pin has no precondition to check")

    chosen = routing.route(row, [_seat("cheap", 1.0), _seat("expensive", 10.0)], check=check)

    assert chosen == "expensive"
    assert state_admission.counters()["admitted"] == 0


def test_route_all_admits_each_enveloped_pin_independently():
    """Caching one row's verdict would incorrectly reuse it for another row."""
    valid = {"id": "valid", "need": 5, "pinned": "a", "envelope": _entry()}
    expired = {
        "id": "expired",
        "need": 5,
        "pinned": "a",
        "envelope": _entry(expires_at=15),
    }
    seats = [_seat("a", 10.0), _seat("b", 1.0)]

    result = routing.route_all(
        [valid, expired],
        seats,
        now=15,
        versions=_versions(),
        check=lambda item: True,
    )

    assert result == {"valid": "a", "expired": "b"}


def test_docstring_names_the_research_file_every_copied_source_and_the_measure():
    """A docstring that drops a source or the measure fails the kit's record rule."""
    doc = state_admission.__doc__ or ""
    assert "docs/research/sl-q9.md" in doc
    for source in ("2611.22525", "2611.35443", "2611.38067", "2609.00643", "2612.18131"):
        assert source in doc, "docstring must name copied source %s" % source
    assert "counters" in doc


def test_verdict_ignores_an_expired_weak_pin_but_keeps_legacy_weak_pin_refusal():
    """Validating only route() would let verdict() still honor the quarantined pin."""
    expired = {"id": "r", "need": 5, "pinned": "weak", "envelope": _entry(expires_at=15)}
    seats = [_seat("strong", 1.0), _seat("weak", 1.0, rating=1)]

    assert routing.verdict(expired, seats, now=15, versions=_versions(), check=lambda item: True) == ("pass", "")
    bare = {"id": "r", "need": 5, "pinned": "weak"}
    assert routing.verdict(bare, seats) == ("refuse", "below need: weak")
