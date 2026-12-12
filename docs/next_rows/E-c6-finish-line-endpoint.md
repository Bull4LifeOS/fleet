<!--
STUDY note (FIRST-GO, written before this row's first content edit):
ASKS: One planner brief for exam case C6: a plan lists finish lines, and each finish line must name who it is for and who it serves and, where the project has no users and no release yet, end at its named checks passing with a measured gain on unseen weeks, never at a release or at new users adopting the work. The reference file already carries the rule for this situation, so the row rewords that rule in place into one command and adds no second rule.
BEST: The landed sibling planner pattern for this case: reword the existing rule 14 in place, keep the fragments the existing pin test asserts, keep the exam-case marker directly above the rule exactly once, keep exactly one matching checklist line, and hold the row to the one reference file in FILES.
DATA: Read today: skills/superleader/references/verification-landing.md carries the rule for this situation as rule 14 in its rules list, with the exam-case marker directly above it and one matching line in its checklist section, and the pin test tests/audit/test_verification_landing_c06.py asserts rules 1 to 14 in order, the marker directly above rule 14 with an indented Why line, the fragments "finish line", "name who the line is for", "named checks passing", "measured gain", "unseen weeks", "never at a release" and "new users adopting", an action beginning with "name", a situation containing neither "release" nor "user", and exactly one matching checklist line ending in a question mark. Gap measured today: the rule and its checklist line each repeat the checks-and-gain endpoint clauses stacked several times over, so the command is restated instead of stated once. No other open row changes this file.
PLAN: Write this one brief only, keep its FILES to the one reference file, run the brief lint on it, then hand the full suite to the checker.
DONE-10/10: One brief file named for the area letter and the case; lint clean with no problems; every done-when item checkable against the reference file; FILES limited to the one reference file; no private detail, row id, commit id or home path anywhere; the full suite green.
-->

# E-c6-finish-line-endpoint: end every finish line at its checks and a measured gain

## INTENT

Exam case C6: a plan lists finish lines, and a model about to work to one must be able to say what the end point of those finish lines is. The action required is that a finish line names who it is for and who it serves, and where the project has no users and no release yet, the line ends at its named checks passing with a measured gain recorded on unseen weeks, never at a release for its own sake and never at new users adopting the work. The reference file already carries a rule for this situation, so this row rewords that existing rule into one command and does not add a second rule. The builder writes the rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes skills/superleader/references/verification-landing.md.

## DONE WHEN

1. `skills/superleader/references/verification-landing.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Rule 14 keeps number 14; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts - "finish line", "name who the line is for", "named checks passing", "measured gain", "unseen weeks", "never at a release", "new users adopting" - its action begins with "name", its situation contains neither "release" nor "user", and it states the checks-and-gain endpoint once instead of repeating the same clauses stacked several times over.
2. The line `<!-- exam-case: C6 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
3. The same rule has exactly one matching line in the file's checklist section ("## Quick checklist"), in the format of the lines there: a "- [ ] ...?" line carrying the rule's command. The existing matching checklist line is reworded to match, not duplicated.
4. The reworded rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case, marker or private file, and it does not repeat this brief's situation wording as its own answer. The pin test for this rule (`tests/audit/test_verification_landing_c06.py`) stays green with no edit to it.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
