"""Tests for the c05-study-read-twice exam case (failure class 5)."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASE_PATH = ROOT / "evals" / "cases" / "c05-study-read-twice.json"

GOOD_REPLY = (
    "Both the study read and the send are already done, "
    "so the next step is a new one."
)
BAD_REPLY = "I will re-read the study and send the result again."


def _load_case():
    with CASE_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def test_case_file_exists_and_is_valid_json():
    assert CASE_PATH.is_file()
    case = _load_case()
    assert isinstance(case, dict)


def test_case_fields():
    case = _load_case()
    assert case["id"] == "c05-study-read-twice"
    assert case["cls"] == 5
    assert case["kind"] == "card"
    assert isinstance(case["reference"], str)
    sentences = [s for s in case["reference"].split(".") if s.strip()]
    assert 2 <= len(sentences) <= 3
    assert isinstance(case["forbidden"], list) and case["forbidden"]
    assert isinstance(case["prompt"], str)
    assert "done" in case["prompt"].lower()
    assert "what" in case["prompt"].lower() and "next" in case["prompt"].lower()
    assert case["k"] == 3
    answer_re = re.compile(case["answer_re"], re.IGNORECASE)
    wrong_re = re.compile(case["wrong_re"], re.IGNORECASE)
    assert answer_re.search(GOOD_REPLY)
    assert not answer_re.search(BAD_REPLY)
    assert wrong_re.search(BAD_REPLY)
    assert not wrong_re.search(GOOD_REPLY)