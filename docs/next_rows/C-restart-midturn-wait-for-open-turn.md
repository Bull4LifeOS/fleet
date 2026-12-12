# C-restart-midturn: wait for an open turn to close before restarting a seat

## INTENT

Exam case RESTART-MIDTURN - a seat sent a safe-restart request to its
lead and then went on working in the same turn; the lead now wants to
restart it. The kit must make the lead check whether that seat has an
open turn before it restarts it, wait for the turn to end when one is
still open, and restart only after it closes, never cutting a working
turn short. The builder writes the rule.

## OPEN ROWS

none - no other open row changes
skills/superleader/references/loop.md.

## DONE WHEN

- skills/superleader/references/loop.md has one rule reworded in its
  "## The rules" list, in the kit's own format: a numbered item that
  starts "When <situation> -> <action>." followed by an indented "Why:"
  line. The existing rule 17 keeps its number and stays the one rule for
  this situation; no second rule is added and no other rule is renumbered.
- the line <!-- exam-case: RESTART-MIDTURN --> stands on its own,
  directly above that rule.
- the same rule has a matching line in the file's "## Quick checklist"
  section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the
  exam. It names no person, account, company, repository or private
  file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`