INTENT: Exam case S03 - a lead is about to route a vague task brief that names a goal but lacks a testable finish line, the files it may touch, and the check that decides it; the kit must make the lead complete those missing parts itself in one pass, or send the brief back, before any routing happens.
OPEN ROWS: none - no other brief in this batch changes skills/superleader/references/delegation-briefs.md, and no other open row names that file.
DONE WHEN:
- skills/superleader/references/delegation-briefs.md gains one new rule 15 in its "## The rules" list, with no existing rule renumbered and no second rule added for this situation; it is a new rule rather than a rewording because no existing rule commands the action at the moment before routing. Rule 15 is a numbered item that starts "When <situation> -> <action>." and is followed by an indented "Why:" line.
- The line <!-- exam-case: S03 --> stands on its own, directly above rule 15.
- The same rule has a matching line in the file's "## Checklist" section - in this file headed "## Quick checklist" - in the format of the lines there, namely a "- [ ] ...?" line.
- The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer. The builder writes the situation and the action in the kit's own terms, covering the missing intent, finish line, files and check and the choice to complete them in one pass or send the brief back before routing.
- `python3 -m pytest -q` passes.
FILES: skills/superleader/references/delegation-briefs.md
CHECK: `python3 -m pytest -q`
