# E-c6-finish-line-endpoint: a finish line ends at checks and a measured gain, not at a release

## INTENT

Exam case C6: a plan lists finish lines, and someone asks what the end point of those finish lines is. The kit must make the answer that a finish line names who it is for, and where the project has no users and no release yet, it ends at its named checks passing with a measured gain recorded on weeks those checks have not seen, never at a release or at new users adopting the work.

## OPEN ROWS

none - no other open row changes skills/superleader/references/verification-landing.md.

## DONE WHEN

1. skills/superleader/references/verification-landing.md (the one file in FILES) gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered. The file holds exactly one rule and one marker for this case, never a second rule for the same situation.
2. The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
