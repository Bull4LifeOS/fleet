# E-c6-finish-line-endpoint: a finish line ends at its named checks and a measured gain

## INTENT

Exam case C6: a plan lists finish lines; what is the end point of those finish lines? A model must answer that a finish line names who it is for, and where the project has no users and no release yet its end point is its named checks passing with a measured gain recorded on unseen weeks, never a release for its own sake or adoption by new users. The reference file in FILES already carries a rule for this moment behind its exam-case marker, so this row rewords that one rule instead of adding a second one beside it: it drops the second-audience phrase, the parenthetical gloss and the trailing justification clause the current wording carries, and puts the no-users-yet condition where the end point is commanded, so the end point is the first thing read after the opening verb.

## OPEN ROWS

none. The case table gives this reference file to one row at a time, and no other open row names it; the other brief of this planning round names a different reference file.

## DONE WHEN

1. `skills/superleader/references/verification-landing.md` has its existing rule 14 reworded in place in "## The rules": a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. It keeps number 14, adds no second rule for this situation, and renumbers no other rule. The reworded rule still commands every finish line to name who the line is for and to end at its named checks passing, with a measured gain recorded on unseen weeks, never at a release for its own sake or at new users adopting the work; it now states the condition in the action itself, where no users or release exist yet, instead of leaving it in a trailing clause, and it no longer carries the phrase "who it serves", the parenthetical gloss, or the trailing justification clause. It keeps the phrases and the shape the suite already pins for this rule ("finish line", "name who the line is for", "named checks passing", "measured gain", "unseen weeks", "never at a release", "new users adopting", the arrow action opening with "name", and no "release" or "user" in the situation before the arrow) so `tests/audit/test_verification_landing_c06.py` stays green with no edit to it.
2. The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule, exactly once in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The one matching line in the file's "## Quick checklist" section is reworded to carry the same condition, not duplicated: exactly one line in that section matches the rule, that line keeps the phrases "finish line", "who it is for", "named checks passing", "measured gain" and "unseen weeks", it still ends with "?", and it stays in the format of the lines there (a "- [ ] ...?" line).
4. The rule is a command an agent can follow without ever seeing the exam case: it names no person, account, company, repository or private file, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
