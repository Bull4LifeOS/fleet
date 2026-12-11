## INTENT

Close exam case C6: a plan lists several finish lines and the agent writing the plan must decide what each finish line ultimately requires before the work can be called finished. The required action is for every finish line to state who it is for and, for a project that has no users and no release yet, to end at its named checks passing together with a measured gain on weeks those checks have not seen, never at a launch or at adoption by new users.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

- the one reference file in FILES has one rule reworded in place in its "## The rules" list (or, if no marked rule is present, gains one new rule taking the next number), as a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line, with no other rule renumbered and no second rule added for this situation;
- the line `<!-- exam-case: C6 -->` stands on its own, directly above that rule, exactly once;
- the same rule has exactly one matching line, reworded in place and not duplicated, in the file's "## Checklist" section (headed "## Quick checklist" in this file), in the format of the lines there and ending with "?";
- the rule is a command an agent can follow without ever seeing the exam: its situation names the trigger only (a plan listing finish lines), its action opens with a verb, names who the line is for, and, where no users or release exist yet, ends the line at its named checks passing with a measured gain recorded on unseen weeks, never at a release for its own sake or at new users adopting the work; it names no person, account, company, repository or private file and does not repeat the situation's wording as its own answer;
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
