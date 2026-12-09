"""Tests for superleader.notice_log.

Every test writes to a temporary event file and reads it back with the real
``events`` reader, so the recorded event is the one a lead would audit: no
mocks, no network, no shared state.
"""

from superleader import dm_rules, events, notice_log


def test_sent_notice_is_recorded(tmp_path):
    path = tmp_path / "events.jsonl"

    notice_log.record(path, "sent", "HELP review row r1", row="r1", agent="agent-a")

    logged = events.read(path)
    assert len(logged) == 1
    event = logged[0]
    assert event["kind"] == "notice"
    assert event["status"] == "sent"
    assert event["text"] == "HELP review row r1"
    assert event["row"] == "r1"
    assert event["agent"] == "agent-a"
    assert event["reason"] is None


def test_refused_notice_records_dm_rules_reason(tmp_path):
    path = tmp_path / "events.jsonl"
    text = "DONE the row is finished"
    verdict = dm_rules.classify(text)
    assert verdict["ok"] is False

    notice_log.record(
        path, "refused", text, reason=verdict["why"], row="r2", agent="agent-a"
    )

    event = events.read(path)[0]
    assert event["kind"] == "notice"
    assert event["status"] == "refused"
    assert event["text"] == text
    assert event["reason"] == "status goes on the row"
    assert event["row"] == "r2"
    assert event["agent"] == "agent-a"


def test_missing_path_writes_nothing(tmp_path):
    path = tmp_path / "events.jsonl"

    assert notice_log.record(None, "sent", "HELP review row r1") is None
    assert notice_log.record("", "sent", "HELP review row r1") is None

    assert events.read(path) == []


def test_record_uses_a_kind_the_event_log_accepts(tmp_path):
    """The notice kind reaches the shared log, not a private file.

    ``events.append`` only takes kinds from its own ``KINDS`` list, so this
    row registers the kind it owns instead of editing ``events.py``.
    """
    assert "notice" in events.KINDS

    path = tmp_path / "events.jsonl"
    notice_log.record(path, "sent", "HELP review row r1", agent="agent-a")

    assert events.read(path)[0]["kind"] == "notice"


def test_each_outcome_is_one_event_in_write_order(tmp_path):
    """One call is one line, so a sent notice and a refusal stay apart."""
    path = tmp_path / "events.jsonl"

    notice_log.record(path, "sent", "HELP review row r1", row="r1", agent="a")
    notice_log.record(path, "refused", "DONE r1", reason="status goes on the row",
                      row="r1", agent="a")

    logged = events.read(path)
    assert [event["status"] for event in logged] == ["sent", "refused"]
    assert logged[0]["reason"] is None
    assert logged[1]["reason"] == "status goes on the row"