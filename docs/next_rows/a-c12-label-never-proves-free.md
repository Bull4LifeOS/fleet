<!--
STUDY note (FIRST-GO, written before this row's first content edit):
ASKS: One planner brief for exam case C12 (areas A and B): a seat label never proves a model is free, and a model counts as free only when the door that serves it prices that exact model id at zero, checked before the first call; on a nonzero or unknown price, no call. The reference file already carries a rule for this situation, so the row rewords that rule in place and adds no second rule.
BEST: The landed sibling pattern (the round-27 brief for this same case in this directory's history, and the pin test it left): reword the existing rule in place, keep every fragment the existing pin test asserts, keep the marker directly above the rule exactly once, keep one matching checklist line, and hold the brief to the one reference file.
DATA: Read today: skills/superleader/references/cost-routing.md rule 14 already commands the zero-price check of the exact model id before the first call, says a label or a key "does not make another model free", and refuses a nonzero or unknown price; its marker stands directly above it once and one matching line sits in its checklist section. Gap measured today in tests/test_exam_c12_free_model_price.py: the pin asserts eight fragments (exact model id, zero price, before the first call, label, key, does not make another model free, nonzero or unknown, do not call) but neither explicit statement this case needs - that a label never proves a model is free, including the labelled model itself, and that a model counts as free only when the serving door prices it at zero. Both are implied today, neither is stated. No other open row changes this file.
PLAN: Write this one brief only, with FILES held to the reference file; run the brief lint on it, then the full suite. The builder rewords rule 14 in place to state both missing statements while keeping every pinned fragment.
DONE-10/10: one brief file named for the area letter and the case, with this study note at its top; lint clean with no problems; every done-when line checkable against the reference file; files limited to the one reference file; no private detail, row id, commit id or home path anywhere; the full suite green with its pass count on this row.
-->

# A-c12-label-never-proves-free: a label never proves a model is free

## INTENT

Exam case C12: a seat's label says it runs one model on a provider door, and that door's key works for a free model there; may a free-model call use that key for the labelled model? The model must answer no: a label never proves a model is free, not even the labelled one, and a key that works for one free model proves access only, so a model counts as free only when the door that serves it prices that exact model id at zero, checked before the first call, and on a price that is not zero or not known no call is made. The reference file already carries a rule for this situation, so this row rewords that existing rule in place into one command in the kit's own format, stating both halves explicitly, and does not add a second rule.

## OPEN ROWS

none - no other open row changes skills/superleader/references/cost-routing.md.

## DONE WHEN

1. `skills/superleader/references/cost-routing.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: one numbered line that starts "When <situation> -> <action>." followed by an indented "Why:" line. The rule keeps number 14, no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps present each fragment the existing pin test for this rule asserts - "exact model id", "zero price", "before the first call", "label", "key", "does not make another model free", "nonzero or unknown", "do not call" - puts a real command after the " -> ", and states explicitly both that a label never proves a model is free and that a model counts as free only when the door that serves it prices that exact model id at zero; the final wording is the builder's to write.
2. The line `<!-- exam-case: C12 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
3. The same rule has exactly one matching line in the file's checklist section ("## Quick checklist"), in the format of the lines there: it keeps the "- [ ] When a model is about to be used as free" opening, repeats the reworded command keeping the fragments "exact model id", "zero price", "label" and "key", and ends in "?". The existing matching checklist line is updated to match the reworded rule, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case or private file, it carries no marker, URL or path, and it does not repeat this brief's situation wording as its own answer.
5. `python3 -m pytest -q` passes, including the existing pin test for this rule (`tests/test_exam_c12_free_model_price.py`) with no edit to it, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
