from superleader import ready_note


def test_ready_formats_and_cuts_sha():
    assert ready_note.ready("main", "abcdef1234567890") == "READY main abcdef123456"


def test_ready_requires_seven_hex_chars():
    import pytest
    with pytest.raises(ValueError):
        ready_note.ready("main", "abc")
    with pytest.raises(ValueError):
        ready_note.ready("main", "zzzzzzz")
    with pytest.raises(ValueError):
        ready_note.ready("main", None)


def test_seen_formats_one_line():
    assert ready_note.seen("hello world") == "SEEN: hello world"


def test_seen_newlines_become_semicolons():
    assert ready_note.seen("a\nb\nc") == "SEEN: a; b; c"


def test_seen_truncates_over_300():
    ev = "x" * 301
    assert ready_note.seen(ev) == "SEEN: " + ("x" * 297) + "..."


def test_parse_ready_and_landed_carry_branch_and_sha():
    r = ready_note.parse("READY main abcdef123456")
    assert r == {"kind": "READY", "branch": "main", "sha": "abcdef123456", "text": "READY main abcdef123456"}
    l = ready_note.parse("LANDED feat deadbeef")
    assert l["kind"] == "LANDED" and l["branch"] == "feat" and l["sha"] == "deadbeef"


def test_parse_seen_fix_and_unknown():
    assert ready_note.parse("SEEN: hi")["kind"] == "SEEN"
    assert ready_note.parse("FIX: the tests")["kind"] == "FIX"
    assert ready_note.parse("random note")["kind"] is None
    assert ready_note.parse("SEEN: hi")["branch"] is None
    assert ready_note.parse("SEEN: hi")["sha"] is None


def test_latest_ready_picks_newest():
    notes = [
        {"note": "READY old 1111111"},
        {"note": "FIX: retry"},
        {"note": "READY new 2222222"},
    ]
    r = ready_note.latest_ready(notes)
    assert r is not None and r["kind"] == "READY" and r["branch"] == "new" and r["sha"] == "2222222"


def test_latest_ready_none_when_no_ready():
    assert ready_note.latest_ready([{"note": "SEEN: x"}]) is None
    assert ready_note.latest_ready(None) is None
