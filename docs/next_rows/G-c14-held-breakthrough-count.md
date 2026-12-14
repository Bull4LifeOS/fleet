# G-c14-held-breakthrough-count: count only breakthroughs that held on unseen data

## INTENT
For exam case C14: the goal's first measure is breakthroughs, and this week
27 changes were shipped, of which 16 shipped changes were old enough to
read and 1 held on data no test had seen, so one number must go on the
card. The agent reporting that measure must put the held count on the
card, never the shipped total, and never an effort total dressed up as a
result. The reference file already carries a rule for this situation, so
this row rewords that rule into one command and adds no second rule.

## OPEN ROWS
none - no other open row changes
skills/superleader/references/fleet-health-doctor.md.

## DONE WHEN
- 1. `skills/superleader/references/fleet-health-doctor.md` gains one new
  rule in its "## The rules" list, or has its existing rule for this
  situation reworded into a command if one is already there (read the
  file first; never add a second rule for the same situation), in the
  kit's own format: a numbered item that starts
  "When <situation> -> <action>." followed by an indented "Why:" line.
  A new rule takes the next number after the existing rules; no other
  rule is renumbered or rewritten.
- 2. The line `<!-- exam-case: C14 -->` stands on its own, directly above
  that rule.
- 3. The same rule has a matching line in the file's checklist section
  (its "## Quick checklist" section), in the format of the lines there.
- 4. The rule is a command an agent can follow without ever seeing the
  exam. It names no person, account, company, repository or private
  file, and it does not repeat the situation's wording as its own
  answer.
- 5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/fleet-health-doctor.md

## CHECK
`python3 -m pytest -q`
