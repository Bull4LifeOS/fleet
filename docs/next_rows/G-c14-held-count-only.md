# C14: report only breakthroughs that held on unseen data

INTENT: For exam case C14, when a report's headline measure is breakthroughs and many changes have shipped, the model must report only the shipped changes old enough to read whose results held on weeks and data no test had seen, and must never report a shipped total or an effort total as that number.

OPEN ROWS: none - no other open row changes skills/superleader/references/fleet-health-doctor.md; that file already carries a C14 rule under its marker, so this row rewords that rule in place, adds no second rule, and renumbers nothing.

DONE WHEN:
- the one file in FILES has its existing C14 rule reworded in place in its "## The rules" list as one command: a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line giving the reason only; no new rule is added and numbering stays 1-16 with no rule renumbered
- the line <!-- exam-case: C14 --> stands on its own, directly above that rule, exactly once
- the same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there and ending in "?", carrying the same guarantees - held on data and weeks no test saw, old enough to read, never the count shipped, never changes too new to read, never an effort total - with each guarantee stated once in the rule and once in the checklist line
- the reworded rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, carries no case id and no digits from the situation, does not repeat the situation's wording as its own answer, and keeps every phrase the existing pin test asserts so this one-file change stays green
- `python3 -m pytest -q` passes

FILES: skills/superleader/references/fleet-health-doctor.md

CHECK: python3 -m pytest -q
