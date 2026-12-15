# E C6 finish-line endpoint

INTENT: Close exam case C6: a plan lists finish lines, and the question is what those finish lines end at when the project they serve has no users and no release yet. The action a model must take is to name who each finish line is for and to end it at evidence available now - its named checks passing with a measured gain - rather than at a later release, an install or new users adopting the work.

OPEN ROWS: none - no other open row changes this reference file. The file already carries a rule for this situation, so this row rewords that existing rule in place and adds no second rule.

DONE WHEN:
- The existing C6 rule in skills/superleader/references/verification-landing.md is reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. No second rule is added and no other rule is renumbered.
- The line <!-- exam-case: C6 --> stands on its own, directly above that rule.
- The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there, reworded in place rather than duplicated.
- The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/verification-landing.md

CHECK: `python3 -m pytest -q`
