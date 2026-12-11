## INTENT

Close exam case C13: a goal lives on a board with its title and its rule lines, while a page tool shows the same goal under a shorter title written inside the tool's own code. The action required is to give every fact a reader sees one home source and make each displaying tool read it there instead of carrying a copy, since a copy kept in code drifts stale and presents two versions of the same goal.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

- `skills/superleader/references/memory-playbook.md` gains one new rule, or has one rule reworded, in its `## The rules` list, in the kit's own format: a numbered item that starts `When <situation> -> <action>.` followed by an indented `Why:` line. A new rule takes the next number; no other rule is renumbered.
- the line `<!-- exam-case: C13 -->` stands on its own, directly above that rule.
- the same rule has a matching line in the file's `## Quick checklist` section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/memory-playbook.md

## CHECK

- `python3 -m pytest -q`
