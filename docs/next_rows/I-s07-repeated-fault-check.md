# Planner brief: exam case S07 — a fault corrected twice gets a check shown red then green

## INTENT
Exam case S07: the same fault was corrected twice this week and the lead runs the retro; the change it makes must be a check, hook or test that is shown red before the fix and green after it, never a sentence or a note written into a file alone, and the rule's first words must be the action. This states the situation and the required action, not the rule's final wording; the builder writes that.

## OPEN ROWS
none — no other open row changes skills/superleader/references/self-improvement-retro.md; my other brief in this row names skills/superleader/references/delegation-briefs.md only.

## DONE WHEN
1. skills/superleader/references/self-improvement-retro.md keeps one numbered "## The rules" list: rules 1 to 12 stay in order, none is renumbered, there is no second rule for this situation, and rule 3 is one numbered item that starts "When <situation> -> <action>." with an indented "Why:" line under it.
2. The line `<!-- exam-case: S07 -->` stands on its own directly above rule 3, exactly once in the file and nowhere else.
3. The file's "## Quick checklist" section carries exactly one "- [ ] ...?" line mirroring rule 3 — it names check, hook or test, red before and green after, and never only a note — and that line ends in "?".
4. Rule 3 is a command an agent can follow without ever seeing the exam: the text before "->" is the trigger only ("the same fault is corrected again"), the text after it opens with a verb that ships a check failing when the fault returns (shown red then green), and the rule names no person, account, company, repository or private file and carries no case id or exam marker.
5. `python3 -m pytest -q` passes for the whole suite.

## FILES
- skills/superleader/references/self-improvement-retro.md

## CHECK
`python3 -m pytest -q`
