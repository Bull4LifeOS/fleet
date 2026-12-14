## INTENT

C14: when the goal's first measure is breakthroughs, the card reports the held count - results that held on data and weeks no test saw, out of shipped changes old enough to read - never the count shipped, never changes too new to read, never an effort total. The planner files exactly one command rule for this situation in the reference file, takes the next rule number, and renumbers nothing.

## OPEN ROWS

none. The table assigns skills/superleader/references/fleet-health-doctor.md to this row alone, and no other open row changes it.

## DONE WHEN

1. skills/superleader/references/fleet-health-doctor.md carries exactly one breakthrough rule in its "## The rules" list: a numbered item taking the next number (16), starting "When reporting breakthroughs -> " followed by the action to report the held count on the card - results that held on data and weeks no test saw, out of shipped changes old enough to read - never the count shipped, never changes too new to read, never an effort total - with an indented "Why:" line that gives the reason only; rules stay 1-16 in order, no rule is renumbered, and no second rule for this situation is added.
2. The line `<!-- exam-case: C14 -->` stands alone on its own line directly above that rule.
3. The file's "## Quick checklist" section contains exactly one line starting "- [ ] When reporting breakthroughs" and ending with "?", mirroring the rule's guarantee once each: held count on the card, weeks and data no test saw, shipped changes old enough to read, never the count shipped, never changes too new to read, never an effort total.
4. The rule is a command an agent can follow without ever seeing the exam: "When <situation> -> <action>", naming no person, account, company, repository or private file, carrying no case id, no exam word and no digit beyond its own number, and not repeating the situation's wording as its answer.
5. `python3 -m pytest -q` passes.

## FILES

skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`
