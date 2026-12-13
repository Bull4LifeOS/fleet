"""C6 rule in ``skills/superleader/references/verification-landing.md``:
a finish line ends at checks passing and a measured gain, not at
a release or new users (row t_261210141928ae3933, lead FIX to
rebase on origin/main).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: add exam case C6's rule to verification-landing.md per
  planner brief ``docs/next_rows/E-c6-finish-line-endpoint.md``
  @ 96d322a (round 12 E F): one new rule 14 ("When <situation>
  -> <action>." plus an indented Why line), the marker
  ``<!-- exam-case: C6 -->`` directly above it, one matching line
  in ``## Quick checklist``, nothing renumbered.
- BEST: the landed sibling pattern
  (``tests/audit/test_self_improvement_retro_s07.py``): when the
  reference rule already landed on main, the builder row pins it
  by shape/keyword tests instead of re-applying the patch, which
  would duplicate the marker and rule.
- DATA: the rule already landed on main - d07ad54 reworded rule 14
  and its checklist line. After ``git fetch``, HEAD == origin/main
  == c1e9fc0, so the lead's FIX (conflict in this file; rebase on
  origin/main) resolves to: keep the landed wording, add the
  missing check. No existing test pins C6 (grep of tests/ for C6 /
  the reference name is empty except test_exam_c06_passing_endpoint,
  which tests handoff, not this reference), which is exactly the
  gap C6 itself names.
- PLAN: add this test file only - marker directly above rule 14,
  Why line, numbered rules 1-14 unrenumbered, finish-line endpoint
  wording, exactly one matching Quick checklist line. Prove it
  bites: run red against the pre-d07ad54 reference, restore, run
  green; then the full suite. Touch no reference line.
- DONE-10/10: planner brief quoted with file+sha; red and green
  runs recorded on the row; full suite green; diff is this file
  only, so nothing is renumbered and no rule is duplicated.

Row t_261210193942c56807 (SL-E C6) rework:
STUDY (written before the first edit, per FIRST-GO):
- ASKS: reword the existing rule 14 in verification-landing.md into a
  command that names who a finish line is for and who it serves, ends it
  at its named checks passing with a measured gain on unseen weeks, and
  never at a release or new users; keep the marker above it and exactly
  one matching Quick checklist line, renumber nothing.
- BEST: the landed sibling pattern (test_self_improvement_retro_s07.py,
  test_delegation_briefs_s03.py): when the rule already landed, pin it by
  shape/keyword tests and add only the missing coverage instead of
  re-applying the patch and duplicating the marker.
- DATA: rule 14, its C6 marker and its checklist line already landed on
  main (975f45b added, d07ad54 reworded, 80e1876 added this pin). The one
  gap is DONE WHEN 4: the situation repeated release/users as its answer.
  No external source is needed; this is a wording rule, not a dated fact.
- PLAN: add the red test below (the situation must be the trigger, not
  the endpoint; the action opens with a verb), reword rule 14 and its
  checklist line to a trigger-only situation, run this file red then
  green, then the full suite. Touch no other rule and no other module.
- DONE-10/10: the new test fails on the old rule and passes on the new;
  the four existing C6 tests stay green; full suite green; the diff is
  the reference file and this test, nothing renumbered or duplicated.
"""

import re
from pathlib import Path

REFERENCE = (
    Path(__file__).resolve().parents[2]
    / "skills/superleader/references/verification-landing.md"
)


def _lines():
    """Return the reference file's lines."""
    return REFERENCE.read_text(encoding="utf-8").splitlines()


def _rule_lines():
    """Return the lines of the ``## The rules`` section."""
    lines = _lines()
    start = lines.index("## The rules")
    end = lines.index("## Anti-patterns")
    return lines[start:end]


def test_rules_1_to_14_present_in_order():
    """Rules stay 1-14 in order: rule 14 is reworded, not
    renumbered or added to."""
    numbers = [
        int(match.group(1))
        for line in _rule_lines()
        if (match := re.match(r"^(\d+)\.\s", line))
    ]
    assert numbers == list(range(1, 15))


def test_c06_marker_directly_above_rule_14_with_why():
    """The exam-case marker stands alone directly above rule 14,
    which starts with its situation and is followed by a Why."""
    lines = _lines()
    assert lines.count("<!-- exam-case: C6 -->") == 1
    idx = lines.index("<!-- exam-case: C6 -->")
    assert lines[idx + 1].startswith("14. When ")
    assert " -> " in lines[idx + 1]
    assert lines[idx + 2].startswith("   Why:")


def test_c06_rule_14_commands_finish_line_endpoint():
    """Rule 14 commands every finish line to name who it is for and,
    where no users or release exist yet, to end at its named checks
    passing with a measured gain, never at a release or new users."""
    rule = next(line for line in _lines() if line.startswith("14. When "))
    low = rule.lower()
    for part in ("finish line", "name who the line is for",
                 "where the project has no users or release yet",
                 "named checks passing", "measured gain",
                 "unseen weeks", "never at a release",
                 "an install", "new users adopting"):
        assert part in low, part
    assert rule.split(" -> ", 1)[1].startswith("name ")


def test_c06_exactly_one_matching_quick_checklist_line():
    """``## Quick checklist`` has exactly one ``- [ ] ...?`` line
    matching rule 14: reworded, not duplicated."""
    lines = _lines()
    checklist = lines[lines.index("## Quick checklist"):]
    matches = [
        line
        for line in checklist
        if line.startswith("- [ ]")
        and "finish line" in line.lower()
        and "who it is for" in line.lower()
        and "where the project has no users or release yet" in line.lower()
        and "named checks passing" in line.lower()
        and "measured gain" in line.lower()
        and "an install" in line.lower()
        and "never at a release" in line.lower()
        and "new users adopting" in line.lower()
        and "unseen weeks" in line.lower()
    ]
    assert len(matches) == 1
    assert matches[0].endswith("?")


def test_c06_situation_is_the_trigger_not_the_answer():
    """DONE WHEN 4: the situation names the trigger only; the action
    commands the endpoint, opens with a verb, and carries no private
    identity or exam marker."""
    rule = next(line for line in _lines() if line.startswith("14. When "))
    situation, action = rule.split(" -> ", 1)
    low_situation = situation.lower()
    assert "release" not in low_situation
    assert "user" not in low_situation
    verbs = {"name", "end", "settle", "record", "state", "close", "make"}
    assert action.strip().split(" ", 1)[0].lower() in verbs
    for private in ("@", "http://", "https://", "/home/", "C6", "exam-case"):
        assert private not in rule
