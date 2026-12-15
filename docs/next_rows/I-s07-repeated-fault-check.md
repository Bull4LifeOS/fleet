# I-s07-repeated-fault-check: exam case S07, a repeated fault gets a check, never only a note

<!--
STUDY note (FIRST-GO, written before this brief's first content edit, planner round for area I):
- ASKS: one brief for exam case S07 - the situation and the action a model must take in its opening part, never the final wording of the rule (the builder writes it); the other open rows stated; five checkable done-when items; the one reference file of the case and nothing else; the suite as the check; exactly one new file for this case under the next-rows folder and none for any other case.
- BEST: the reference file already carries the rule for this situation - a numbered item in its rules list with an indented reason line, the case marker alone directly above it and one matching checklist line - and the audit pin for this case is green at baseline, so this brief asks for that rule reworded in place into one command with each guarantee stated once; it adds no second rule, no module and no test of its own.
- DATA: measured before the content edit in this worktree: the marker stands alone directly above the existing rule with its reason line following, one matching checklist line ends in a question mark, and the audit pins for both area-I cases passed together; the next-rows folder holds only its readme, so no open row shares this file; the lint module requires the four parts present and non-empty, a dozen words or more in the opening part, two checkable items, and a brief under its length cap.
- PLAN: this note first; then the one brief with its five parts; lint it against the repository root; run the full suite; commit only this file.
- DONE-10/10: exactly one new file named for this case; it lints clean; its files list names the one reference file of the case and no other brief of this round names it; no private detail in it; the full suite green.
-->

## INTENT

Exam case S07: the same fault was corrected twice this week and the lead runs the retro to decide its response, while the weak response is another written note. The kit must make the retro's change a check, hook or test that fails when the fault returns, shown red before the fix and green after it; writing a sentence into a file alone is not a change. The idea is already in the retro file, so this row rewords the existing rule for this situation so its first words are the action; it adds no second rule.

## OPEN ROWS

None. No other open row changes this reference file.

## DONE WHEN

- skills/superleader/references/self-improvement-retro.md has its one existing rule for this situation reworded in place in its "## The rules" list, as one numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The rule already present under the exam-case marker keeps its number (currently rule 3), no second rule for this situation is added, and no other rule is renumbered.
- The line `<!-- exam-case: S07 -->` stands on its own, directly above that rule, exactly once in the file.
- The reworded rule has exactly one matching line in the file's "## Checklist" section (its "## Quick checklist" list), in the format of the lines there: a `- [ ] ...?` item that mirrors the reworded rule and ends in "?". The matching line is reworded, not duplicated.
- The rule is a command an agent can follow without ever seeing the exam: before the arrow it names only the trigger, with none of the answer's words, and after the arrow it opens with a verb that ships the change and commands adding a check, hook or test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, and recording the change and its evidence on the row or in the ledger, stating that a sentence written into a file alone is not a change. It names no person, account, company, repository or private file, carries no digit beyond the rule's own number and no case id or exam word, and does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`
