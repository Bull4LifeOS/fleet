## INTENT

Exam case RESTART-MIDTURN: a seat sends a safe-restart request to its lead and then keeps working in the same turn; before restarting that seat the lead checks whether a turn is still open and, if one is, waits for it to end and restarts only afterwards, never during it. The reference file already carries a rule for this situation, so the row rewords that rule into a direct command in place rather than adding a second rule.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

1. `skills/superleader/references/loop.md` gains one new rule, or has its existing rule for this situation reworded, in its `## The rules` list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's `## Quick checklist` section, in the format of the lines there: `- [ ] ...?`.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
