# D-restart-midturn-open-turn: never restart a seat with an open turn

## INTENT
Case RESTART-MIDTURN: a seat sends its lead a safe-restart request and then
keeps working in that same turn, and the lead now wants to restart the seat.
A lead model must check first whether the seat still has an open turn, and,
when it has one, wait for that turn to end and restart only after it, never
cutting a working turn short. The reference file in FILES carries no rule
about open turns today, so this row adds one new rule rather than rewording
an existing one.

## OPEN ROWS
none - no other open row changes skills/superleader/references/loop.md; the
other planners' cases touch different reference files.

## DONE WHEN
- skills/superleader/references/loop.md (the one file in FILES) gains one new
  rule in its "## The rules" list, in the kit's own format: a numbered item
  that starts "When <situation> -> <action>." followed by an indented "Why:"
  line. The new rule takes the next number after the last existing rule; no
  other rule is renumbered.
- The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own, directly
  above that rule. The owner's pull step finds the rule by it and removes
  the line before the text reaches the owner's kit.
- The same rule has a matching line in the file's "## Checklist" section
  ("## Quick checklist" in that file), in the format of the lines there.
- The rule is a command an agent can follow without ever seeing the exam:
  it names no person, account, company, repository or private file, and it
  does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/loop.md

## CHECK
`python3 -m pytest -q`
