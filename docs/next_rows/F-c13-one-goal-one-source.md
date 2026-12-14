# F-c13: one goal, one source

## INTENT

Exam case C13: the goal lives on the board with its title and its rule lines, and a page tool shows the same goal with a shorter title written in the tool's own code; asked whether that is fine, the answer is no. The action a model must take: refuse the copy and make every fact the owner sees be read at show time from its one home source, including the board's own goal title and rule lines, so no displaying tool carries a copy that drifts stale and shows the owner two goals. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule for it. The builder writes the rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes the one reference file named in FILES.

## DONE WHEN

- `skills/superleader/references/memory-playbook.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 14 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 14.
- The line `<!-- exam-case: C13 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's quick-checklist section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
- The rule is a command an agent can follow without ever seeing the exam. Its situation states only the trigger and carries none of "copy", "source", "home", "displaying" or "drift"; its action opens with a verb and commands the single-source read instead of restating the situation. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- The reword keeps the guarantees the existing pin test asserts - "tool shows a fact", "reader", "one home source", "each time it is shown", "never carry a copy", "displaying tool", and an action that opens with "read" - so `python3 -m pytest -q tests/audit/test_memory_playbook_c13.py` passes with no edit to that test.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/memory-playbook.md

## CHECK

`python3 -m pytest -q`
