## INTENT
Close exam case C13: a goal lives on a board with its title and its rule lines, while a page tool shows the same goal under a shorter title written inside the tool's own code. The action required is to give every fact a reader sees one home source and make each displaying tool read it there instead of carrying a copy, since a copy kept in code drifts stale and presents two versions of the same goal. Today no kit text states that single-source duty for facts shown to a reader.

## OPEN ROWS
none - no other open row changes skills/superleader/references/memory-playbook.md; the companion brief under these letters changes a different reference file, so the two FILES lists stay disjoint.

## DONE WHEN
1. `skills/superleader/references/memory-playbook.md` gains one new rule in its `## The rules` list, in the kit's own format: a numbered item taking the next number after the list's last rule, with no other rule renumbered, that starts "When <situation> -> <action>." followed by an indented "Why:" line.
2. The line `<!-- exam-case: C13 -->` stands on its own, directly above that rule; a later pull step finds the rule by it and removes the line before the rule text travels on.
3. The same rule has a matching line in the file's `## Quick checklist` section, in the format of the lines there, restating the same duty as a yes-or-no question.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/memory-playbook.md

## CHECK
`python3 -m pytest -q`
