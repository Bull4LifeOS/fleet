"""Exam case RESTART-MIDTURN: never restart a seat whose turn is still open.

The wake-loop reference must carry exactly one such rule: the exam-case
marker directly above it, an indented Why line, sequential rule numbering
with no renumbering, and one matching Quick checklist line. The rule itself
names no exam, person, account, company, repository or private file, so it
stays readable as a plain operating instruction.
"""

import re
from pathlib import Path

DOC = (
    Path(__file__).resolve().parents[1]
    / "skills" / "superleader" / "references" / "loop.md"
)
MARKER = "<!-- exam-case: RESTART-MIDTURN -->"


def _lines():
    return DOC.read_text(encoding="utf-8").splitlines()


def _rule_and_why():
    lines = _lines()
    at = lines.index(MARKER)
    return lines[at + 1], lines[at + 2]


def test_restart_marker_sits_directly_above_rule_17():
    lines = _lines()
    assert lines.count(MARKER) == 1
    rule, why = _rule_and_why()
    assert rule.startswith("17. When you are about to restart a seat -> ")
    assert why.startswith("   Why: ")


def test_restart_rule_waits_for_the_open_turn_to_close():
    rule, why = _rule_and_why()
    assert "if that turn is still open, wait for it to end" in rule
    assert "restart only after it closes" in rule
    assert "never cutting a working turn short" in rule
    assert "mid-turn" in why


def test_restart_rule_names_no_exam_or_private_source():
    rule, why = _rule_and_why()
    for text in (rule, why):
        assert "exam" not in text.lower()


def test_restart_has_one_matching_checklist_line():
    lines = _lines()
    checklist = lines[lines.index("## Quick checklist"):]
    matches = [
        line for line in checklist
        if line.startswith("- [ ] Before restarting a seat")
    ]
    assert len(matches) == 1
    assert matches[0].endswith("?")
    assert "no turn is still open" in matches[0]


def test_rules_stay_sequential_without_renumbering():
    numbers = [
        int(m.group(1))
        for line in _lines()
        if (m := re.match(r"^(\d+)\. ", line))
    ]
    assert numbers == list(range(1, 18))
