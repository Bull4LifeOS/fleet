from superleader import ledger


def test_add_appends_one_json_line_per_entry(tmp_path):
    path = tmp_path / "ledger.jsonl"
    L = ledger.Ledger(path)
    L.add("subj", "approach words here", "refuted", "why text")
    L.add("subj2", "kept approach", "kept", "why2")
    lines = path.read_text().strip().splitlines()
    assert len(lines) == 2
    first = __import__("json").loads(lines[0])
    assert set(first.keys()) == {"t", "subject", "approach", "verdict", "why"}
    assert first["subject"] == "subj"
    assert first["verdict"] == "refuted"


def test_entries_read_back_in_order(tmp_path):
    path = tmp_path / "ledger.jsonl"
    L = ledger.Ledger(path)
    L.add("a", "approach one", "refuted", "why a")
    L.add("b", "approach two", "kept", "why b")
    entries = L.entries()
    assert [e["subject"] for e in entries] == ["a", "b"]


def test_broken_line_skipped_not_fatal(tmp_path):
    path = tmp_path / "ledger.jsonl"
    path.write_text('{"t":1,"subject":"a","approach":"x","verdict":"refuted","why":"w"}\n'
                    'this is not json\n'
                    '{"t":2,"subject":"b","approach":"y","verdict":"kept","why":"w2"}\n')
    L = ledger.Ledger(path)
    entries = L.entries()
    assert [e["subject"] for e in entries] == ["a", "b"]


def test_invalid_verdict_raises_valueerror(tmp_path):
    L = ledger.Ledger(tmp_path / "ledger.jsonl")
    try:
        L.add("s", "a", "maybe", "w")
        raised = False
    except ValueError as e:
        raised = True
        assert "verdict" in str(e)
    assert raised


def test_empty_subject_raises_valueerror(tmp_path):
    L = ledger.Ledger(tmp_path / "ledger.jsonl")
    try:
        L.add("", "a", "refuted", "w")
        raised = False
    except ValueError as e:
        raised = True
        assert "subject" in str(e)
    assert raised


def test_empty_approach_raises_valueerror(tmp_path):
    L = ledger.Ledger(tmp_path / "ledger.jsonl")
    try:
        L.add("s", "   ", "refuted", "w")
        raised = False
    except ValueError as e:
        raised = True
        assert "approach" in str(e)
    assert raised


def test_empty_why_raises_valueerror(tmp_path):
    L = ledger.Ledger(tmp_path / "ledger.jsonl")
    try:
        L.add("s", "a", "refuted", "")
        raised = False
    except ValueError as e:
        raised = True
        assert "why" in str(e)
    assert raised


def test_do_not_repeat_filters_refuted_and_sorts_best_first(tmp_path):
    path = tmp_path / "ledger.jsonl"
    L = ledger.Ledger(path)
    L.add("s1", "retry with backoff strategy", "refuted", "failed")
    L.add("s2", "use cache layer", "kept", "ok")
    L.add("s3", "retry retry retry", "refuted", "x")
    res = L.do_not_repeat("retry with backoff")
    assert [e["subject"] for e in res] == ["s3", "s1"]
    assert all(e["verdict"] == "refuted" for e in res)


def test_do_not_repeat_min_overlap_threshold(tmp_path):
    path = tmp_path / "ledger.jsonl"
    L = ledger.Ledger(path)
    L.add("s1", "retry with backoff strategy", "refuted", "failed")
    L.add("s3", "retry retry retry", "refuted", "x")
    res = L.do_not_repeat("retry with backoff", min_overlap=0.9)
    assert [e["subject"] for e in res] == ["s3"]