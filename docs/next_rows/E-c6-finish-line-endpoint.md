# E-c6-finish-line-endpoint: a finish line ends at its named checks and a measured gain

## INTENT

Exam case C6: a plan lists finish lines, and what is the end point of those finish lines? A model must answer by naming who each finish line is for and ending it at its named checks passing with a measured gain recorded on unseen weeks, and, where the project has no users and no release yet, at that checks-and-gain point itself, never at a release for its own sake or at new users adopting the work. The file in FILES already carries a rule for this moment behind its exam-case marker, so this row rewords that existing rule in place and adds no second one; the delta from the wording now on disk is to state the no-users-yet condition inside the commanded action, before the gain clause, in place of the second-audience phrase, the parenthetical gloss and the trailing justification clause the current wording carries, so the end point is read as the command itself rather than as an afterthought.

## OPEN ROWS

none. The case table gives this reference file to one row at a time and no other open row names it; the other brief of this planning round names a different reference file.

## DONE WHEN

- The existing rule 14 in `skills/superleader/references/verification-landing.md` is reworded in place in "## The rules": a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line, keeping number 14, adding no second rule for this situation and renumbering no other rule. The reworded rule still commands every finish line to name who the line is for and to end at its named checks passing, with a measured gain recorded on unseen weeks, where no users and no release exist yet, and never at a release for its own sake or at new users adopting the work; it states the no-users-yet condition in the action before the gain clause, and it no longer carries the second-audience phrase, the parenthetical gloss or the trailing justification clause. It keeps the phrases and shape the suite already pins for this rule ("finish line", "name who the line is for", "named checks passing", "measured gain", "unseen weeks", "never at a release", "new users adopting", the action after the arrow opening with "name", and no "release" or "user" in the situation before the arrow) so the existing pin test for this file stays green with no edit to it.
- The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule, exactly once in the file; the pull step finds the rule by it and removes the line before the text reaches the reader of the rule.
- The one matching line in the file's "## Quick checklist" section is reworded to match, not duplicated: exactly one line there matches the rule, it keeps the phrases "finish line", "who it is for", "named checks passing", "measured gain" and "unseen weeks", it carries the same no-users-yet condition with readable punctuation separating it from the end point, it stays in the format of the lines there (a "- [ ] ...?" line) and it ends with "?".
- The rule is a command an agent can follow without ever seeing the exam case: it names no person, account, company, repository or private file, it carries no case id in the rule line itself, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
