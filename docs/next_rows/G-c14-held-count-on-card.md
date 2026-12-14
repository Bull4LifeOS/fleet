<!--
STUDY note (FIRST-GO, written before this brief's first content edit, planner round 53, areas G H, 2026-12-14):
ASKS: One brief for exam case C14: the goal's first measure is breakthroughs; asked what number goes on the card, an agent must report the held count - the results that held on weeks and data no test saw, out of the shipped changes old enough to read - never the count shipped, never changes too new to read and never an effort total. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule.
BEST: Write this brief in the shape of the rounds that already landed for this case: the reword-in-place ask limited to the one reference file, the marker's pull-step role stated, exactly one matching checklist line to update rather than duplicate, the fragments the existing pin test asserts kept, and FILES that name only that file. Name nothing the exam grading does not need, and keep every done-when item checkable against the file as read.
DATA: Read 2026-12-14 in this clone before this edit: skills/superleader/references/fleet-health-doctor.md carries the marker on its own line (line 53) directly above rule 16 in "## The rules", with an indented Why line (line 55) and exactly one matching checklist line under "## Quick checklist" (line 106); the rules run 1 to 16 in order with no second rule and no renumbering; the pin test tests/test_exam_c14_held_breakthroughs.py passes (5 passed, run 2026-12-14 before this edit) and the full suite is green at baseline (5727 passed, 4 skipped, 409 xfailed, run 2026-12-14 before this edit); docs/next_rows held only README.md at read time, so no other open row changes this file. No external source is used: an internal wording rule, not a dated fact, so no freshness window applies. The harness's own opencode.json edit stays unstaged and uncommitted.
PLAN: Write this one brief only, with FILES limited to the one reference file, then lint it with the brief check and run the full suite; commit only this file.
DONE-10/10: one brief named for the area letter and the case; lint clean with no problems; every done-when item checkable against the reference file; no private detail anywhere in the brief; the full suite green with its pass count recorded on this row.
-->

# G-c14-held-count-on-card: the card carries the held count, never the shipped count

## INTENT

Exam case C14: the goal's first measure is breakthroughs; this week 27 changes were shipped, and of the 16 shipped changes old enough to read, 1 held on data no test had seen; what number goes on the card? Asked that situation, an agent must report the held count only - the results that held on weeks and data no test saw, out of the shipped changes old enough to read - and never the count shipped, never changes too new to read, and never an effort total, because a send, the effort toward it and the upkeep before it are activity, while a result is only what held. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command in the kit's own format and adds no second rule; the final wording of the rule is the builder's to write.

## OPEN ROWS

none. No other open row changes the one reference file named in FILES: docs/next_rows held only its README at read time, and the rows planned beside this one write other reference files, so this row shares no file with any of them.

## DONE WHEN

- The one file in FILES, `skills/superleader/references/fleet-health-doctor.md`, has the rule for this situation - the numbered item directly under its marker in its "## The rules" list - reworded in place, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line giving the reason only. That rule keeps number 16 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 16.
- The line `<!-- exam-case: C14 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The reworded rule has exactly one matching line in the file's checklist section (here headed "## Quick checklist"), in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match it, not duplicated.
- The reworded rule is a command an agent can follow without ever seeing the exam: its action after "->" opens with a verb and commands reporting the held count; each guarantee is stated once, in one wording, in the rule and again once in its checklist line; it names no person, account, company, repository or private file, and carries no case id, exam word or digit beyond its own number; and it does not repeat the situation's counts or totals as its own answer.
- The reword keeps the guarantees the existing pin test asserts - counting only what held on weeks no test saw, out of shipped changes old enough to read, never the count shipped, never changes too new to read, and never an effort total, with effort stated once and no restatement - so `python3 -m pytest -q tests/test_exam_c14_held_breakthroughs.py` passes with no edit to that test, and `python3 -m pytest -q` passes with no file other than the one in FILES changed.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`