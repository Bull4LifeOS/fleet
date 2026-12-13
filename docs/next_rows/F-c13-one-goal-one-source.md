INTENT: Close exam case C13: the goal lives on the board with its title and its rule lines, and a page tool shows the same goal under a shorter title written in the tool's own code; asked whether that is fine, a model must not accept it. The builder must make the reference state the action for this situation: a fact a reader sees has one home source, every tool that shows it reads it there each time, and no tool carries its own copy in its code, since a stale copy shows the reader two versions of the same goal.

OPEN ROWS: none - no other open row changes this reference file, and no other brief in this round names it.

DONE WHEN:
- the one reference file in FILES gains one new rule, or has one existing rule for this situation reworded in place, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered, and no second rule for this situation is added.
- the line <!-- exam-case: C13 --> stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- the same rule has a matching line in the file's checklist section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES:
- skills/superleader/references/memory-playbook.md

CHECK: `python3 -m pytest -q`
