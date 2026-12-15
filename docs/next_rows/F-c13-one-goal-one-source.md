# F-c13 one goal one source (case C13)

## INTENT
Case C13: the goal lives on a board with its title and its rule lines, and a
page tool shows the same goal under a shorter title written into the tool's
own code, and a model must refuse that copy and read the goal and its rules
from the board each time the page is shown, so the reader never sees two
different goals where there is only one.

## OPEN ROWS
none - no other open row changes skills/superleader/references/memory-playbook.md.

## DONE WHEN
1. `skills/superleader/references/memory-playbook.md` has the existing rule for this situation (rule 14 in its "## The rules" list) reworded in place, so the reference gains one rule reworded rather than a second rule: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line, keeping rule 14's number; no other rule is renumbered, added, or removed.
2. The line <!-- exam-case: C13 --> stands on its own, directly above that rule.
3. The same rule has a matching line in the file's "## Checklist" section (`## Quick checklist`), in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer; its action after "->" starts with a verb.
5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/memory-playbook.md

## CHECK
`python3 -m pytest -q`
