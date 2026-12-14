## INTENT

Exam case C13: the goal lives on the board with its title and its rule lines, and a page tool shows the same goal under a
shorter title written in the tool's own code; a fact a reader sees must have one home source, and every tool that shows it
must read it there instead of carrying a copy. The action: make the one reference file carry a rule for this situation in
its "## The rules" list, in the kit's own numbered "When <situation> -> <action>." format with an indented "Why:" line,
reworded in place when a rule for the situation already exists so no second rule is added, with the exam-case marker alone
on its own line directly above that rule and one matching "- [ ] ...?" line in the "## Quick checklist" section - so a page
tool shows the owner one goal read from its one home source, never a copy written in the tool's code, without ever seeing
the exam.

## OPEN ROWS

none: no other open row changes skills/superleader/references/memory-playbook.md, and this row's FILES name only that file.

## DONE WHEN

- skills/superleader/references/memory-playbook.md carries one rule for this situation in its "## The rules" list: a
  numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line. When the file already
  carries a rule for the situation it is reworded in place and keeps its number; otherwise a new rule takes the next
  number. No other rule is renumbered and no second rule for this case is added. Check:
  `python3 -m pytest -q tests/audit/test_memory_playbook_c13.py` passes.
- The line `<!-- exam-case: C13 -->` stands on its own line, directly above that rule, and occurs exactly once in the file.
  Check: `grep -c "^<!-- exam-case: C13 -->$" skills/superleader/references/memory-playbook.md` returns 1.
- The "## Quick checklist" section has exactly one "- [ ] ...?" line matching that rule - a tool that shows a fact reads it
  from its one home source each time it is shown and never carries a copy in the displaying tool - reworded in place and
  not duplicated. Check: `python3 -m pytest -q tests/audit/test_memory_playbook_c13.py` passes.
- The rule is a command an agent can follow without ever seeing the exam: its situation is the trigger only (carrying none
  of "copy", "source", "home", "displaying" or "drift"), its action opens with a verb, it names no person, account,
  company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes with no file other than the one in FILES changed.

## FILES

skills/superleader/references/memory-playbook.md

## CHECK

python3 -m pytest -q