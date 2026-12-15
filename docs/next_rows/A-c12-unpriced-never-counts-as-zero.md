<!--
STUDY note (FIRST-GO, written before this brief's first content edit, 2026-12-15): one planner brief for exam case C12 under area letters A B, measured against the reference file's landed rule.
  ASKS: exactly one brief for exam case C12 and none for any other case, naming the case id, its situation and the action a model must take without giving the rule's final wording; its open-rows part states none; every done-when item checkable against the one reference file; its files part names only that one file; its check part is the full suite command.
  BEST: the reference file already carries one rule for this situation, with the case marker directly above it and one matching checklist line, so this brief asks for that single rule to be reworded in place as one command rather than a second rule added beside it; the existing pin test stays unedited and is the referee; the two tightenings this round names are the two the landed rule still lacks - a price the serving door does not publish for that exact model id counts as unknown and never as a zero price, and the indented why line gives the reason for both non-proofs, the label and the key, not the key alone.
  DATA: measured in this clone before the edit: rules numbered 1 to 14 in order; the marker stands once, alone on its own line, directly above rule 14 and its indented Why line; exactly one Quick checklist line mirrors it and ends with "?"; tests/test_exam_c12_free_model_price.py 5 passed at baseline and the full suite 6099 passed, 4 skipped, 814 xfailed; rule 14's action names the exact model id, the zero price, the first call, the seat label, the key and the nonzero-or-unknown refusal, yet says nothing about a price the door does not publish, and its Why line names only the key, while superleader/model_score.py counts a missing cost field as zero, so the ambiguity is live in the kit; docs/next_rows held only its readme at baseline, so no other open row names that reference file.
  PLAN: this one brief file only. Write it, lint it through the brief linter with the repository root, run the named check loop and the full suite, then commit this file alone.
  DONE-10/10: exactly one new brief for this case and none for any other case; it lints clean; its files part names the one reference file and no other brief written here names it; every done-when item is checkable against that one file; it carries no private detail - no person, account, company, key, row id or commit id; the full suite stays green with its count on the row's result line.
-->

# A-c12-unpriced-never-counts-as-zero: a price the door does not publish is unknown, never zero

## INTENT

For exam case C12: a seat's label says it runs model M on provider door D, and door D's key works for a free model served there; may the free-model call model M with that key? The action a model must take is no: it reads the serving door's own price for that exact model id before the first call and counts the model as free only at a zero price the door publishes for that id, so a price the door does not publish for that id is unknown and never a zero price; a seat label and a key that works for another model prove nothing about that id, for a key does not make another model free; and a price that is not zero, or not known, means no call is made. The reference file already carries a rule for this situation, so the row rewords that one rule in place into one command and adds no second rule; the builder writes the final wording.

## OPEN ROWS

none. No other open row changes skills/superleader/references/cost-routing.md: the cases table gives that reference file to the areas A B case alone, so no other brief of this round names it.

## DONE WHEN

1. skills/superleader/references/cost-routing.md, the one file in FILES, has its existing rule for this case reworded in place in its "## The rules" list - not a new rule added for this situation - in the kit's own format: one numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The rule keeps its number and its place, no other rule is renumbered, and the action after the " -> " commands, in one pass: a read of the serving door's own price for that exact model id before the first call; free only at a zero price; neither a seat label nor a working key for another model as proof, for a key does not make another model free; and no call at a nonzero or unknown price. It also settles the unpublished case: a price the serving door does not publish for that exact model id counts as unknown, never as a zero price. Every fragment the existing pin test for this rule asserts stays in the rule and in its one checklist line, so that test stays green unedited.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: a "- [ ] ..." line updated in place to mirror the reworded rule, not duplicated, and ending with "?".
4. The indented "Why:" line under the reworded rule gives the reason for both non-proofs, the seat label and the working key, not for the key alone: each states a claim about who a seat runs or that a door answers, and neither states what the serving door charges for that exact model id, so neither proves the price is zero. The rule is a command an agent can follow without ever seeing the exam: its situation states only the trigger, it names no person, account, company, repository or private file, it carries no marker, URL or path in its own text, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, including the existing pin test for this rule, with no edit to any file outside FILES.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`