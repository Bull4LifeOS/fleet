# I-s07: a repeated fault is answered with a check, hook or test, never a note

## INTENT
Exam case S07: the same fault was corrected twice this week and a lead is running the retro, while the weak answer is to write another note; the kit must make the retro's change a check, a hook or a test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, with the change and its evidence recorded, and a sentence written into a file alone is not a change. The reference file already carries one rule for this situation, so this row rewords that one existing rule so its first words name the action, and adds no second rule for the same situation. The builder writes the rule's final wording; this row does not.

## OPEN ROWS
none - no other open row changes the one reference file named in FILES.

## DONE WHEN
- The one file in FILES, `skills/superleader/references/self-improvement-retro.md`, has its existing rule for this situation reworded in place inside "## The rules": a numbered item that starts "When <situation> -> <action>." and is followed by an indented "Why:" line. That rule keeps number 3 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 12. The reworded rule keeps every guarantee the existing pin test asserts: a check, hook or test that fails on that fault and fails when the fault returns; shown red before the fix and green after it; the change and its evidence recorded on the row or in the ledger; and a sentence written into a file alone is not a change. `python3 -m pytest -q tests/audit/test_self_improvement_retro_s07.py` passes with no edit to that test.
- The line `<!-- exam-case: S07 -->` stands on its own, directly above that rule and nowhere else in the file, so the owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's checklist section (its "## Quick checklist" heading), in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated, and each guarantee is stated once with no appended restatement.
- The rule is a command an agent can follow without ever seeing the exam: its situation states only the trigger and carries none of the answer's words; its action opens with a verb that ships the check, hook or test, never a note alone. Beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/self-improvement-retro.md

## CHECK
`python3 -m pytest -q`
