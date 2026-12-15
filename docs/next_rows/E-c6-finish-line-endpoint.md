# E C6 finish-line endpoint

INTENT: Close exam case C6: a plan lists finish lines, and the question is what those finish lines end at when the project they serve has no users and no release yet. The action a model must take is to name who each finish line is for and to settle it on evidence the project can produce now - its named checks passing with a measured gain - never on a later release, an install or new users adopting the work.

OPEN ROWS: none - no other open row changes this reference file. The file already carries a rule for this situation, so this row rewords that existing rule in place and adds no second rule.

DONE WHEN:
- The one reference file in FILES carries exactly one rule for this situation in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Search the file for the exam marker first: when the marker is present, reword that rule in place; when it is absent, add the rule as the next number. Add no second rule and renumber no other rule.
- The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule, and appears exactly once in the reference file.
- The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there and ending in "?"; reword the existing line in place rather than adding a second one.
- The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and its situation states only the trigger instead of repeating the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/verification-landing.md

CHECK: `python3 -m pytest -q`
