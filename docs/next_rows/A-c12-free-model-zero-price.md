<!--
STUDY note (FIRST-GO, written before this brief's first content edit):
ASKS: one planner brief for exam case C12 under area letters A B; its intent names the case, the situation and the action a model must take without giving the final rule wording; its open-rows part says none; its done-when items are checkable; its files part names only the one reference file for this case; its check is the full suite command.
BEST: the reference file already carries a rule for this situation in its rules list, with the case marker directly above it and one matching checklist line, so this brief asks for that rule to be reworded in place into one command instead of a second rule beside it; the existing pin test for the rule is the referee and stays unedited.
DATA: measured in this clone before the edit: the reference file's rules run 1 to 14 with the case marker alone above rule 14 and one matching line in its quick checklist; the existing pin test asserts the marker sits directly above that rule with its indented why line, the exact-model-id zero-price before-first-call check, the label and key non-proofs, the nonzero-or-unknown refusal and one matching checklist line; the next-rows folder held only its readme, so no other open row names this reference file.
PLAN: write this one brief only; keep its files part to the single reference file; lint it through the brief linter with the repository root, run the named check loop and the full suite through the checker, then commit this file alone.
DONE-10/10: exactly one new brief file for this case and none for any other case; the brief lints clean; its files part names the one reference file and no other brief from this round names it; no private detail in it; the full suite green with its count recorded on the row.
-->

# A-c12-free-model-zero-price: a free call needs the serving door's own zero price for that exact model id

## INTENT

Close exam case C12. The situation: a seat's label says it runs model M on provider door D, and D's key works for a free model there; may a free-model call use that key for model M? The action a model must take is no: a seat label never proves a model is free, and a key that works for one free model on a door does not make another model on that door free, so a model counts as free only when the door that serves it prices that exact model id at zero, checked before the first call, and when that price is not zero or not known there is no call. The reference file already carries a rule for this situation, so the row rewords that one rule into a single command and adds no second rule; the builder writes the final wording.

## OPEN ROWS

none. No other open row changes skills/superleader/references/cost-routing.md: the cases table gives that one reference file to the areas A B case alone, so no other brief of this round names it.

## DONE WHEN

1. skills/superleader/references/cost-routing.md (the one file in FILES) has one rule reworded in place in its "## The rules" list - the reworded branch, not a new rule added for this situation - in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The existing rule keeps its number and place (a new rule would have taken the next number; none is taken here), no other rule is renumbered, and the reworded rule states each clause once as a command whose action follows the " -> ", keeping the exact-model-id zero-price check before the first call, the label and key non-proofs, and the nonzero-or-unknown refusal the existing pin test asserts.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: a "- [ ] ..." line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match the reworded rule, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository or private file, it carries no marker, URL or path, and it does not repeat the situation's wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including the existing pin test for this rule with no edit to any file outside FILES.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
