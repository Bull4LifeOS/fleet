# C12: a working key never proves a model is free

## INTENT

Case C12: a seat label says model M runs on provider door D, and D's
key works for a free model there, so a caller asks whether M may be
called as free with that key. The kit must make the agent check the
serving door's own pricing for that exact model before any first call,
refuse to treat a label or another model's working key as proof of a
zero price, and withhold the call whenever that price is not known to
be zero.

## OPEN ROWS

none - no other open row changes this reference file.

## DONE WHEN

- `skills/superleader/references/cost-routing.md` has its existing C12
  rule reworded in place in its "## The rules" list (no second C12 rule
  added): one numbered item that starts "When <situation> -> <action>."
  followed by an indented "Why:" line, keeping number 14, with rules
  1-14 present in order and no other rule renumbered.
- The line <!-- exam-case: C12 --> stands on its own, directly above
  that rule, exactly once in the file.
- The same rule has one matching line in the file's "## Quick
  checklist" section, in the format of the lines there.
- The reworded rule is a command an agent can follow without ever
  seeing the exam: it names no person, account, company, repository or
  private file, and it does not repeat the situation's wording as its
  own answer.
- `python3 -m pytest -q` passes.

## FILES

skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
