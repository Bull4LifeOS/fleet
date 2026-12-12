# I-s07: a fault corrected again gets a check shown red then green

<!--
STUDY note (FIRST-GO, written before this brief's first content edit,
2026-12-12, SL-PLAN round 37, areas I):

- ASKS: write this one brief for kit exam case S07 under area letter I -
  INTENT naming the case, its situation as the exam poses it and the
  action a model must take (never the final rule wording), OPEN ROWS
  none, DONE WHEN checkable, FILES the one reference file and nothing
  else, CHECK `python3 -m pytest -q`; one new file under
  docs/next_rows/ named for this case, none for any other case, and no
  other file in the tree changes.

- BEST: the reference file already carries the S07 rule - the numbered
  "When <situation> -> <action>." item with an indented Why line -
  with the marker line alone directly above it and one matching
  "- [ ] ...?" Quick checklist line, and tests/audit/
  test_self_improvement_retro_s07.py pins all of it green at baseline,
  so this row asks for that rule reworded in place into one command
  with each guarantee stated once; it adds no second rule. No new
  module and no test of its own: the pin and the suite are the
  referee.

- DATA: measured 2026-12-12 in this worktree:
  skills/superleader/references/self-improvement-retro.md line 26
  holds the marker alone directly above rule 3 (line 27) with its Why
  line (line 28), and the matching checklist line (line 82) under
  "## Quick checklist" (line 76); the rule and its checklist line
  state each guarantee once today. docs/next_rows/ holds only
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
  case S07 and starting with area letter I; it lints clean through
  brief_lint.lint(text, repo_root="."); its FILES names the one
  reference file of the case and no other brief of mine names it; no
  private detail in it; `python3 -m pytest -q` green with its pass
  count on the row; git shows only this file added.
-->

## INTENT

Exam case S07 - the same fault was corrected twice this week and a
retro is deciding its response, while the weak response is another
written note; the kit must make the retro's change a check, hook or
test that is shown red before the fix and green after it, never a
sentence or a note written into a file.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

- The rule in the reference file's "## The rules" list that the S07
  marker points at (rule 3 today) is reworded in place, in the kit's
  own format: one numbered item that starts "When <situation> ->
  <action>." followed by an indented "Why:" line. It stays the one
  rule for this situation and keeps its number; no second rule is
  added, rules 1 to 12 keep their order and no rule is renumbered.
- The line <!-- exam-case: S07 --> stands on its own, directly above
  that rule, exactly once in the file; the owner's pull step finds the
  rule by it and removes the line before the text reaches the owner's
  kit.
- The same rule has exactly one matching line in the file's "## Quick
  checklist" section, in the format of the lines there: one "- [ ]"
  line that mirrors the rule and ends with "?".
- The reworded rule is one command an agent can follow without ever
  seeing the exam: the text before the arrow is the situation as a
  trigger only and repeats none of its wording as the answer; the
  action after the arrow opens with a verb that adds a check, hook or
  test which fails on that fault and fails when the fault returns, is
  shown red before the fix and green after it, and has the change and
  its evidence recorded on the row or in the ledger; the clause that a
  sentence or note written into a file alone is not a change is stated
  once - no guarantee is stated twice and no restatement is appended;
  the rule names no person, account, company, repository or private
  file.
- `python3 -m pytest -q` passes, with the audit pin test for this case
  (tests/audit/test_self_improvement_retro_s07.py) green on the
  reworded rule.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`