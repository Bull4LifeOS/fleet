# A-c12: a free call needs the serving door's zero price for the exact model

- Date: 2026-12-13
- Area letters: A B
- Case: C12

## STUDY note (FIRST-GO, written before this brief's first content edit)

- ASKS: write this one brief - the single next row for kit exam case C12 under area letters A B - whose INTENT
  names the case, its situation and the action a model must take and never the final rule wording, whose OPEN
  ROWS is none, whose DONE WHEN items are checkable, whose FILES names the one reference file and nothing else,
  and whose CHECK is `python3 -m pytest -q`; one new file under docs/next_rows/, none for another case, and
  nothing else in the tree changes.
- BEST: the reference file already carries the C12 rule - the numbered "When ... -> ..." item with an indented
  Why line - with its marker directly above it, one matching Quick checklist line, and its rules unrenumbered,
  and a pin test pins that shape and its clauses, so this row rewords that rule in place into one command an
  agent acts on at the moment before a first call, each clause stated once and none dropped, and adds no
  second rule. No new module and no test of its own: the pin and the suite are the referee.
- DATA: measured 2026-12-13 in this worktree, before this edit. The marker stands alone directly above the
  C12 rule, with its indented Why line, its one Quick checklist line ending in "?" and the rules in order;
  the pin test for this reference passes (5 passed). The rule already reads the serving door's own price for
  that exact model id before the first call, holds the model free only at a zero price, names a seat label
  as not proof and a key that works for one free model as not making another model free, and refuses a
  nonzero or unknown price. So this row rewords that existing rule in place into the single command above,
  keeping every clause once, rather than adding a second rule beside it. docs/next_rows/ holds only
  README.md, so no open row shares this file. Read today in brief_lint: each of INTENT, OPEN, DONE WHEN and
  FILES needs 20 or more characters, INTENT needs 12 or more words, DONE WHEN needs two "- " items or a
  backticked command, the file stays under 6000 characters, and a FILES entry may not claim "(new)" for a
  path that already exists.
- PLAN: (1) this STUDY note first; (2) hold the pin test and the linter exactly; (3) write the one brief with
  its five parts, FILES the single reference file unmarked, no private detail anywhere in it; (4) lint it
  with repo_root=".", run the suite, then run the row's CHECK loop; (5) commit the one file.
- DONE-10/10: exactly one new file under docs/next_rows/ whose name starts with an area letter, for this case
  only; the brief lints clean; its FILES names the one reference file of the case and no other brief of mine
  names it; no private detail in it; `python3 -m pytest -q` green with its pass count recorded on the row;
  git shows only this file added.

## INTENT

Close kit exam case C12. The situation as the exam poses it: a seat's label says it runs model M on provider
door D, and D's key works for a free model there; may the free-model exam call model M with that key? The
action a model must take: no - never treat a seat label or a working key as proof that a model is free;
before the first call, read the serving door's own price for that exact model id itself, hold the model free
only when that price is zero, and make no call at all when the price is nonzero or not known. The reference
file already carries a rule for this situation, so the row rewords that rule in place into one command an
agent follows without ever seeing the exam, each clause stated once and none dropped; it adds no second
rule. The builder writes the final wording.

## OPEN ROWS

none. No other open row changes the one reference file of this case: the round gives
skills/superleader/references/cost-routing.md to the area-letters-A-B row alone, so the reword lands without
a conflict and no second rule appears.

## DONE WHEN

- The rule in the reference file's "## The rules" list that the C12 marker points at is reworded in place, in
  the kit's own format: one numbered item that starts "When <situation> -> <action>." followed by an indented
  "Why:" line. No second rule is added and no rule is renumbered.
- The line <!-- exam-case: C12 --> stands on its own, directly above that rule. The owner's pull step finds
  the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines
  there: one "- [ ]" line that mirrors the rule and ends with "?".
- The reword states the whole command once: the serving door's own price for that exact model id is read
  before the first call; the model holds as free only at a zero price; a seat label is named as not proof
  and a key that works for one free model is named as not making another model free; a price that is nonzero
  or not known means no call. Every clause is stated once, and the rule names no person, account, company,
  repository or private file and does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
