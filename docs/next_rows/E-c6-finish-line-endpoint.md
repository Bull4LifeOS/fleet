## INTENT

Case C6: a plan lists finish lines, and the lead must make every finish line name who it is for and who it serves, ending where no users or release exist yet at its named checks passing with a measured gain on unseen weeks, never at a release or new users adopting the work.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

- `skills/superleader/references/verification-landing.md` gains one new rule, or has one rule reworded, in its `## The rules` list, in the kit's own format: a numbered item that starts `When <situation> -> <action>.` followed by an indented `Why:` line. A new rule takes the next number; no other rule is renumbered.
- the line `<!-- exam-case: C6 -->` stands on its own, directly above that rule.
- the same rule has a matching line in the file's `## Quick checklist` section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

- `python3 -m pytest -q`
