# I-s03: unready briefs are not routed

## INTENT

Exam case S03: a lead is about to route a brief that carries only a vague goal, with no intent, no done-when, no files and no check. The kit must make the lead stop before routing, supply every missing part in one pass or send the brief back to be completed, and hand it over only once it is ready and checkable.

## OPEN ROWS

none - no other open row changes this reference file; other planner rows own different reference files.

## DONE WHEN

1. The one reference file in FILES has its existing rule for this situation (rule 15) reworded in place in its "## The rules" list into one command in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. No second rule is added and no other rule is renumbered. The reworded rule still requires refusing to route the brief as it stands, and completing every missing intent, done-when, files and check in one pass or sending the brief back, all before routing.
2. The line <!-- exam-case: S03 --> stands on its own, directly above that rule, exactly once.
3. The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there (`- [ ] ...?`), reworded to match the rule rather than duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: the part before the arrow names the trigger only, the action opens with a verb, the rule names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
