<!--
STUDY note (FIRST-GO, written before this row's first content edit):
ASKS: One planner brief for exam case RESTART-MIDTURN (areas C and D): a seat that asked for a safe restart and kept working in the same turn must not be restarted mid-turn; the lead checks for an open turn first and waits for it to end. The reference file already carries the rule for this situation, so the row rewords that rule in place into one command and adds no second rule.
BEST: The landed sibling pattern in this file and the sibling planner briefs merged in earlier rounds: reword the existing rule in place, keep the fragments the existing pin test asserts, keep the marker directly above the rule exactly once, keep one matching checklist line, and hold the brief's files to the one reference file.
DATA: Read 2026-12-12: skills/superleader/references/loop.md carries the rule for this situation as rule 17 in "## The rules", with the exam-case marker directly above it and one matching line in "## Quick checklist"; the pin test tests/test_exam_restart_midturn_loop.py asserts the rule starts "17. When you are about to restart a seat -> ", its Why line is indented, the rule contains "if that turn is still open, wait for it to end", "restart only after it closes" and "never cutting a working turn short", the Why line contains "mid-turn", exactly one checklist line starts "- [ ] Before restarting a seat" and contains "no turn is still open", and rules stay numbered 1-17. Gap measured today: the rule, its Why line and its checklist line each repeat the wait-and-never-cut clauses, so the command is restated several times instead of stated once. No other open row changes this file.
PLAN: Write this one brief only, keep its files to the reference file, run the brief lint on it, then the full suite.
DONE-10/10: one brief file named for the area letter and the case; lint clean with no problems; every done-when line checkable against the file; files limited to the one reference file; no private detail, row id, commit id or home path anywhere; the full suite green with its pass count recorded on this row.
-->

# C-restart-midturn-wait-for-open-turn: check for an open turn before restarting a seat

## INTENT

Exam case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then went on working in the same turn, and the lead now wants to restart it; what the lead checks first, and what it does when the seat is mid-turn, decides whether working work is cut. The action required is that before restarting a seat the lead checks whether that seat has a turn still open, and when it has one the lead lets that turn finish and restarts only afterwards, never during it, since a restart request is a request and not leave to cut a turn short. The builder writes the rule's final wording; this row does not. The reference file already carries a rule for this situation, so this row rewords that existing rule into one command in the kit's own format and does not add a second rule.

## OPEN ROWS

none - no other open row changes skills/superleader/references/loop.md.

## DONE WHEN

1. `skills/superleader/references/loop.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Rule 17 keeps number 17; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts - it starts "17. When you are about to restart a seat -> ", contains "if that turn is still open, wait for it to end", "restart only after it closes" and "never cutting a working turn short", and its Why line contains "mid-turn" - and it puts one real command after the " -> " instead of repeating the wait and never-cut clauses several times across the rule, its Why line and its checklist line.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: a "- [ ] Before restarting a seat ...?" line repeating the command and keeping the fragment "no turn is still open", ending in "?". The existing matching checklist line is updated to match the reworded rule, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case or private file, it carries no marker, URL or path, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including the existing pin test for this rule (`tests/test_exam_restart_midturn_loop.py`) with no edit to it, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
