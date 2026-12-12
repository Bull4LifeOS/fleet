<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12):
ASKS: One brief for exam case C14 (areas G and H): when the goal's first measure is breakthroughs, the number that goes on the card is the count that held on data no test had seen, out of the shipped changes old enough to read - never the count shipped, a share of it, or an effort total. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule.
BEST: The pattern that already landed for this case: reword the existing rule in place under its marker, keep the fragments the existing pin test asserts, keep one matching checklist line, hold the brief to the one reference file - and add the two things the case still needs, what counts as a held result and that a send, an effort total or a green meter is effort and never a result.
DATA: Read 2026-12-12 from this clone: skills/superleader/references/fleet-health-doctor.md carries the marker line directly above rule sixteen of "## The rules", with one matching line in "## Quick checklist"; tests/test_exam_c14_held_breakthroughs.py pins that rule's fragments, the marker position, no digit and no case id in the rule, and sequential numbering one to sixteen; docs/next_rows held only README.md at read time, so no other open row changes this file; the full suite measured green before this edit.
PLAN: Write this one brief only, with FILES limited to the one reference file, then lint it and run the full suite.
DONE-10/10: one brief named for the area letter and the case; lint clean with no problems; every done-when checkable against the reference file; no private detail anywhere in the brief; the full suite green with its pass count recorded on this row.
-->

# G-c14-held-breakthrough-count: the card carries the held count, never the shipped count

## INTENT

Exam case C14: the goal's first measure is breakthroughs; a week ships 27 changes, 16 of those shipped changes are old enough to read, and 1 of them held on data no test had seen. An agent asked what number goes on the card must answer with the held count out of the shipped changes old enough to read, never with the count shipped, a share of it, or an effort total, because a measure counts only results that held on data no test saw while a send, an effort total and a green meter are effort and not a result. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command in the kit's own format, adds no second rule for it, and leaves the final wording to the builder.

## OPEN ROWS

none. No other open row changes skills/superleader/references/fleet-health-doctor.md. The rows planned beside this one write other reference files, so this row shares no file with any of them.

## DONE WHEN

1. `skills/superleader/references/fleet-health-doctor.md`, the one file in FILES, has its existing rule for this situation reworded in place in the "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps its number and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential.
2. The reworded rule keeps every fragment the existing pin test for it asserts - "weeks no test saw", "old enough to read", "never the count shipped", "held count", "on the card", "shipped changes old enough to read", "never changes too new to read", "never an effort total" - and keeps the "When reporting breakthroughs ->" opening, so `python3 -m pytest -q tests/test_exam_c14_held_breakthroughs.py` passes with no edit to that test.
3. The reworded rule names what counts as a held result - a result that held on data no test saw, such as a forward hold or a fresh account - and states that a send, an effort total or a green meter is effort and never a result.
4. The line `<!-- exam-case: C14 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once, so the pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
5. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: a "- [ ] When reporting breakthroughs ...?" line that mirrors the reworded rule and repeats "weeks no test saw", "never the count shipped", "never changes too new to read" and "never an effort total". The existing matching line is updated to match, not duplicated.
6. The rule is a command an agent can follow without ever seeing the exam: beyond its own number it carries no digit, and it carries no case id, no "exam" word, no repository, path, person, account or company name, and it does not restate this brief's situation counts as its own answer. The final wording is the builder's to write.
7. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`