<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12):
  ASKS: one brief for exam case C6 that has the rule already landed in the
  reference file reworded in place into one command, never a second rule
  and never a renumber, with its marker kept alone directly above it and
  one matching Quick checklist line.
  BEST: the reword arm this case names. The audit pin test for this
  reference already fixes the rule's shape, so a second rule would double
  the marker and break the suite.
  DATA: measured 2026-12-12 before this row's first edit: the reference
  file carries rule 14 under the C6 marker with one matching checklist
  line, and the full suite is green (5093 passed, 4 skipped, 312 xfailed).
  PLAN: write this brief only, lint it, run the full suite; the diff is
  this file alone.
  DONE-10/10: lints clean, FILES name the one reference file, the DONE
  WHEN items carry the reword arm, marker, checklist line, command form
  and suite, no private detail, and the suite stays green.
-->

## SL-E C6: reword the finish-line rule into one command

INTENT: Exam case C6: a plan lists finish lines, and a model must say what the end point of each one is. This row has the kit's existing rule for this situation reworded in place into a single command an agent follows without ever seeing the exam: every finish line names who it is for, and where the project has no users and no release yet, the end point is its named checks passing with a measured gain, never a release, an install, or new users adopting the work.

OPEN ROWS: none - no other open row changes this reference file; the area table gives this one file to this row alone.

DONE WHEN:
- skills/superleader/references/verification-landing.md has its existing rule for this situation, the numbered rule directly above the <!-- exam-case: C6 --> marker, reworded in place in its "## The rules" list into the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; the rule keeps its number and no other rule is renumbered
- the line <!-- exam-case: C6 --> stands on its own, directly above that rule, and appears exactly once in the file
- the reworded rule has one matching line in the file's "## Quick checklist" section, in the format of the lines there (`- [ ] <the rule as a yes/no question>?`)
- the reworded rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and its situation carries none of the action's own words
- `python3 -m pytest -q` passes

FILES:
- skills/superleader/references/verification-landing.md

CHECK: `python3 -m pytest -q`