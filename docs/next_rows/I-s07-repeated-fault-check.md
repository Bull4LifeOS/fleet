# I-s07: a repeated fault gets a check, not a note

## INTENT

Exam case S07: the same fault was corrected twice this week and the lead is running the retro, while the weak response is writing another sentence or note into a file. The kit must make the retro's change a check, hook or test that fails when the fault returns, shown failing before the fix and passing after it, with the change and its evidence recorded.

## OPEN ROWS

none - no other open row changes this reference file; other planner rows own different reference files.

## DONE WHEN

1. The one reference file in FILES has its existing rule for this situation (rule 3) reworded in place in its "## The rules" list into one command in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. No second rule is added and no other rule is renumbered. The reworded rule still requires adding a check, hook or test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, recording the change and its evidence, and states that a sentence written into a file alone is not a change.
2. The line <!-- exam-case: S07 --> stands on its own, directly above that rule, exactly once.
3. The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there (`- [ ] ...?`), reworded to match the rule rather than duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: the part before the arrow names the trigger only, the action opens with a verb, the rule names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`
