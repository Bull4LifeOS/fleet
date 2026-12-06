from superleader import ready_note


def test_ready_rejects_non_string_sha():
    import pytest
    for sha in (None, 123, 1.0, [], {}, b"abcdef1", object()):
        with pytest.raises(ValueError):
            ready_note.ready("main", sha)
    for sha in ("", "abc", "zzzzzzz", "abcdef", "ééééééé"):
        with pytest.raises(ValueError):
            ready_note.ready("main", sha)


def test_ready_accepts_empty_branch_and_unicode():
    assert ready_note.ready("", "abcdef1") == "READY  abcdef1"
    assert ready_note.ready("mäin", "abcdef1") == "READY mäin abcdef1"
    assert ready_note.ready(None, "abcdef1") == "READY None abcdef1"


def test_ready_strips_sha_whitespace():
    assert ready_note.ready("main", "  abcdef123456  ") == "READY main abcdef123456"


def test_seen_none_empty_and_unicode():
    assert ready_note.seen(None) == "SEEN: "
    assert ready_note.seen("") == "SEEN: "
    assert ready_note.seen("café") == "SEEN: café"
    assert ready_note.seen(123) == "SEEN: 123"


def test_seen_unicode_truncation_by_code_point():
    ev = "é" * 301
    out = ready_note.seen(ev)
    assert out.endswith("...")
    assert len(out) == len("SEEN: ") + 297 + 3


def test_seen_normalizes_all_newlines():
    assert ready_note.seen("a\r\nb\rc") == "SEEN: a; b; c"


def test_parse_none_empty_and_non_string():
    for note in (None, "", "   "):
        r = ready_note.parse(note)
        assert r["kind"] is None
        assert r["branch"] is None
        assert r["sha"] is None
    r = ready_note.parse(None)
    assert r["text"] == ""
    r = ready_note.parse(123)
    assert r["text"] == "123"
    assert r["kind"] is None


def test_parse_malformed_ready_lines():
    assert ready_note.parse("READY")["kind"] == "READY"
    assert ready_note.parse("READY")["branch"] is None
    assert ready_note.parse("READY")["sha"] is None
    r = ready_note.parse("READY main")
    assert r["kind"] == "READY"
    assert r["branch"] == "main"
    assert r["sha"] is None
    r = ready_note.parse("READY  main   sha123  ")
    assert r["kind"] == "READY"
    assert r["branch"] == "main"
    assert r["sha"] == "sha123"
    r = ready_note.parse("READY main sha extra")
    assert r["sha"] == "sha"
    # not a READY line
    assert ready_note.parse("ready main sha")["kind"] is None
    assert ready_note.parse("XREADY main sha")["kind"] is None
    assert ready_note.parse("READYX main sha")["kind"] is None


def test_parse_unicode_and_tabs():
    r = ready_note.parse("READY\tmäin\tshä123")
    assert r["kind"] == "READY"
    assert r["branch"] == "mäin"
    assert r["sha"] == "shä123"
    r = ready_note.parse("SEEN: café")
    assert r["kind"] == "SEEN"


def test_latest_ready_none_empty_and_bad_items():
    assert ready_note.latest_ready(None) is None
    assert ready_note.latest_ready([]) is None
    assert ready_note.latest_ready([None, "", 123, {"note": None}]) is None


def test_latest_ready_picks_last_ready_and_handles_text_key():
    notes = [
        {"text": "READY old 1111111"},
        {"note": "FIX: retry"},
        {"note": "READY new 2222222"},
    ]
    r = ready_note.latest_ready(notes)
    assert r is not None
    assert r["kind"] == "READY"
    assert r["branch"] == "new"
    assert r["sha"] == "2222222"


def test_latest_ready_handles_strings_and_dicts():
    notes = ["READY a 111", {"note": "READY b 222"}]
    r = ready_note.latest_ready(notes)
    assert r["branch"] == "b"


def test_latest_ready_does_not_raise_on_weird_inputs():
    for notes in ("READY x y", {"note": "READY x y"}, 42):
        # should not raise
        ready_note.latest_ready(notes)