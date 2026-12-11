## INTENT
Case C12: a seat's label says it runs model M on provider door D, and D's key works for a free model there; may the free-model exam call M with that key? No. The builder must reword the C12 rule in cost-routing.md so a model is treated as free only when the serving door itself prices that exact model id at zero, checked before the first call, with a nonzero or unknown price meaning do not call, and a label or another free model's working key counting as no proof.

## OPEN ROWS
none (no other open row changes this reference file)

## DONE WHEN
- skills/superleader/references/cost-routing.md has its C12 rule reworded in place in "## The rules" as a numbered "When <situation> -> <action>." item followed by an indented "Why:" line, with no other rule renumbered.
- the line <!-- exam-case: C12 --> stands on its own directly above that rule.
- the same rule has one matching line in "## Quick checklist" in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES
skills/superleader/references/cost-routing.md

## CHECK
`python3 -m pytest -q`