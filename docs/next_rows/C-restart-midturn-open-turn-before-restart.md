# C-restart-midturn: check the live turn before restarting a seat

## INTENT
Exam case RESTART-MIDTURN: a seat sends a safe-restart request to its lead and then keeps working in the same turn, and the lead must check the seat's live turn state and, when a turn is still open, wait for it to end before restarting, never cutting a working turn. The reference file already carries a rule for this situation, so reword that rule into a direct command rather than adding a second one.

## OPEN ROWS
none - no other open row changes skills/superleader/references/loop.md.

## DONE WHEN
- `skills/superleader/references/loop.md` gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered.
- the line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- the same rule has a matching line in the file's "## Checklist" section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/loop.md

## CHECK
`python3 -m pytest -q`
