<!--
STUDY note (FIRST-GO, written before this brief's first content edit, planner round 42, areas C D):
ASKS: One brief for exam case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then went on working in the same turn; before restarting any seat the lead checks whether that seat still has an open turn, waits for the turn to end when one is open, and restarts only afterwards. The reference file already carries a rule for this situation, so the row rewords that rule in place into one command and adds no second rule.
BEST: Follow the landed planner-brief format for this case: five parts in order, FILES naming only the one reference file, and DONE WHEN items that pin the marker, the reworded rule's format and number, its matching checklist line, and a green suite, without supplying the rule's final wording (the builder writes it).
DATA: Read in this clone before writing - the reference file's rules list already carries this situation's rule with its exam-case marker directly above it and a matching checklist line, so this is a reword-in-place case, not a new-rule case; the brief lint requires INTENT, OPEN, DONE WHEN and FILES parts and an unthin intent, with no quoted block over the length limit.
PLAN: (1) This STUDY note first; (2) write the one brief with INTENT, OPEN ROWS, DONE WHEN, FILES and CHECK; (3) run the brief lint and the full test suite; (4) commit only this one new file.
DONE-10/10: Exactly one brief file for this case and no other case; INTENT names the case, its situation and the action a model must take in 12+ words without dictating the rule's wording; OPEN ROWS names any other row changing the same file or states none; every DONE WHEN item is checkable; FILES names only the one reference file and nothing else; no person, account, company, key, row id or commit id appears; the brief lint passes and python3 -m pytest -q passes.
-->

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
