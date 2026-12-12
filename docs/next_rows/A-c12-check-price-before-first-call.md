# A-c12-check-price-before-first-call: check the serving door's price before a free-model call

## INTENT

Exam case C12: a seat label says the seat runs one model on a provider door, and that door's key already works for a different model there that costs nothing, so someone proposes calling the labelled model with that key in a free-model run. An agent must refuse that shortcut: a label or a working key is never proof that a model is free, a model counts as free only when the door serving it lists that exact model id at zero, and that zero price must be confirmed before the first call, with no call made when the price is nonzero or unknown.

## OPEN ROWS

none - no other open row changes skills/superleader/references/cost-routing.md.

## DONE WHEN

1. skills/superleader/references/cost-routing.md (the one file in FILES) gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered. The file already carries this case's rule, so this row rewords that existing rule in place: the file holds exactly one rule and one marker for this case, never a second rule for the same situation.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
