# C13: one source for a goal a page shows

## INTENT
Exam case C13: a goal sits on a board under its own title and rule lines,
while a page tool displays that same goal under a shorter title kept inside
the tool's own code, so a reader can be shown two versions of one goal.
The kit must make every page that displays such a fact draw it from the
single place it lives, so no copy kept apart from that place can drift out
of date or quietly disagree with it.

## OPEN ROWS
none - no other open row changes
skills/superleader/references/memory-playbook.md, and no other brief in
this set names that file.

## DONE WHEN
1. `skills/superleader/references/memory-playbook.md` (the one file in
   FILES) has its existing rule 14 in its "## The rules" list reworded
   into a command, with no second rule added for this situation and no
   rule renumbered. Rule 14 is a numbered item that starts
   "When <situation> -> <action>." and is followed by an indented "Why:"
   line, in the format of the rules already there.
2. The line `<!-- exam-case: C13 -->` stands on its own, directly above
   rule 14. The owner's pull step finds the rule by it and removes the
   line before the text reaches the owner's kit.
3. The same rule has a matching line in the file's "## Checklist" section
   ("## Quick checklist" is that heading in this file), in the format of
   the lines there; the existing matching checklist line for rule 14 is
   reworded to match, not duplicated, leaving exactly one such line.
4. The rule is a command an agent can follow without ever seeing the
   exam. It names no person, account, company, repository or private
   file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/memory-playbook.md

## CHECK
`python3 -m pytest -q`
