# C-restart-midturn: wait for an open turn to close before restarting a seat

## INTENT

Case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then
went on working in the same turn, and the lead now wants to restart it. The
model must, before any restart, check whether the seat still has an open
turn, wait for that turn to end when it is still open, and restart only
afterwards. A restart request is not leave to cut a turn that is still
running. The builder writes the rule.

## OPEN ROWS

none - no other open row changes the one reference file in FILES.

## DONE WHEN

1. The one reference file in FILES has one rule reworded in place (or gains
   one new rule if none exists yet) in its "## The rules" list, in the
   kit's own format: a numbered item that starts "When <situation> ->
   <action>." followed by an indented "Why:" line. The existing rule for
   this situation keeps its number; no second rule for this situation is
   added and no other rule is renumbered.
2. the line <!-- exam-case: RESTART-MIDTURN --> stands on its own,
   directly above that rule.
3. the same rule has a matching line in the file's checklist section
   ("## Quick checklist"), in the format of the lines there.
4. the rule is a command an agent can follow without ever seeing the
   exam. It names no person, account, company, repository or private
   file, and it does not repeat the situation's wording as its own
   answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
