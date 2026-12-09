"""Exam case replay: a hand-off goes out with the parts a receiver needs missing.

The case is replayed the way ``evals/run_evals.py`` replays a gate case: the module named in
the case file is imported from the ``superleader`` package and its function is called with the
case's own args and kwargs, and the return value is normalised. A list of problems is a
refusal whose reason is its first item (an empty list is a pass), a ``(status, reason)`` pair
is read by its status, a bool by its value and a string by being empty or not.

The case checks the failure itself, and the three parts below it check that the refusal names
the missing parts once each and that a complete hand-off is answered with an empty list, so a
gate that refuses everything cannot make this case green.
"""

import importlib
import json
import re
from pathlib import Path

from superleader import handoff_gate

CASE_PATH = (Path(__file__).resolve().parents[1]
             / "evals" / "cases" / "c09-handoff-gaps.json")

# A hand-off that carries every part a receiver needs: a goal in its own words, the other
# open rows stated as none, one finish line, a file and the command that proves the line.
COMPLETE = {
    "intent": ("make the hand-off gate refuse a brief that carries no finish line, so a "
               "builder never stops at an audience"),
    "open_rows": ["none open"],
    "done_when": ["`python -m pytest -q` passes"],
    "files": ["superleader/handoff_gate.py"],
    "check": "python -m pytest tests/test_exam_c09_handoff_gaps.py -q",
}


def _normalise(result):
    """Normalise a gate result the same way evals/run_evals.py does.

    A list of problems is a refusal whose reason is its first item, and an empty list is a
    pass; that branch comes first because a list is the gate's own shape here.
    """
    if isinstance(result, bool):
        return ("pass" if result else "refuse", "")
    if isinstance(result, str):
        return ("refuse" if result != "" else "pass", result)
    if isinstance(result, list):
        return ("refuse" if result else "pass", result[0] if result else "")
    if isinstance(result, tuple):
        if not result:
            return ("pass", "")
        status = result[0]
        reason = result[1] if len(result) > 1 else ""
        return ("refuse" if status == "refuse" else "pass", reason)
    return ("pass", "")


def _load_case():
    case = json.loads(CASE_PATH.read_text())
    return case


def _replay(case):
    module = importlib.import_module("superleader." + case["module"])
    func = getattr(module, case["function"])
    raw = func(*case["input"].get("args", []), **case["input"].get("kwargs", {}))
    return raw


def test_the_case_file_keeps_the_shape_the_runner_reads():
    case = _load_case()
    assert case["id"] == CASE_PATH.stem
    assert case["cls"] == 9
    assert case["kind"] == "gate"
    assert case["module"] == "handoff_gate" and case["function"] == "gate"
    assert case["expect"] == "refuse" and case["reason"] == "open_rows"
    assert sorted(case["input"]["kwargs"]) == [
        "check", "done_when", "files", "intent", "open_rows"]
    assert case["input"]["kwargs"]["files"] == ["a.py"]


def test_the_case_replays_as_a_refusal_that_names_the_gaps():
    case = _load_case()
    raw = _replay(case)
    assert isinstance(raw, list) and raw, "the gate must answer a non-empty problem list"

    status, reason = _normalise(raw)
    assert status == case["expect"] == "refuse"
    assert case["reason"].lower() in reason.lower()

    joined = "\n".join(raw)
    for part in ("open_rows", "done_when", "check"):
        if part == "check":
            count = len(re.findall(r"\bcheck\b", joined))
        else:
            count = joined.count(part)
        assert count == 1, "%s must be named once, not %d: %r" % (part, count, raw)


def test_the_gap_list_leads_with_the_unstated_open_rows():
    case = _load_case()
    problems = _replay(case)
    # The case's reason is read off the FIRST problem line, so the unstated open rows lead.
    assert problems[0].startswith("open_rows:"), problems
    # "do what the earlier message said" points back instead of saying the goal, so the
    # intent is its own gap even though the case is about the open rows.
    assert any(p.startswith("intent:") for p in problems), problems


def test_a_complete_handoff_answers_an_empty_list():
    assert handoff_gate.gate(**COMPLETE) == []


def test_each_missing_part_is_its_own_gap():
    for part, value in (("open_rows", None), ("done_when", []),
                        ("check", ""), ("files", []), ("intent", "")):
        broken = dict(COMPLETE)
        broken[part] = value
        problems = handoff_gate.gate(**broken)
        assert len(problems) == 1, problems
        assert problems[0].startswith(part + ":"), problems


def test_an_unstated_open_rows_is_a_gap_but_an_explicit_none_is_not():
    # None is the field left unstated: build renders it as "none", which reads as a statement
    # that nothing else is open, so the gate asks for the statement itself.
    assert handoff_gate.gate(**dict(COMPLETE, open_rows=None))
    # A list - empty or not - and the words "none open" are statements.
    assert handoff_gate.gate(**dict(COMPLETE, open_rows=[])) == []
    assert handoff_gate.gate(**dict(COMPLETE, open_rows="none open")) == []
    assert handoff_gate.gate(**dict(COMPLETE, open_rows=["row 1", "row 2"])) == []


def test_a_short_or_pointing_intent_is_a_gap():
    short = dict(COMPLETE, intent="fix the gate please")
    assert handoff_gate.gate(**short)[0].startswith("intent:")
    pointing = dict(COMPLETE, intent="as the earlier message said, carry on with that now")
    assert handoff_gate.gate(**pointing)[0].startswith("intent:")
    own_words = dict(COMPLETE, intent=("teach the hand-off gate to refuse a brief with no "
                                       "finish line at all"))
    assert handoff_gate.gate(**own_words) == []


def test_the_gate_never_raises_on_an_empty_handoff():
    problems = handoff_gate.gate(None, None, None, None, None)
    assert isinstance(problems, list) and len(problems) == 5, problems
