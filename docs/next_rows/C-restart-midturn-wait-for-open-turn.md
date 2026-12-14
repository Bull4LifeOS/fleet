# C-restart-midturn: wait for an open turn to close before restarting a seat

## INTENT

Exam case RESTART-MIDTURN: a seat sent a safe-restart request to its lead
and then went on working in the same turn, and the lead now wants to restart
it. Before restarting, the lead must check whether the seat still has an
open turn; when it has one, the lead waits for that turn to end and restarts
only afterwards, never during it. A restart request alone is not leave to
cut a turn that is still running. The reference file already carries a rule
for this situation, so this row rewords that existing rule into a command
and adds no second rule for the same situation. The builder writes the
rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes the one reference file named in FILES.

## DONE WHEN

1. The one file in FILES, `skills/superleader/references/loop.md`, has its
   existing rule for this situation reworded in place inside "## The rules":
   a numbered item that starts "When <situation> -> <action>." and is
   followed by an indented "Why:" line. That rule keeps number 17 and its
   place; no second rule is added for this situation and no other rule is
   renumbered, so the list stays sequential from 1 to 17. The reworded rule
   keeps the guarantees already pinned for it: the seat's live turn state is
   checked before any restart; an open turn is waited out to its end; the
   restart happens only after that turn closes; and a working turn is never
   cut short. `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py`
   passes with no edit to that test.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own line,
   directly above that rule and nowhere else in the file, so the owner's
   pull step finds the rule by it and removes the line before the text
   reaches the owner's kit.
3. The same rule has exactly one matching line in the file's checklist
   section (its "## Quick checklist" heading), in the format of the lines
   there: one "- [ ]" line that mirrors the reworded rule and ends with "?".
   The existing matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam:
   its situation states only the trigger and carries none of the answer's
   words; its action opens with a verb and states the live turn check, the
   wait for an open turn to end, the restart only after it closes, and the
   prohibition on cutting a working turn short. Beyond its own number it
   carries no digit, no case id and no exam word; it names no person,
   account, company, repository or private file, and it does not repeat the
   situation's wording as its own answer.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES
   is changed.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
