# Planner brief: exam case S03 — an unready brief is completed or sent back before routing

## INTENT
Exam case S03: a brief reads "improve the router" with no done-when, no files and no check while the lead is about to route it; the lead must refuse to route an unready brief, complete every missing part itself in one pass, run the brief lint until it reports no problem, record the decision with its evidence, or send the brief back to be completed — all of it before routing. This states the situation and the required action, not the rule's final wording; the builder writes that.

## OPEN ROWS
none — no other open row changes skills/superleader/references/delegation-briefs.md; my other brief in this row names skills/superleader/references/self-improvement-retro.md only.

## DONE WHEN
1. skills/superleader/references/delegation-briefs.md keeps one numbered "## The rules" list: rules 1 to 15 stay in order, none is renumbered, there is no second rule for this situation, and rule 15 is one numbered item that starts "When <situation> -> <action>." with an indented "Why:" line under it.
2. The line `<!-- exam-case: S03 -->` stands on its own directly above rule 15, exactly once in the file and nowhere else.
3. The file's "## Quick checklist" section carries exactly one "- [ ] ...?" line mirroring rule 15 — it names intent, finish line, files and check — and that line ends in "?".
4. Rule 15 is a command an agent can follow without ever seeing the exam: the text before "->" is the trigger only ("a brief is about to be handed to another agent"), the text after it opens with a verb that refuses to route and then completes every missing part in one pass or sends the brief back, and the rule names no person, account, company, repository or private file and carries no case id or exam marker.
5. `python3 -m pytest -q` passes for the whole suite.

## FILES
- skills/superleader/references/delegation-briefs.md

## CHECK
`python3 -m pytest -q`
