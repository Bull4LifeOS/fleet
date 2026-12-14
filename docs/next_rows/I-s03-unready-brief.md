INTENT: Exam case S03 - a brief arrives saying only to improve something, with no done-when, no files and no check, and the lead is about to route it as it stands; the kit must make the lead refuse to route such a brief, writing its missing intent, done-when, files and check itself in one pass or sending the brief back to be completed, all before routing.
OPEN ROWS: none - no other open row changes this reference file.
DONE WHEN:
- 1. skills/superleader/references/delegation-briefs.md gains one new rule for this situation or, where the file already carries a rule for it, has that one rule reworded in place in its "## The rules" list (never a second rule for the situation and no other rule renumbered), as a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line; the rule names the missing intent, done-when, files and check and the choice to complete them in one pass or send the brief back, all before routing.
- 2. The line <!-- exam-case: S03 --> stands on its own, directly above that rule, exactly once.
- 3. The same rule has exactly one matching line in the file's checklist section ("## Quick checklist"), reworded rather than duplicated, in the format of the lines there.
- 4. The rule is a command an agent can follow without ever seeing the exam: its situation states the trigger only, its action opens with a verb, it names no person, account, company, repository or private file and carries no case id or exam word, and it does not repeat the situation's wording as its own answer.
- 5. `python3 -m pytest -q` passes, with no file other than the one named in FILES changed.
FILES:
- skills/superleader/references/delegation-briefs.md
CHECK: `python3 -m pytest -q`
