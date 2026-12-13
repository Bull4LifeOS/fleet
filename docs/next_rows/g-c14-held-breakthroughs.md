INTENT: Close exam case C14: the goal's first measure is breakthroughs, and this week 27 changes were shipped, with 16 old enough to read and 1 of those holding on data no test had seen, so the card must show 1. The builder must put into the reference a command that makes the measure count only results that held on data no test saw, never the count shipped, the effort, or the upkeep before them; a send or a green meter is effort, and a result is what held. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command in the kit's own format and adds no second rule; the final wording of the rule is the builder's to write.

OPEN ROWS: none - no other open row changes skills/superleader/references/fleet-health-doctor.md, and no other brief in this round names that file.

DONE WHEN:
- the one reference file in FILES gains one new rule, or has one existing rule for this situation reworded in place, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered, and no second rule for this situation is added.
- the line <!-- exam-case: C14 --> stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- the same rule has a matching line in the file's checklist section, in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES:
- skills/superleader/references/fleet-health-doctor.md

CHECK: `python3 -m pytest -q`
