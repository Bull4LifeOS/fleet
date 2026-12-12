# I-s07: a repeated fault gets a check, not a note

## INTENT

Exam case S07 - the same fault was corrected twice this week and a
retro is deciding its response, while the weak response is another
written note; the kit must make the retro's change a check, hook or
test that is shown red before the fix and green after it, never a
sentence or a note written into a file.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

- The one file in FILES gains one new rule, or has one rule reworded, in
  its "## The rules" list, in the kit's own format: a numbered item that
  starts "When <situation> -> <action>." followed by an indented "Why:"
  line. A new rule takes the next number; no other rule is renumbered.
- The line <!-- exam-case: S07 --> stands on its own, directly above that
  rule.
- The same rule has a matching line in the file's "## Checklist" section,
  in the format of the lines there.
- The rule is a command an agent can follow without ever seeing the exam:
  it names no person, account, company, repository or private file, and it
  does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`
