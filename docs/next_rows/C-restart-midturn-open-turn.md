## INTENT

Exam case RESTART-MIDTURN: a seat sends a safe-restart request to its lead and then keeps working in the same turn, and the lead is about to restart it. The reference file must make the lead check that seat's live turn state first and, when a turn is still open, wait for it to end and restart only after it closes, never cutting a working turn short. The file already carries a rule for this situation, so the row rewords that rule in place into a direct command; it adds no second rule.

## OPEN ROWS

none - no other open row changes skills/superleader/references/loop.md.

## DONE WHEN

1. `skills/superleader/references/loop.md` carries exactly one rule for this situation in its `## The rules` list, as a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The clone already carries that rule at number 17 with its marker and its checklist line, so reword it in place under the same number; add no second rule for this situation and renumber no other rule.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands alone on its own line directly above that rule and appears exactly once in the file; the owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's `## Quick checklist` section, in the `- [ ] ...?` format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam: the situation clause names the trigger only (the moment before a restart), the action clause opens with a verb and carries the live-turn check, the wait for an open turn to end, the restart only after it closes and the never-cut-a-working-turn limit; the rule names no person, account, company, repository or private file, carries no case id, and does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, including the existing pin test for this rule.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
