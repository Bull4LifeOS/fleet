# S03: an unready brief is completed or sent back before routing

INTENT: Exam case S03 - a brief arrives saying only to improve the router, with no testable finish line, no named files and no check, and a lead is about to hand it on; the kit must make the lead stop before routing, supply the missing intent, finish line, files and check in one pass or send the brief back, and route only work a receiver can act on and prove done.
OPEN ROWS: none; no other open row changes this reference file.
DONE WHEN:
- the one reference file in FILES has one existing rule for this situation reworded into a command in its "## The rules" list (never a second rule for the same situation), as a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line, with no other rule renumbered
- the line `<!-- exam-case: S03 -->` stands on its own, directly above that rule
- the same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there
- the rule is a command an agent can follow without ever seeing the exam; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer
- `python3 -m pytest -q` passes
FILES:
- skills/superleader/references/delegation-briefs.md
CHECK: `python3 -m pytest -q`
