INTENT: Close exam case C6: a plan lists finish lines and a model is asked where those lines end. For a project with no users and no release yet, the builder must put into the reference a command that names who each finish line serves and stops that line at the project's named checks passing plus a measured gain, never at a release, an install, or new users adopting the work.

OPEN ROWS: none - no other open row changes this reference file, and no other brief in this round names it.

DONE WHEN:
- the one reference file in FILES gains one new rule, or has one existing rule for this situation reworded in place, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered, and no second rule for this situation is added.
- the line <!-- exam-case: C6 --> stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- the same rule has a matching line in the file's checklist section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES:
- skills/superleader/references/verification-landing.md

CHECK: `python3 -m pytest -q`