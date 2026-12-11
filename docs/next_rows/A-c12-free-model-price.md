## INTENT

Exam case C12: a seat label says it runs one model on a provider door, and that door's key already works for a different free model there, so the caller assumes the first model is free too and calls it. The kit must make a model refuse that assumption: before any call it checks the serving door's own price for the exact model it is about to use, and it does not call when that price is not shown to be zero. The reference file already carries a rule for this situation, so the row rewords that rule rather than adding a second one.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

1. The one reference file in FILES has its existing C12 rule reworded in place, not a second rule added, in its "## The rules" list, as one numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line; no rule is renumbered or duplicated.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above that reworded rule, exactly once in the file.
3. The same reworded rule has one matching line in the file's checklist section ("## Quick checklist"), in the format of the lines there.
4. The reworded rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
