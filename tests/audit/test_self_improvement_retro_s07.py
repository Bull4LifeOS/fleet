"""S07 rule in ``skills/superleader/references/self-improvement-retro.md``:
a fault corrected again gets a check, hook or test shown red then
green, never only a note (row t_2612101419281c9bd0, lead FIX to
rebase on origin/main).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: add exam case S07's rule to self-improvement-retro.md per
  planner brief ``docs/next_rows/I-s07-repeated-fault-check.md``
  @ 3d5638337349fca3d0f40c9c308a2361c37de6b0 (identical to git2's
  round-12 original @ 3c9b4b89361ac2ada42c2f550a18cf6c92da3731 on
  burst/t_261210001911351b9c):
  reword existing rule 3 in ``## The rules`` into a command
  ("When <situation> -> <action>." plus an indented Why line),
  marker ``<!-- exam-case: S07 -->`` directly above it, one
  matching line in ``## Quick checklist``, nothing renumbered.
  Brief INTENT verbatim: "Exam case S07 - the same fault was
  corrected twice in one week and a retro is deciding its
  response, while the weak response is another written note; the
  kit must make the retro's change a check, hook or test that is
  shown red before the fix and green after it, never a sentence
  alone."
- BEST: the landed sibling pattern (git49's S03 builder,
  tests/audit/test_delegation_briefs_s03.py @ d2f8a99): when the
  reference rule already landed on main, the builder row pins it
  by shape/keyword tests instead of re-applying the patch, which
  would duplicate the marker and rule.
- DATA: the rule already landed on main - 7e395b73 added the
  marker, reworded rule 3 and its checklist line; ec366b40
  extended the checklist line with "never only a note or a
  sentence". After ``git fetch``, HEAD == origin/main ==
  19a1a18c95a3de8b8670d96b08d33b3fb505e921, so the lead's FIX
  (conflict in this file; rebase on origin/main) resolves to:
  keep the landed wording, add the missing check. No existing
  test pins S07 (grep of tests/ for S07 / the reference name is
  empty), which is exactly the gap S07 itself names.
- PLAN: add this test file only - marker directly above rule 3,
  Why line, numbered rules 1-12 unrenumbered, red/green check
  wording, exactly one matching Quick checklist line. Prove it
  bites: run red against the pre-7e395b73 reference, restore,
  run green; then the full suite. Touch no reference line.
- DONE-10/10: planner brief quoted with file+sha; red and green
  runs recorded on the row; full suite green; diff is this file
  only, so nothing is renumbered and no rule is duplicated.
"""

import re
from pathlib import Path

REFERENCE = (
    Path(__file__).resolve().parents[2]
    / "skills/superleader/references/self-improvement-retro.md"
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


def test_rules_1_to_12_present_in_order():
    """Rules stay 1-12 in order: rule 3 is reworded, not renumbered
    or added to."""
    numbers = [
        int(match.group(1))
        for line in _rule_lines()
        if (match := re.match(r"^(\d+)\.\s", line))
    ]
    assert numbers == list(range(1, 13))


def test_s07_marker_directly_above_rule_3_with_why():
    """The exam-case marker stands alone directly above rule 3,
    which starts with its situation and is followed by a Why."""
    lines = _lines()
    assert lines.count("<!-- exam-case: S07 -->") == 1
    idx = lines.index("<!-- exam-case: S07 -->")
    assert lines[idx + 1].startswith("3. When ")
    assert " -> " in lines[idx + 1]
    assert lines[idx + 2].startswith("   Why:")


def test_s07_rule_3_is_command_for_red_then_green_check():
    """Rule 3 commands a check/hook/test that fails on the fault,
    shown red before the fix and green after it, and says a note
    alone is not a change - the old leading sentence is gone."""
    rule = next(line for line in _lines() if line.startswith("3. When "))
    assert "default fix is a check, not a rule" not in rule
    assert rule.split(" -> ", 1)[1].startswith("add ")
    low = rule.lower()
    for part in ("check", "hook", "test", "fails on that fault",
                 "red before", "green after", "alone is not a change"):
        assert part in low, part


def test_s07_exactly_one_matching_quick_checklist_line():
    """``## Quick checklist`` has exactly one ``- [ ] ...?`` line
    matching rule 3: reworded, not duplicated."""
    lines = _lines()
    checklist = lines[lines.index("## Quick checklist"):]
    matches = [
        line
        for line in checklist
        if line.startswith("- [ ]")
        and "check, hook or test" in line.lower()
        and "repeated fault" in line.lower()
        and "red before" in line.lower()
        and "green after" in line.lower()
    ]
    assert len(matches) == 1
    assert matches[0].endswith("?")
