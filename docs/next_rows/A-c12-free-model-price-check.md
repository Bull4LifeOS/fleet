INTENT: Case C12: a seat label says it runs model M on provider door D, and D's key works for a free model there; the lead must not call M as free unless the door prices that exact model id at zero, checked before the first call, and must refuse when the price is nonzero or unknown.

OPEN ROWS: none (no other open row changes this reference file)

DONE WHEN:
- skills/superleader/references/cost-routing.md gains one new rule, or has one rule reworded, in its "## The rules" list, in kit format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; a new rule takes the next number and no other rule is renumbered.
- the line <!-- exam-case: C12 --> stands on its own, directly above that rule.
- the same rule has a matching line in the file's "## Checklist" section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/cost-routing.md

CHECK: `python3 -m pytest -q`