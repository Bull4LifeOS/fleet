# A-c12-free-model-price-check: a free-model call needs a zero-price check of the exact model id

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and D's key works for a free model there, so someone asks whether the free-model exam may call M with that key. The kit must make the answer no: a label or a working key never proves a model is free; a model counts as free only when the door that serves it lists that exact model id at a zero price, checked before the first call, and no call is made when that price is not zero or not known.

## OPEN ROWS

none - no other open row changes skills/superleader/references/cost-routing.md.

## DONE WHEN

1. skills/superleader/references/cost-routing.md (the one file in FILES) gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered. The file holds exactly one rule and one marker for this case, never a second rule for the same situation: when the file already carries a rule for this situation, that rule is reworded in place, not duplicated.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's "## Checklist" section (headed "## Quick checklist" in this file), in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
