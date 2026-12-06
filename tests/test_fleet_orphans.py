"""Tests for superleader.fleet_orphans - rows no live agent can own.

A lead sees claimed rows parked on an agent that is not on the roster any more,
and open rows nobody picked up. Both are invisible in the status view (which
only knows about stale claims for known owners) and in the assignment view
(which only groups rows by the owner name on the row).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_data, fleet_orphans


ROSTER = ["agent-a", "agent-b"]


def _ids(findings):
    return [f["id"] for f in findings]


# --- orphans: rows claimed by someone who is not on the roster ---------------


def test_claimed_row_with_unknown_owner_is_an_orphan():
    rows = [{"id": "r1", "status": "claimed", "assignee": "ghost"}]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert found == [
        {"id": "r1", "status": "claimed", "owner": "ghost", "reason": "unknown owner"}
    ]


def test_claimed_row_with_known_owner_is_not_an_orphan():
    rows = [
        {"id": "r1", "status": "claimed", "assignee": "agent-a"},
        {"id": "r2", "status": "in_progress", "owner": "agent-b"},
    ]
    assert fleet_orphans.orphans(rows, ROSTER) == []


def test_in_progress_spellings_all_count_as_claimed():
    rows = [
        {"id": "r1", "status": "in-progress", "assignee": "ghost"},
        {"id": "r2", "status": "In Progress", "assignee": "ghost"},
        {"id": "r3", "state": "in progress", "claimed_by": "ghost"},
    ]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert _ids(found) == ["r1", "r2", "r3"]
    assert {f["reason"] for f in found} == {"unknown owner"}


def test_claimed_row_with_no_owner_is_an_orphan():
    rows = [{"id": "r1", "status": "claimed"}]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert found == [
        {"id": "r1", "status": "claimed", "owner": None, "reason": "unknown owner"}
    ]
    # It is not an open row, so it is not "unowned".
    assert fleet_orphans.unowned(rows) == []


def test_every_owner_key_is_read():
    rows = [
        {"id": "r1", "status": "claimed", "assignee": "ghost"},
        {"id": "r2", "status": "claimed", "claimed_by": "ghost"},
        {"id": "r3", "status": "claimed", "owner": "ghost"},
        {"id": "r4", "status": "claimed", "agent": "ghost"},
        {"id": "r5", "status": "claimed", "assigned_to": "ghost"},
    ]
    assert _ids(fleet_orphans.orphans(rows, ROSTER)) == ["r1", "r2", "r3", "r4", "r5"]


def test_roster_accepts_a_comma_separated_string():
    rows = [{"id": "r1", "status": "claimed", "assignee": "ghost"}]
    assert fleet_orphans.orphans(rows, "agent-a, agent-b") == fleet_orphans.orphans(rows, ROSTER)


def test_roster_accepts_any_iterable_of_names():
    rows = [{"id": "r1", "status": "claimed", "assignee": "ghost"}]
    assert fleet_orphans.orphans(rows, iter(["agent-a", "agent-b"])) == fleet_orphans.orphans(rows, ROSTER)


def test_owner_whitespace_is_ignored():
    rows = [
        {"id": "r1", "status": "claimed", "assignee": " ghost "},
        {"id": "r2", "status": "claimed", "assignee": "agent-a "},
    ]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert _ids(found) == ["r1"]
    assert found[0]["owner"] == "ghost"


# --- unowned: open rows nobody picked up -------------------------------------


def test_open_row_without_owner_is_unowned():
    rows = [{"id": "r1", "status": "open"}]
    assert fleet_orphans.unowned(rows) == [
        {"id": "r1", "status": "open", "owner": None, "reason": "no owner"}
    ]


def test_owned_open_row_is_not_unowned():
    rows = [{"id": "r1", "status": "open", "assignee": "agent-a"}]
    assert fleet_orphans.unowned(rows) == []
    assert fleet_orphans.orphans(rows, ROSTER) == []


def test_open_row_with_unknown_owner_is_not_reported():
    # The brief is exact: orphans are claims on unknown agents and open rows
    # with no owner. An open row still naming a dead agent is not either.
    rows = [{"id": "r1", "status": "open", "assignee": "ghost"}]
    assert fleet_orphans.unowned(rows) == []
    assert fleet_orphans.orphans(rows, ROSTER) == []


def test_row_without_status_and_without_owner_is_unowned():
    rows = [{"id": "r1"}]
    assert _ids(fleet_orphans.unowned(rows)) == ["r1"]


# --- finished rows are ignored ------------------------------------------------


def test_landed_done_merged_closed_rows_are_ignored():
    rows = [
        {"id": "r1", "status": "landed", "assignee": "ghost"},
        {"id": "r2", "status": "done"},
        {"id": "r3", "status": "merged", "assignee": "ghost"},
        {"id": "r4", "status": "closed"},
        {"id": "r5", "status": "LANDED", "assignee": "ghost"},
    ]
    assert fleet_orphans.orphans(rows, ROSTER) == []
    assert fleet_orphans.unowned(rows) == []


def test_only_live_problems_are_listed():
    rows = [
        {"id": "r1", "status": "landed"},                      # ignored
        {"id": "r2", "status": "claimed", "assignee": "ghost"},  # orphan: unknown owner
        {"id": "r3", "status": "claimed", "assignee": "agent-a"},  # fine
        {"id": "r4", "status": "open"},                        # unowned
        {"id": "r5", "status": "open", "assignee": "agent-b"},   # fine
    ]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert found == [
        {"id": "r2", "status": "claimed", "owner": "ghost", "reason": "unknown owner"},
        {"id": "r4", "status": "open", "owner": None, "reason": "no owner"},
    ]
    assert fleet_orphans.unowned(rows) == [
        {"id": "r4", "status": "open", "owner": None, "reason": "no owner"}
    ]


# --- inputs: report dict vs plain row list, ordering, empties -----------------


def test_report_dict_and_plain_list_agree():
    rows = [
        {"row": "r9", "state": "claimed", "claimed_by": "ghost"},
        {"id": "r2", "status": "claimed", "assignee": "ghost"},
        {"id": "r1", "status": "open"},
        {"id": "r3", "status": "claimed", "owner": "agent-a"},
        {"id": "r8", "status": "landed", "assignee": "ghost"},
    ]
    report = fleet_data.collect(rows)
    from_dict = fleet_orphans.orphans(report, ROSTER)
    from_list = fleet_orphans.orphans(rows, ROSTER)
    assert from_dict == from_list
    assert from_dict == [
        {"id": "r1", "status": "open", "owner": None, "reason": "no owner"},
        {"id": "r2", "status": "claimed", "owner": "ghost", "reason": "unknown owner"},
        {"id": "r9", "status": "claimed", "owner": "ghost", "reason": "unknown owner"},
    ]


def test_results_are_sorted_by_id():
    rows = [
        {"id": "r10", "status": "open"},
        {"id": "r2", "status": "open"},
        {"id": "r1", "status": "open"},
    ]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert _ids(found) == ["r1", "r10", "r2"]
    assert _ids(found) == sorted(_ids(found))


def test_empty_and_missing_inputs():
    assert fleet_orphans.orphans([], ROSTER) == []
    assert fleet_orphans.orphans(None, ROSTER) == []
    assert fleet_orphans.unowned([]) == []
    assert fleet_orphans.unowned({"rows": []}) == []
    assert fleet_orphans.orphans(fleet_data.collect([]), ROSTER) == []


def test_report_without_a_rows_list_is_normalized():
    # A single row dict and a "tasks" wrapper both reach the same answer.
    single = {"id": "r1", "status": "claimed", "assignee": "ghost"}
    wrapper = {"tasks": [single]}
    assert fleet_orphans.orphans(single, ROSTER) == fleet_orphans.orphans(wrapper, ROSTER)
    assert _ids(fleet_orphans.orphans(wrapper, ROSTER)) == ["r1"]


def test_rows_without_an_id_come_last():
    # A row no owner is named on still shows up, with no id, after the others.
    rows = [{"status": "open"}, {"id": "r1", "status": "open"}]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert [f["id"] for f in found] == ["r1", None]


# --- the helpers the two entry points share -----------------------------------


def test_roster_helper():
    orphans = fleet_orphans
    assert orphans._roster(None) == set()
    assert orphans._roster("") == set()
    assert orphans._roster("agent-a") == {"agent-a"}
    assert orphans._roster("agent-a, agent-b") == {"agent-a", "agent-b"}
    assert orphans._roster(["agent-a", "agent-a", "agent-b"]) == {"agent-a", "agent-b"}


def test_status_text_helper():
    orphans = fleet_orphans
    assert orphans._status_text({"status": " Claimed "}) == "claimed"
    assert orphans._status_text({"status": "in-progress"}) == "in_progress"
    assert orphans._status_text({"status": "in progress"}) == "in_progress"
    assert orphans._status_text({"state": "open"}) == "open"
    assert orphans._status_text({}) is None
    assert orphans._status_text("not-a-dict") is None


def test_owner_text_helper():
    orphans = fleet_orphans
    assert orphans._owner_text({"assignee": " agent-a "}) == "agent-a"
    assert orphans._owner_text({"owner": "agent-b"}) == "agent-b"
    assert orphans._owner_text({"assignee": ""}) is None
    assert orphans._owner_text({}) is None
    assert orphans._owner_text(None) is None


def test_row_id_value_helper():
    orphans = fleet_orphans
    assert orphans._row_id_value({"id": "r1"}) == "r1"
    assert orphans._row_id_value({"row": "r2"}) == "r2"
    assert orphans._row_id_value({"slug": 7}) == 7
    assert orphans._row_id_value({"status": "open"}) is None
    assert orphans._row_id_value("bare") == "bare"


def test_sort_key_helper():
    orphans = fleet_orphans
    ordered = sorted(
        [{"id": "r10"}, {"id": None}, {"id": "r2"}], key=orphans._sort_key
    )
    assert ordered == [{"id": "r10"}, {"id": "r2"}, {"id": None}]


def test_classify_helper_ignores_finished_rows():
    orphans = fleet_orphans
    for status in ("landed", "done", "merged", "closed"):
        assert orphans._classify({"id": "r1", "status": status, "assignee": "ghost"}, {"agent-a"}) is None


def test_rows_of_helper_normalizes_every_shape():
    orphans = fleet_orphans
    plain = [{"row": "r1", "state": "claimed", "claimed_by": "ghost"}]
    from_list = orphans._rows_of(plain)
    assert from_list == fleet_data.collect(plain)["rows"]
    assert orphans._rows_of(None) == []
    assert orphans._rows_of({}) == []
    report = fleet_data.collect(plain)
    assert orphans._rows_of(report) == report["rows"]