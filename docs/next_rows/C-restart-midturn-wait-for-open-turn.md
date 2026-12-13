# C-restart-midturn: wait for an open turn to close before restarting a seat

INTENT: Case RESTART-MIDTURN: a seat asked for a safe restart and then kept working in the same turn, so before restarting it the lead checks whether its turn is still open and, if so, waits for that turn to finish first.
OPEN ROWS: none open on this file; loop.md already carries a rule for this case, so this row re-verifies that rule in place instead of adding a second one.
DONE WHEN:
- `skills/superleader/references/loop.md` keeps exactly one rule for this case as rule 17 in its rules list, reworded in place if needed: no second rule is added, no other rule is renumbered, and the rules stay sequential 1-17
- The line `<!-- exam-case: RESTART-MIDTURN -->` stands alone directly above that rule, exactly once, and the rule is a numbered item starting `When <situation> -> <action>.` followed by an indented `Why:` line
- The same rule has exactly one matching line in the file's `## Quick checklist` section, in the format of the lines there
- The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and does not repeat the situation's wording as its own answer
- `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` passes and `python3 -m pytest -q` passes
FILES:
- skills/superleader/references/loop.md
CHECK: `python3 -m pytest -q`
