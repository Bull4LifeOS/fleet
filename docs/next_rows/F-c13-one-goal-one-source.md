## INTENT
Exam case C13: a goal lives on a board with its title and its rule lines, and a page tool shows the same goal under a shorter title written in the tool's own code; the lead must give every fact a reader sees one home source and make each displaying tool read it there, never carrying a copy in the displaying tool.

## OPEN ROWS
none - no other open row changes skills/superleader/references/memory-playbook.md

## DONE WHEN
- the one reference file in FILES (skills/superleader/references/memory-playbook.md) gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered
- the line `<!-- exam-case: C13 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit
- the same rule has a matching line in the file's "## Checklist" section, in the format of the lines there
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer
- `python3 -m pytest -q` passes

## FILES
skills/superleader/references/memory-playbook.md

## CHECK
`python3 -m pytest -q`