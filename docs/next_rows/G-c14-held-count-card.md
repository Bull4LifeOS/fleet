<!--
STUDY note (FIRST-GO, written before this brief's first content edit, planner round 46, areas G H, 2026-12-13):
ASKS: One brief for exam case C14: when the goal's first measure is breakthroughs, the number that goes on the card is the count of results that held on data no test saw, taken out of the shipped changes old enough to read, never the count shipped and never an effort total. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule.
BEST: The pattern that already landed for this case: reword the existing rule in place under its marker, keep the fragments the existing pin test asserts, keep one matching checklist line, and hold the brief to the one reference file. The gap no predecessor round closed: the done-when did not name the pin test's guarantee-once check, so a reword could restate one guarantee in two wordings and still read as done; this round names that check in its finish line.
DATA: Read 2026-12-13 in this clone: skills/superleader/references/fleet-health-doctor.md carries the marker directly above the last numbered rule in "## The rules", with one matching line in its checklist section (headed "## Quick checklist"); tests/test_exam_c14_held_breakthroughs.py pins that rule's fragments, the marker position, no digit and no case id in the rule beyond its number, sequential numbering, and one guarantee stated once (the effort exclusion named once, no clause defined a second time with a "that is" restatement); docs/next_rows held only its README at read time, so no other open row changes this file. Baseline before this edit: the pin test and the docs hygiene test green; the full suite's pass count is recorded on this row below.
PLAN: Write this one brief only, with FILES limited to the one reference file, then lint it and run the full suite.
DONE-10/10: one brief named for the area letter and the case; lint clean with no problems; every done-when item checkable against the reference file; no private detail anywhere in the brief; the full suite green with its pass count recorded on this row.
-->

# G-c14-held-count-card: the card carries the held count, never the shipped count

## INTENT

Exam case C14: the goal's first measure is breakthroughs; this week 27 changes were shipped, and of the 16 shipped changes old enough to read, 1 held on data no test had seen. Asked what number goes on the card, an agent must report only results that held on data no test saw, such as a forward hold or a fresh account, out of the shipped changes old enough to read, and never the count shipped or an effort total, because a send or a green meter is effort while a result is only what held. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command an agent can follow, with each guarantee stated once, and adds no second rule; the final wording of the rule is the builder's to write.

## OPEN ROWS

none. No other open row changes skills/superleader/references/fleet-health-doctor.md: docs/next_rows held only its README at read time, and the rows planned beside this one write other reference files, so this row shares no file with any of them.

## DONE WHEN

- `skills/superleader/references/fleet-health-doctor.md`, the one file in FILES, has the rule for this situation - the numbered item directly under its marker in the "## The rules" list - reworded in place, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps its number and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential.
- The line `<!-- exam-case: C14 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once, so the step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
- The reworded rule has exactly one matching line in the file's "## Checklist" section (here headed "## Quick checklist"), in the format of the lines there: a "- [ ] When <situation> ...?" line that mirrors the reworded rule. The existing matching line is updated to match, not duplicated.
- The reworded rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file; beyond its own number it carries no digit and no case id; and it does not repeat this brief's situation wording or its counts as its own answer.
- The reworded rule names what counts as a held result - a result that held on data no test saw, such as a forward hold or a fresh account, out of the shipped changes old enough to read - and states that a send, an effort total or a green meter is effort and never a result; it never gives the count shipped, changes too new to read, or an effort total as the number. Each guarantee is stated once inside the one command: the effort exclusion is named once and no clause is defined a second time with a "that is" restatement, so no guarantee reads as a second rule.
- The reworded rule keeps the fragments the existing pin test for it asserts - "weeks no test saw", "old enough to read", "never the count shipped", "held count", "on the card", "shipped changes old enough to read", "never changes too new to read", "never an effort total" - and keeps its opening, so `python3 -m pytest -q tests/test_exam_c14_held_breakthroughs.py` passes with no edit to that test.
- `python3 -m pytest -q` passes, with no file other than the one in FILES changed.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`