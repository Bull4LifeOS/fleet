<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12):
- ASKS: one brief for exam case C12 under area letters A B. Situation: a seat label names model M on provider door D, and D's key already serves a different free model; may the free-model exam call M with that key? No. A label never proves a model free, a key that works for one free model does not make another model free, and a model is free only when the door that serves that exact model id lists its price at zero, read before the first call; a nonzero or unknown price means do not call. The reference file already carries the rule for this situation, so this row rewords that rule in place into one command and adds no second rule for it.
- BEST: the reword arm this case names, with tests/test_exam_c12_free_model_price.py pinning its shape: reword the marked rule in place, keep every fragment the pin asserts, keep exactly one matching checklist line, hold the brief to the one reference file - never a second rule, never a renumber, never a restatement of the situation as the rule's own answer.
- DATA: measured 2026-12-12 in this worktree: skills/superleader/references/cost-routing.md carries the marker line alone directly above rule 14 of "## The rules", with an indented Why line and one matching line in "## Quick checklist" ending in "?", and rules 1 to 14 in order; the pin test asserts the marker placement, the fragments "exact model id", "zero price", "before the first call", "label", "key", "does not make another model free", "nonzero or unknown" and "do not call", and the full suite is green before this edit; docs/next_rows held only its README at read time, so no open row shares this file.
- PLAN: write this one brief with its five parts and its single reference file; give the reword the one gap it closes - the price is read from the door that serves that exact model id, never the door the seat label names; lint it with repo_root="."; run the full suite and the row's CHECK loop; commit this one file.
- DONE-10/10: exactly one new file under docs/next_rows/ whose name starts with area letter A, for this case only; the brief lints clean; its files-part names the one reference file and no other brief of mine names it; no private detail anywhere in it; the full suite green with its pass count recorded; git shows only this file added.
-->

# A-c12: a free call needs the zero price of the door that serves the exact id

## INTENT
Exam case C12: a seat's label says it runs model M on provider door D, and D's key already works for a different free model there, so the question put to the model is whether the free-model exam may call M with that key. The action a model must take: treat the label and the working key as no proof of price, and before the first call read the price listed by the door that serves that exact model id; the model holds as free only at a zero price, and a nonzero or unknown price means do not call. The reference file already carries a rule for this situation, so this row rewords that existing rule into one command in the kit format and adds no second rule. The builder writes the rule's final wording; this row does not.

## OPEN ROWS
none - no other open row changes skills/superleader/references/cost-routing.md.

## DONE WHEN
1. `skills/superleader/references/cost-routing.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 14 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 14. The reword makes the price source the door that serves that exact model id, never the door named by the seat label, and it keeps the fragments the existing pin test asserts - "exact model id", "zero price", "before the first call", "label", "key", "does not make another model free", "nonzero or unknown", "do not call" - so `python3 -m pytest -q tests/test_exam_c12_free_model_price.py` passes with no edit to that test.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above that rule and nowhere else in the file, exactly once. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam. It opens on the price read, holds the model free only at a zero price, names a seat label and a key that serves another free model as no proof, refuses a nonzero or unknown price, carries no digit beyond its own number, no case id and no exam word, names no person, account, company, repository or private file, and does not repeat the situation's wording as its own answer - the situation names the trigger only and the action carries the price check.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/cost-routing.md

## CHECK
`python3 -m pytest -q`
