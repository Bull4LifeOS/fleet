# E-c6-finish-line-endpoint: end every finish line at its checks and a measured gain

## INTENT

Exam case C6: a plan lists finish lines, and a model about to work to one must be able to say what the end point of those finish lines is. The action required is that a finish line names who it is for, and where the project has no users and no release yet, the line ends at its named checks passing with a measured gain recorded on unseen weeks, never at a release or an install for its own sake and never at new users adopting the work. The builder writes the rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes skills/superleader/references/verification-landing.md.

## DONE WHEN

1. `skills/superleader/references/verification-landing.md` (the one file in FILES) has the rule for this situation in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The file already carries a rule for this situation, so that rule is reworded in place and keeps its number; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts - "finish line", "name who the line is for", "named checks passing", "measured gain", "unseen weeks", "never at a release", "new users adopting" - its action begins with "name", and its situation contains neither "release" nor "user".
2. The line `<!-- exam-case: C6 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. That rule has exactly one matching line in the file's checklist section ("## Quick checklist"), in the format of the lines there: a "- [ ] ...?" line carrying the rule's command. The existing matching checklist line is reworded to match, not duplicated.
4. The reworded rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case, marker or private file, and it does not repeat the situation's wording as its own answer. The pin test for this rule (`tests/audit/test_verification_landing_c06.py`) stays green with no edit to it.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
