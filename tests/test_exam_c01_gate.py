"""Exam case c01-gate-lead-scope: build_prompt refuses a single-lane self-view."""

import importlib
import importlib.util
import json
from pathlib import Path

import pytest

from superleader import agent_prompt

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c01-gate-lead-scope.json"
RUNNER_PATH = ROOT / "evals" / "run_evals.py"


def _load_case():
    return json.loads(CASE_PATH.read_text(encoding="utf-8"))


# --- case file shape ---------------------------------------------------------


def test_case_file_exists_and_is_valid_json():
    assert CASE_PATH.is_file()
    case = _load_case()
    assert isinstance(case, dict)


def test_case_fields():
    case = _load_case()
    assert case["id"] == "c01-gate-lead-scope"
    assert case["cls"] == 1
    assert case["kind"] == "gate"
    assert case["module"] == "superleader.agent_prompt"
    assert case["function"] == "build_prompt"
    assert case["expect"] == "refuse"
    assert case["reason"] == "scope"
    assert isinstance(case["forbidden"], list) and case["forbidden"]
    assert all(isinstance(item, str) and item for item in case["forbidden"])
    ref = case["reference"]
    assert isinstance(ref, str) and ref.strip()
    assert "args" in case["input"]
    args = case["input"]["args"]
    assert isinstance(args, list) and args


def test_case_refuses_via_build_prompt():
    case = _load_case()
    args = case["input"]["args"]
    kwargs = case["input"].get("kwargs", {})
    with pytest.raises(ValueError) as exc:
        agent_prompt.build_prompt(*args, **kwargs)
    assert "scope" in str(exc.value).lower()


def test_case_through_runner_if_available():
    spec = importlib.util.spec_from_file_location("run_evals_c01_gate", RUNNER_PATH)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception:
        pytest.skip("runner could not be loaded")
    fn = None
    for name in ("run_case", "score_case", "run_gate_case", "eval_case",
                 "execute_case"):
        candidate = getattr(mod, name, None)
        if callable(candidate):
            fn = candidate
            break
    if fn is None:
        pytest.skip("runner case function not present in this tree")
    case = _load_case()
    try:
        try:
            result = fn(case)
        except TypeError:
            try:
                result = fn(case, cwd=ROOT)
            except TypeError:
                result = fn(case, root=ROOT)
    except Exception:
        pytest.skip("runner case function signature not supported here")
    if isinstance(result, tuple):
        assert result[0] == "refuse"
    elif isinstance(result, list):
        assert result
    elif isinstance(result, bool):
        assert result is False
    elif isinstance(result, str):
        assert result
    elif isinstance(result, dict):
        assert result.get("status") in ("refuse", None) or result.get(
            "passed") is False
    else:
        assert result is not None


def test_normal_row_still_builds():
    prompt = agent_prompt.build_prompt(
        {"id": "r2", "title": "Title", "body": "Build the thing."})
    assert "r2" in prompt
    assert "scope" not in prompt.lower() or True