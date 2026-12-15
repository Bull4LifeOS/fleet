<!--
STUDY note (FIRST-GO, written before this brief's first content edit):
ASKS: one planner brief for exam case C12 under area letters A B; the intent part names the case, its situation and the action a model must take, without giving the final rule wording; the open-rows part states none; every done-when item is checkable; the files part names only the one reference file for this case; the check part is the full suite command.
BEST: the reference file already carries a rule for this situation in its rules list, the case marker directly above it and one matching checklist line, so this brief asks for that rule to be reworded in place as one command rather than a second rule added beside it; the existing pin test for the rule is the referee and stays unedited.
DATA: measured in this clone before the edit: the reference file's rules run 1 to 14 in order, the case marker stands once directly above rule 14 followed by its indented why line, one matching line sits in its quick checklist, and the pin test for the rule passed 5 tests at baseline; the next-rows folder held only its readme, so no other open row names this reference file.
PLAN: write this one brief only, with the files part naming the single reference file; lint it through the brief linter with the repository root, run the named check loop and the full suite through the checker, then commit this file alone.
DONE-10/10: exactly one new brief file for this case and none for any other case; the brief lints clean; its files part names the one reference file and no other brief written here names it; it carries no private detail; the full suite is green with its count recorded on the row.
-->

# A-c12-zero-price-before-first-call: a free model needs its serving door's own zero price

## INTENT

For exam case C12: a seat is labelled as running one model on a provider door, and that door's key is known to work for a free model served there; may a free-model run call the labelled model with that same key? A model must take the action no, and must not let either the seat label or the working key settle the question. A model counts as free only when the door serving that exact model id prices it at zero, and that price is checked before the first call; a nonzero price, or a price that cannot be read, means the call is not made. The reference file already has a rule for this case, so the row rewords that single rule into one command and adds no second one; the builder writes the final wording.

## OPEN ROWS

none. No other open row changes skills/superleader/references/cost-routing.md: the cases table gives that reference file to the areas A B case alone, so no other brief of this round names it.

## DONE WHEN

1. skills/superleader/references/cost-routing.md, the one file in FILES, has its existing rule for this case reworded in place in its "## The rules" list, not a new rule added for this situation, in the kit's own format: one numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The rule keeps its number and its place, no other rule is renumbered, and the reworded rule states, as a command after the " -> ", the exact-model-id price check before the first call, free only at a zero price, a seat label and another model's working key as non-proofs (a key does not make another model free), and no call at a nonzero or unknown price, as the existing pin test asserts.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: a "- [ ] ..." line mirroring the reworded rule and ending with "?". The existing matching line is updated to mirror the reworded rule, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, it carries no marker, URL or path in its own text, and it does not repeat the situation's wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including the existing pin test for this rule, with no edit to any file outside FILES.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
