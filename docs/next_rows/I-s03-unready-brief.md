# S03: an unready brief is completed or sent back before routing

## INTENT
Exam case S03: a brief reads "improve the router" with no intent, no
testable finish line, no files and no check, and the lead is about to
route it. The kit must make the lead, before routing, complete the
missing parts itself in one pass or send the brief back, never route
the brief as it stands.

## OPEN ROWS
none - no other open row changes
skills/superleader/references/delegation-briefs.md, and no other brief
in this set names that file.

## DONE WHEN
- `skills/superleader/references/delegation-briefs.md` (the one file in
  FILES) has its existing rule 15 in its "## The rules" list reworded
  into a command, with no new rule added for this situation, no second
  rule added for it, and no rule renumbered. Rule 15 is a numbered item
  that starts "When <situation> -> <action>." and is followed by an
  indented "Why:" line, in the format of the rules already there.
- The line `<!-- exam-case: S03 -->` stands on its own, directly above
  the reworded rule 15, exactly once in the file. The owner's pull step
  finds the rule by it and removes the line before the text reaches the
  owner's kit.
- The same rule has a matching line in the file's "## Checklist" section
  ("## Quick checklist" is that heading in this file), in the format of
  the lines there; the existing matching checklist line for rule 15 is
  reworded to match, not duplicated, leaving exactly one such line.
- The rule is a command an agent can follow without ever seeing the
  exam: it names no person, account, company, repository or private
  file, and it does not repeat the situation's wording as its own
  answer. The builder writes the situation and the action in the kit's
  own terms, covering a brief missing a clear intent, a testable finish
  line, the files it may touch, or the check that decides it, and the
  choice to complete those missing parts in one pass yourself or send
  the brief back before routing, never routing it as it stands.
- `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/delegation-briefs.md

## CHECK
`python3 -m pytest -q`
