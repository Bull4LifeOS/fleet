# G-c14-held-breakthrough-count: count only breakthroughs that held on unseen data

## INTENT
For exam case C14: the goal's first measure is breakthroughs, and this week
27 changes were shipped, but of the 16 shipped changes old enough to read
only 1 held on data no test had seen, so one number must go on the card.
The agent reporting that measure must put the held count on the card,
excluding shipped changes too new to read and excluding effort counts.

## OPEN ROWS
none - no other open row changes this reference file.

## DONE WHEN
- 1. `skills/superleader/references/fleet-health-doctor.md` gains one new
  rule in its "## The rules" list, in the kit's own format: a numbered item
  that starts "When <situation> -> <action>." followed by an indented
  "Why:" line. The new rule takes the next number after the existing
  rules; no other rule is renumbered or rewritten.
- 2. The line `<!-- exam-case: C14 -->` stands on its own, directly above
  that rule.
- 3. The same rule has a matching line in the file's "## Checklist"
  section (the "## Quick checklist" section), in the format of the
  lines there.
- 4. The rule is a command an agent can follow without ever seeing the
  exam. It names no person, account, company, repository or private
  file, and it does not repeat the situation's wording as its own
  answer.
- 5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/fleet-health-doctor.md

## CHECK
`python3 -m pytest -q`
