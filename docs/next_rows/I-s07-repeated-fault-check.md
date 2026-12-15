<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-15, row t_261215105424f6785a):
  ASKS: write one brief for exam case S07 at docs/next_rows/I-s07-repeated-fault-check.md whose FILES is only skills/superleader/references/self-improvement-retro.md and whose DONE WHEN lines state that the file keeps exactly one rule for a repeated fault (rule 3, "When <situation> -> <action>." plus an indented Why), the exam-case marker stands alone directly above it exactly once, exactly one matching "## Quick checklist" line ending in "?", the rule is a command whose situation is the trigger only and whose action opens with a verb shipping a check that fails when the fault returns and is shown red before the fix and green after it, with no identity, no case id and no situation wording repeated as the answer, and python3 -m pytest -q passes.
  BEST: the reference file already carries rule 3 in command form with its marker, Why line and one checklist line, and tests/audit/test_self_improvement_retro_s07.py pins it (7 passed at baseline); this planning row adds no code, no second rule and no renumbering.
  DATA: measured at HEAD: rule 3 on line 28, marker alone on line 27, Why on line 29, rules 1-12 sequential, checklist line 84 ending in "?", suite baseline green; pin test 7 passed.
  PLAN: create docs/next_rows/I-s07-repeated-fault-check.md in the kit's brief format (INTENT, OPEN ROWS, DONE WHEN, FILES, CHECK), run brief_lint on it, then run python3 -m pytest -q; commit only this brief.
  DONE-10/10: brief lints clean, FILES names only self-improvement-retro.md, DONE WHEN matches rule 3 with marker and checklist line intact, no private detail, full suite green.
-->

# I S07 repeated fault gets a check

INTENT: Close exam case S07: the same fault was corrected twice this week and the lead is running the retro, where the weak answer is another sentence written into a file. The action a model must take is to make the change a check, a hook or a test that fails when the fault returns, shown red before the fix and green after it, and to record that evidence.

OPEN ROWS: none - no other open row changes skills/superleader/references/self-improvement-retro.md. The file already carries a rule for this situation, found by its exam-case marker, so this row rewords that rule in place and adds no second rule.

DONE WHEN:
- The one reference file in FILES carries exactly one rule for this situation in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Search the file for the exam marker first: when the marker is present, reword that rule in place and keep its number; when it is absent, add the rule as the next number. Add no second rule for the situation and renumber no other rule.
- The line `<!-- exam-case: S07 -->` stands on its own, directly above that rule, and appears exactly once in the reference file.
- The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there and ending in "?"; reword the existing line in place rather than adding a second one.
- The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, carries no case id in the rule text, and does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/self-improvement-retro.md

CHECK: `python3 -m pytest -q`
