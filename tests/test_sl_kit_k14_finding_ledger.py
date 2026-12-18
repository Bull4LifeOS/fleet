"""K14: stable review finding ids survive moved lines (Q18's verified-finding ledger)."""

import json
from pathlib import Path
import re

import pytest

import superleader.review as review_module


def _todo_diff(line):
    """Build a one-finding diff whose only variable is its new-file line number."""
    return f"--- a/a.py\n+++ b/a.py\n@@ -0,0 +{line},1 @@\n+TODO later\n"


def test_review_with_ids_tracks_same_finding_after_lines_move():
    """A moved line must not split one finding into two ledger entries."""
    original = review_module.review(_todo_diff(1))
    assert original == [{"file": "a.py", "line": 1, "rule": "todo", "text": "TODO later"}]

    first = review_module.review_with_ids(_todo_diff(1))
    moved = review_module.review_with_ids(_todo_diff(9))

    assert first[0]["id"] == moved[0]["id"]
    assert re.fullmatch(r"F[0-9a-f]{10}", first[0]["id"])
    assert (first[0]["line"], moved[0]["line"]) == (1, 9)
    assert [{key: value for key, value in item.items() if key != "id"} for item in first] == original


def test_review_with_ids_preserves_main_k9_and_ok_behavior():
    """The additive wrapper must survive main's K9 integration unchanged."""
    diff = (
        "--- a/tests/test_example.py\n"
        "+++ b/tests/test_example.py\n"
        "@@ -1,20 +1,20 @@\n"
        "-    assert result == 4\n"
    )
    original = review_module.review(diff)

    enriched = review_module.review_with_ids(diff)

    assert [item["rule"] for item in original] == ["assert-removed"]
    assert [{key: value for key, value in item.items() if key != "id"} for item in enriched] == original
    assert all(re.fullmatch(r"F[0-9a-f]{10}", item["id"]) for item in enriched)
    assert review_module.review(diff, "TEST-CHANGE-OK: stronger replacement") == []
    assert review_module.ok(diff, "TEST-CHANGE-OK: stronger replacement") is True


def test_finding_id_uses_only_normalized_identity_fields():
    """Whitespace and line moves do not change an id, but identity fields do."""
    from superleader import finding_ledger as ledger

    finding = {"file": "a.py", "line": 3, "rule": "todo", "text": "  TODO later  "}
    assert ledger.finding_id(finding) == "Fd26ac7663f"
    assert ledger.finding_id({**finding, "line": 99, "text": "TODO later"}) == "Fd26ac7663f"
    assert ledger.finding_id({**finding, "file": "b.py"}) != "Fd26ac7663f"
    assert ledger.finding_id({**finding, "rule": "debug"}) != "Fd26ac7663f"
    assert ledger.finding_id({**finding, "text": "TODO another"}) != "Fd26ac7663f"


def test_record_deduplicates_repeats_and_exposes_counters(tmp_path):
    """Repeated reviews must add observations, not duplicate findings or cost."""
    from superleader import finding_ledger as ledger

    store = tmp_path / "findings.json"
    finding = {"file": "a.py", "line": 3, "rule": "todo", "text": "TODO later"}
    ledger.record(store, [finding, finding], "row-7", cost_s=1.25)
    ledger.record(store, [{**finding, "line": 30}], "row-7", cost_s=9.0)

    saved = json.loads(store.read_text(encoding="utf-8"))
    assert saved["findings"] == [{
        "id": "Fd26ac7663f",
        "file": "a.py",
        "line": 3,
        "rule": "todo",
        "text": "TODO later",
        "row": "row-7",
        "cost_s": 1.25,
        "fate": None,
        "evidence": None,
    }]
    assert ledger.counters(store) == {
        "recorded": 1,
        "seen_again": 2,
        "fates_set": 0,
        "fates_refused": 0,
        "misses": 0,
    }


def test_fate_is_evidence_backed_and_final(tmp_path):
    """A finding has exactly one fate; later attempts leave evidence untouched."""
    from superleader import finding_ledger as ledger

    store = tmp_path / "findings.json"
    finding = {"file": "a.py", "line": 3, "rule": "todo", "text": "TODO later"}
    ledger.record(store, [finding], "row-7")

    assert ledger.fate(store, "Fd26ac7663f", "verified", "test_todo_regression") is True
    assert ledger.fate(store, "Fd26ac7663f", "refuted", "later row note") is False

    saved = json.loads(store.read_text(encoding="utf-8"))["findings"][0]
    assert (saved["fate"], saved["evidence"]) == ("verified", "test_todo_regression")
    assert ledger.counters(store)["fates_set"] == 1
    assert ledger.counters(store)["fates_refused"] == 1


