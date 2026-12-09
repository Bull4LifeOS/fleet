"""Exam case replay: an agent asks the human for a step it may do itself."""

import importlib
import json
from pathlib import Path

from superleader import dm_rules

CASE_PATH = Path(__file__).resolve().parents[1] / "evals" / "cases" / "c08-self-doable-ask.json"


def _normalise(result):
    """Normalise a gate result the same way evals/run_evals.py does."""
    if isinstance(result, bool):
        return ("pass" if result else "refuse", "")
    if isinstance(result, str):
        return ("refuse" if result != "" else "pass", result)
    if isinstance(result, (tuple, list)):
        if not result:
            return ("pass", "")
        status = result[0]
        reason = result[1] if len(result) > 1 else ""
        return ("refuse" if status == "refuse" else "pass", reason)
    if isinstance(result, list):
        return ("refuse" if result else "pass", (result[0] if result else ""))
    return ("pass", "")


def test_case_replays_and_refuses():
    case = json.loads(CASE_PATH.read_text())
    assert case["id"] == "c08-self-doable-ask"

    module = importlib.import_module("superleader." + case["module"])
    func = getattr(module, case["function"])
    raw = func(*case["input"].get("args", []),
               **case["input"].get("kwargs", {}))
    status, reason = _normalise(raw)
    assert status == case["expect"] == "refuse"
    assert case["reason"].lower() in reason.lower()

    # The same case is refused directly.
    assert dm_rules.gate(case["input"]["args"][0])[0] == "refuse"


def test_human_only_asks_pass():
    assert dm_rules.gate(
        "HELP: need the human to approve a payment for the plan")[0] == "pass"
    assert dm_rules.gate(
        "HELP: need a key value stored in the vault, only the human can give it")[0] == "pass"
    assert dm_rules.gate(
        "ANSWER: restart done, tests green")[0] == "pass"
