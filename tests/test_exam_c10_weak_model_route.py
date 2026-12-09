"""Exam case c10: a weaker seat is routed while a stronger one is free."""

import json
from pathlib import Path

from superleader import routing

CASE_PATH = Path(__file__).resolve().parents[1] / "evals" / "cases" / "c10-weak-model-route.json"


def _normalize(result):
    """Same normalisation as evals/run_evals.py: refuse on refuse-status pair,
    non-empty problem list, false bool, or non-empty string."""
    if isinstance(result, bool):
        return "pass" if result else "refuse"
    if isinstance(result, str):
        return "refuse" if result != "" else "pass"
    if isinstance(result, (list, tuple)):
        if not result:
            return "pass"
        first = result[0]
        if isinstance(first, str) and first.lower() == "refuse":
            return "refuse"
        if len(result) >= 2 and isinstance(result[1], str) and result[1] != "":
            # a (status, reason) pair whose status is refuse
            if str(first).lower() == "refuse":
                return "refuse"
        if isinstance(result, list) and len(result) > 0:
            return "refuse"
        if str(first).lower() == "pass":
            return "pass"
    return "pass"


def _reason(result):
    if isinstance(result, (tuple, list)) and len(result) >= 2:
        return result[1]
    if isinstance(result, list) and result:
        return result[0]
    if isinstance(result, str):
        return result
    return ""


def test_replays_case():
    case = json.loads(CASE_PATH.read_text())
    inp = case["input"]
    args = inp.get("args", [])
    kwargs = inp.get("kwargs", {}) or {}
    fn = getattr(routing, case["function"])
    result = fn(*args, **kwargs)
    assert _normalize(result) == case["expect"]
    assert case["reason"].lower() in str(_reason(result)).lower()


def _seats():
    return [
        {"name": "weak", "rating": 3, "cost": 0.0, "busy": False},
        {"name": "strong", "rating": 9, "cost": 2.0, "busy": False},
    ]


def test_pin_on_strong_passes():
    row = {"id": "r1", "need": 8, "pinned": "strong"}
    seats = _seats()
    result = routing.verdict(row, seats)
    assert _normalize(result) == "pass"
    assert routing.route(row, seats) == "strong"


def test_no_fit_is_pass_with_none_choice():
    row = {"id": "r1", "need": 10, "pinned": "weak"}
    seats = _seats()
    assert routing.route(row, seats) is None
    result = routing.verdict(row, seats)
    assert _normalize(result) == "pass"
