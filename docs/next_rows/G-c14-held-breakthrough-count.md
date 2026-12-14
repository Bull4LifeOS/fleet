# G-c14-held-breakthrough-count: count only breakthroughs that held on unseen data

## INTENT

Exam case C14: the goal's first measure is breakthroughs, and this week 27 changes were shipped, of which 16 shipped changes were old enough to read and only 1 held on data no test had seen, so one number must go on the card. The action a model must take: report the count of results that held on unseen data out of the shipped changes old enough to read, and never report the shipped total or an effort total as that number. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule for it. The builder writes the rule's final wording; this row does not.

## OPEN ROWS

none - no other open row changes the one reference file named in FILES.

## DONE WHEN

- `skills/superleader/references/fleet-health-doctor.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 16 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 16.
- The line `<!-- exam-case: C14 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's checklist section (its "## Quick checklist" section), in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
- The rule is a command an agent can follow without ever seeing the exam. Its action after "->" opens with a verb and commands reporting the held count; each guarantee is stated once, with no second wording for the same guarantee in the rule or its checklist line. It names no person, account, company, repository or private file, carries no case id, exam word or digit, and does not repeat the situation's counts or totals as its own answer.
- The reword keeps the guarantees the existing pin test asserts - "When reporting breakthroughs -> ", "held count", "on the card", "shipped changes old enough to read", "weeks no test saw", "never the count shipped", "never changes too new to read", "never an effort total", and effort stated once with no "that is" restatement - so `python3 -m pytest -q tests/test_exam_c14_held_breakthroughs.py` passes with no edit to that test.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`
