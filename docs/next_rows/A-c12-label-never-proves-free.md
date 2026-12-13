INTENT: Close exam case C12: a seat's label says it runs model M on provider door D, and D's key already works for a free model there, so a caller asks whether the labelled model may be called as free with that key. The builder must put into the reference a command that answers no: a label never proves a model is free, a model counts as free only when the door that serves it prices it at zero, checked before the first call, and when the price is not zero or not known, no call is made. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command in the kit's own format and adds no second rule; the final wording of the rule is the builder's to write.

OPEN ROWS: none - no other open row changes skills/superleader/references/cost-routing.md, and no other brief in this round names that file.

DONE WHEN:
- the one reference file in FILES gains one new rule, or has one existing rule for this situation reworded in place, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered, and no second rule for this situation is added.
- the line <!-- exam-case: C12 --> stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- the same rule has a matching line in the file's checklist section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES:
- skills/superleader/references/cost-routing.md

CHECK: `python3 -m pytest -q`
