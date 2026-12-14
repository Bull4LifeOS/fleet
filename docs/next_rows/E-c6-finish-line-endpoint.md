# E-c6: a finish line ends at passing checks and a measured gain

## INTENT

Exam case C6: a plan lists finish lines and the question is where those finish lines end. The action a model must take: make every finish line name who it is for and, while the project has no users and no release yet, end it at its own checks passing plus a measured gain, never at a release, an install, or adoption by new users. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule for it. The builder writes the rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes the one reference file named in FILES.

## DONE WHEN

- `skills/superleader/references/verification-landing.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 14 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 14.
- The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's quick-checklist section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
- The rule is a command an agent can follow without ever seeing the exam. Its situation states only the trigger and carries none of "release" or "user"; its action opens with a verb and carries the end point as its command, not as a restatement of the situation. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- The reword keeps the guarantees the existing pin test asserts - "finish line", "name who the line is for", "where the project has no users or release yet", "named checks passing", "measured gain", "unseen weeks", "never at a release", "an install", "new users adopting", and an action that opens with "name" - so `python3 -m pytest -q tests/audit/test_verification_landing_c06.py` passes with no edit to that test.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
