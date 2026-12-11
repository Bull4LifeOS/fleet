## INTENT

Close exam case C13: the goal lives on the board together with its title and its rule lines, while a page tool presents that same goal under a shorter title written inside the tool's own code. The required action is that every fact shown to a reader, including a goal's title and its rules, is fetched from its single home source at the moment it is shown, and any stored copy that disagrees with that source is deleted and replaced by a live read instead of being edited by hand to match.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

- the one reference file in FILES has one rule reworded in place in its "## The rules" list (or, if no marked rule is present, gains one new rule taking the next number), as a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line, with no other rule renumbered and no second rule added for this situation;
- the line `<!-- exam-case: C13 -->` stands on its own, directly above that rule, exactly once;
- the same rule has exactly one matching line, reworded in place and not duplicated, in the file's "## Checklist" section (headed "## Quick checklist" in this file), in the format of the lines there and ending with "?";
- the rule is a command an agent can follow without ever seeing the exam: its action opens with a verb and commands every tool that shows a fact to a reader, including a goal's title and rule lines, to read that fact from its one home source each time it is shown, to never carry a copy in the displaying tool, and to remove any copy that disagrees with its source instead of editing the copy by hand to match; it names no person, account, company, repository or private file and does not repeat the situation's wording as its own answer;
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/memory-playbook.md

## CHECK

`python3 -m pytest -q`
