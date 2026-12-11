## INTENT
Exam case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then went on working in the same turn, and the lead now wants to restart it. The lead must not restart while the seat has an open turn; it checks the seat's live turn state first, and when a turn is still open it waits for that turn to end and restarts only after it closes, never during it. A restart request is a request, not leave to cut a turn.

## OPEN ROWS
none - no other open row changes skills/superleader/references/loop.md

## DONE WHEN
- the one reference file in FILES (skills/superleader/references/loop.md) gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered
- the line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit
- the same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer
- `python3 -m pytest -q` passes

## FILES
skills/superleader/references/loop.md

## CHECK
`python3 -m pytest -q`