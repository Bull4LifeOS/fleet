<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12):
- ASKS: one brief for exam case C13 under area letters E F: the goal lives on the board with its title and its rule lines, and a page tool shows the same goal with a shorter title written in the tool's own code - is that fine? No. A fact a reader sees, such as a goal, its title and its rules, has one source on the board and every page reads it there; a copy written in a tool's own code goes stale and shows the reader two versions of one goal. The reference file already carries the rule for this situation, so this row rewords that rule in place into one command and adds no second rule for it.
- BEST: the reword arm this case itself names (its rule landed on this file round after round, with tests/audit/test_memory_playbook_c13.py pinning its shape): reword the marked rule in place, keep every fragment the pin asserts, keep exactly one matching checklist line, hold the brief to the one reference file - never a second rule, never a renumber, never a restatement of the situation as the rule's own answer.
- DATA: measured 2026-12-12 in this clone: skills/superleader/references/memory-playbook.md carries the marker line alone directly above rule fourteen of "## The rules", with an indented Why line and one matching line in "## Quick checklist" ending in "?", and rules one to fourteen in order; the pin test asserts the marker placement, the fragments "tool shows a fact", "reader", "one home source", "each time it is shown", "never carry a copy" and "displaying tool", a situation carrying none of "copy", "source", "home", "displaying" or "drift", and an action that opens with "read"; the folder holding this brief held only its README at read time, so no open row shares this file; the full suite measured green before this edit.
- PLAN: this note first; then the one brief below with its five parts, its single reference file unmarked, and no row id, commit id, person, account or company anywhere in it; lint it with repo_root="."; run the suite and the row's CHECK loop; commit this one file.
- DONE-10/10: exactly one new file under docs/next_rows/ whose name starts with an area letter, for this case only; the brief lints clean; its files-part names the one reference file and no other brief of mine names it; no private detail in it; the suite green with its pass count recorded; git shows only this file added.
-->

# F-c13: one goal has one source, and every page reads it there

## INTENT
Exam case C13: the goal lives on the board with its title and its rule
lines, and a page tool shows the same goal with a shorter title written
in the tool's own code - is that fine? No. The action a model must
take: a fact a reader sees, such as the goal's title and its rule
lines, has one source on the board and every page that shows it reads
it there each time it is shown; a copy written in a tool's own code is
not allowed, because it goes stale and shows the reader two versions of
one goal. The reference file already carries a rule for this situation,
so this row rewords that existing rule into one command in the kit
format and adds no second rule. The builder writes the rule's final
wording; this row does not.

## OPEN ROWS
none - no other open row changes skills/superleader/references/memory-playbook.md.

## DONE WHEN
1. `skills/superleader/references/memory-playbook.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 14 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 14. The reworded rule keeps the fragments the existing pin test for it asserts - "tool shows a fact", "reader", "one home source", "each time it is shown", "never carry a copy", "displaying tool" - so `python3 -m pytest -q tests/audit/test_memory_playbook_c13.py` passes with no edit to that test, its situation carries none of "copy", "source", "home", "displaying" or "drift", and its action opens with "read".
2. The line `<!-- exam-case: C13 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam. Beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer - the situation names the trigger only and the action carries the one-source read.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/memory-playbook.md

## CHECK
`python3 -m pytest -q`