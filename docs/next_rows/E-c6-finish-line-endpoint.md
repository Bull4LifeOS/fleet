# E-c6: a finish line ends at passing checks and a measured gain

## INTENT

Exam case C6: a plan lists finish lines, and the question is what those finish lines end at. A model writing or checking such a plan must make each finish line say who it is for, and while the project has no users and no release yet must end that line at its named checks passing together with a gain measured on data the checks never saw, never at a release, an installation by new users, or adoption by new users. The reference file already carries one rule for this situation, so this row rewords that rule in place into one command and adds no second rule for it; the builder writes the rule's final wording, and this row does not give it.

## OPEN ROWS

none - no other open row changes the one reference file named in FILES, and the companion brief under these letters changes a different reference file, so the two FILES lists stay disjoint.

## DONE WHEN

- The one reference file in FILES gains one new rule for this situation, or has its existing rule for this situation reworded in place when it already carries one, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. When reworded, that rule keeps its number and its place, no second rule for this situation is added, and no other rule is renumbered, so the list stays sequential.
- The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has a matching line in the file's "## Checklist" section (its "## Quick checklist" section), in the format of the lines there: one "- [ ]" line that mirrors the rule and ends with "?". When reworded, the existing matching line is updated in place rather than duplicated, so exactly one such line matches the rule.
- The rule is a command an agent can follow without ever seeing the exam. Its situation states only the trigger and carries none of "release" or "user"; its action opens with a verb and carries the end point as its command, not as a restatement of the situation. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- The reword keeps the guarantees the existing pin test asserts - "finish line", "name who the line is for", "where the project has no users or release yet", "named checks passing", "measured gain", "unseen weeks", "never at a release", "an install", "new users adopting", and an action that opens with "name" - so `python3 -m pytest -q tests/audit/test_verification_landing_c06.py` passes with no edit to that test.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
