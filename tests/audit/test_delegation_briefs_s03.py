"""S03 rule in ``skills/superleader/references/delegation-briefs.md``:
an unready brief is completed or sent back before routing (row
t_2612101242549b2ff9).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: add exam case S03's rule to delegation-briefs.md per planner
  brief ``docs/next_rows/I-s03-unready-brief.md`` @
  f83e3e89f7d1fdcfac89b74ff9258117c4e0d920 on
  ``origin/burst/t_261210001911351b9c``: one new rule 15 ("When
  <situation> -> <action>." plus an indented Why line), the marker
  ``<!-- exam-case: S03 -->`` directly above it, a matching
  ``- [ ] ...?`` line in ``## Quick checklist``, nothing renumbered.
- BEST: the landed sibling pattern
  (``tests/audit/test_opencode_adapter_audit.py``,
  ``tests/audit/test_verify_gate_audit.py``): a reference rule is
  pinned by shape/keyword tests, not by verbatim text copied into
  the test, so a differently worded landing of the same rule passes.
- DATA: round 2 (commit d1680628) left the reference untouched and
  marked these tests ``xfail(strict=True)`` as a READY-PATCH. The
  rule then landed on main anyway (commit 1766a51b, row
  t_2612101312058da0a3), so on the GitHub runner the three tests
  XPASS(strict) and fail the suite (3 failed, 3625 passed):
  ``READY-PATCH: S03 checklist line in delegation-briefs.md``.
  The landed wording differs verbatim from the round-2 patch text
  but satisfies every assertion below.
- PLAN: de-xfail the three S03 tests (now plain, must pass on the
  landed reference); prove they bite by running them against the
  pre-1766a51b reference (3 failed) and then restored (green).
  Change this test file only; re-applying the READY-PATCH would
  duplicate the marker and rule 15.
- DONE-10/10: planner brief quoted with file+sha; red (pre-landing
  reference) and green (landed reference) runs recorded; full suite
  green; diff is this file only.
"""

import re
from pathlib import Path

REFERENCE = (
    Path(__file__).resolve().parents[2]
    / "skills/superleader/references/delegation-briefs.md"
)


def _lines():
    """Return the reference file's lines."""
    return REFERENCE.read_text(encoding="utf-8").splitlines()


def test_rules_1_to_14_present_in_order():
    """Rules 1-14 stay present and in order (rule 15 is added after
    them without renumbering)."""
    numbers = [
        int(match.group(1))
        for line in _lines()
        if (match := re.match(r"^(\d+)\.\s", line))
    ]
    assert numbers[:14] == list(range(1, 15))


def test_s03_marker_directly_above_rule_15():
    """The exam-case marker stands alone directly above rule 15, a
    "When ... -> ..." item followed by an indented Why line."""
    lines = _lines()
    assert lines.count("<!-- exam-case: S03 -->") == 1
    idx = lines.index("<!-- exam-case: S03 -->")
    assert lines[idx + 1].startswith("15. When ")
    assert " -> " in lines[idx + 1]
    assert lines[idx + 2].startswith("   Why:")


def test_s03_rule_15_covers_four_parts_and_before_routing_choice():
    """Rule 15 names the intent, finish line, files and check, and
    the choice to complete them in one pass or send the brief back
    before routing."""
    rule = next(line for line in _lines() if line.startswith("15. When "))
    low = rule.lower()
    for part in ("intent", "finish line", "files", "check"):
        assert part in low
    assert "one pass" in low
    assert "send the brief back" in low
    assert "before routing" in low


def test_s03_matching_quick_checklist_line():
    """The Quick checklist has a "- [ ] ...?" line matching rule 15."""
    lines = _lines()
    checklist = lines[lines.index("## Quick checklist"):]
    matches = [
        line
        for line in checklist
        if line.startswith("- [ ]")
        and "intent" in line.lower()
        and "finish line" in line.lower()
        and "files" in line.lower()
        and "check" in line.lower()
    ]
    assert matches
    assert matches[0].endswith("?")
 
 
def test_s03_situation_is_the_trigger_not_the_answer():
    """DONE WHEN 4: the situation names the trigger only; the action
    commands the refusal and the completion or send-back in one pass,
    opens with a verb, and carries no private identity or exam
    marker."""
    rule = next(line for line in _lines() if line.startswith("15. When "))
    situation, action = rule.split(" -> ", 1)
    low_situation = situation.lower()
    for wording in ("intent", "finish line", "files", "check", "unready",
                    "vague", "missing", "lacks", "route", "routed",
                    "as it stands", "send back", "lint", "record",
                    "decision", "evidence", "before routing", "rewrite",
                    "completed", "testable", "done-when", "done when"):
        assert wording not in low_situation, wording
    verbs = {"refuse", "complete", "send", "write", "run", "record", "never"}
    assert action.strip().split(" ", 1)[0].lower() in verbs
    for private in ("@", "http://", "https://", "/home/", "S03", "exam-case"):
        assert private not in rule, private