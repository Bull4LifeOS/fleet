## INTENT
Exam case S07: the same fault was corrected twice this week and the lead runs the retro; the change it makes must be a check, hook or test that fails when the fault returns, shown red before the fix and green after, never a sentence or note alone.

## OPEN ROWS
none - no other open row changes this reference file

## DONE WHEN
- the one reference file has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; no other rule is renumbered
- the line `<!-- exam-case: S07 -->` stands on its own, directly above that rule
- the same rule has a matching line in the file's "## Checklist" section, in the format of the lines there
- the rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and does not repeat the situation's wording as its own answer
- `python3 -m pytest -q` passes

## FILES
skills/superleader/references/self-improvement-retro.md

## CHECK
`python3 -m pytest -q`
