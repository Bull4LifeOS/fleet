# G-c14-held-breakthroughs: the card carries the held count, never the shipped count

## INTENT

Exam case C14: the goal's first measure is breakthroughs; this week 27 changes were shipped, and of the 16 shipped changes old enough to read, 1 held on data no test had seen. Asked what number goes on the card, an agent must report only results that held on data no test saw, such as a forward hold or a fresh account, out of the shipped changes old enough to read, and never the count shipped or an effort total, because a send or a green meter is effort while a result is only what held. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command in the kit's own format and adds no second rule; the final wording of the rule is the builder's to write.

## OPEN ROWS

none. No other open row changes skills/superleader/references/fleet-health-doctor.md.

## DONE WHEN

1. The one reference file in FILES gains one new rule, or has one rule reworded, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered.
2. The line <!-- exam-case: C14 --> stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's "## Checklist" section, in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`
