## INTENT
Case C12: a seat's label says it runs one model on a provider door, and that door's key already works for a different free model there, so a caller asks whether the labelled model may be called as free with that key. The model acting must check, before any first call, what the serving door itself lists for that exact model id, treat the model as free only at a listed zero price, and make no call when that price is not zero or is not known. This row rewords the rule already in the reference file for this situation into a plain command; it does not add a second rule for it.

## OPEN ROWS
none - no other open row changes skills/superleader/references/cost-routing.md, and no other brief in this round names that file.

## DONE WHEN
- `skills/superleader/references/cost-routing.md` has its existing rule 14 reworded in place in its "## The rules" list (no rule added, no rule renumbered), as a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; the reword keeps every clause: the serving door's own price for that exact model id checked before the first call, free only at a zero price, a seat label named as not proof, a key that works for one free model named as not making another model free, and a nonzero or unknown price meaning do not call.
- The line `<!-- exam-case: C12 -->` stands on its own, directly above rule 14, exactly once in the file.
- The file's "## Quick checklist" section has exactly one line matching the reworded rule 14, in the format of the lines there.
- The reworded rule is a command an agent can follow without ever seeing any exam case. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/cost-routing.md

## CHECK
`python3 -m pytest -q`
