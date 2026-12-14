# I-s07-repeated-fault-check: a repeated fault gets a check, not a note

## INTENT

Exam case S07: the same fault was corrected twice this week and the lead runs the
retro to decide its response, while the weak response is writing another note or
sentence into a file. The kit must make the retro's change a check, hook or test
that fails when the fault returns, shown red before the fix and green after it, so
that a sentence written into a file alone never counts as the change. The
reference file already carries one rule for this situation, so this row rewords
that rule into a command in place; it does not add a second rule for the same
situation. The builder writes the rule's final wording.

## OPEN ROWS

none - no other open row changes the one reference file named in FILES.

## DONE WHEN

1. The one file in FILES, `skills/superleader/references/self-improvement-retro.md`,
   has its existing rule for this situation reworded in place inside "## The rules":
   a numbered item that starts "When <situation> -> <action>." followed by an
   indented "Why:" line. That rule keeps number 3 and its place; no second rule is
   added for this situation and no other rule is renumbered, so the list stays
   sequential from 1 to 12. The reworded rule keeps the guarantees already pinned
   for it: it commands a check, hook or test that fails on that fault and fails
   when the fault returns, shown red before the fix and green after it, with each
   guarantee stated once, and it names a sentence written into a file alone as not
   a change.
2. The line `<!-- exam-case: S07 -->` stands on its own line, directly above that
   rule and nowhere else in the file, exactly once. The owner's pull step finds the
   rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's checklist section
   (its "## Quick checklist" heading), in the format of the lines there: one
   "- [ ]" line that mirrors the reworded rule and ends with "?". The existing
   matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: its
   situation states only the trigger and carries none of the answer's words; its
   action opens with a verb that lands the check, hook or test and states that it
   fails when the fault returns, shown red before the fix and green after it. Beyond
   its own number it carries no digit, no case id and no exam word; it names no
   person, account, company, repository or private file; and it does not repeat the
   situation's wording as its own answer.
5. `python3 -m pytest -q tests/audit/test_self_improvement_retro_s07.py` passes
   with no edit to that test, and `python3 -m pytest -q` passes with no file other
   than the one in FILES changed.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`
