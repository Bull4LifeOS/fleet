from superleader import clean


def test_untracked_empty():
    assert clean.untracked("") == []
    assert clean.untracked(None) == []


def test_untracked_parses_question_lines():
    text = "?? a.txt\nM  b.txt\n?? c.txt\n"
    assert clean.untracked(text) == ["a.txt", "c.txt"]


def test_untracked_unquotes_quoted_paths():
    text = '?? "space file.txt"\n?? plain.txt\n'
    assert clean.untracked(text) == ["plain.txt", "space file.txt"]


def test_untracked_sorted():
    text = "?? z.txt\n?? a.txt\n?? m.txt\n"
    assert clean.untracked(text) == ["a.txt", "m.txt", "z.txt"]


def test_stale_returns_older_than_limit():
    now = 1000 * 86400
    files = [("old.txt", now - 4 * 86400), ("fresh.txt", now - 1 * 86400)]
    assert clean.stale(files, now) == ["old.txt"]


def test_stale_boundary_not_stale_at_exact_limit():
    now = 1000 * 86400
    files = [("edge.txt", now - 3 * 86400)]
    assert clean.stale(files, now) == []


def test_stale_custom_max_age():
    now = 1000 * 86400
    files = [("a.txt", now - 2 * 86400)]
    assert clean.stale(files, now, max_age_days=1) == ["a.txt"]
    assert clean.stale(files, now, max_age_days=3) == []


def test_verdict_clean():
    r = clean.verdict("", [], 100.0)
    assert r == {"ok": True, "untracked": [], "stale": [], "why": "clean"}


def test_verdict_counts():
    now = 1000 * 86400
    text = "?? a.txt\n?? b.txt\n"
    files = [("t.txt", now - 5 * 86400)]
    r = clean.verdict(text, files, now)
    assert r["ok"] is False
    assert r["untracked"] == ["a.txt", "b.txt"]
    assert r["stale"] == ["t.txt"]
    assert r["why"] == "2 untracked, 1 stale"


def test_verdict_accepts_dict_tmp_files():
    now = 1000 * 86400
    files = [{"path": "t.txt", "mtime": now - 5 * 86400}]
    r = clean.verdict("?? x.txt\n", files, now)
    assert r["stale"] == ["t.txt"]