## INTENT

Exam case RESTART-MIDTURN: a seat has asked its lead for a safe restart and then carried on working through the same turn, and the lead is about to restart that seat now. The action a model must take: before any restart, the lead looks at whether the seat is still in the middle of a turn; when it is, the restart waits until that turn has finished, and a restart never happens during a working turn. Make the one reference file carry that instruction as one rule in its "## The rules" list, in the kit's numbered item format with an indented "Why:" line - rewording the existing rule for this situation in place when one is already there, so no second rule is added - with the exam-case marker alone on its own line directly above that rule and exactly one matching checklist line in the "## Quick checklist" section, as a command a lead can follow without ever seeing the exam.

## OPEN ROWS

none: no other open row changes skills/superleader/references/loop.md, and this row's FILES name only that file.

## DONE WHEN

- skills/superleader/references/loop.md carries exactly one rule for this situation in its "## The rules" list: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. When the file already carries a rule for the situation, that rule is reworded in place and keeps its number; otherwise the new rule takes the next number. No other rule is renumbered and no second rule for this case is added. Check: `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` passes.
- The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own line, directly above that rule, and occurs exactly once in the file. Check: `grep -c '^<!-- exam-case: RESTART-MIDTURN -->$' skills/superleader/references/loop.md` returns 1.
- The "## Quick checklist" section carries exactly one "- [ ] ...?" line matching that rule - the lead checks the seat's turn state before restarting and lets an open turn finish first, never restarting during it - reworded in place with the rule and not duplicated. Check: `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` passes.
- The rule is a command an agent can follow without ever seeing the exam: the situation is the trigger only, the action opens with a verb, and the rule names no person, account, company, repository, exam or private file, and does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes, with no file other than the one named in FILES changed.

## FILES

skills/superleader/references/loop.md

## CHECK

python3 -m pytest -q
