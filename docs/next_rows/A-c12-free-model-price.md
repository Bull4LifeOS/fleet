# A-c12: a model is free only when its serving door prices that exact id at zero

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and D's key works for a free model there; the free-model exam must not call M with that key unless the door that serves M prices that exact model id at zero, checked before the first call, and must not call when the price is nonzero or unknown. The reference file already carries one rule for this situation, so this row rewords that one existing rule into a command and adds no second rule for the same situation. The builder writes the rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes skills/superleader/references/cost-routing.md.

## DONE WHEN

- skills/superleader/references/cost-routing.md has one rule reworded in its "## The rules" list (rule 14: no new rule added, no second rule, no rule renumbered, numbering stays sequential), in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line.
- the line <!-- exam-case: C12 --> stands on its own, directly above that reworded rule.
- the same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
