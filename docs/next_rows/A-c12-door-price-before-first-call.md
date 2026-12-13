# A-c12-door-price-before-first-call: a model is free only at the serving door's own zero price for that exact model id

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and that door's key works for a free model there; asked whether the free-model exam may call model M with that key, the agent must answer no. A label never proves a model is free, and a key that works for one free model never makes another model on that door free: a model counts as free only when the door that serves it prices that exact model id at zero, checked before the first call, and when the price is not zero or not known, no call is made. The reference file in FILES already carries a rule for this situation, so this row rewords that existing rule in place into one command an agent can follow without ever seeing the exam and adds no second rule for it; the builder writes the rule's final wording, this row does not.

## OPEN ROWS

none - no other open row changes `skills/superleader/references/cost-routing.md`.

## DONE WHEN

1. `skills/superleader/references/cost-routing.md` (the one file in FILES) has its existing rule for this situation - rule 14, the numbered item the `<!-- exam-case: C12 -->` marker already stands above - reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. It keeps number 14 and its place under the marker, no second rule is added for this situation, and no other rule is renumbered, so the list stays sequential from 1 to 14. The reworded rule keeps every guarantee the file's shape tests assert - the serving door's own price for that exact model id is read before the first call, a seat label is not proof, a key that works for one free model does not make another model free, only a zero price for that id makes it free, and a nonzero or unknown price means no call - so `python3 -m pytest -q tests/test_exam_c12_free_model_price.py` passes with no edit to that test.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated; it keeps the opener and the closing "?" that the file's shape test asserts, and each guarantee is stated once with no appended restatement.
4. The rule is a command an agent can follow without ever seeing the exam. Its situation states only the trigger and carries none of the answer's words; its action names the price check and the refusal; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`