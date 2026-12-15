INTENT: Exam case RESTART-MIDTURN: a seat sends a safe-restart request to its lead and then keeps working in the same turn, and the lead is about to restart it; the kit must make the lead check that seat's open turn first and, when one is still open, wait for it to end and restart only after it closes, never cutting a working turn short.

OPEN ROWS: none — no other open row changes this reference file.

DONE WHEN:
- skills/superleader/references/loop.md has exactly one rule for this situation in its "## The rules" list: the existing exam-case rule reworded in place keeping its number if one is already present, otherwise one new rule with the next number; no other rule is renumbered and no second rule for this situation is added. The rule is a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line.
- The line <!-- exam-case: RESTART-MIDTURN --> stands alone directly above that rule, exactly once in the file.
- The file's "## Quick checklist" section has exactly one line matching that rule, in the "- [ ] ...?" format of the lines there.
- The rule and its checklist line are a standalone command usable without seeing any exam case: they name no person, account, company, repository or private file, carry no case id in the rule text, and do not merely repeat the situation's example wording as their answer.
- `python3 -m pytest -q` passes.

FILES:
- skills/superleader/references/loop.md

CHECK: python3 -m pytest -q
