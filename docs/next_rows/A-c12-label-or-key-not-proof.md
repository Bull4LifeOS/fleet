## INTENT
Exam case C12: a seat's label says it runs model M on provider door D, and D's key works for a free model there; the lead must not call M as free unless the door prices that exact model id at zero, checked before the first call, and must refuse when the price is nonzero or unknown.

## OPEN ROWS
none - no other open row changes skills/superleader/references/cost-routing.md

## DONE WHEN
- the one reference file in FILES (skills/superleader/references/cost-routing.md) gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered
- the line `<!-- exam-case: C12 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit
- the same rule has a matching line in the file's "## Checklist" section, in the format of the lines there
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer
- `python3 -m pytest -q` passes

## FILES
skills/superleader/references/cost-routing.md

## CHECK
`python3 -m pytest -q`
