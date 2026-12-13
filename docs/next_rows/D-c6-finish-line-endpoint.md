## INTENT

The exam case C6: a plan lists finish lines and the lead must state their end point, so that where the project has no users or release yet every finish line ends at its named checks passing with a measured gain, never at a release, an install or adoption by new users. The reference file already carries a rule for this situation, so reword that rule into a direct command rather than adding a second one.

## OPEN ROWS

none.

## DONE WHEN

1. `skills/superleader/references/verification-landing.md` gains one new rule, or has its existing rule for this situation reworded, in its `## The rules` list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered.
2. The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's `## Quick checklist` section, in the format of the lines there: `- [ ] ...?`.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
