import pytest

from superleader import board, land_gate, brief_lint, wake, retro, dm_rules, handoff


TOKEN = "super-secret-token-do-not-leak"


# --- board -----------------------------------------------------------------

def test_board_row_url_encodes_special_id():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(url)
        return 200, b"{}"

    b = board.Board("http://example.com", "agent-a", TOKEN, transport=transport)
    b.row("a b/c")
    assert "a%20b%2Fc" in calls[0]


def test_board_none_inputs_do_not_crash():
    b = board.Board(None, None, None, transport=lambda *a, **k: (200, b""))
    assert b.rows() == []
    assert b.row(None) == {}
    assert b.claim(None) == {}
    assert b.note(None, "t") == {}


def test_board_transport_error_redacts_token():
    def transport(method, url, headers, body_bytes):
        return 401, b'{"error":"bad token super-secret-token-do-not-leak"}'

    b = board.Board("http://example.com", "agent-a", TOKEN, transport=transport)
    try:
        b.row("1")
    except board.BoardError as exc:
        assert TOKEN not in str(exc)
        assert "[redacted]" in str(exc)
    else:
        raise AssertionError("expected BoardError")


# --- land_gate -------------------------------------------------------------

def _n(note, by="agent"):
    return {"by": by, "note": note}


def test_land_gate_fix_between_invalidates_same_sha_repost():
    notes = [
        _n("SEEN: checked"),
        _n("READY b sha1"),
        _n("FIX: broken"),
        _n("READY b sha1"),
    ]
    assert land_gate.decide(notes)[0] == "hold"


def test_land_gate_fixed_word_is_not_a_fix():
    notes = [
        _n("SEEN: checked"),
        _n("READY b sha1"),
        _n("FIXED typo"),
        _n("READY b sha1"),
    ]
    assert land_gate.decide(notes)[0] == "land"


def test_land_gate_none_and_empty_inputs():
    assert land_gate.decide(None) == ("hold", "no READY")
    assert land_gate.decide([]) == ("hold", "no READY")
    assert land_gate.decide([None]) == ("hold", "no READY")


# --- brief_lint ------------------------------------------------------------

def test_brief_lint_none_and_empty_text():
    expected = ["missing: INTENT", "missing: OPEN", "missing: DONE WHEN", "missing: FILES"]
    assert brief_lint.lint(None) == expected
    assert brief_lint.lint("") == expected


def test_brief_lint_very_long_text_is_flagged():
    text = "INTENT: " + ("a" * 6000) + "\nOPEN: x\nDONE WHEN: y\nFILES: z\n"
    # pad parts to satisfy length thresholds
    text = (
        "INTENT: " + ("a" * 30) + "\n"
        "OPEN: " + ("b" * 30) + "\n"
        "DONE WHEN: " + ("c" * 30) + "\n"
        "FILES: " + ("d" * 30) + "\n"
        + ("e" * 6000)
    )
    assert "too long: split the row" in brief_lint.lint(text)


def test_brief_lint_unicode_heading_does_not_crash():
    text = (
        "# intent: build the thing now because users need a working brief lint module today\n"
        "## open: SL-KIT-1 is in progress\n"
        "done when: `python3 -m pytest -q` passes cleanly\n"
        "files: superleader/brief_lint.py\n"
    )
    assert brief_lint.lint(text) == []


# --- wake ------------------------------------------------------------------

def test_wake_none_seq_sorts_without_crash():
    inbox = [
        {"seq": None, "sender": "x", "text": "STOP now"},
        {"seq": 1, "sender": "x", "text": "HELP me"},
    ]
    res = wake.plan(inbox, [], "me")
    assert len(res["answer"]) == 2
    assert res["idle"] is False


def test_wake_skips_none_rows():
    rows = [
        None,
        {"id": "a", "score": 5, "cost": 1, "assignee": None, "fits": ["me"]},
    ]
    res = wake.plan([], rows, "me")
    assert res["take"] is not None
    assert res["take"]["id"] == "a"


def test_wake_empty_inputs_idle():
    res = wake.plan(None, None, "me")
    assert res["idle"] is True
    assert res["take"] is None
    assert res["answer"] == []
    assert res["hand"] == []


# --- retro -----------------------------------------------------------------

def test_retro_none_records_returns_empty():
    assert retro.candidates(None) == []
    assert retro.top(None) == []


def test_retro_none_fields_no_crash():
    records = [{"rule": None, "minutes_lost": None, "ignored": None, "check": None}]
    c = retro.candidates(records)
    assert len(c) == 1
    assert c[0]["rule"] is None
    assert c[0]["minutes"] == 0.0
    assert c[0]["action"] == "check"


def test_retro_top_with_none_n_returns_all():
    records = [
        {"rule": "a", "minutes_lost": 3, "ignored": False, "check": ""},
        {"rule": "b", "minutes_lost": 2, "ignored": False, "check": ""},
    ]
    assert len(retro.top(records, None)) == 2


# --- dm_rules --------------------------------------------------------------

def test_dm_rules_none_text():
    r = dm_rules.classify(None)
    assert r["ok"] is False
    assert r["kind"] is None


def test_dm_rules_unicode_long_text():
    r = dm_rules.classify("HELP " + ("é" * 100))
    assert r["ok"] is True
    assert r["kind"] == "HELP"


# --- handoff ---------------------------------------------------------------

# The padding ends with a backtick command so the done-when it feeds names a
# check: build refuses a done-when with no checkable item (class 6).
LONG = "x" * 25 + " `cmd`"


def test_handoff_none_open_rows_renders_none():
    text = handoff.build("intent " + LONG, None, "done " + LONG, "files " + LONG, "check " + LONG)
    assert "OPEN: none" in text


def test_handoff_title_none_not_rendered():
    text = handoff.build("intent " + LONG, "open " + LONG, "done " + LONG, "files " + LONG, "check " + LONG, title=None)
    assert not text.startswith("#")


def test_handoff_done_when_none_raises():
    with pytest.raises(ValueError) as exc:
        handoff.build("intent " + LONG, "open " + LONG, None, "files " + LONG, "check " + LONG)
    assert "done_when" in str(exc.value)


def test_handoff_parse_none_returns_empty_fields():
    d = handoff.parse(None)
    assert d["intent"] == ""
    assert d["open_rows"] == ""
    assert d["done_when"] == ""
    assert d["files"] == ""
    assert d["check"] == ""
