<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12):
  ASKS: one brief for exam case C13 that has the rule already landed in the
  reference file reworded in place into one command, never a second rule
  and never a renumber, with its marker kept alone directly above it and
  one matching Quick checklist line.
  BEST: the reword arm this case names. The audit pin test for this
  reference already fixes the rule's shape, so a second rule would double
  the marker and break the suite.
  DATA: measured 2026-12-12 before this row's first edit: the reference
  file carries rule 14 under the C13 marker with one matching checklist
  line, and the full suite is green (5093 passed, 4 skipped, 312 xfailed).
  PLAN: write this brief only, lint it, run the full suite; the diff is
  this file alone.
  DONE-10/10: lints clean, FILES name the one reference file, the DONE
  WHEN items carry the reword arm, marker, checklist line, command form
  and suite, no private detail, and the suite stays green.
-->

## SL-F C13: reword the one-source rule into one command

INTENT: Exam case C13: the goal lives on the board with its title and its rule lines, and a page tool shows the same goal under a shorter title written in the tool's own code; a model must say whether that is fine. This row has the kit's existing rule for this situation reworded in place into a single command an agent follows without ever seeing the exam: a fact a reader sees has one home source, every page reads it there, and no displaying tool carries a copy in its own code.

OPEN ROWS: none - no other open row changes this reference file; the area table gives this one file to this row alone.

DONE WHEN:
- skills/superleader/references/memory-playbook.md has its existing rule for this situation, the numbered rule directly above the <!-- exam-case: C13 --> marker, reworded in place in its "## The rules" list into the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; the rule keeps its number and no other rule is renumbered
- the line <!-- exam-case: C13 --> stands on its own, directly above that rule, and appears exactly once in the file
- the reworded rule has one matching line in the file's "## Quick checklist" section, in the format of the lines there (`- [ ] <the rule as a yes/no question>?`)
- the reworded rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and its situation carries none of the action's own words
- `python3 -m pytest -q` passes

FILES:
- skills/superleader/references/memory-playbook.md

CHECK: `python3 -m pytest -q`