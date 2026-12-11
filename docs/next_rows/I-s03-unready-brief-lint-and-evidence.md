# I-s03-unready-brief-lint-and-evidence: the unready brief is completed, linted, recorded and never routed as it stands

## INTENT

Exam case S03: a brief reads "improve the router" with no done-when, no files and no check, and the lead is about to route it. A lead model must never route a brief that lacks its intent, its done-when or its files and check; it writes those missing parts itself, in one pass, or sends the brief back, and it records that decision with its evidence so the routing is checkable afterwards. The reference file in FILES already carries a rule for this exact moment, so this row sharpens that one rule into a command instead of adding a second rule beside it.

## OPEN ROWS

none. The case table gives this reference file to one row at a time, and no other open row names it; the other brief of this planning round names a different reference file.

## DONE WHEN

1. `skills/superleader/references/delegation-briefs.md` has its existing rule for this moment reworded in the kit's own format: a numbered item in "## The rules" that starts "When <situation> -> <action>." followed by an indented "Why:" line. It keeps its number, no second rule is added for this situation, and no other rule is renumbered. The reworded rule still commands the one-pass completion of the missing parts or the send-back, before routing, and it now also commands that the completed brief is run through the kit's brief lint with no problem before it is routed and that the decision and its evidence are written on the row or in the ledger. It keeps the phrases the suite already pins for this rule ("intent", "finish line", "files", "check", "one pass", "send the brief back", "before routing") so `tests/audit/test_delegation_briefs_s03.py` stays green.
2. The line `<!-- exam-case: S03 -->` stands on its own, directly above that rule, exactly once in the file.
3. The one matching line in the file's "## Quick checklist" section is reworded to carry the same lint-and-evidence point, not duplicated: exactly one line in that section matches the rule, that line keeps naming the intent, the finish line, the files and the check, it still ends with "?", and it stays in the format of the lines there (a "- [ ] ...?" line).
4. The rule is a command an agent can follow without ever seeing the exam case: it names no person, account, company, repository or private file, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`