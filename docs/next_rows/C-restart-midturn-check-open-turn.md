<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12):
- ASKS: one brief for exam case RESTART-MIDTURN under area letters C D: a seat asks its lead for a safe restart and then keeps working in the same turn, so the lead must check for an open turn first and, when one is still open, wait for it to end and restart only after it closes, never cutting a working turn short. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule.
- BEST: the reword arm this case itself names (its rule landed on this file in an earlier round, with tests/test_exam_restart_midturn_loop.py pinning its shape): reword the marked rule in place, keep every fragment the pin asserts, keep exactly one matching checklist line, hold the brief to the one reference file - never a second rule, never a renumber, never a restatement of the situation as the rule's own answer.
- DATA: measured 2026-12-12 in this clone: skills/superleader/references/loop.md carries the marker line alone directly above rule seventeen of "## The rules", with an indented Why line and one matching line in "## Quick checklist" ending in "?", and rules one to seventeen in order; the pin test asserts the marker placement, the opening "17. When you are about to restart a seat -> ", the fragments "if that turn is still open, wait for it to end", "restart only after it closes" and "never cutting a working turn short", "mid-turn" in the Why line, no exam word, and one checklist line starting "- [ ] Before restarting a seat", ending "?", containing "no turn is still open"; the folder holding this brief held only its README at read time, so no open row shares this file; the full suite measured 5093 passed, 4 skipped, 312 xfailed before this edit.
- PLAN: this note first; then the one brief below with its five parts, its single reference file unmarked, and no row id, commit id, person, account, company or private file anywhere in it; lint it with repo_root="."; run the suite and the row's CHECK loop; commit this one file and leave the harness config edit alone.
- DONE-10/10: exactly one new file under docs/next_rows/ whose name starts with an area letter, for this case only; the brief lints clean; its files-part names the one reference file and no other brief of mine names it; no private detail in it; the suite green with its pass count recorded; git shows only this file added.
-->

# C-restart-midturn: check for an open turn before restarting a seat

## INTENT

Exam case RESTART-MIDTURN: a seat sent a safe-restart request to its
lead and then went on working in the same turn, and the lead now wants
to restart it. The action a model must take: before restarting a seat,
read that seat's live turn state; when a turn is still open, wait for
it to end and restart only after it closes, never cutting a working
turn short, because a restart request is a request and not leave to cut
a turn. The reference file already carries a rule for this situation,
so this row rewords that existing rule into one command in the kit
format and adds no second rule. The builder writes the rule's final
wording; this row does not.

## OPEN ROWS

none - no other open row changes skills/superleader/references/loop.md.

## DONE WHEN

1. `skills/superleader/references/loop.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 17 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 17. The reworded rule keeps the fragments the existing pin test for it asserts - the opening "17. When you are about to restart a seat -> ", "if that turn is still open, wait for it to end", "restart only after it closes", "never cutting a working turn short", and "mid-turn" in the Why line - so `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` passes with no edit to that test, its situation stays the trigger only, and its action opens with a verb and treats a restart request as a request, not leave to cut a turn.
2. The line `<!-- exam-case: RESTART-MIDTURN -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule, starts "- [ ] Before restarting a seat", ends with "?", and contains "no turn is still open". The existing matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam. Beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer - the situation names the trigger only and the action carries the live turn check, the wait, and the restart only after the turn closes.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
