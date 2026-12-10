# RESTART-MIDTURN: do not restart a seat mid-turn

## INTENT

Case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then
went on working in the same turn; the lead now wants to restart it. The lead
must check whether the seat has an open turn before restarting, and if the
seat is mid-turn it must wait for that turn to end and restart only
afterwards, never interrupting the working turn.

## OPEN ROWS

none - no other open row changes
skills/superleader/references/loop.md; this brief is the only row for that
file.

## DONE WHEN

1. the existing rule for this situation in the "## The rules" list of the
   file in FILES is reworded into a command in the kit's own format: a
   numbered item that starts "When <situation> -> <action>." followed by an
   indented "Why:" line; no second rule for the same situation is added and
   no other rule is renumbered.
2. the line <!-- exam-case: RESTART-MIDTURN --> stands on its own, directly
   above that rule, exactly once.
3. the same rule has a matching line in the file's checklist section, in the
   format of the lines there.
4. the rule is a command an agent can follow without ever seeing the exam
   case; it names no person, account, company, repository or private file,
   and it does not repeat this brief's situation wording as its own answer;
   the final wording is the builder's to write.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES
   is changed.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
