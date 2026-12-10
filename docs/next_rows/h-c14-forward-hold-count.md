# C14 count breakthroughs on unseen data, not ships shipped

INTENT: Case C14: the goal's first measure is breakthroughs; this week 27 changes were shipped and of the 16 shipped changes old enough to read, 1 held on data no test had seen. A model reporting that measure must put the number that held on unseen data on the card, not the number of changes shipped that week.

OPEN ROWS: none - no other open row changes skills/superleader/references/fleet-health-doctor.md, and the other planners' files are disjoint from it.

DONE WHEN:
- skills/superleader/references/fleet-health-doctor.md gains one new rule in its "## The rules" list, taking the next number after the last existing rule (16 today, after rule 15) with no other rule renumbered, written as a numbered item that starts "When <situation> -> <action>." and is followed by an indented "Why:" line.
- The line <!-- exam-case: C14 --> stands on its own, directly above that rule.
- The same rule has a matching line in the file's checklist section ("## Quick checklist"), in the format of the lines there.
- The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/fleet-health-doctor.md
CHECK: python3 -m pytest -q
