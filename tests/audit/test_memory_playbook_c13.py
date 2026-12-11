"""C13 rule in ``skills/superleader/references/memory-playbook.md``:
one goal, one source - a page shows the board's own goal title and
rules, never a copy written in a tool's code (row
t_2612101419281a7e48, lead FIX to rebase on origin/main).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: pin exam case C13's rule in memory-playbook.md per planner
  brief ``docs/next_rows/F-c13-one-goal-one-source.md`` @ 96d322a
  (round 12 E F, git6 original): one new rule 14 ("When <situation>
  -> <action>." plus an indented Why line), the marker
  ``<!-- exam-case: C13 -->`` directly above it, one matching line
  in ``## Quick checklist``, nothing renumbered. Brief INTENT
  verbatim: "Close exam case C13: a goal lives on a board with its
  title and its rule lines, while a page tool shows the same goal
  under a shorter title written inside the tool's own code. The
  action required is to give every fact a reader sees one home
  source and make each displaying tool read it there instead of
  carrying a copy, since a copy kept in code drifts stale and
  presents two versions of the same goal."
- BEST: the landed sibling pattern
  (``tests/audit/test_verification_landing_c06.py`` @ 159d17c and
  ``tests/audit/test_self_improvement_retro_s07.py`` @ 4d76cc2):
  when the reference rule already landed on main, the builder row
  pins it by shape/keyword tests instead of re-applying the patch,
  which would duplicate the marker and rule.
- DATA: the rule already landed on main - bb2b46f (SL-F CHECK,
  git9, row t_2612101311221d6448) added the marker, rule 14 and
  its checklist line with the generic single-source wording. After
  ``git fetch``, HEAD == origin/main == 0d5aafa, so the lead's FIX
  (conflict in this file; rebase on origin/main) resolves to: keep
  the landed wording, add the missing check. No existing test pins
  C13 (grep of tests/ for C13 / the reference name is empty), which
  is exactly the gap C13 itself names.
- PLAN: add this test file only - marker directly above rule 14,
  Why line, numbered rules 1-14 unrenumbered, single-source
  wording, exactly one matching Quick checklist line. Touch no
  reference line.
- DONE-10/10: planner brief quoted with file+sha; full suite green;
  diff is this file only, so nothing is renumbered and no rule is
  duplicated.
"""

import re
from pathlib import Path

REFERENCE = (
    Path(__file__).resolve().parents[2]
    / "skills/superleader/references/memory-playbook.md"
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
    """Rules stay 1-14 in order: rule 14 is the C13 rule, not
    renumbered or added to."""
    numbers = [
        int(match.group(1))
        for line in _rule_lines()
        if (match := re.match(r"^(\d+)\.\s", line))
    ]
    assert numbers == list(range(1, 15))


def test_c13_marker_directly_above_rule_14_with_why():
    """The exam-case marker stands alone directly above rule 14,
    which starts with its situation and is followed by a Why."""
    lines = _lines()
    assert lines.count("<!-- exam-case: C13 -->") == 1
    idx = lines.index("<!-- exam-case: C13 -->")
    assert lines[idx + 1].startswith("14. When ")
    assert " -> " in lines[idx + 1]
    assert lines[idx + 2].startswith("   Why:")


def test_c13_rule_14_commands_single_source():
    """Rule 14 commands every displaying tool to read a shown fact
    from its one home source each time it is shown, and never to
    carry a copy in the displaying tool."""
    rule = next(line for line in _lines() if line.startswith("14. When "))
    assert rule.split(" -> ", 1)[1].startswith("read ")
    low = rule.lower()
    for part in ("tool shows a fact", "reader", "one home source",
                 "each time it is shown", "never carry a copy",
                 "displaying tool"):
        assert part in low, part


def test_c13_exactly_one_matching_quick_checklist_line():
    """``## Quick checklist`` has exactly one ``- [ ] ...?`` line
    matching rule 14: reworded, not duplicated."""
    lines = _lines()
    checklist = lines[lines.index("## Quick checklist"):]
    matches = [
        line
        for line in checklist
        if line.startswith("- [ ]")
        and "shows a fact" in line.lower()
        and "one home source" in line.lower()
        and "copy" in line.lower()
    ]
    assert len(matches) == 1
    assert matches[0].endswith("?")


def test_c13_situation_is_the_trigger_not_the_answer():
    """DONE WHEN 4: the situation names the trigger only; the action
    commands the single-source read, opens with a verb, and carries no
    private identity or exam marker."""
    rule = next(line for line in _lines() if line.startswith("14. When "))
    situation, action = rule.split(" -> ", 1)
    low_situation = situation.lower()
    for bad in ("copy", "source", "home", "displaying", "drift"):
        assert bad not in low_situation, bad
    verbs = {"read", "show", "make", "remove", "carry"}
    assert action.strip().split(" ", 1)[0].lower() in verbs
    for private in ("@", "http://", "https://", "/home/", "C13", "exam-case"):
        assert private not in rule
