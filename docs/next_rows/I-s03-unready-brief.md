# I-s03: an unready brief is completed or sent back before it is routed

## INTENT
Exam case S03: a brief reads "improve the router" with no done-when, no files and no check, and a lead is about to route it; the kit must make the lead never route a brief that lacks its intent, its done-when or its files and check, instead writing the missing parts first in one pass or sending the brief back. The reference file already carries one rule for this situation, so this row rewords that one existing rule into a command and adds no second rule for the same situation. The builder writes the rule's final wording; this row does not.

## OPEN ROWS
none - no other open row changes the one reference file named in FILES.

## DONE WHEN
- The one file in FILES, `skills/superleader/references/delegation-briefs.md`, has its existing rule for this situation reworded in place inside "## The rules": a numbered item that starts "When <situation> -> <action>." and is followed by an indented "Why:" line. That rule keeps number 15 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 15. The reworded rule keeps every guarantee the existing pin test asserts: the intent, the done-when, the testable finish line, the files and the check; completing the missing parts in one pass or sending the brief back; running the brief lint until it reports no problem; and recording the decision with its evidence, all of it before routing. `python3 -m pytest -q tests/audit/test_delegation_briefs_s03.py` passes with no edit to that test.
- The line `<!-- exam-case: S03 -->` stands on its own, directly above that rule and nowhere else in the file, so the owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's checklist section (its "## Quick checklist" heading), in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
- The rule is a command an agent can follow without ever seeing the exam: its situation states only the trigger and carries none of the answer's words; its action opens with a verb, states the refusal to route, then the one-pass completion or the send-back. Beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/delegation-briefs.md

## CHECK
`python3 -m pytest -q`