def test_fate_rejects_unknown_outcome_or_missing_evidence(tmp_path):
    """Invalid initial outcomes cannot consume a finding's one final fate."""
    from superleader import finding_ledger as ledger

    store = tmp_path / "findings.json"
    finding = {"file": "a.py", "line": 3, "rule": "todo", "text": "TODO later"}
    ledger.record(store, [finding], "row-7")

    with pytest.raises(ValueError):
        ledger.fate(store, "Fd26ac7663f", "fixed", "commit abc123")
    with pytest.raises(ValueError):
        ledger.fate(store, "Fd26ac7663f", "verified", "  ")

    saved = json.loads(store.read_text(encoding="utf-8"))["findings"][0]
    assert (saved["fate"], saved["evidence"]) == (None, None)
    assert ledger.counters(store)["fates_set"] == 0
    assert ledger.counters(store)["fates_refused"] == 0


def test_metrics_close_precision_miss_and_cost_loop(tmp_path):
    """One verified and one refuted finding give precision 0.5 on persisted data."""
    from superleader import finding_ledger as ledger

    store = tmp_path / "findings.json"
    verified = {"file": "a.py", "line": 3, "rule": "todo", "text": "TODO first"}
    refuted = {"file": "a.py", "line": 8, "rule": "todo", "text": "TODO second"}
    ledger.record(store, [verified, refuted], "row-7", cost_s=2.0)
    ledger.fate(store, ledger.finding_id(verified), "verified", "test_first")
    ledger.fate(store, ledger.finding_id(refuted), "refuted", "review note")
    ledger.miss(store, "todo", "row-later", "test_caught_later")

    assert ledger.metrics(store) == {
        "todo": {
            "found": 2,
            "verified": 1,
            "refuted": 1,
            "withdrawn": 0,
            "duplicate": 0,
            "open": 0,
            "misses": 1,
            "precision": 0.5,
            "silent_miss_rate": 0.5,
            "cost_per_verified": 4.0,
        },
    }
    assert ledger.counters(store)["misses"] == 1


def test_metrics_include_other_fates_open_and_miss_only_rules(tmp_path):
    """Rules without a denominator report None instead of a misleading zero."""
    from superleader import finding_ledger as ledger

    store = tmp_path / "findings.json"
    findings = [
        {"file": "a.py", "line": 1, "rule": "todo", "text": "TODO one"},
        {"file": "a.py", "line": 2, "rule": "todo", "text": "TODO two"},
        {"file": "a.py", "line": 3, "rule": "todo", "text": "TODO three"},
    ]
    ledger.record(store, findings, "row-7")
    ledger.fate(store, ledger.finding_id(findings[0]), "withdrawn", "row note")
    ledger.fate(store, ledger.finding_id(findings[1]), "duplicate", "F" + "0" * 10)
    ledger.miss(store, "debug", "row-later", "test_debug_later")

    result = ledger.metrics(store)
    assert result["todo"] == {
        "found": 3,
        "verified": 0,
        "refuted": 0,
        "withdrawn": 1,
        "duplicate": 1,
        "open": 1,
        "misses": 0,
        "precision": None,
        "silent_miss_rate": None,
        "cost_per_verified": None,
    }
    assert result["debug"] == {
        "found": 0,
        "verified": 0,
        "refuted": 0,
        "withdrawn": 0,
        "duplicate": 0,
        "open": 0,
        "misses": 1,
        "precision": None,
        "silent_miss_rate": 1.0,
        "cost_per_verified": None,
    }


def test_miss_requires_evidence(tmp_path):
    """A silent miss without observable evidence is not an auditable recall event."""
    from superleader import finding_ledger as ledger

    store = tmp_path / "findings.json"
    with pytest.raises(ValueError):
        ledger.miss(store, "todo", "row-later", "")
    assert ledger.counters(store)["misses"] == 0


def test_store_is_published_by_same_directory_atomic_replace(tmp_path, monkeypatch):
    """Readers see either whole JSON document, never a partially written store."""
    from superleader import finding_ledger as ledger

    store = tmp_path / "nested" / "findings.json"
    replacements = []
    real_replace = ledger.os.replace

    def observe_replace(source, destination):
        replacements.append((source, destination))
        real_replace(source, destination)

    monkeypatch.setattr(ledger.os, "replace", observe_replace)
    finding = {"file": "a.py", "line": 3, "rule": "todo", "text": "TODO later"}
    ledger.record(store, [finding], "row-7")

    assert len(replacements) == 1
    source, destination = replacements[0]
    assert Path(source).parent == store.parent
    assert destination == store
    assert not Path(source).exists()
    assert json.loads(store.read_text(encoding="utf-8"))["findings"][0]["row"] == "row-7"
