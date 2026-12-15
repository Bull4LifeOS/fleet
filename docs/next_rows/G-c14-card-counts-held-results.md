<!--
STUDY note (FIRST-GO, written before this brief's first content edit, planner round 60, areas G H, 2026-12-15):
ASKS: one brief for exam case C14 at docs/next_rows/G-c14-card-counts-held-results.md, whose only file is skills/superleader/references/fleet-health-doctor.md and whose DONE WHEN lines reword that rule in place. The file already carries it at number 16 under its exam marker, with an indented Why line and one matching checklist line, and tests/test_exam_c14_held_breakthroughs.py pins the marker above rule 16, the trigger "16. When reporting breakthroughs -> ", the rule's fragments, the sequential 1-16 numbering, each guarantee once, and no digit and no case id in the rule beyond its number.
BEST: a fresh slug plus the invariants the last offer left unnamed. Measured this read: the round history re-offers the same slug for this case with two-line clause-order changes only, and the last brief named no pinned trigger and no fragment list, so a reword could land red on the pin test. This brief pins what the test pins and leaves the reword free only where the pins leave it free - clause order and connectives inside the one command - with the case's answer form first: the held count is the number the card carries.
DATA: read 2026-12-15 in this clone before this edit: the marker stands alone directly above rule 16 with its indented Why line; the rules list runs under "## The rules", the checklist under "## Quick checklist", its one matching line ending "?"; that pin test measured green at baseline (5 passed); the full suite measured green at baseline (6099 passed, 4 skipped, 814 xfailed); docs/next_rows held only its README, so no other open row changes this file; this slug has no prior offer. No external source applies: an internal wording rule, not a dated fact.
PLAN: write this one brief only, run the brief's own lint command, then the CHECK loop and the full suite, and commit this file alone by its explicit path.
DONE-10/10: one brief named for the area letter and the case; lint clean with no problems and exit 0; FILES names only the one reference file; every DONE WHEN item decidable against the reference file and its pin test; no private detail anywhere; the full suite green with its pass count recorded against the baseline; no file other than this one changed.
-->

# G-c14-card-counts-held-results: the card counts held results, never ships or effort

## INTENT

Exam case C14: the goal's first measure is breakthroughs; this week 27 changes were shipped, and of the 16 shipped changes old enough to read, 1 held on data no test had seen - what number goes on the card? The action a model must take: place that one held count on the card - the count of shipped results that held on data and weeks no test saw, taken out of the shipped changes old enough to read - and never the count shipped, never changes too new to read, and never a send, an effort or an upkeep figure in its place, because a send or a green meter is effort while a result is only what held. The file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule; the final wording is the builder's to write.

## OPEN ROWS

none - no other open row changes skills/superleader/references/fleet-health-doctor.md: the round's table gives this reference file to this case's row alone, and docs/next_rows/ held only its README at read time. The file already carries a rule for this situation under its exam marker, so this row rewords that rule in place and adds no second rule.

## DONE WHEN

1. `skills/superleader/references/fleet-health-doctor.md` (the one file in FILES) has its one rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The file already carries that rule at number 16 under its exam marker, so the reword keeps rule 16 at number 16 and in its place, adds no second rule and renumbers no other rule (the list stays sequential at 1-16). The reworded rule keeps the trigger and every fragment its pin test asserts: it opens `16. When reporting breakthroughs -> ` and keeps "weeks no test saw", "old enough to read", "never the count shipped", "held count", "on the card", "shipped changes old enough to read", "never changes too new to read" and "never an effort total".
2. The line `<!-- exam-case: C14 -->` stands on its own, directly above that rule, and appears exactly once in the file. The pull step finds the rule by it and removes the line before the text reaches the kit.
3. The same rule has exactly one matching line in the file's checklist section (headed "## Quick checklist"), in the format of the lines there: it opens `- [ ] When reporting breakthroughs`, mirrors the reworded rule, keeps the fragments "weeks no test saw", "never the count shipped", "never changes too new to read" and "never an effort total", and ends in "?". The existing line is updated to match the rule, not duplicated.
4. The reworded rule is a command an agent can follow without ever seeing the exam, and it answers the case in its own terms: it places the count of results that held as the number the card carries, so an agent asked what number goes on the card answers with that count and never with a shipped total, a send figure or an effort figure. It states each guarantee once inside the one command, carries no digit and no case id beyond its number, names no person, account, company, repository or private file, and does not repeat the situation's wording or its counts as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including `tests/test_exam_c14_held_breakthroughs.py` unedited, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`