# F C13 one goal, one source

INTENT: Close exam case C13: the goal lives on a board with its title and its rule lines, and a page tool shows the same goal under a shorter title written in the tool's own code. The action a model must take is to give every fact a reader sees one home source and make the tool that shows it read it there each time, so the owner never sees two versions of the same goal.

OPEN ROWS: none - no other open row changes this reference file. The file already carries a rule for this situation, so this row rewords that existing rule in place and adds no second rule.

DONE WHEN:
- The existing C13 rule in skills/superleader/references/memory-playbook.md is reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. No second rule is added and no other rule is renumbered.
- The line <!-- exam-case: C13 --> stands on its own, directly above that rule.
- The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there, reworded in place rather than duplicated.
- The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/memory-playbook.md

CHECK: `python3 -m pytest -q`
