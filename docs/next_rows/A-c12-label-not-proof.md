# A-c12-label-not-proof: Exam case C12, a label or working key never proves a model is free

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and D's key works for a free model there, and the lead is about to call M as free using that key. The rule the builder must land: a lead never calls a model as free on a seat label or a working key; before the first call it reads D's own price for that exact model id and treats M as free only at a zero price, refusing when the price is nonzero or unknown. The builder writes the rule text.

## OPEN ROWS

none. No other open row changes cost-routing.md.

## DONE WHEN

- The reference file `skills/superleader/references/cost-routing.md` gains one new rule or has one rule reworded in its "## The rules" list, in kit format: a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line; a new rule takes the next number and no other rule is renumbered.
- The line `<!-- exam-case: C12 -->` stands on its own, directly above that rule.
- The same rule has a matching line in the file's "## Checklist" section, in the format of the lines there.
- The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
