INTENT: Exam case S07: the same fault has been corrected twice this week and a retro is deciding its response, while the weak response would be another sentence noted in a file; the kit must make the retro's change something that demonstrably fails when the fault returns, shown red before the fix and green after it.

OPEN ROWS: none — no other open row changes this reference file.

DONE WHEN:
- skills/superleader/references/self-improvement-retro.md has exactly one rule for this situation in its "## The rules" list: the existing exam-case rule reworded in place keeping its number if one is already present, otherwise one new rule with the next number; no other rule is renumbered and no second rule for this situation is added. The rule is a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line.
- The line <!-- exam-case: S07 --> stands alone directly above that rule, exactly once in the file.
- The file's "## Quick checklist" section has exactly one line matching that rule, in the "- [ ] ...?" format of the lines there.
- The rule and its checklist line are a standalone command usable without seeing any exam case: they name no person, account, company, repository or private file, carry no case id in the rule text, and do not merely repeat the situation's wording as their answer.
- `python3 -m pytest -q` passes.

FILES:
- skills/superleader/references/self-improvement-retro.md

CHECK: python3 -m pytest -q
