<!--
STUDY note (FIRST-GO, written before this brief's first content edit, 2026-12-12, this planner row):
ASKS: Write one planner brief for exam case RESTART-MIDTURN (areas C D) whose builder row makes a lead check a seat's open turn before restarting it and wait for that turn to end when one is open, never restarting during it; the brief must carry INTENT, OPEN ROWS, DONE WHEN, FILES and CHECK, name only skills/superleader/references/loop.md in FILES, and demand a reword-in-place (not a second rule) with the exam-case marker exactly once directly above the reworded rule and one matching checklist line.
BEST: The landed sibling pattern in skills/superleader/references/loop.md (rule 17 under its exam-case marker, an indented Why line, sequential numbering, one matching Quick checklist line) is the shape to demand; reword rule 17 in place instead of adding a rule 18, as the brief's own instruction requires when the file already carries a rule for the situation.
DATA: Read 2026-12-12: docs/MASTER_GOAL.md "How a planner writes rows" (format and feeder rules), docs/next_rows/ (only README.md present at baseline), skills/superleader/references/loop.md (rule 17 already present under the marker at its lines 55-57, Quick checklist line for it at its line 109 under the heading at its line 91), tests/test_exam_restart_midturn_loop.py (pins marker position, rule fragments, no "exam" in rule or Why, one checklist line, numbering 1-17; baseline run this session: 5 passed), superleader/brief_lint.py (required parts, intent 12+ words, at least 2 checkable DONE WHEN items, 6000 char cap), tests/test_docs.py next_rows leak scan for the a-e slice. No tools/test_study_door.py exists in this clone, so no door pass is claimed.
PLAN: This STUDY note first; then add the brief body (heading, INTENT with case, situation and required action but never the final rule wording, OPEN ROWS, five checkable DONE WHEN items, FILES with the one reference file, CHECK); lint the brief with repo_root, run the full suite; commit only this new file.
DONE-10/10: Exactly one new C/D brief file and no brief for any other case; lint returns no problems; FILES names only the one reference file and no other new brief names it; no private detail (no names, keys, owner row ids, commit ids, home paths or emails); marker and reword-in-place instruction present; full suite green with its pass count recorded.
-->

# RESTART-MIDTURN: wait for an open turn before restarting a seat

## INTENT

Exam case RESTART-MIDTURN: a seat has sent a safe-restart request to its lead and then gone on working in the same turn, so the lead who now wants to restart that seat must first check whether a turn is still open and, when one is, wait for that turn to end before restarting, never during it, because a restart request is not leave to cut a working turn short.

## OPEN ROWS

none: no other open row changes this reference file; the planner table gives this file to this case alone.

## DONE WHEN

1. skills/superleader/references/loop.md has its existing rule for this situation reworded in place in its "## The rules" list (rule 17: no new rule added, no second rule, no rule renumbered, numbering stays sequential), in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line, keeping every fragment the existing pin test for this rule asserts.
2. The line <!-- exam-case: RESTART-MIDTURN --> stands on its own, exactly once, directly above that reworded rule.
3. The same rule has a matching line in the file's "## Checklist" section (headed "## Quick checklist" in this file), in the format of the lines there: exactly one such line, reworded in place to match the reworded rule, and no duplicate line added.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, names no exam, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`
