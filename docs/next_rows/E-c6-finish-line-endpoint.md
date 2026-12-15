# E-c6 finish-line endpoint (case C6)

## INTENT
Case C6: a plan lists finish lines for a project that has no users and no
release yet, and a model must say who each finish line is for and end it at
its named checks passing together with a measured gain on unseen weeks,
never at a release, an install, or adoption by new users, so the work stops
at evidence that can be checked in the present state rather than at a wish.

## OPEN ROWS
none - no other open row changes skills/superleader/references/verification-landing.md.

## DONE WHEN
1. `skills/superleader/references/verification-landing.md` has the existing rule for this situation (rule 14 in its "## The rules" list) reworded in place, so the reference gains one rule reworded rather than a second rule: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line, keeping rule 14's number; no other rule is renumbered, added, or removed.
2. The line <!-- exam-case: C6 --> stands on its own, directly above that rule.
3. The same rule has a matching line in the file's "## Checklist" section (`## Quick checklist`), in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer; its action after "->" starts with a verb.
5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/verification-landing.md

## CHECK
`python3 -m pytest -q`
