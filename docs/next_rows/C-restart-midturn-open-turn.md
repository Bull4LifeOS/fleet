# C-restart-midturn-open-turn

## INTENT

Case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then went on working in the same turn, and the lead now wants to restart that seat. Before a lead restarts any seat it must first check whether that seat still has an open turn, and when one is open it waits for the turn to end and restarts only after it closes, never during it, because a restart request asks for a restart and is not leave to cut a working turn short. The reference file already carries one rule for this situation, so this row rewords that rule into a command in place; it does not add a second rule for the same situation.

## OPEN ROWS

none - no other open row changes this reference file, and no other row in this round is assigned the same file.

## DONE WHEN

1. The one reference file in FILES has its existing rule for this situation reworded in place in its "## The rules" list, keeping its number and renumbering nothing, as one numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; no second rule for this situation is added.
2. The line <!-- exam-case: RESTART-MIDTURN --> stands on its own, directly above that rule, exactly once.
3. The same rule has a matching line in the file's "## Quick checklist" section (its quick checklist), updated in place rather than duplicated, in the format of the lines there (`- [ ] ...?`).
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`