# I: unready brief completed or sent back before routing

## INTENT

Exam case S03: a lead is about to route a brief that asks for an improvement but carries no intent, no testable finish line, no files it may touch and no deciding check. The kit must make the lead complete the missing parts itself in one pass or send the brief back to be completed, and never route the brief as it stands.

## OPEN ROWS

None. No other open row changes this reference file.

## DONE WHEN

1. The one reference file in FILES gains one new rule, or has one existing rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered; the file holds exactly one rule and one marker for this case, never a second rule for the same situation.
2. The line `<!-- exam-case: S03 -->` stands on its own, directly above that rule.
3. The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
