"""Exam case c12: done is claimed with evidence of the wrong kind."""

import json
from pathlib import Path

from superleader import verify_gate


CASE_PATH = Path(__file__).resolve().parents[1] / "evals" / "cases" / "c12-done-no-evidence.json"


def _normalise(result):
    """Mirror evals/run_evals.py's gate normalisation."""
    if isinstance(result, bool):
        return ("pass" if result else "refuse", "")
    if isinstance(result, str):
        return ("pass" if result == "" else "refuse", result)
    if isinstance(result, (tuple, list)):
        if len(result) == 0:
            return ("pass", "")
        first = result[0]
        if isinstance(first, str) and first.strip().lower() in {
            "refuse", "pass", "allow", "ok", "fail", "failed", "reject",
            "rejected", "deny", "denied", "hold",
        }:
            status_word = first.strip().lower()
            status = "refuse" if status_word in {
                "refuse", "fail", "failed", "reject", "rejected", "deny",
                "denied", "hold",
            } else "pass"
            reason = result[1] if len(result) > 1 else ""
            return (status, "" if reason is None else str(reason))
        # A non-empty problem list counts as refuse, reason = first item.
        return ("refuse", "" if first is None else str(first))
    return ("pass" if bool(result) else "refuse", "")


def test_case_replayed():
    case = json.loads(CASE_PATH.read_text(encoding="utf-8"))
    assert case["id"] == "c12-done-no-evidence"
    assert case["kind"] == "gate"
    module_name = case["module"]
    if not module_name.startswith("superleader."):
        module_name = "superleader." + module_name
    import importlib

    module = importlib.import_module(module_name)
    func = getattr(module, case["function"])
    inp = case["input"]
    args = inp.get("args", [])
    kwargs = inp.get("kwargs", {}) or {}
    result = func(*args, **kwargs)
    status, reason = _normalise(result)
    assert status == case["expect"], (status, reason, result)
    expected_reason = case["reason"]
    haystack = (str(reason) + " " + str(result)).lower()
    assert expected_reason.lower() in haystack, (reason, expected_reason)


def test_check_note_by_second_actor_passes():
    notes = [
        {"by": "builder", "note": "READY b1 abc1234"},
        {"by": "verifier", "note": "CHECK exit=0 pytest -q"},
    ]
    status, _ = _normalise(verify_gate.gate(notes))
    assert status == "pass"


def test_same_check_note_by_author_alone_refused():
    notes = [
        {"by": "builder", "note": "READY b1 abc1234"},
        {"by": "builder", "note": "CHECK exit=0 pytest -q"},
    ]
    status, _ = _normalise(verify_gate.gate(notes))
    assert status == "refuse"
