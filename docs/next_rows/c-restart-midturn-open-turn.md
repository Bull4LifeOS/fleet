## INTENT

Exam case RESTART-MIDTURN: a seat sends a safe-restart request to its lead and then keeps working in the same turn, so before restarting a seat the lead checks the seat's live turn state and, when a turn is still open, waits for it to end and restarts only after it closes, never cutting a working turn short. The action: make the one reference file carry one rule for this situation in its "## The rules" list, in the kit's own numbered "When <situation> -> <action>." format with an indented "Why:" line - reworded in place when a rule for the situation already exists so no second rule is added - with the exam-case marker alone on its own line directly above that rule and one matching "- [ ] ...?" line in the "## Quick checklist" section, a command a lead can follow without ever seeing the exam.

## OPEN ROWS

none: no other open row changes skills/superleader/references/loop.md, and this row's FILES name only that file.

## DONE WHEN

- skills/superleader/references/loop.md carries one rule for this situation in its "## The rules" list: a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line. When the file already carries a rule for the situation it is reworded in place and keeps its number; otherwise a new rule takes the next number. No other rule is renumbered and no second rule for this case is added. Check: `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` passes.
- The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own line, directly above that rule, and occurs exactly once in the file. Check: `grep -c "^<!-- exam-case: RESTART-MIDTURN -->$" skills/superleader/references/loop.md` returns 1.
- The "## Quick checklist" section has exactly one "- [ ] ...?" line matching that rule - a lead checks the live turn state before restarting and waits for an open turn to end before restarting, never during it - reworded in place and not duplicated. Check: `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` passes.
- The rule is a command an agent can follow without ever seeing the exam: its situation is the trigger only, its action opens with a verb, it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes with no file other than the one in FILES changed.

## FILES

skills/superleader/references/loop.md

## CHECK

python3 -m pytest -q
