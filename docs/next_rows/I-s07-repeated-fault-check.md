# S07: a repeated fault gets a check, not a note

INTENT: Exam case S07 - the same fault was corrected twice in one week and a retro is deciding its response, while the weak response is another written note; the kit must make the retro's change a check, hook or test that is shown red before the fix and green after it, never a sentence alone.
OPEN ROWS: none; no other open row changes this reference file.
DONE WHEN:
- the one reference file in FILES has one existing rule for this situation reworded into a command in its "## The rules" list (never a second rule for the same situation), as a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line, with no other rule renumbered
- the line `<!-- exam-case: S07 -->` stands on its own, directly above that rule
- the same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there
- the rule is a command an agent can follow without ever seeing the exam; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer
- `python3 -m pytest -q` passes
FILES:
- skills/superleader/references/self-improvement-retro.md
CHECK: `python3 -m pytest -q`
