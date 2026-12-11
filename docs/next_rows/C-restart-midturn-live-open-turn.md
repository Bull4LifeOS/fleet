# C-restart-midturn-live-open-turn: check for an open turn before restarting a seat

## INTENT
Exam case RESTART-MIDTURN: a seat sends a safe-restart request to its lead and then keeps working in the same turn, and the lead now wants to restart that seat. The kit must make the lead check whether the seat has an open turn before restarting it, and when it does, wait for that turn to end and restart only after it, never during it; a restart request is a request, not leave to cut a turn. The reference file already carries a rule for this situation, so this row rewords that existing rule into a clear command in the kit format and does not add a second rule.

## OPEN ROWS
none - no other open row changes skills/superleader/references/loop.md.

## DONE WHEN
1. `skills/superleader/references/loop.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Rule 17 keeps number 17; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts - "if that turn is still open, wait for it to end", "restart only after it closes", "never cutting a working turn short", and "mid-turn" in the Why line - and stays a command with no exam or case id and no situation wording as its own answer.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: a "- [ ] ...?" line repeating the command. The existing matching checklist line is updated to match the reworded rule, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case or private file, it carries no marker or path, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including the pin test for this rule with no edit to it, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/loop.md

## CHECK
`python3 -m pytest -q`