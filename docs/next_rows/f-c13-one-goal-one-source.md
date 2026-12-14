## INTENT

Exam case C13: a goal lives on the board with its title and its rule lines, and a page tool shows the same goal under a shorter title written inside the tool's own code; every fact a reader sees must have one home source and each displaying tool must read it there instead of carrying a copy. The action: reword the existing rule for this situation in skills/superleader/references/memory-playbook.md into a single command "When <situation> -> <action>." with an indented "Why:" line, keep its number with rules 1-14 sequential and no second rule for this case, place the exam-case marker on its own line directly above the rule, and add one matching "- [ ] ...?" line to the "## Quick checklist" section - so any agent follows one source without ever seeing the exam.

## OPEN ROWS

none: no other open row changes skills/superleader/references/memory-playbook.md, and this row's FILES name only that file.

## DONE WHEN

- skills/superleader/references/memory-playbook.md carries one rule for this situation in its "## The rules" list: a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line; the existing rule is reworded in place, keeps its number, rules stay 1-14 sequential with no renumbering, and no second rule for this case is added. Check: `python3 -m pytest -q tests/audit/test_memory_playbook_c13.py` passes.
- The line `<!-- exam-case: C13 -->` stands on its own line directly above that rule and occurs exactly once in the file. Check: `grep -c "^<!-- exam-case: C13 -->$" skills/superleader/references/memory-playbook.md` returns 1.
- The "## Quick checklist" section has exactly one "- [ ] ...?" line matching this rule (shows a fact, one home source, never carry a copy in the displaying tool), reworded in place and not duplicated. Check: `python3 -m pytest -q tests/audit/test_memory_playbook_c13.py` passes.
- The rule is a command an agent can follow without ever seeing the exam: its situation is the trigger only (carrying none of "copy", "source", "home", "displaying" or "drift"), its action opens with a verb commanding the single-origin read, it names no person, account, company, repository, private file or exam id, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes with no file other than skills/superleader/references/memory-playbook.md changed.

## FILES

skills/superleader/references/memory-playbook.md

## CHECK

python3 -m pytest -q
