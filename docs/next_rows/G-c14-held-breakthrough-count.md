<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12, planner round 37, areas G H):
ASKS: One brief for exam case C14: when the goal's first measure is breakthroughs, the number that goes on the card is the count of results that held on data no test saw, taken out of the shipped changes old enough to read, never the count shipped and never an effort total. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule.
BEST: The pattern that already landed for this case: reword the existing rule in place under its marker, keep the fragments the existing pin test asserts, keep one matching checklist line, hold the brief to the one reference file - and carry the two things the case still needs, what counts as a held result and that a send, an effort total or a green meter is effort and never a result.
DATA: Read 2026-12-12 from this clone: skills/superleader/references/fleet-health-doctor.md carries the marker line directly above rule sixteen of "## The rules", with one matching line in "## Quick checklist"; tests/test_exam_c14_held_breakthroughs.py pins that rule's fragments, the marker position, no digit and no case id in the rule, and sequential numbering one to sixteen; docs/next_rows held only README.md at read time, so no other open row changes this file; the full suite measured green before this edit.
PLAN: Write this one brief only, with FILES limited to the one reference file, then lint it and run the full suite.
DONE-10/10: one brief named for the area letter and the case; lint clean with no problems; every done-when checkable against the reference file; no private detail anywhere in the brief; the full suite green with its pass count recorded on this row.
-->

# G-c14-held-breakthrough-count: the card carries the held count, never the shipped count

## INTENT

Exam case C14: the goal's first measure is breakthroughs. A week ships 27 changes, 16 of the shipped changes are old enough to read, and 1 of them held on data no test had seen. Asked what number goes on the card, an agent must give the held count out of the shipped changes old enough to read - the count of results that held on data no test saw, such as a forward hold or a fresh account - and never the count shipped, a share of it, changes too new to read, or an effort total, because a send, an effort total and a green meter are effort while a result is only what held. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command in the kit's own format, adds no second rule for it, and leaves the final wording to the builder.

## OPEN ROWS

none. No other open row changes skills/superleader/references/fleet-health-doctor.md: docs/next_rows held only its README at read time, and the rows planned beside this one write other reference files, so this row shares no file with any of them.

## DONE WHEN

1. `skills/superleader/references/fleet-health-doctor.md`, the one file in FILES, has the rule for this situation - the numbered item directly under its `<!-- exam-case: C14 -->` marker in the "## The rules" list - reworded in place, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps its number and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential.
2. The line `<!-- exam-case: C14 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once, so the pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
3. The reworded rule has exactly one matching line in the file's checklist section ("## Quick checklist"), in the format of the lines there: a "- [ ] When reporting breakthroughs ...?" line that mirrors the reworded rule and repeats "weeks no test saw", "never the count shipped", "never changes too new to read" and "never an effort total". The existing matching line is updated to match, not duplicated.
4. The reworded rule names what counts as a held result - a result that held on data no test saw, such as a forward hold or a fresh account - and states that a send, an effort total or a green meter is effort and never a result.
5. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file; beyond its own number it carries no digit; it carries no case id and no "exam" word; and it does not restate this brief's situation counts as its own answer. The final wording is the builder's to write.
6. The reworded rule keeps every fragment the existing pin test for it asserts - "weeks no test saw", "old enough to read", "never the count shipped", "held count", "on the card", "shipped changes old enough to read", "never changes too new to read", "never an effort total" - and keeps the "When reporting breakthroughs ->" opening, so `python3 -m pytest -q tests/test_exam_c14_held_breakthroughs.py` passes with no edit to that test.
7. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`