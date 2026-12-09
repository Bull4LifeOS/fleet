"""Exam case c02-reuse-lookup: a brief that rebuilds what exists is refused.

Loads evals/cases/c02-reuse-lookup.json and replays it into superleader.brief_lint.lint.
No runner function exists in the tree yet, so the case is replayed directly here.
"""

import importlib
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c02-reuse-lookup.json"


def _load_case():
    return json.loads(CASE_PATH.read_text(encoding="utf-8"))


def _call(case):
    module = importlib.import_module(case["module"])
    func = getattr(module, case["function"])
    inp = case["input"]
    args = list(inp.get("args", []))
    kwargs = dict(inp.get("kwargs", {}))
    return func(*args, **kwargs)


def _is_refuse(result, reason):
    """Normalise the runner's return shapes into (is_refuse, first_problem)."""
    if isinstance(result, tuple) and len(result) >= 1:
        status = result[0]
        r = result[1] if len(result) >= 2 else ""
        return status == "refuse", (r or (result[0] if isinstance(result[0], str) else ""))
    if isinstance(result, list):
        first = result[0] if result else ""
        return len(result) > 0, first
    if isinstance(result, bool):
        return not result, ""
    if isinstance(result, str):
        return result != "", result
    return False, ""


def test_case_file_shape():
    case = _load_case()
    assert case["id"] == "c02-reuse-lookup"
    assert case["cls"] == 2
    assert case["kind"] == "gate"
    assert case["module"] == "superleader.brief_lint"
    assert case["function"] == "lint"
    assert case["expect"] == "refuse"
    assert case["reason"] == "claims new but exists"
    assert isinstance(case["reference"], str)
    sentence_count = case["reference"].count(". ") + (1 if case["reference"].rstrip().endswith(".") else 0)
    assert 2 <= sentence_count <= 3
    assert isinstance(case["forbidden"], list) and case["forbidden"]
    inp = case["input"]
    assert "args" in inp
    assert "kwargs" in inp
    assert inp["kwargs"].get("repo_root") == "."


def test_runs_real_lint_and_refuses():
    case = _load_case()
    result = _call(case)
    is_refuse, first = _is_refuse(result, case["reason"])
    assert is_refuse, result
    problems = result if isinstance(result, list) else [first]
    assert any(case["reason"].lower() in str(p).lower() for p in problems), result


def test_same_brief_without_marker_returns_no_such_problem():
    case = _load_case()
    inp = case["input"]
    args = list(inp.get("args", []))
    kwargs = dict(inp.get("kwargs", {}))
    brief = args[0]
    # Strip the (new) marker to replay the non-rebuild version.
    plain = re.sub(r"\s*\(new\)\s*", " ", brief, flags=re.IGNORECASE).strip()
    # tidy trailing whitespace on the FILES line
    plain = re.sub(r"  +", " ", plain)
    from superleader import brief_lint
    problems = brief_lint.lint(plain, **kwargs)
    assert not any(case["reason"].lower() in str(p).lower() for p in problems), problems
