# I-s07-repeated-fault-check: a repeated fault becomes a check, not a note

## INTENT

Exam case S07: the same fault was corrected twice this week and the lead runs the retro. The kit must make the change a check, a hook or a test that fails when the fault returns (red before the fix, green after it), and never only a sentence or a note in a file.

## OPEN ROWS

None. No other open row changes this reference file.

## DONE WHEN

1. The one reference file in FILES gains one new rule, or has one existing rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered; the file holds exactly one rule and one marker for this case, never a second rule for the same situation.
2. The line `<!-- exam-case: S07 -->` stands on its own, directly above that rule.
3. The same rule has a matching line in the file's "## Checklist" section (headed "## Quick checklist" in this file), in the format of the lines there.4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`
