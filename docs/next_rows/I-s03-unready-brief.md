# I-s03: an unready brief is completed or sent back before routing

<!--
STUDY note (FIRST-GO, written before this brief's first content edit,
2026-12-12, SL-PLAN round 37, areas I):

- ASKS: write this one brief for kit exam case S03 under area letter I -
  INTENT naming the case, its situation as the exam poses it and the
  action a model must take (never the final rule wording), OPEN ROWS
  none, DONE WHEN checkable, FILES the one reference file and nothing
  else, CHECK `python3 -m pytest -q`; one new file under
  docs/next_rows/ named for this case, none for any other case, and no
  other file in the tree changes.

- BEST: the reference file already carries the S03 rule - the numbered
  "When <situation> -> <action>." item with an indented Why line -
  with the marker line alone directly above it and one matching
  "- [ ] ...?" Quick checklist line, and tests/audit/
  test_delegation_briefs_s03.py pins all of it green at baseline, so
  this row asks for that rule reworded in place into one command; it
  adds no second rule. No new module and no test of its own: the pin
  and the suite are the referee.

- DATA: measured 2026-12-12 in this worktree:
  skills/superleader/references/delegation-briefs.md line 51 holds the
  marker alone directly above rule 15 (line 52) with its Why line
  (line 53), and the matching checklist line (line 98) under
  "## Quick checklist" (line 85); docs/next_rows/ holds only
  README.md, so no open row shares this file. Read today in
  superleader/brief_lint.py: each of the four parts needs 20 or more
  characters, INTENT needs 12 or more words, DONE WHEN needs two "- "
  items or a backticked command, the brief stays under 6000
  characters, and no ">"-quoted block runs over 300 characters.

- PLAN: this STUDY note first; then the one brief with its five parts,
  FILES the single reference file unmarked and no row ids, commit ids,
  people, accounts or companies anywhere in it; lint it with
  repo_root="."; run the suite and then the row's CHECK loop; commit
  the one file.

- DONE-10/10: exactly one new file under docs/next_rows/ named for
  case S03 and starting with area letter I; it lints clean through
  brief_lint.lint(text, repo_root="."); its FILES names the one
  reference file of the case and no other brief of mine names it; no
  private detail in it; `python3 -m pytest -q` green with its pass
  count on the row; git shows only this file added.
-->

## INTENT

Exam case S03 - a brief reads "improve the router" with no done-when,
no files and no check, and the lead is about to route it; the kit must
make the lead refuse to route an unready brief, complete every missing
part in one pass or send the brief back, before routing.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

- The rule in the reference file's "## The rules" list that the S03
  marker points at (rule 15 today) is reworded in place, in the kit's
  own format: one numbered item that starts "When <situation> ->
  <action>." followed by an indented "Why:" line. It stays the one
  rule for this situation and keeps its number; no second rule is
  added, rules 1 to 14 keep their order and no rule is renumbered.
- The line <!-- exam-case: S03 --> stands on its own, directly above
  that rule, exactly once in the file; the owner's pull step finds the
  rule by it and removes the line before the text reaches the owner's
  kit.
- The same rule has one matching line in the file's "## Quick
  checklist" section, in the format of the lines there: one "- [ ]"
  line that mirrors the rule and ends with "?".
- The reworded rule is one command an agent can follow without ever
  seeing the exam: the text before the arrow is the situation as a
  trigger only and repeats none of its wording as the answer; the
  action after the arrow commands the refusal to route an unready
  brief and the choice to complete every missing intent, done-when,
  testable finish line, files and check in one pass, or to send the
  brief back, all before routing; the rule names no person, account,
  company, repository or private file.
- `python3 -m pytest -q` passes, with the audit pin test for this case
  (tests/audit/test_delegation_briefs_s03.py) green on the reworded
  rule.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`