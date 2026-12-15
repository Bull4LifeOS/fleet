# A-c12: a model is free only at the serving door's own zero price

## STUDY note (FIRST-GO, written before this brief's first content edit)

The named study-door check file is absent in this checkout, so this note ships
inside the row's only file, as the landed planner-brief precedent does.

- ASKS: write this one brief - the single next row for kit exam case C12 under
  area letters A B - whose opening part names the case, its situation and the
  action a model must take and never the final rule wording, whose open-rows
  part is none, whose done-when items are checkable, whose files part names
  the one reference file and nothing else, and whose check is
  `python3 -m pytest -q`; one new file under docs/next_rows/, none for
  another case, and nothing else in the tree changes.

- BEST: the reference file already carries a rule for this situation - the
  numbered item with an indented Why line, its marker directly above it, one
  matching checklist line, and the rules unrenumbered - so this row rewords
  that rule in place into one command and adds no second rule. No new module
  and no test of its own: the existing pin and the suite are the referee.

- DATA: measured in this worktree before writing. The marker stands once,
  directly above the rule, which is followed by its indented Why line; one
  checklist line mirrors it and ends with "?"; the pin test for this case
  passes with 5 tests. docs/next_rows/ holds only README.md, so no open row
  shares this file. Read in the brief linter: each required part needs 20 or
  more characters, the opening part needs 12 or more words, the done-when
  part needs at least two checkable lines, the file stays under 6000
  characters, and a files entry may not claim "(new)" for a path that
  already exists.

- PLAN: (1) this STUDY note first; (2) write the one brief with its parts in
  order, the files part naming the single reference file unmarked; (3) lint
  it with the repository root given, run the suite, then run the check loop;
  (4) commit the one file only.

- DONE-10/10: exactly one new file under docs/next_rows/ whose name starts
  with an area letter, for this case only; the brief lints clean through the
  brief linter with the repository root given; its files part names the one
  reference file of the case and no other brief of mine names it; no private
  detail in it (no people, accounts, companies, keys, or board or commit
  ids); `python3 -m pytest -q` green with its pass count recorded on the
  row; the tree shows only this file added by this row.

## INTENT

Close kit exam case C12. The situation as the exam poses it: a seat's label
says it runs one model on a provider door, and that door's key works for a
different free model there; may a free-model call use that key for the
labelled model? The action a model must take: no - a label and a key that
works elsewhere prove reach, never price. Before any first call, read the
price the serving door itself sets for that exact model id; hold the model
as free only while that price is zero; make no call when the price is
nonzero or cannot be known. The reference file already carries a rule for
this situation, so the row rewords that rule in place into one command an
agent follows without ever seeing the exam, and adds no second rule. The
builder writes the final wording.

## OPEN ROWS

none. No other open row changes the one reference file of this case: the
round gives skills/superleader/references/cost-routing.md to the
area-letters-A-B row alone, so the reword lands without a conflict and no
second rule appears.

## DONE WHEN

- The one reference file gains no second rule for this situation: its rule
  for the case is reworded in place in its "## The rules" list, in the kit's
  own format - one numbered item that starts "When <situation> -> <action>."
  followed by an indented "Why:" line - keeping its number and place, with
  no other rule renumbered.
- The line <!-- exam-case: C12 --> stands on its own, directly above that
  rule. The owner's pull step finds the rule by it and removes the line
  before the text reaches the owner's kit.
- The same rule has a matching line in the file's checklist section, in the
  format of the lines there: exactly one "- [ ]" line that mirrors the rule
  and ends with "?".
- The rule is a command an agent can follow without ever seeing the exam:
  it covers reading the serving door's own price for the exact model id
  before the first call, free only at a zero price, a seat label and a key
  working for another model as no proof, and no call at a nonzero or
  unknown price. It names no person, account, company, repository or
  private file, and it does not repeat the situation's wording as its own
  answer.
- `python3 -m pytest -q` passes.

## FILES

skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
