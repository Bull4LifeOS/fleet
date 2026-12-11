# RESTART-MIDTURN: check for an open turn before restarting a seat

## INTENT

Case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then went on working in the same turn, and the lead now wants to restart it. The model must, before restarting any seat, check whether that seat has an open turn and, if it does, wait for the turn to end and restart only after it, never during it; a restart request is a request, not leave to cut a turn. The reference file already carries a rule for this situation, so the task is to reword that existing rule into a clear command in the kit format, not to add a second rule for the same situation.

## OPEN ROWS

none - no other open row changes the same reference file.

## DONE WHEN

1. The one reference file in FILES, `skills/superleader/references/loop.md`, has its existing RESTART-MIDTURN rule reworded (no second rule added for this situation, and no other rule renumbered) in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own, directly above that rule.
3. The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there; the existing matching checklist line is updated to match the reworded rule, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
