"""Dispatch-time state-admission envelope helpers."""

from superleader import state_admission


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


def test_supersede_hits_descendants_not_branches():
    state_admission.reset_counters()
    pin_a = {"id": "pin-a", "deps": {"A": 1}, "depends_on": []}
    cache_a = {"id": "cache-a", "deps": {}, "depends_on": ["pin-a"]}
    pin_b = {"id": "pin-b", "deps": {"B": 1}, "depends_on": []}
    entries = [pin_a, cache_a, pin_b]

    stale, admitted = state_admission.supersede(entries, {"A": 2}, 10)

    assert [e["id"] for e in stale] == ["pin-a", "cache-a"]
    assert [e["id"] for e in admitted] == ["pin-b"]
    assert state_admission.counters()["superseded"] == 2
    assert all(e.get("reason") == "superseded" for e in stale)


def test_recheck_refuses_a_fenced_entry_at_dispatch():
    state_admission.reset_counters()
    entry = _entry()
    live = {"owner": "lane-a", "generation": 4}
    versions = _versions()
    ok, reason = state_admission.recheck(entry, live, 15, versions, lambda p: True)
    assert (ok, reason) == (False, "superseded")
    assert state_admission.counters()["rechecks"] == 1


def test_late_write_is_history_not_value():
    state_admission.reset_counters()
    entry = _entry()
    entry["value"] = "v2"
    history = state_admission.late_write(entry, "v1-result", 12, "callback")
    assert history == [{"at": 12, "generation": 3, "source": "callback", "payload": "v1-result"}]
    assert entry["value"] == "v2"
    assert state_admission.counters()["late_writes_archived"] == 1
    # a second late write appends, does not replace
    state_admission.late_write(entry, "v1-result-2", 13, "callback-2")
    assert len(entry["history"]) == 2


def test_supersede_depends_on_object_identity():
    state_admission.reset_counters()
    parent = {"id": "p", "deps": {"A": 1}, "depends_on": []}
    child = {"id": "c", "deps": {}, "depends_on": [parent]}
    other = {"id": "o", "deps": {"B": 1}, "depends_on": []}
    stale, admitted = state_admission.supersede([parent, child, other], {"A": 2}, 1)
    assert [e["id"] for e in stale] == ["p", "c"]
    assert [e["id"] for e in admitted] == ["o"]


def test_recheck_admits_current_entry():
    state_admission.reset_counters()
    entry = _entry()
    ok, reason = state_admission.recheck(entry, {"owner": "lane-a", "generation": 3}, 15, _versions(), lambda p: True)
    assert (ok, reason) == (True, "admitted")
    assert state_admission.counters()["rechecks"] == 0


def test_late_write_versions_field():
    state_admission.reset_counters()
    entry = _entry()
    state_admission.late_write(entry, {"x": 1}, 5, "src")
    assert entry["history"][0]["at"] == 5