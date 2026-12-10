## INTENT
Close exam case C6: a plan lists finish lines for a project that has no users and no release yet, and each of those lines must name an endpoint that a checker can verify in the present state of the project. The action required is to make every finish line name who it is for and, where no users or release exist yet, end it at the checks passing with a measured gain recorded, never at a release or at adoption by new users. Today no kit text states that endpoint, so a plan can still end at shipping instead of at passing and measured gain.

## OPEN ROWS
none - no other open row changes skills/superleader/references/verification-landing.md; the companion brief under these letters changes a different reference file, so the two FILES lists stay disjoint.

## DONE WHEN
1. `skills/superleader/references/verification-landing.md` gains one new rule in its `## The rules` list, in the kit's own format: a numbered item taking the next number after the list's last rule, with no other rule renumbered, that starts "When <situation> -> <action>." followed by an indented "Why:" line.
2. The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule; a later pull step finds the rule by it and removes the line before the rule text travels on.
3. The same rule has a matching line in the file's `## Quick checklist` section, in the format of the lines there, restating the same duty as a yes-or-no question.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/verification-landing.md

## CHECK
`python3 -m pytest -q`
