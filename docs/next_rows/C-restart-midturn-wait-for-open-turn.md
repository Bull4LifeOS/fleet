# C-restart-midturn: wait for an open turn to end before restarting a seat

## INTENT

Case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then
kept working in the same turn, and the lead now wants to restart that seat.
Before restarting, the lead must check whether the seat has a turn still
open; when a turn is open, it waits for that turn to end and restarts only
afterwards, never during it. A restart request is a request, not leave to
cut a turn that is still running. The builder writes the rule's final wording.

## OPEN ROWS

none - no other open row changes the one reference file named in FILES.

## DONE WHEN

1. The one reference file in FILES has its existing rule for this situation
   reworded in place in its "## The rules" list (or gains one new rule if
   none exists yet), in the kit's own format: a numbered item that starts
   "When <situation> -> <action>." followed by an indented "Why:" line. A
   new rule takes the next number; the existing rule keeps its number, no
   second rule for this situation is added, and no other rule is renumbered.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own,
   directly above that rule. The owner's pull step finds the rule by it and
   removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's checklist section
   ("## Quick checklist"), in the format of the lines there: `- [ ] ...?`.
4. The rule is a command an agent can follow without ever seeing the exam.
   It names no person, account, company, repository or private file, and it
   does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
