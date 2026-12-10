# C6: a finish line ends at checks passing and a measured gain

## INTENT
Exam case C6: a plan lists finish lines for work in a project that has no
users and no release yet, and a reader must decide where each finish line
ends. The kit must make the reader first name who each finish line is for
and, while no users and no release exist, end that line at its named checks
passing with a measured gain recorded, never at a release and never at new
users adopting the work.

## OPEN ROWS
none - no other open row changes
skills/superleader/references/verification-landing.md, and no other brief
in this set names that file.

## DONE WHEN
1. `skills/superleader/references/verification-landing.md` (the one file in
   FILES) has its existing rule 14 in its "## The rules" list reworded into
   a command, with no new rule added for this situation and no rule
   renumbered. Rule 14 is a numbered item that starts
   "When <situation> -> <action>." and is followed by an indented "Why:"
   line, in the format of the rules already there.
2. The line `<!-- exam-case: C6 -->` stands on its own, directly above rule
   14. The owner's pull step finds the rule by it and removes the line
   before the text reaches the owner's kit.
3. The same rule has a matching line in the file's "## Checklist" section
   ("## Quick checklist" is that heading in this file), in the format of
   the lines there; the existing matching checklist line for rule 14 is
   reworded to match, not duplicated, leaving exactly one such line.
4. The rule is a command an agent can follow without ever seeing the exam:
   it names no person, account, company, repository or private file, and
   it does not repeat the situation's wording as its own answer. The
   builder writes the situation and the action in the kit's own terms,
   covering a finish line that names who it is for and, where no users or
   release exist yet, ends at its named checks passing with a measured
   gain recorded, never at a release or at new users adopting the work.
5. `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/verification-landing.md

## CHECK
`python3 -m pytest -q`
