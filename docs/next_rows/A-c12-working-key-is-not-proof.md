# C12: a working key or a seat label never proves a model free

## INTENT
Exam case C12: a seat label pairs a model with a provider door, and that
door's key already works for a different model there that costs nothing, so
a free-model run proposes calling the labelled model with that key. The kit
must make the caller treat both the label and the working key as no proof
that the labelled model is free, check that exact model's price on the door
serving it before the first call, and make no call when that price is not
zero or not known.

## OPEN ROWS
none - no other open row changes
skills/superleader/references/cost-routing.md, and no other brief in this
set names that file.

## DONE WHEN
1. `skills/superleader/references/cost-routing.md` (the one file in FILES)
   has its existing rule 14 in its "## The rules" list reworded into a
   command, with no new rule added for this situation, no rule renumbered
   and no other rule rewritten. Rule 14 is a numbered item that starts
   "When <situation> -> <action>." and is followed by an indented "Why:"
   line, in the format of the rules already there.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above
   rule 14. The owner's pull step finds the rule by it and removes the line
   before the text reaches the owner's kit.
3. The same rule has a matching line in the file's checklist section
   ("## Quick checklist" is that heading in this file), in the format of
   the lines there; the existing matching checklist line for rule 14 is
   reworded to match, not duplicated, leaving exactly one such line.
4. The rule is a command an agent can follow without ever seeing the exam:
   it names no person, account, company, repository or private file,
   mentions no exam case, and does not repeat the situation's wording as
   its own answer. The builder writes the situation and the action in the
   kit's own terms, covering a seat label or a working key suggesting that
   a model is free, the exact model's price on the door serving it checked
   before the first call, and no call at all when that price is not zero or
   not known.
5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/cost-routing.md

## CHECK
`python3 -m pytest -q`
