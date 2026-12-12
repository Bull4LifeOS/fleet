# I-s07: a repeated fault gets a check, not a note

## INTENT

Exam case S07 - the same fault was corrected twice this week and a retro
is deciding its response, while the weak response is to write another
note; the kit must make the retro's change a check, hook or test that is
shown failing on that fault before the fix and passing after it, and that
fails again if the fault returns, never a sentence or a note alone.

## OPEN ROWS

none - no other open row changes
skills/superleader/references/self-improvement-retro.md.

## DONE WHEN

- The one file in FILES has exactly one existing rule reworded in place in
  its "## The rules" list (the existing rule for this situation, rule 3,
  reworded into a command; no second rule added and no other rule
  renumbered): a numbered item that starts "When <situation> -> <action>."
  followed by an indented "Why:" line.
- The line <!-- exam-case: S07 --> stands on its own, directly above that
  rule, exactly once in the file.
- The same rule has exactly one matching line in the file's checklist
  section ("## Quick checklist" in this file), in the format of the lines
  there.
- The rule is a command an agent can follow without ever seeing the exam:
  it names no person, account, company, repository or private file, and it
  does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`
