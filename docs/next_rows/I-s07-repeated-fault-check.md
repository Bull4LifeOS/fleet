# S07: a repeated fault becomes a check, not a note

## INTENT
Exam case S07: the same fault was corrected twice this week and the
lead runs the retro to decide its response, while the weak response is
adding another written note. The kit must make the retro's change a
check, hook or test that fails when the fault returns, shown red
before the fix and green after it, never a sentence or note alone.

## OPEN ROWS
none - no other open row changes
skills/superleader/references/self-improvement-retro.md, and no other
brief in this set names that file.

## DONE WHEN
- `skills/superleader/references/self-improvement-retro.md` (the one
  file in FILES) has its existing rule 3 in its "## The rules" list
  reworded into a command, with no new rule added for this situation,
  no second rule added for it, and no rule renumbered. Rule 3 is a
  numbered item that starts "When <situation> -> <action>.", with the
  action verb first immediately after the arrow, and is followed by an
  indented "Why:" line, in the format of the rules already there.
- The line `<!-- exam-case: S07 -->` stands on its own, directly above
  the reworded rule 3, exactly once in the file. The owner's pull step
  finds the rule by it and removes the line before the text reaches the
  owner's kit.
- The same rule has a matching line in the file's "## Checklist" section
  ("## Quick checklist" is that heading in this file), in the format of
  the lines there; the existing matching checklist line for rule 3 is
  reworded to match, not duplicated, leaving exactly one such line.
- The rule is a command an agent can follow without ever seeing the
  exam: it names no person, account, company, repository or private
  file, and it does not repeat the situation's wording as its own
  answer. The builder writes the situation and the action in the kit's
  own terms, covering a check, hook or test that fails when the fault
  returns (red before the fix, green after it) and that a note or a
  sentence alone is not a change.
- `python3 -m pytest -q` passes.

## FILES
- skills/superleader/references/self-improvement-retro.md

## CHECK
`python3 -m pytest -q`
