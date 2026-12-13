"""Exam case C14: a report counts breakthroughs that held on unseen data.

The fleet-health doctor reference must carry exactly one such rule: the
exam-case marker directly above it, an indented Why line, sequential rule
numbering with no renumbering, and one matching Quick checklist line.

STUDY (FIRST-GO, before the first edit to the reference):
- ASKS: rewrite rule 16 in place so the card shows the held count over the
  shipped changes old enough to read, naming never the count shipped, never
  changes too new to read, and never an effort total; no second rule, no
  renumbering, one matching checklist line.
- BEST: keep the pinned prefix and fragments, swap the loose "ships too new"
  wording for the brief's exact "changes too new to read", and mirror the
  nevers in the checklist line.
- DATA: current rule 16 (fleet-health-doctor.md:44-46), its checklist line
  (fleet-health-doctor.md:98), the C14 kit line, and this file's pins, all
  read 2026-12-11; internal rule only, so no external source applies.
- PLAN: red first (assert the brief's exact fragments), rewrite rule 16 and
  the checklist line in place, then run the full suite.
- ADDED (row t_261213104640b65536, 2026-12-13): one more check,
  test_c14_rule_states_each_guarantee_once, red while the rule or its
  checklist line states a guarantee twice - the effort exclusion in two
  wordings ("the effort" and "an effort total") or the definition of held
  restated with "that is" - and green once each guarantee is stated once
  inside the one command.
- DONE-10/10: marker once, directly above rule 16; rule and checklist carry
  every named fragment and no exam or situation numbers; numbering 1-16
  unchanged; `python3 -m pytest -q` green.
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
    assert "held count" in rule
    assert "on the card" in rule
    assert "shipped changes old enough to read" in rule
    assert "never changes too new to read" in rule
    assert "never an effort total" in rule
    # A command, not the exam situation repeated: no case id, no counts.
    assert "C14" not in rule
    assert "exam" not in rule.lower()
    assert not any(ch.isdigit() for ch in rule[4:])


def test_c14_has_one_matching_checklist_line():
    lines = _lines()
    checklist = lines[lines.index("## Quick checklist"):]
    matches = [l for l in checklist if l.startswith("- [ ] When reporting breakthroughs")]
    assert len(matches) == 1
    assert matches[0].endswith("?")
    assert "weeks no test saw" in matches[0]
    assert "never the count shipped" in matches[0]
    assert "never changes too new to read" in matches[0]
    assert "never an effort total" in matches[0]


def test_c14_rule_states_each_guarantee_once():
    """One command: no guarantee is restated in a second wording.

    The repeat this stops: successive reword rows stated the same
    exclusion twice ("the effort" and again "an effort total") and the
    same definition of held twice ("held on data no test saw, that is,
    results that held on weeks no test saw"). Two wordings of one
    guarantee read as two rules and hide which clause is the command;
    the brief asks for one command that does not repeat the situation's
    wording as its own answer.
    """
    lines = _lines()
    rule = lines[lines.index(MARKER) + 1]
    body = rule.split("-> ", 1)[1]
    assert body.count("effort") == 1, body
    assert "that is" not in body, body
    checklist = [
        l for l in lines[lines.index("## Quick checklist"):]
        if l.startswith("- [ ] When reporting breakthroughs")
    ][0]
    assert checklist.count("effort") == 1, checklist
    assert "that is" not in checklist, checklist


def test_rules_stay_sequential_without_renumbering():
    numbers = [
        int(m.group(1))
        for line in _lines()
        if (m := re.match(r"^(\d+)\. ", line))
    ]
    assert numbers == list(range(1, 17))
