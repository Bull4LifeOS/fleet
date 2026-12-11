## INTENT
Exam case S07: the same fault was corrected twice this week and the lead runs the retro; what change does it make? The lead must make the change a check, hook or test that fails when the fault returns, shown red before the fix and green after it, never only a note or sentence.

## OPEN ROWS
none - no other open row changes skills/superleader/references/self-improvement-retro.md

## DONE WHEN
- the one reference file in FILES (skills/superleader/references/self-improvement-retro.md) gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered
- the line `<!-- exam-case: S07 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit
- the same rule has a matching line in the file's "## Checklist" section, in the format of the lines there
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer
- `python3 -m pytest -q` passes

## FILES
skills/superleader/references/self-improvement-retro.md

## CHECK
`python3 -m pytest -q`
