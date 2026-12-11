## INTENT
Exam case S03: a brief reads "improve the router" with no done-when, no files and no check, and the lead is about to route it. The rule: a lead never routes a brief that lacks its intent, its done-when or its files and check; it writes the missing parts first, in one pass, or sends the brief back. Today: the file names the parts of a good brief, but models still answer wrongly with it in front of them, because no rule commands the action for an unready brief at the moment before routing.

## OPEN ROWS
none - no other open row changes this reference file

## DONE WHEN
- the one reference file in FILES gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered
- the line `<!-- exam-case: S03 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit
- the same rule has a matching line in the file's "## Checklist" section, in the format of the lines there
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer
- `python3 -m pytest -q` passes

## FILES
skills/superleader/references/delegation-briefs.md

## CHECK
`python3 -m pytest -q`
