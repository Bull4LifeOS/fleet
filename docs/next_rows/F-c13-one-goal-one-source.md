# F C13 one goal, one source

INTENT: Close exam case C13: the goal lives on a board with its title and its rule lines, while a page tool shows the same goal under a shorter title written inside the tool's own code. The action a model must take is to give every fact a reader sees one home source and make the tool that shows it read it there each time it is shown, so the owner never sees two versions of the same goal.

OPEN ROWS: none - no other open row changes this reference file; the companion brief for these letters changes a different reference file, so the two FILES lists stay disjoint. The file already carries a rule for this situation, so this row rewords that existing rule in place and adds no second rule.

DONE WHEN:
- The one reference file in FILES carries exactly one rule for this situation in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Search the file for the exam marker first: when the marker is present, reword that rule in place; when it is absent, add the rule as the next number. Add no second rule, renumber no other rule, and keep the wording's meaning and every phrase the repository's tests already assert for that rule so the suite stays green.
- The line `<!-- exam-case: C13 -->` stands on its own, directly above that rule, and appears exactly once in the reference file; the owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there and ending in "?"; reword the existing line in place rather than adding a second one.
- The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and its situation states only the trigger instead of repeating the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/memory-playbook.md

CHECK: `python3 -m pytest -q`
