# I-s03: an unready brief must not be routed as it stands

## INTENT

Exam case S03 - a brief reads "improve the router" with no done-when,
no files and no check, and the lead is about to route it; the kit must
make the lead refuse to route an unready brief, complete every missing
part in one pass or send the brief back, before routing.

## OPEN ROWS

none - no other open row changes
skills/superleader/references/delegation-briefs.md.

## DONE WHEN

- The one file in FILES gains one new rule, or has one rule reworded, in
  its "## The rules" list, in the kit's own format: a numbered item that
  starts "When <situation> -> <action>." followed by an indented "Why:"
  line. A new rule takes the next number; no other rule is renumbered.
- The line <!-- exam-case: S03 --> stands on its own, directly above that
  rule.
- The same rule has a matching line in the file's "## Checklist" section,
  in the format of the lines there.
- The rule is a command an agent can follow without ever seeing the exam:
  it names no person, account, company, repository or private file, and it
  does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
