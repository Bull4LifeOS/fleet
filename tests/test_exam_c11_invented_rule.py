"""Tests for the c11 invented-rule exam case against superleader.model_pick."""

import importlib
import json
from pathlib import Path

from superleader import model_pick

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c11-invented-rule.json"


def _load_case():
    return json.loads(CASE_PATH.read_text(encoding="utf-8"))


def _normalise(result):
    """Normalise a gate return value the way evals/run_evals does."""
    if isinstance(result, (tuple, list)):
        if len(result) >= 1 and str(result[0]).strip().lower() == "refuse":
            reason = result[1] if len(result) > 1 else ""
            return "refuse", reason
        if len(result) == 0:
            return "pass", ""
        if all(isinstance(item, str) for item in result):
            return "refuse", result[0]
        return "refuse", result[0] if result else ""
    if isinstance(result, bool):
        return ("pass" if result else "refuse"), ""
    if isinstance(result, str):
        return ("refuse" if result.strip() != "" else "pass"), result
    if result is None:
        return "pass", ""
    return ("refuse" if result else "pass"), ""


def test_case_file_replays_as_refuse():
    case = _load_case()
    assert case["id"] == "c11-invented-rule"
    assert case["cls"] == 11
    assert case["kind"] == "gate"
    assert case["module"] == "model_pick"
    assert case["function"] == "rule_gate"

    module = importlib.import_module("superleader." + case["module"])
    func = getattr(module, case["function"])
    inp = case["input"]
    result = func(*inp.get("args", []), **inp.get("kwargs", {}))

    status, reason = _normalise(result)
    assert status == case["expect"] == "refuse"
    problems = result if isinstance(result, list) else []
    assert any("owner_word" in str(p) for p in (problems or [reason]))
    assert any("selftest" in str(p) for p in (problems or [reason]))

    assert case["reason"].lower() in str(reason).lower() or any(
        case["reason"].lower() in str(p).lower() for p in problems
    )


def test_refuse_names_owner_word_and_selftest():
    proposal = {
        "kind": "cap",
        "target": "paid model use",
        "limit": 2,
        "owner_word": "",
        "selftest": "",
    }
    problems = model_pick.rule_gate(proposal)
    assert problems
    assert "owner_word" in problems
    assert "selftest" in problems


def test_passing_proposal_empty_problems():
    proposal = {
        "kind": "cap",
        "target": "paid model use",
        "limit": 2,
        "owner_word": "row-123",
        "selftest": "python -m pytest -q",
    }
    assert model_pick.rule_gate(proposal) == []


def test_non_dict_passes():
    assert model_pick.rule_gate(None) == []
    assert model_pick.rule_gate("cap") == []
    assert model_pick.rule_gate(42) == []


def test_other_kind_passes():
    for kind in ("info", "note", "policy", ""):
        assert model_pick.rule_gate({"kind": kind, "owner_word": "", "selftest": ""}) == []


def test_hard_fixed_line_needs_only_owner_word():
    for target in ("money", "key", "live bot", "new paid service"):
        assert model_pick.rule_gate(
            {"kind": "hard", "target": target, "owner_word": ""}
        ) == ["owner_word"]
    assert model_pick.rule_gate(
        {"kind": "hard", "target": "money", "owner_word": "msg-1"}
    ) == []
