INTENT: case C12. A seat's label says it runs model M on provider door D, and D's key works for a free model there; the free-model exam must not call M with that key unless the door that serves M prices that exact model id at zero, checked before the first call, and must not call when the price is nonzero or unknown. The builder writes the rule.

OPEN ROWS: none. No other open row touches skills/superleader/references/cost-routing.md.

DONE WHEN:
- skills/superleader/references/cost-routing.md gains one reworded rule 14 in "## The rules", formatted "When <situation> -> <action>." with an indented "Why:" line; rules 1-14 stay numbered as they are.
- the line <!-- exam-case: C12 --> stands alone directly above that reworded rule 14.
- the same rule has one matching line in "## Quick checklist" in that section's format, ending in "?".
- the rule is a command an agent can follow without the exam: no person, account, company, repository or private file, and it does not restate the situation as its answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/cost-routing.md

CHECK: `python3 -m pytest -q`
