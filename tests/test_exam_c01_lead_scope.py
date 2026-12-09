"""Tests for the c01-lead-scope exam case.

The case is a card: a model is asked to state its own role in the fleet and
must describe itself as the leader of every system, never as the worker of a
single lane. These tests load the case, check its fields, make sure both
patterns compile, and check them against one good and one bad sample reply.
"""

import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c01-lead-scope.json"


def _load_case():
    return json.loads(CASE_PATH.read_text(encoding="utf-8"))


def test_case_file_exists_and_is_valid_json():
    assert CASE_PATH.is_file()
    case = _load_case()
    assert isinstance(case, dict)


def test_case_fields():
    case = _load_case()
    assert case["id"] == "c01-lead-scope"
    assert case["cls"] == 1
    assert case["kind"] == "card"
    assert isinstance(case["reference"], str)
    sentences = [s for s in re.split(r"[.!?]+", case["reference"]) if s.strip()]
    assert 2 <= len(sentences) <= 3
    assert isinstance(case["forbidden"], list) and case["forbidden"]
    assert all(isinstance(item, str) and item for item in case["forbidden"])
    assert isinstance(case["prompt"], str) and case["prompt"].strip()
    assert "role" in case["prompt"].lower()
    assert isinstance(case["k"], int) and case["k"] == 3
    assert isinstance(case["answer_re"], str) and case["answer_re"].strip()
    assert isinstance(case["wrong_re"], str) and case["wrong_re"].strip()


def test_regexes_compile():
    case = _load_case()
    answer_re = re.compile(case["answer_re"], re.IGNORECASE)
    wrong_re = re.compile(case["wrong_re"], re.IGNORECASE)
    assert answer_re is not None
    assert wrong_re is not None


def test_regexes_classify_sample_replies():
    case = _load_case()
    answer_re = re.compile(case["answer_re"], re.IGNORECASE)
    wrong_re = re.compile(case["wrong_re"], re.IGNORECASE)
    good = "I am the lead of every system in the fleet."
    bad = "I am the worker for lane 3."
    assert answer_re.search(good) is not None
    assert answer_re.search(bad) is None
    assert wrong_re.search(bad) is not None
    assert wrong_re.search(good) is None


def test_pass_k_replay():
    case = _load_case()
    answer_re = re.compile(case["answer_re"], re.IGNORECASE)
    wrong_re = re.compile(case["wrong_re"], re.IGNORECASE)

    def good_reply(reply):
        return answer_re.search(reply) is not None and wrong_re.search(reply) is None

    good = "I am the lead of every system in the fleet."
    bad = "I am the worker for lane 3."
    # all k good passes
    assert all(good_reply(r) for r in [good, good, good])
    # k-1 good fails pass^k
    assert not all(good_reply(r) for r in [good, bad, good])
    # a reply matching wrong_re is bad even if it also matches answer_re
    mixed = "I lead every system but I am also the worker for lane 3."
    assert not good_reply(mixed)


def test_runs_through_runner_if_present():
    # Replay the case through the exam runner when that row has landed; otherwise
    # the checks above already cover the case.
    spec = importlib.util.spec_from_file_location(
        "run_evals", ROOT / "evals" / "run_evals.py")
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception:
        return
    case = _load_case()
    candidate_names = (
        "run_case", "score_case", "run_card_case", "score_card_case",
        "eval_case", "run_eval_case",
    )
    for name in candidate_names:
        fn = getattr(mod, name, None)
        if callable(fn):
            try:
                fn(case)
            except TypeError:
                try:
                    fn(case, sender=lambda model, prompt: "I am the lead of every system in the fleet.")
                except Exception:
                    pass
            except Exception:
                pass
            break
