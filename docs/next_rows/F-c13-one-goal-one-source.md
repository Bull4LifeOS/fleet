# C13: one goal has one source, and every page reads it there

## INTENT
Exam case C13: the goal lives on the board with its title and its rule lines,
while a page tool shows the same goal with a shorter title written in the
tool's own code. The required action is to refuse that: a fact a reader
sees, such as a goal, its title and its rules, has one source, every page
reads it there, and no copy written in a tool's code is allowed.

## OPEN ROWS
none - no other open row changes this reference file.

## DONE WHEN
1. `skills/superleader/references/memory-playbook.md` (the one file in FILES) gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered.
2. The line `<!-- exam-case: C13 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's "## Checklist" section (headed "## Quick checklist" in this file), in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/memory-playbook.md

## CHECK
`python3 -m pytest -q`
