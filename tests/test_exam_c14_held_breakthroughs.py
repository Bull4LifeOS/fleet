"""Exam case C14: a report counts breakthroughs that held on unseen data.

The fleet-health doctor reference must carry exactly one such rule: the
exam-case marker directly above it, an indented Why line, sequential rule
numbering with no renumbering, and one matching Quick checklist line.
"""

import re
from pathlib import Path

DOC = (
    Path(__file__).resolve().parents[1]
    / "skills" / "superleader" / "references" / "fleet-health-doctor.md"
)
MARKER = "<!-- exam-case: C14 -->"


def _lines():
    return DOC.read_text(encoding="utf-8").splitlines()


def test_c14_marker_sits_directly_above_rule_16():
    lines = _lines()
    assert lines.count(MARKER) == 1
    rule = lines[lines.index(MARKER) + 1]
    assert rule.startswith("16. When reporting breakthroughs -> ")
    why = lines[lines.index(MARKER) + 2]
    assert why.startswith("   Why: ")


def test_c14_rule_counts_only_what_held_on_unseen_weeks():
    lines = _lines()
    rule = lines[lines.index(MARKER) + 1]
    assert "weeks no test saw" in rule
    assert "old enough to read" in rule
    assert "never the count shipped" in rule


def test_c14_has_one_matching_checklist_line():
    lines = _lines()
    checklist = lines[lines.index("## Quick checklist"):]
    matches = [l for l in checklist if l.startswith("- [ ] When reporting breakthroughs")]
    assert len(matches) == 1
    assert matches[0].endswith("?")
    assert "weeks no test saw" in matches[0]


def test_rules_stay_sequential_without_renumbering():
    numbers = [
        int(m.group(1))
        for line in _lines()
        if (m := re.match(r"^(\d+)\. ", line))
    ]
    assert numbers == list(range(1, 17))
