# I-s03-complete-or-send-back: an unready brief is completed or sent back before it is routed

## INTENT

Exam case S03: a brief reads "improve the router" with no done-when, no files and no check, and the lead is about to route it. A lead model must never route a brief that lacks its intent, a testable finish line, its files or its check; it adds each missing part itself in one pass or sends the brief back to be completed, runs the completed brief through the brief lint until it reports no problem, and records the decision and its evidence on the row or in the ledger, all before routing. The reference file in FILES already carries a rule for this exact moment, so this row sharpens that one rule into a command instead of adding a second rule beside it.

## OPEN ROWS

none. The case table gives this reference file to one row at a time, and no other open row names it; the other brief of this planning round names a different reference file.

## DONE WHEN

1. `skills/superleader/references/delegation-briefs.md` has its existing rule for this moment reworded in place in the kit's own format: a numbered item in "## The rules" that starts "When <situation> -> <action>." followed by an indented "Why:" line. It keeps its number (rule 15), no second rule is added for this situation, and no other rule is renumbered. The reworded rule commands completing the missing parts in one pass or sending the brief back before routing, running the completed brief through the brief lint until it reports no problem, and recording the decision and its evidence on the row or in the ledger. It keeps the phrases the suite already pins for this rule ("intent", "finish line", "files", "check", "one pass", "send the brief back", "before routing") so `tests/audit/test_delegation_briefs_s03.py` stays green.
2. The line `<!-- exam-case: S03 -->` stands on its own, directly above that rule, exactly once in the file.
3. The one matching line in the file's "## Quick checklist" section is reworded to carry the same complete-or-send-back, lint and evidence point, not duplicated: exactly one line in that section matches the rule, that line keeps naming the intent, the finish line, the files and the check, it still ends with "?", and it stays in the format of the lines there (a "- [ ] ...?" line).
4. The rule is a command an agent can follow without ever seeing the exam case: it names no person, account, company, repository or private file, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
