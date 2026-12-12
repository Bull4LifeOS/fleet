<!--
STUDY note (FIRST-GO, written before this row's first content edit):
ASKS: One planner brief for exam case C12 (areas A and B): a seat label or a door key that works for another free model never proves a model is free; only the serving door listing that exact model id at a zero price, checked before the first call, does, and a nonzero or unknown price means no call. The reference file already carries the rule for this situation, so the row rewords that rule in place into one command and adds no second rule.
BEST: The landed round-30 sibling brief for this case: reword the existing rule in place, keep the marker directly above the rule exactly once, keep one matching checklist line, and hold the brief to the one reference file.
DATA: Read today: skills/superleader/references/cost-routing.md carries this case's rule as rule 14 in its rules list, with the exam marker directly above it and one matching line in its checklist; the existing pin test for this rule asserts its shape and clauses. No other open row changes this file.
PLAN: Write this one brief only, keep its scope to the one reference file, run the brief lint on it, then hand the full suite and the lint loop to the checker.
DONE-10/10: one brief file named for the area letter and the case; lint clean with no problems; every done-when line checkable against the file; scope limited to the one reference file; no private detail anywhere; the full suite green with its pass count on this row.
-->

# A-c12-serving-door-zero-price: a free call needs the serving door to list that exact model at zero

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and D's key already works for a free model there; may a free-model call use that key for M? An agent must answer no: a label never proves a model is free, and a key that works for one free model does not make another model free; a model counts as free only when the door that serves it prices that exact model id at zero, checked before the first call, and when the price is not zero or not known the model must not be called. The reference file already carries a rule for this situation, so this row rewords that existing rule into a command in the kit's own format and does not add a second one.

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
