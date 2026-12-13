# C-restart-midturn: wait for an open turn to close before restarting a seat

## INTENT

Case RESTART-MIDTURN: a seat sent a safe-restart request to its lead
and then went on working in the same turn, and the lead now wants to
restart it. The lead must check first whether that seat has an open
turn, wait for the turn to end when one is still open, and restart
only after it closes, never during it; a restart request is a request,
not leave to cut a turn. The builder writes the rule.

## OPEN ROWS

none - no other open row changes the one reference file in FILES.
That file already carries a rule for this situation, so this row
rewords that rule in place instead of adding a second one.

## DONE WHEN

1. The one reference file in FILES has one rule reworded in its
   "## The rules" list, in the kit's own format: a numbered item that
   starts "When <situation> -> <action>." followed by an indented
   "Why:" line. The existing rule for this situation keeps its number
   (17); no second rule is added, no other rule is renumbered, and
   the rules stay sequential.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own,
   directly above that rule, exactly once.
3. The same rule has a matching line in the file's checklist section
   ("## Quick checklist"), in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the
   exam. It names no person, account, company, repository or private
   file, and it does not repeat the situation's wording as its own
   answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
