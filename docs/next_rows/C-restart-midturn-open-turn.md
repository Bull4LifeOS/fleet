# SL-PLAN brief: RESTART-MIDTURN (areas C D)

## INTENT
Exam case RESTART-MIDTURN: a seat sends a safe-restart request to its lead and then keeps working in the same turn, and the lead now wants to restart that seat. The kit must make the lead check whether the seat has an open turn before restarting it, and when it does, wait for that turn to end and restart only after it, never during it. A restart request is a request, not leave to cut a turn.

## OPEN ROWS
none (no other open row changes skills/superleader/references/loop.md).

## DONE WHEN
- skills/superleader/references/loop.md has rule 17 reworded in place in its "## The rules" list, in kit format: a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line, with no other rule renumbered and no second rule for this situation.
- the line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own directly above that reworded rule.
- the same rule has one matching line in the file's "## Quick checklist" section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/loop.md

## CHECK
`python3 -m pytest -q`