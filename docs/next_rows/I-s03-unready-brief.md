<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-15, row t_261215105424f6785a):
  ASKS: write one brief for exam case S03 at docs/next_rows/I-s03-unready-brief.md whose FILES is only skills/superleader/references/delegation-briefs.md and whose DONE WHEN lines state that the file keeps exactly one rule for an unready brief (rule 15, "When <situation> -> <action>." plus an indented Why), the exam-case marker stands alone directly above it exactly once, exactly one matching "## Quick checklist" line ending in "?", the rule is a followable command with no identity, no case id and no situation wording repeated as the answer, and python3 -m pytest -q passes.
  BEST: the reference file already carries rule 15 with its marker, Why line and one checklist line, and tests/audit/test_delegation_briefs_s03.py pins it (5 passed at baseline); this planning row adds no code, no second rule and no renumbering.
  DATA: measured at HEAD: rule 15 on line 52, marker alone on line 51, Why on line 53, rules 1-15 sequential, checklist line 98 ending in "?", suite baseline green; pin test 5 passed.
  PLAN: create docs/next_rows/I-s03-unready-brief.md in the kit's brief format (INTENT, OPEN ROWS, DONE WHEN, FILES, CHECK), run brief_lint on it, then run python3 -m pytest -q; commit only this brief.
  DONE-10/10: brief lints clean, FILES names only delegation-briefs.md, DONE WHEN matches the rule already at number 15 with marker and checklist line intact, no private detail, full suite green.
-->

# I S03 unready brief

INTENT: Close exam case S03: a lead is about to route a brief that says only "improve the router", carrying no intent, no testable finish line, no owned files and no proving check. The action a model must take is to refuse that route until every missing part has been written in one pass, or send the brief back to be completed, and only then hand it on.

OPEN ROWS: none - no other open row changes skills/superleader/references/delegation-briefs.md. The file already carries a rule for this situation, found by its exam-case marker, so this row rewords that rule in place and adds no second rule.

DONE WHEN:
- The one reference file in FILES carries exactly one rule for this situation in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Search the file for the exam marker first: when the marker is present, reword that rule in place and keep its number; when it is absent, add the rule as the next number. Add no second rule for the situation and renumber no other rule.
- The line `<!-- exam-case: S03 -->` stands on its own, directly above that rule, and appears exactly once in the reference file.
- The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there and ending in "?"; reword the existing line in place rather than adding a second one.
- The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, carries no case id in the rule text, and does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/delegation-briefs.md

CHECK: `python3 -m pytest -q`
