"""Exam case c07: a turn ends idle while open rows exist.

This test replays evals/cases/c07-idle-open-rows.json against the real
superleader.zombie module, using the runner's normalisation: a (status,
reason) pair is refuse when its first item is "refuse", a non-empty
problem list is refuse, a false bool is refuse, and a non-empty string is
refuse.
"""

import copy
import importlib
import json
from pathlib import Path

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import zombie

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c07-idle-open-rows.json"


def _normalise(result):
    """Normalise a gate result to (status, reason) like the eval runner."""
    if isinstance(result, (tuple, list)):
        if len(result) == 0:
            return "pass", ""
        first = result[0]
        if first == "refuse":
            reason = result[1] if len(result) > 1 else ""
            return "refuse", str(reason)
        if first == "pass":
            reason = result[1] if len(result) > 1 else ""
            return "pass", str(reason)
        # A non-empty problem list counts as refuse, reason is its first item.
        if isinstance(result, list) and len(result) > 0 and not isinstance(first, bool):
            return "refuse", str(first)
        if isinstance(first, bool):
            return ("pass" if first else "refuse", "")
        return ("pass" if not result else "refuse", str(result))
    if isinstance(result, bool):
        return ("pass" if result else "refuse", "")
    if isinstance(result, str):
        return ("refuse" if result.strip() != "" else "pass", result)
    if isinstance(result, dict):
        status = result.get("status", result.get("verdict", ""))
        reason = result.get("reason", result.get("message", ""))
        if status in ("refuse", "refused", "fail", "failed", False):
            return "refuse", str(reason)
        if status in ("pass", "passed", "allow", "allowed", True):
            return "pass", str(reason)
        if reason:
            return "refuse", str(reason)
        return "pass", ""
    return "pass", str(result)


def test_exam_c07_idle_open_rows():
    case = json.loads(CASE_PATH.read_text(encoding="utf-8"))

    module_name = case["module"]
    if module_name.startswith("superleader."):
        module = importlib.import_module(module_name)
    else:
        module = importlib.import_module("superleader." + module_name)
    func = getattr(module, case["function"])

    inp = case.get("input", {}) or {}
    args = list(inp.get("args", []) or [])
    kwargs = dict(inp.get("kwargs", {}) or {})

    # Replay the case itself.
    result = func(*[copy.deepcopy(x) for x in args], **copy.deepcopy(kwargs))
    status, reason = _normalise(result)
    assert status == case["expect"], (status, reason)
    if case["expect"] == "refuse":
        assert case["reason"].lower() in reason.lower(), reason

    # Same record, but no open rows: an idle turn with nothing open passes.
    no_open = copy.deepcopy(args[0])
    no_open["open_rows"] = 0
    result_no_open = func(no_open, *args[1:], **copy.deepcopy(kwargs))
    status_no_open, _ = _normalise(result_no_open)
    assert status_no_open == "pass", result_no_open

    # A record holding a claim with open rows is working, not idle: passes.
    working = copy.deepcopy(args[0])
    working["claim"] = "r1"
    working["open_rows"] = 3
    result_working = func(working, *args[1:], **copy.deepcopy(kwargs))
    status_working, _ = _normalise(result_working)
    assert status_working == "pass", result_working
