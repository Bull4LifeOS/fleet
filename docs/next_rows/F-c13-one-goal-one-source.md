<!--
STUDY note (FIRST-GO, written before this row's first content edit):
ASKS: One planner brief for exam case C13: a goal lives on the board with its title and its rule lines, while a page tool shows the same goal under a shorter title written in the tool's own code, and that copy is not fine. The action required is that a fact a reader sees has one home source and every displaying tool reads it there each time it is shown, never carrying a copy in its own code, since a copy kept apart from its source drifts stale and shows two versions of the same goal. The reference file already carries the rule for this situation, so the row rewords that rule in place into one command and adds no second rule.
BEST: The landed sibling planner pattern for this case: reword the existing rule 14 in place, keep the fragments the existing pin test asserts, keep the exam-case marker directly above the rule exactly once, keep exactly one matching checklist line, and hold the row to the one reference file in FILES.
DATA: Read today: skills/superleader/references/memory-playbook.md carries the rule for this situation as rule 14 in its rules list, with the exam-case marker directly above it and one matching line in its checklist section, and the pin test tests/audit/test_memory_playbook_c13.py asserts rules 1 to 14 in order, the marker directly above rule 14 with an indented Why line, the fragments "tool shows a fact", "reader", "one home source", "each time it is shown", "never carry a copy" and "displaying tool", an action beginning with "read", a situation carrying none of "copy", "source", "home", "displaying" or "drift", and exactly one matching checklist line ending in a question mark. Gap measured today: the rule words the command only for a fact in general and names no goal, title or rule lines, so the board goal a page tool shows under a shorter title is not named as the shown fact the command governs. No other open row changes this file.
PLAN: Write this one brief only, keep its FILES to the one reference file, run the brief lint on it, then hand the full suite to the checker.
DONE-10/10: One brief file named for the area letter and the case; lint clean with no problems; every done-when item checkable against the reference file; FILES limited to the one reference file; no private detail, row id, commit id or home path anywhere; the full suite green.
-->

# F-c13-one-goal-one-source: one home source for every fact a reader sees

## INTENT

Exam case C13: a goal lives on the board with its title and its rule lines, and a page tool shows the same goal with a shorter title written in the tool's own code; is that fine? The action required is no: a fact a reader sees has one home source and every page reads it there each time it is shown, never carrying a copy in the tool's own code, since a copy written apart from its source goes stale and shows the reader two goals. The reference file already carries a rule for this situation, so this row rewords that existing rule into one command and does not add a second rule. The builder writes the rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes skills/superleader/references/memory-playbook.md.

## DONE WHEN

1. `skills/superleader/references/memory-playbook.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Rule 14 keeps number 14; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts - "tool shows a fact", "reader", "one home source", "each time it is shown", "never carry a copy", "displaying tool" - and it also names "goal", "title" and "board" for the shown fact it governs, its action begins with "read", and its situation carries none of "copy", "source", "home", "displaying" or "drift".
2. The line `<!-- exam-case: C13 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
3. The same rule has exactly one matching line in the file's checklist section ("## Quick checklist"), in the format of the lines there: a "- [ ] ...?" line carrying the rule's command and keeping the fragments "shows a fact", "one home source" and "copy". The existing matching checklist line is reworded to match, not duplicated.
4. The reworded rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case, marker or private file, and it does not repeat this brief's situation wording as its own answer. The pin test for this rule (`tests/audit/test_memory_playbook_c13.py`) stays green with no edit to it.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/memory-playbook.md

## CHECK

`python3 -m pytest -q`
