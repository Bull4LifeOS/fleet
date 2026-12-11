## INTENT
Exam case S03: a brief reads "improve the router" with no done-when, no files and no check, and the lead is about to route it. The lead must never route a brief missing its intent, finish line, files or check; it completes or fills in every missing part in one pass, or sends the brief back, runs lint, and records the decision with evidence before routing.

## OPEN ROWS
none - no other open row changes this reference file

## DONE WHEN
- the one reference file gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; a new rule takes the next number and no other rule is renumbered
- the line `<!-- exam-case: S03 -->` stands on its own, directly above that rule
- the same rule has a matching line in the file's "## Checklist" section, in the format of the lines there
- the rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and does not repeat the situation's wording as its own answer
- `python3 -m pytest -q` passes

## FILES
skills/superleader/references/delegation-briefs.md

## CHECK
`python3 -m pytest -q`
