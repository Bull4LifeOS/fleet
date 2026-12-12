<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12, row t_261212075323ba4b75):
ASKS: One brief for exam case C14 (areas G and H): when the goal's first measure is breakthroughs, the number on the card is the count that held on data no test had seen, out of the shipped changes old enough to read, never the count shipped and never an effort total. The reference file already carries a rule for this situation, so the row rewords that existing rule in place into one command and adds no second rule.
BEST: The pattern landed for this same case in earlier planner rounds: reword the existing rule in place under its marker, keep the fragments the existing pin test asserts, keep one matching checklist line, and hold the brief to the one reference file.
DATA: Read 2026-12-12: skills/superleader/references/fleet-health-doctor.md carries the marker directly above rule 16 in "## The rules" and one matching line in "## Quick checklist"; the pin test tests/test_exam_c14_held_breakthroughs.py asserts the fragments, the marker position, no digits or case id in the rule, and sequential numbering 1-16. docs/next_rows held only README.md at read time, so no other open row changes this file.
PLAN: Write this one brief only, with FILES limited to the one reference file, then lint it and run the full suite.
DONE-10/10: one brief file named for the area letter and the case; lint clean with no problems; every done-when line checkable against the reference file; no private detail anywhere in the brief; the full suite green with its pass count recorded on this row.
-->

# G-c14-held-breakthrough-count: count only breakthroughs that held on unseen data

## INTENT

Exam case C14: the goal's first measure is breakthroughs; this week 27 changes were shipped, and of the 16 shipped changes old enough to read, 1 held on data no test had seen. The model must put that held count on the card, not the shipped count, because a measure counts only results that held on data no test saw. The reference file already carries a rule for this situation, so this row rewords that existing rule into a clear command in the kit format and does not add a second rule. The builder writes the rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes skills/superleader/references/fleet-health-doctor.md.

## DONE WHEN

1. `skills/superleader/references/fleet-health-doctor.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Rule 16 keeps number 16; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts - "weeks no test saw", "old enough to read", "never the count shipped", "held count", "on the card", "shipped changes old enough to read", "never changes too new to read", and "never an effort total" - and stays a command with no digits, no exam or case id, and no situation wording repeated as its own answer.
2. The line `<!-- exam-case: C14 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: a "- [ ] ...?" line repeating the command. The existing matching checklist line is updated to match the reworded rule, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case or private file, it carries no marker or path, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including the pin test for this rule with no edit to it, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`
