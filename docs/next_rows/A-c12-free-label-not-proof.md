# C12: price check before a free-model call

INTENT: For exam case C12: a seat label pairs a model with a provider door, and a key on that door already works for a different model there that costs nothing, so someone proposes calling the labelled model with that key in a free-model run. That call must be blocked until the labelled model's own price on its own door has been checked beforehand and found to be zero.

OPEN ROWS: none; no other open row changes skills/superleader/references/cost-routing.md, and no other brief in this set names that file.

DONE WHEN:

1. `skills/superleader/references/cost-routing.md` (the one file in FILES) gains one new rule in its "## The rules" list: a numbered item 14 (the next number after the existing rules 1-13, with no other rule renumbered or rewritten) that starts "When <situation> -> <action>." and is followed by an indented "Why:" line, in the format of the rules already there.
2. The line `<!-- exam-case: C12 -->` stands on its own line directly above that new rule.
3. The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there (a yes-or-no line restating the rule).
4. The new rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, mentions no exam case, and does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

FILES: skills/superleader/references/cost-routing.md
CHECK: `python3 -m pytest -q`
