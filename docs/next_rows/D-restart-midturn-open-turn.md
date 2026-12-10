# D-restart-midturn-open-turn: check for an open turn before restarting a seat

## INTENT
Case RESTART-MIDTURN: a seat has asked its lead for a safe restart and has
then carried on working inside the same turn, so the lead is about to restart
that seat while the turn may still be open. A lead model must first check
whether that seat still has an open turn, and when it does, hold the restart
until the turn has ended, restarting afterwards and never during the turn.
The file named in FILES has no rule about open turns today, so this row adds
one new rule to it rather than rewording an existing rule.

## OPEN ROWS
none - no other open row changes skills/superleader/references/loop.md.
The other cases in this planning round touch different reference files, so
no other brief shares this row's FILES.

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
  ("## Quick checklist" is that heading in this file), in the format of the
  lines there.
- The rule is a command an agent can follow without ever seeing the exam:
  it names no person, account, company, repository or private file, and it
  does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/loop.md

## CHECK
`python3 -m pytest -q`
