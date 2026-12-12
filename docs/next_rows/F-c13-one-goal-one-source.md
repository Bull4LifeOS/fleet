# F-c13: one goal has one source, and every page reads it there

## INTENT
Exam case C13: the goal lives on the board with its title and its rule
lines, while a page tool shows the same goal with a shorter title written
in the tool's own code. The required action is to refuse that: a fact a
reader sees, such as a goal, its title and its rules, has one source, every
page reads it there, and no copy written in a tool's code is allowed. The
reference file already carries a rule for this situation, so this row
rewords that existing rule into a clear command in the kit format and does
not add a second rule. The builder writes the rule's final wording; this
row does not.

## OPEN ROWS
none - no other open row changes skills/superleader/references/memory-playbook.md.

## DONE WHEN
1. `skills/superleader/references/memory-playbook.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Rule 14 keeps number 14; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts - "tool shows a fact", "reader", "one home source", "each time it is shown", "never carry a copy", "displaying tool" - and stays a command whose situation names the trigger only (no "copy", "source", "home", "displaying" or "drift") and whose action opens with "read".
2. The line `<!-- exam-case: C13 -->` stands on its own, directly above that rule, exactly once.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, including the pin test for this rule with no edit to it, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/memory-playbook.md

## CHECK
`python3 -m pytest -q`