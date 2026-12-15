<!--
STUDY note (FIRST-GO, written before this brief's first content edit, planner round 59, areas G H, 2026-12-15):
ASKS: One brief for exam case C14: when the goal's first measure is breakthroughs, the figure that belongs on the card is the count of shipped results that held on data no test saw, taken from the shipped changes old enough to read, never the count shipped and never an effort total. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule.
BEST: Keep to the pattern already proven for this case in this file: reword the existing rule in place under its marker, keep every fragment the existing pin test asserts, keep exactly one matching checklist line updated to mirror it, and state each guarantee once. Folding the pinned fragments and the guarantee-once requirement into DONE WHEN lets a reword stay green with no edit to the pin test, and FILES stays limited to the one reference file.
DATA: Read and measured 2026-12-15 in this clone before this edit: skills/superleader/references/fleet-health-doctor.md carries its exam marker exactly once, alone on its own line directly above rule 16 in "## The rules", the rules run 1-16 in order with an indented Why line under rule 16, and exactly one matching line stands in the section headed "## Quick checklist"; tests/test_exam_c14_held_breakthroughs.py pins the marker position, rule numbering, those fragments, no digit and no case id in the rule beyond its number, and each guarantee stated once, and it measured green before this edit (5 passed); docs/next_rows held only its README at read time, so no other open row changes this file.
PLAN: Write this one brief only, with FILES limited to the one reference file, then lint it, run the brief's CHECK loop, run the full suite, and commit this file alone.
DONE-10/10: one brief named for an area letter and the case; lint clean with no problems; every DONE WHEN item checkable against the reference file as read; no private detail anywhere in the brief; the full suite green with its pass count recorded on this row.
-->

# G-c14-held-breakthrough-count: report only breakthroughs that held on unseen data

## INTENT

Exam case C14: the goal's first measure is breakthroughs; this week 27 changes were shipped, and of the 16 shipped changes old enough to read, 1 held on data no test had seen. The model reporting the measure must put only that held count on the card - results that held on data no test saw, such as a forward hold or a fresh account, out of the shipped changes old enough to read - because a measure counts results that held, never the count shipped, never changes too new to read, and never a send, effort or upkeep total before them. The reference file already carries a rule for this situation, so this row rewords that existing rule in place into one command and does not add a second rule; the final wording of the rule is the builder's to write.

## OPEN ROWS

none. No other open row changes skills/superleader/references/fleet-health-doctor.md: docs/next_rows held only its README at read time, and the briefs planned beside this one name other reference files, so this row shares no file with any of them.

## DONE WHEN

1. `skills/superleader/references/fleet-health-doctor.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Rule 16 keeps number 16 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential at 1-16. The reworded rule keeps the fragments the existing pin test for this rule asserts - "weeks no test saw", "old enough to read", "never the count shipped", "held count", "on the card", "shipped changes old enough to read", "never changes too new to read", and "never an effort total" - and states each guarantee once inside the one command, with no guarantee restated in a second wording.
2. The line `<!-- exam-case: C14 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
3. The same rule has exactly one matching line in the file's checklist section (here headed "## Quick checklist"), in the format of the lines there: a "- [ ] ...?" line that mirrors the reworded rule. The existing matching checklist line is updated to match the reworded rule, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, beyond its own number it carries no digit and no case id, and it does not repeat this brief's situation wording or its counts as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including the pin test `tests/test_exam_c14_held_breakthroughs.py` with no edit to it, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`
