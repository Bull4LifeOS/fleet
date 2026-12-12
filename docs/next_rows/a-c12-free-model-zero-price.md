<!--
STUDY note (FIRST-GO, written before this row's first content edit):
ASKS: One planner brief for exam case C12 (areas A and B): a seat label or a key that works for another free model never proves a model is free; only the serving door's zero price for that exact model id, checked before the first call, does, and a nonzero or unknown price means no call. The reference file already carries the rule for this situation, so the row rewords that rule in place into one command and adds no second rule.
BEST: The landed sibling brief docs/next_rows/G-c14-held-breakthrough-count.md: reword the existing rule in place, keep the fragments the existing pin test asserts, keep the marker directly above the rule exactly once, keep one matching checklist line, and hold the brief's files to the one reference file.
DATA: Read today: skills/superleader/references/cost-routing.md carries the rule for this situation in "## The rules", with the marker <!-- exam-case: C12 --> directly above it and one matching line in "## Quick checklist"; the pin test tests/test_exam_c12_free_model_price.py asserts the rule's shape and the fragments "exact model id", "zero price", "before the first call", "label", "key", "does not make another model free", "nonzero or unknown" and "do not call", rules 1-14 in order, and exactly one matching checklist line. Gap measured today: the rule's action repeats the same clauses several times (the first-call check three times) and so restates the situation instead of commanding the check once. No other open row changes this file.
PLAN: Write this one brief only, keep its files to the reference file, run the brief lint on it, then hand the full suite and the lint loop to the checker.
DONE-10/10: one brief file named for the area letter and the case; lint clean with no problems; every done-when line checkable against the file; files limited to the one reference file; no private detail, row id, commit id or home path anywhere; the full suite green with its pass count on this row.
-->

# A-c12-free-model-zero-price: a free call needs the door's zero price for that exact model id

## INTENT

Exam case C12: a seat's label says it runs one model on a provider door, and that door's key works for a free model there; may a free-model call use that key for the labelled model? The model must answer no: a label or a key that works for another free model proves access, never price, and a model counts as free only when the door that serves it prices that exact model id at zero, checked before the first call. The reference file already carries a rule for this situation, so this row rewords that existing rule into one command in the kit's own format and does not add a second rule.

## OPEN ROWS

none - no other open row changes skills/superleader/references/cost-routing.md.

## DONE WHEN

1. `skills/superleader/references/cost-routing.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Rule 14 keeps number 14; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps, each exactly once, the fragments the existing pin test for this rule asserts - "exact model id", "zero price", "before the first call", "label", "key", "does not make another model free", "nonzero or unknown" and "do not call" - it puts a real command after the " -> ", and it commands the zero-price check once instead of restating the situation's clauses several times.
2. The line `<!-- exam-case: C12 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: a "- [ ] When a model is about to be used as free ...?" line repeating the command, keeping the fragments "exact model id", "zero price", "label" and "key" and ending in "?". The existing matching checklist line is updated to match the reworded rule, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: it names no person, account, company, repository, exam case or private file, it carries no marker, URL or path, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including the existing pin test for this rule (`tests/test_exam_c12_free_model_price.py`) with no edit to it, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`