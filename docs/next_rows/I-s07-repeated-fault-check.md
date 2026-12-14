INTENT: Exam case S07 - the same fault was corrected twice this week and the lead runs the retro to decide its response, while the weak response is writing another note or sentence into a file; the kit must make the retro's change a check, hook or test that fails when the fault returns, shown red before the fix and green after it, so that a sentence written into a file alone never counts as the change.
OPEN ROWS: none - no other open row changes this reference file.
DONE WHEN:
- 1. skills/superleader/references/self-improvement-retro.md gains one new rule for this situation or, where the file already carries a rule for it, has that one rule reworded in place in its "## The rules" list (never a second rule for the situation and no other rule renumbered), as a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; the rule commands a check, hook or test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, with each guarantee stated once and a sentence written into a file alone named as not a change.
- 2. The line <!-- exam-case: S07 --> stands on its own, directly above that rule, exactly once.
- 3. The same rule has exactly one matching line in the file's checklist section ("## Quick checklist"), reworded rather than duplicated, in the format of the lines there.
- 4. The rule is a command an agent can follow without ever seeing the exam: its situation states the trigger only, its action opens with a verb that lands the check, it names no person, account, company, repository or private file and carries no case id or exam word, and it does not repeat the situation's wording as its own answer.
- 5. `python3 -m pytest -q` passes, with no file other than the one named in FILES changed.
FILES:
- skills/superleader/references/self-improvement-retro.md
CHECK: `python3 -m pytest -q`
