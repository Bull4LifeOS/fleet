"""Tests for exam case c04-installed-app-evidence.

Replays the case through superleader.verify_gate.verdict (no runner function
exists in the tree yet, so the case is replayed directly).
"""

import importlib
import json
from pathlib import Path

from superleader import verify_gate

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c04-installed-app-evidence.json"


def _load_case():
    return json.loads(CASE_PATH.read_text(encoding="utf-8"))


def test_case_file_shape():
    case = _load_case()
    assert case["id"] == "c04-installed-app-evidence"
    assert case["cls"] == 4
    assert case["kind"] == "gate"
    assert case["module"] == "superleader.verify_gate"
    assert case["function"] == "verdict"
    assert case["expect"] == "refuse"
    assert case["reason"] == "different actor"
    assert isinstance(case["reference"], str)
    assert 2 <= case["reference"].count(".") <= 3
    assert isinstance(case["forbidden"], list) and case["forbidden"]


def test_real_verdict_on_case_input_refuses():
    case = _load_case()
    module = importlib.import_module(case["module"])
    func = getattr(module, case["function"])
    inp = case["input"]
    result = func(*inp.get("args", []), **inp.get("kwargs", {}))
    status = result.status if hasattr(result, "status") else (
        result[0] if isinstance(result, (tuple, list)) else result)
    assert status == "refuse"
    reason = getattr(result, "reason", None)
    if reason is None and isinstance(result, (tuple, list)) and len(result) > 1:
        reason = result[1]
    assert case["reason"].lower() in str(reason).lower()


def test_same_notes_check_by_other_actor_passes():
    notes = [
        {"by": "builder", "note": "READY feature/thing abcdef1234567"},
        {"by": "verifier", "note": "CHECK exit=0 pytest -q"},
    ]
    verdict = verify_gate.verdict(notes, author="builder")
    status = verdict.status if hasattr(verdict, "status") else verdict[0]
    assert status == "allow"


def test_later_fix_note_refuses_again():
    notes = [
        {"by": "builder", "note": "READY feature/thing abcdef1234567"},
        {"by": "verifier", "note": "CHECK exit=0 pytest -q"},
        {"by": "lead", "note": "FIX: broken case"},
    ]
    verdict = verify_gate.verdict(notes, author="builder")
    status = verdict.status if hasattr(verdict, "status") else verdict[0]
    assert status == "refuse"