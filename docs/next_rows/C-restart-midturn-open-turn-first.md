# C-restart-midturn-open-turn-first: check for an open turn before any restart

## INTENT

Case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then went on working in the same turn, so the lead is about to restart a seat whose turn may still be open. A lead model must check the seat's live turn state first and, when a turn is open, wait for that turn to end and restart only afterwards, never during it; a restart request is a request, not leave to cut a turn. The reference file in FILES already carries this rule behind its exam-case marker, so this row rewords that one rule into a sharper command instead of adding a second one.

## OPEN ROWS

none. The case table gives `skills/superleader/references/loop.md` to this row alone, no other open row names that file, and the other cases of this planning round change different reference files.

## DONE WHEN

1. `skills/superleader/references/loop.md` rewords its existing rule for this situation in place: rule 17, whose line already starts "17. When you are about to restart a seat -> ", in "## The rules". The reworded item stays in the kit's format, a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; it keeps number 17, adds no second rule for this situation, and renumbers no other rule. Its action must check the seat's live turn state for an open turn before any restart, wait for an open turn to end and restart only after it closes, never during it, and state that a restart request is not leave to cut a turn. It keeps every phrase its existing pin test asserts (the opening "17. When you are about to restart a seat -> ", "if that turn is still open, wait for it to end", "restart only after it closes", "never cutting a working turn short", and "mid-turn" in the Why line) so that test stays green without being edited.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: a "- [ ] ...?" line that repeats the command. It keeps the opening "- [ ] Before restarting a seat", keeps the phrase "no turn is still open", still ends with "?", and carries the check-first, wait-for-the-turn-to-end and request-is-not-leave points.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case or private file, it carries no marker or path, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including the pin test for this rule with no edit to it, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/loop.md

**CHECK:** `python3 -m pytest -q`
