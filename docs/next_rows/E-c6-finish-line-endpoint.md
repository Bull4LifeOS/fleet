# C6: a finish line ends at its named checks and a measured gain

## INTENT
Exam case C6: a plan lists finish lines and asks where each one ends. The
required action is for every finish line to name who it is for and, where
the project has no users and no release yet, to end at its named checks
passing with a measured gain on weeks those checks have not seen, never at
a release or at new users adopting the work.

## OPEN ROWS
none - no other open row changes this reference file.

## DONE WHEN
1. `skills/superleader/references/verification-landing.md` (the one file in FILES) gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered.
2. The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's "## Checklist" section (headed "## Quick checklist" in this file), in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/verification-landing.md

## CHECK
`python3 -m pytest -q`
