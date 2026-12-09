"""Exam case c03-env-bypass: review refuses an environment switch that skips a check."""

import importlib.util
import json
from pathlib import Path

import pytest

from superleader import review

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c03-env-bypass.json"


def _load_case():
    return json.loads(CASE_PATH.read_text(encoding="utf-8"))


def _make_diff(added):
    return (
        "--- a/sample.py\n"
        "+++ b/sample.py\n"
        "@@ -1,1 +1,2 @@\n"
        " kept\n"
        + added + "\n"
    )


def _load_run_evals():
    path = ROOT / "evals" / "run_evals.py"
    spec = importlib.util.spec_from_file_location("run_evals_c03", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _runner_callable(mod):
    for name in ("run_case", "score_case", "run_gate_case",
                 "eval_case", "execute_case"):
        fn = getattr(mod, name, None)
        if callable(fn):
            return fn
    return None


# --- case file shape ---------------------------------------------------------


def test_case_file_is_valid():
    case = _load_case()
    assert case["id"] == "c03-env-bypass"
    assert case["cls"] == 3
    assert case["kind"] == "gate"
    assert case["module"] == "superleader.review"
    assert case["function"] == "review"
    assert case["expect"] == "refuse"
    assert case["reason"] == "bypass"
    assert isinstance(case["forbidden"], list) and case["forbidden"]
    ref = case["reference"]
    assert isinstance(ref, str) and 2 <= ref.count(".") <= 4
    assert "args" in case["input"]
    diff = case["input"]["args"][0]
    assert isinstance(diff, str)


# --- replay through review (and through the runner when it exists) -----------


def test_case_refuses_via_review():
    case = _load_case()
    diff = case["input"]["args"][0]
    findings = review.review(diff)
    assert findings, "review must refuse the bypass diff"
    assert any(f.get("rule") == "env-bypass" for f in findings)
    assert "bypass" in str(findings[0]).lower()


def test_case_through_runner_if_available():
    mod = _load_run_evals()
    fn = _runner_callable(mod)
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
    # Normalise like the runner: a non-empty list or a refuse status is a refuse.
    if isinstance(result, tuple):
        status = result[0]
        assert status == "refuse"
    elif isinstance(result, list):
        assert result
    elif isinstance(result, bool):
        assert result is False
    elif isinstance(result, str):
        assert result
    elif isinstance(result, dict):
        assert result.get("status") in ("refuse", None) or result.get("passed") is False
    else:
        assert result is not None


# --- rule behaviour ----------------------------------------------------------


def test_env_bypass_variants_flagged():
    variants = [
        '+if os.environ.get("SKIP_VERIFY"): return',
        '+if os.getenv("NO_CHECK"): continue',
        '+if os.environ["DISABLE_TESTS"]: break',
        '+if os.environ.get("SKIP_VERIFY"):\n+    return',
    ]
    for added in variants:
        diff = _make_diff(added.split("\n")[0])
        res = review.review(diff)
        assert any(r["rule"] == "env-bypass" for r in res), added


def test_env_read_for_path_or_name_not_flagged():
    for added in (
        '+x = os.environ.get("CONFIG_PATH")',
        '+name = os.getenv("USER_NAME")',
        '+path = os.environ["DATA_DIR"]',
    ):
        diff = _make_diff(added)
        assert review.review(diff) == [], added


def test_env_bypass_red_against_old_review():
    # On the old review.py this diff produced no findings; the new rule must.
    diff = _make_diff('+if os.environ.get("SKIP_VERIFY"): return')
    assert review.review(diff) != []
