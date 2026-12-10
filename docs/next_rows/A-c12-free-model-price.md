## INTENT

Case C12: a seat's label says it runs model M on provider door D, and D's key works for a free model there, so the free-model exam asks whether M may be called with that key. The model must answer no on that label and key alone: a model counts as free only when the door serving it shows that exact model priced at zero, checked before the first call, and the model must not be called at all when the price is nonzero or not known.

## OPEN ROWS

none - no other open row changes skills/superleader/references/cost-routing.md.

## DONE WHEN

1. skills/superleader/references/cost-routing.md gains one new rule (no existing rule covers this; the new rule takes the next number, 14, and no other rule is renumbered) in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line.
2. The line <!-- exam-case: C12 --> stands on its own, directly above that rule.
3. The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
