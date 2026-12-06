"""Edge-case review tests for SL-KIT-8 to 14 modules."""

from superleader import pace, routing, ledger, clean, ready_note, review


# --- pace ---

def test_pace_empty_history_and_zero_hours_boundary():
    r = pace.pace(97.0, 0, [])
    assert r["left_pct"] == 0
    assert r["target_pct_h"] == 0.0
    assert r["actual_pct_h"] is None
    assert r["verdict"] == "DONE"


def test_pace_skips_readings_with_none_fields():
    t0 = 100000
    hist = [(None, 10.0), (t0, None), (t0, 10.0), (t0 + 3600, 12.0)]
    r = pace.pace(20.0, 5.0, hist)
    assert r["actual_pct_h"] == 2.0


def test_pace_exact_twenty_minutes_counts():
    t0 = 100000
    hist = [(t0, 0.0), (t0 + 20 * 60, 10.0)]
    r = pace.pace(20.0, 5.0, hist)
    assert r["actual_pct_h"] == 30.0


# --- routing ---

def test_routing_none_rating_seat_does_not_crash():
    row = {"id": "r", "need": 5, "pinned": None}
    seats = [{"name": "a", "rating": None, "cost": 1.0, "busy": False}]
    assert routing.route(row, seats) is None


def test_routing_empty_and_none_inputs():
    row = {"id": "r", "need": 1, "pinned": None}
    assert routing.route(row, []) is None
    assert routing.route(row, None) is None
    assert routing.route_all([], [{"name": "a", "rating": 1, "cost": 1.0}]) == {}
    assert routing.route_all(None, None) == {}


def test_routing_unicode_seat_names_tie_break():
    row = {"id": "r", "need": 1, "pinned": None}
    seats = [
        {"name": "b", "rating": 1, "cost": 1.0, "busy": False},
        {"name": "a", "rating": 1, "cost": 1.0, "busy": False},
    ]
    assert routing.route(row, seats) == "a"


# --- ledger ---

def test_ledger_missing_and_empty_file(tmp_path):
    path = tmp_path / "missing.jsonl"
    L = ledger.Ledger(path)
    assert L.entries() == []
    path.write_text("")
    assert L.entries() == []


def test_ledger_unicode_words_counted(tmp_path):
    path = tmp_path / "l.jsonl"
    L = ledger.Ledger(path)
    L.add("s", "café résumé", "refuted", "why")
    res = L.do_not_repeat("café")
    assert len(res) == 1


def test_ledger_bad_utf8_file_does_not_crash(tmp_path):
    path = tmp_path / "bad.jsonl"
    path.write_bytes(b"\xff\xfe\x00not json\n")
    L = ledger.Ledger(path)
    assert L.entries() == []


# --- clean ---

def test_clean_stale_short_tuple_and_none_path():
    now = 1000 * 86400
    files = [("only",), {"path": None, "mtime": now - 10 * 86400}]
    assert clean.stale(files, now) == ["only"]


def test_clean_untracked_unicode_path():
    text = "?? café.txt\n"
    assert clean.untracked(text) == ["café.txt"]


def test_clean_stale_zero_max_age_boundary():
    now = 1000 * 86400
    files = [("edge.txt", now)]
    assert clean.stale(files, now, max_age_days=0) == []


# --- ready_note ---

def test_ready_note_latest_ready_none_variants():
    assert ready_note.latest_ready([]) is None
    assert ready_note.latest_ready(None) is None


def test_ready_note_seen_unicode_truncation():
    ev = "é" * 301
    out = ready_note.seen(ev)
    assert out.endswith("...")
    assert len(out) == len("SEEN: ") + 297 + 3


def test_ready_note_parse_none():
    r = ready_note.parse(None)
    assert r["kind"] is None
    assert r["branch"] is None
    assert r["sha"] is None
    assert r["text"] == ""


# --- review ---

def test_review_none_diff_returns_empty():
    assert review.review(None) == []
    assert review.ok(None) is True


def test_review_quoted_path_with_spaces():
    diff = (
        'diff --git "a/my file.py" "b/my file.py"\n'
        "--- a/my file.py\n"
        "+++ b/my file.py\n"
        "@@ -1,1 +1,2 @@\n"
        " kept\n"
        "+print(token)\n"
    )
    res = review.review(diff)
    assert len(res) == 1
    assert res[0]["file"] == "my file.py"
    assert res[0]["rule"] == "print-token"


def test_review_empty_diff_and_bare_except_spaces():
    assert review.review("") == []
    diff = (
        "--- a/sample.py\n"
        "+++ b/sample.py\n"
        "@@ -1,1 +1,2 @@\n"
        " kept\n"
        "+except   :  \n"
    )
    res = review.review(diff)
    assert any(r["rule"] == "bare-except" for r in res)