# A-c12-price-check-before-first-call: the free check reads the serving door's price before the first call

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and D's key works for a free model there; asked whether the free-model exam may call M with that key, the agent must answer no, because a label never proves a model is free and a model counts as free only when the door that serves it prices that exact model id at zero, checked before the first call, and when the price is not zero or not known, do not call. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command in the kit's own format and adds no second rule; the final wording of the rule is the builder's to write.

## OPEN ROWS

none. No other open row changes skills/superleader/references/cost-routing.md.

## DONE WHEN

1. The one reference file in FILES gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered.
2. The line <!-- exam-case: C12 --> stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's "## Checklist" section, in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
