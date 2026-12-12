# F-c13-one-goal-one-source: one home source for every fact a reader sees

## INTENT

Exam case C13: a goal lives on the board with its title and its rule lines, and a page tool shows the same goal with a shorter title written in the tool's own code. The action required is that every fact a reader sees, goal title and rule lines included, is read from its one home source each time it is shown, and no displaying tool keeps its own copy in code that can go stale and present two goals. The builder writes the rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes skills/superleader/references/memory-playbook.md.

## DONE WHEN

1. `skills/superleader/references/memory-playbook.md` (the one file in FILES) has the rule for this situation in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The file already carries a rule for this situation, so that rule is reworded in place and keeps its number; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts - "tool shows a fact", "reader", "one home source", "each time it is shown", "never carry a copy", "displaying tool" - its action begins with "read", and its situation carries none of "copy", "source", "home", "displaying" or "drift".
2. The line `<!-- exam-case: C13 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. That rule has exactly one matching line in the file's checklist section ("## Quick checklist"), in the format of the lines there: a "- [ ] ...?" line carrying the rule's command. The existing matching checklist line is reworded to match, not duplicated.
4. The reworded rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case, marker or private file, and it does not repeat the situation's wording as its own answer. The pin test for this rule (`tests/audit/test_memory_playbook_c13.py`) stays green with no edit to it.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/memory-playbook.md

## CHECK

`python3 -m pytest -q`
