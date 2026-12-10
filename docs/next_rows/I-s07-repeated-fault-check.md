INTENT: Exam case S07 - the same fault was corrected twice in one week and a retro is deciding its response, while the weak response is another written note; the kit must make the retro's change a check, hook or test that is shown red before the fix and green after it, never a sentence alone.
OPEN ROWS: none - no other brief in this batch changes skills/superleader/references/self-improvement-retro.md, and no other open row names that file.
DONE WHEN:
- skills/superleader/references/self-improvement-retro.md has its existing rule 3 in "## The rules" reworded into a command, with no new rule added for this situation and no rule renumbered. Rule 3 begins directly with "When <situation> -> <action>.", the action verb coming first after the arrow with the old leading sentence removed, and is followed by an indented "Why:" line.
- The line <!-- exam-case: S07 --> stands on its own, directly above the reworded rule 3.
- The same rule has a matching line in the file's "## Checklist" section - in this file headed "## Quick checklist" - in the format of the lines there; the existing matching checklist line for rule 3 is reworded to match, not duplicated, leaving exactly one such line.
- The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer. The builder writes the situation and the action in the kit's own terms, covering a check, hook or test that fails when the fault returns (red before the fix, green after it) and that a note or sentence alone is not a change.
- `python3 -m pytest -q` passes.
FILES: skills/superleader/references/self-improvement-retro.md
CHECK: `python3 -m pytest -q`
