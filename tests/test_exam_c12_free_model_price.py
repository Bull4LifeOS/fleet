"""Exam case C12 in ``skills/superleader/references/cost-routing.md``:
a free-model call needs a zero-price check of the exact model id, not a
seat label or a key that works for another free model (row
t_261210205348d9924a).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: the row's brief asks that cost-routing.md carry exactly one
  C12 rule in the "## The rules" list, in kit format ("When
  <situation> -> <action>." plus an indented Why line), the marker
  ``<!-- exam-case: C12 -->`` directly above it, one matching Quick
  checklist line, nothing renumbered, and ``python3 -m pytest -q``
  green. INTENT: a label or a working key never proves a model is
  free; only the door's zero price for that exact model id, checked
  before the first call, does, and a nonzero or unknown price means
  no call.
- BEST: the landed sibling pattern (tests/audit/
  test_self_improvement_retro_s07.py and
  tests/test_exam_c14_held_breakthroughs.py): pin a landed reference
  rule by shape and keywords, never re-apply its patch and duplicate
  the marker or the rule.
- DATA: at HEAD the reference already carries the marker above rule
  14 and a matching checklist line (landed by fbbe4f2). Its rule
  covers the exact model id, the zero price, the first-call check,
  the working-key trap and the nonzero-or-unknown refusal, but it
  names no seat label, so the label half of the INTENT is missing.
  No test in tests/ reads this reference or the C12 marker; a grep
  for both is empty, which is the gap.
- PLAN: add this test file first and watch it fail on the missing
  label clause; then reword rule 14 and its checklist line to name a
  label as well as a key, keeping every current clause and rules
  1-14 unrenumbered; run the full suite.
- DONE-10/10: one marker directly above rule 14, rules 1-14 in
  order, one matching checklist line, the rule names no person,
  account, company, repository or private file and does not merely
  restate the situation, and the full suite is green with its count
  recorded on the row.
"""

import re
from pathlib import Path

DOC = (
    Path(__file__).resolve().parents[1]
    / "skills" / "superleader" / "references" / "cost-routing.md"
)
MARKER = "<!-- exam-case: C12 -->"


def _lines():
    """Return the reference file's lines."""
    return DOC.read_text(encoding="utf-8").splitlines()


def _rule():
    """Return the numbered rule line the C12 marker points at."""
    lines = _lines()
    return lines[lines.index(MARKER) + 1]


def test_c12_marker_sits_directly_above_rule_14_with_a_why():
    """The marker stands alone directly above rule 14, a
    "When ... -> ..." item followed by an indented Why line."""
    lines = _lines()
    assert lines.count(MARKER) == 1
    idx = lines.index(MARKER)
    assert lines[idx + 1].startswith("14. When ")
    assert " -> " in lines[idx + 1]
    assert lines[idx + 2].startswith("   Why:")


def test_c12_rule_requires_an_exact_id_zero_price_before_the_call():
    """The rule commands a zero-price check of that exact model id on
    the serving door before the first call, refuses a nonzero or
    unknown price, and treats neither a label nor another free
    model's working key as proof."""
    rule = _rule()
    low = rule.lower()
    for part in (
        "exact model id",
        "zero price",
        "before the first call",
        "label",
        "key",
        "does not make another model free",
        "nonzero or unknown",
        "do not call",
    ):
        assert part in low, part
    # The rule answers with a price check, not with the situation.
    assert rule.split(" -> ", 1)[1].strip()


def test_c12_rule_names_no_person_account_company_or_private_file():
    """The rule stays a generic command: no URL, path, handle or
    exam-case marker leaks into it."""
    rule = _rule()
    for banned in ("http", "://", "www.", "@", "<!--", "``"):
        assert banned not in rule, banned


def test_c12_has_one_matching_quick_checklist_line():
    """The Quick checklist has exactly one line matching rule 14."""
    lines = _lines()
    checklist = lines[lines.index("## Quick checklist"):]
    matches = [
        line
        for line in checklist
        if line.startswith("- [ ] When a model is about to be used as free")
        and "exact model id" in line.lower()
        and "zero price" in line.lower()
        and "label" in line.lower()
        and "key" in line.lower()
    ]
    assert len(matches) == 1
    assert matches[0].endswith("?")


def test_rules_stay_sequential_without_renumbering():
    """Rules 1-14 stay present and in order: rule 14 is reworded, not
    renumbered or added to."""
    numbers = [
        int(match.group(1))
        for line in _lines()
        if (match := re.match(r"^(\d+)\. ", line))
    ]
    assert numbers == list(range(1, 15))
