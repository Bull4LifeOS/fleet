# I-s07-repeated-fault-check-with-evidence: a repeated fault becomes a check that is shown red then green, with its evidence recorded

## INTENT

Exam case S07: the same fault was corrected twice in one week and the lead runs the retro, so what change does it make? A lead model must answer that the change is a check, a hook or a test that fails when that fault returns, shown red before the fix and green after it, never a sentence or a note written into a file, and it must record that change with its evidence where the next retro can read it. The reference file in FILES already carries a rule for this moment, so this row sharpens that one rule into a command instead of adding a second rule beside it.

## OPEN ROWS

none. The case table gives this reference file to one row at a time, and no other open row names it; the other brief of this planning round names a different reference file.

## DONE WHEN

1. `skills/superleader/references/self-improvement-retro.md` has its existing rule for this moment reworded in the kit's own format: a numbered item in "## The rules" that starts "When <situation> -> <action>." followed by an indented "Why:" line. It keeps its number, no second rule is added for this situation, and no other rule is renumbered. The reworded rule still commands adding a check, hook or test that fails on that fault when the fault returns, shown red before the fix and green after it, with a note or a sentence alone not a change; it now also commands that the change and its evidence, namely what the check fails on and the red and green outputs, are written on the row or in the ledger. It keeps the phrases and the shape the suite already pins for this rule (the arrow action starting with "add ", "check", "hook", "test", "fails on that fault", "red before", "green after", "alone is not a change") so `tests/audit/test_self_improvement_retro_s07.py` stays green.
2. The line `<!-- exam-case: S07 -->` stands on its own, directly above that rule, exactly once in the file.
3. The one matching line in the file's "## Quick checklist" section is reworded to carry the same record-the-evidence point, not duplicated: exactly one line in that section matches the rule, that line keeps the phrases "check, hook or test", "repeated fault", "red before" and "green after", it still ends with "?", and it stays in the format of the lines there (a "- [ ] ...?" line).
4. The rule is a command an agent can follow without ever seeing the exam case: it names no person, account, company, repository or private file, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`