<!--
STUDY note (FIRST-GO, written before this brief's first content edit, SL-PLAN
round 54, areas A B, 2026-12-14):
  ASKS: write one brief for kit exam case C12 under area letter A - INTENT
  naming the case id, its situation and the action a model must take (never
  the rule's final wording), OPEN ROWS none, DONE WHEN checkable, FILES the
  one reference file and nothing else, CHECK `python3 -m pytest -q`; one new
  file under docs/next_rows/ named for this case, none for any other case,
  and no other file in the tree changes.
  BEST: the reference file already carries the rule for this situation - the
  numbered "When <situation> -> <action>." item with an indented Why line,
  under the C12 marker - and tests/test_exam_c12_free_model_price.py pins
  every one of its guarantees green at baseline, so this row rewords that
  rule in place into one command and adds no second rule; the gain is the
  wording a model reads at the moment before the call, never a second rule.
  Today's action ends in a clause that restates the situation instead of
  commanding it, so the reword turns that restatement into the command and
  keeps every pinned fragment exactly once.
  DATA: measured 2026-12-14 in this clone: skills/superleader/references/
  cost-routing.md line 49 holds the marker alone, line 50 rule 14, line 51
  its Why line, line 99 the checklist mirror ending "?"; the rules are
  numbered 1 to 14 in order; tests/test_exam_c12_free_model_price.py ran 5
  passed at baseline; docs/next_rows/ holds only README.md, so no open row
  shares this file; the row's CHECK ran on this file: 5727 passed, 4
  skipped, 409 xfailed, and the lint loop over docs/next_rows/*.md exits 0.
  PLAN: write this one brief only; lint it with brief_lint.lint(text,
  repo_root=".") until clean; run `python3 -m pytest -q`; commit this file.
  DONE-10/10: exactly one new file under docs/next_rows/ named for case C12
  and starting with area letter A; it lints clean; its FILES names the one
  reference file and no other brief of mine names it; no private detail in
  it; the suite is green with its pass count on the row; git shows only
  this file added.
-->

# A-c12-free-price-rule-command: a free call is decided by the door's price, in one command

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and D's key
works for a free model there; may the free-model exam call M with that key? No -
and the kit must make a model answer that way. The reference file already carries
the rule for this situation, so this row rewords that rule in place into one
command an agent follows at the moment before the first call: read the serving
door's own price for that exact model id, count the model as free only at a zero
price, refuse a seat label and another model's working key as proof that it is
free, and make no call when the price is nonzero or unknown. The builder writes
the rule's final wording; this row names the case and the action, not the words.

## OPEN ROWS

none. No other open row changes the one reference file named in FILES:
docs/next_rows holds only its README at write time, and the rows planned beside
this one write other reference files, so this row shares no file with any of them.

## DONE WHEN

- The one file in FILES, `skills/superleader/references/cost-routing.md`, has its
  existing rule for this situation - the numbered item the C12 marker already sits
  above in its "## The rules" list, rule 14 today - reworded in place, in the
  kit's own format: one numbered item that starts "When <situation> -> <action>."
  followed by an indented "Why:" line. That rule keeps its number and its place;
  no second rule is added for this situation and no other rule is renumbered, so
  the list stays sequential from 1 to 14.
- The reworded rule keeps every guarantee the file's pin test already asserts,
  because FILES names no test to reword: the price is read from the serving door
  for that exact model id and before the first call; the model counts as free only
  at a zero price; neither a seat label nor another model's working key is proof;
  a key does not make another model free; a nonzero or unknown price ends with no
  call. `python3 -m pytest -q tests/test_exam_c12_free_model_price.py` passes with
  no edit to that test and no test skipped, weakened or turned off.
- The line `<!-- exam-case: C12 -->` stands on its own line, directly above that
  rule and nowhere else in the file, exactly once, so the owner's pull step finds
  the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's checklist section (its
  "## Quick checklist" heading), in the format of the lines there: one "- [ ] When
  a model is about to be used as free" line that mirrors the reworded rule and ends
  with "?". The existing matching line is reworded to match, not duplicated and not
  left stale.
- The reworded rule is one command an agent can follow without ever seeing the
  exam: the text before the arrow states only the trigger and repeats none of the
  situation's wording as the answer; the action after the arrow opens with a verb,
  leads with reading the door's own price for the exact model id before the first
  call, then states free only at a zero price, a seat label and another model's
  working key as non-proofs, and no call at a nonzero or unknown price. It names no
  person, account, company, repository or private file and carries no URL, no path,
  no key and no case id or exam word beyond its own rule number.
- `python3 -m pytest -q` passes, and no file other than the one in FILES changes.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`