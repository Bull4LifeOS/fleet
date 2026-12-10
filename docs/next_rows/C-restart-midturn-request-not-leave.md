# C-restart-midturn-request-not-leave: check the live turn before acting on a restart request

## INTENT

Case RESTART-MIDTURN: a seat has asked its lead for a safe restart and has
then carried on working inside the same turn, so the lead is about to restart
that seat while the turn may still be open. A lead model must check the
seat's live turn state before restarting, and when a turn is open it must
wait for that turn to end and restart only afterwards, never cutting the
working turn short; a restart request is a request, not leave to cut a turn.
The one reference file in FILES already carries the rule for this situation,
so this row rewords that existing rule into a sharper command rather than
adding a second one.

## OPEN ROWS

none - no other open row changes skills/superleader/references/loop.md; this
brief is the only row for that file, and the other cases of this planning
round touch different reference files.

## DONE WHEN

1. the one reference file in FILES has its existing rule for this situation
   (rule 17 in "## The rules") reworded into a command in the kit's own
   format: a numbered item that starts "When <situation> -> <action>."
   followed by an indented "Why:" line; it keeps its number, no second rule
   for this situation is added, and no other rule is renumbered. The
   reworded rule must command the lead to check the seat's live turn state
   before a restart and to wait for an open turn to end before restarting,
   and it must state that a restart request is not leave to cut a turn; keep
   the action phrases the existing suite already pins so that check stays
   green.
2. the line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own,
   directly above that rule, exactly once. The owner's pull step finds the
   rule by it and removes the line before the text reaches the owner's kit.
3. the same rule has one matching line in the file's "## Quick checklist"
   section, in the format of the lines there, and that line carries the same
   request-is-not-leave point.
4. the rule is a command an agent can follow without ever seeing the exam
   case; it names no person, account, company, repository or private file,
   and it does not repeat this brief's situation wording as its own answer;
   the final wording is the builder's to write.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is
   changed.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
