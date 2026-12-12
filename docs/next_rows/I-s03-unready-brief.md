# I-s03: an unready brief must not be routed as it stands

## INTENT

Exam case S03 - a lead is about to route a vague brief that carries only a
goal such as "improve the router", with no intent, no checkable done-when,
no files and no check; the kit must make the lead stop before routing,
complete every missing part in one pass or send the brief back unrouted,
so that no agent starts work from an uncheckable ask.

## OPEN ROWS

none - no other open row changes
skills/superleader/references/delegation-briefs.md.

## DONE WHEN

- The one file in FILES has exactly one existing rule reworded in place in
  its "## The rules" list (the existing rule for this situation, rule 15,
  reworded into a command; no second rule added and no other rule
  renumbered): a numbered item that starts "When <situation> -> <action>."
  followed by an indented "Why:" line.
- The line <!-- exam-case: S03 --> stands on its own, directly above that
  rule, exactly once in the file.
- The same rule has exactly one matching line in the file's checklist
  section ("## Quick checklist" in this file), in the format of the lines
  there.
- The rule is a command an agent can follow without ever seeing the exam:
  it names no person, account, company, repository or private file, and it
  does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
