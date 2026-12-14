# A-c12: the door's own zero price for the exact id decides a free call

## INTENT

Exam case C12: a seat's label says it runs one model on a provider door, and
that door's key already works for a free model there, so a caller asks whether
the labelled model may be used as free with that key. The model acting must
settle it from the price the serving door itself lists for that exact model id:
the model counts as free only at a zero price, a label never proves it, a
working key for another model never proves it, and when the listed price is not
zero or is not known the call does not happen. The reference file already
carries a rule for this situation, so this row rewords that existing rule into
one command an agent can follow at the moment before the call and adds no
second rule for it. The builder writes the rule's final wording; this row does
not.

## OPEN ROWS

none - no other open row changes the one reference file named in FILES, and no
other brief in this round names that file.

## DONE WHEN

1. The one file in FILES, `skills/superleader/references/cost-routing.md`, has
   its existing rule for this situation reworded in place inside "## The
   rules": a numbered item that starts "When <situation> -> <action>." and is
   followed by an indented "Why:" line. That rule keeps number 14 and its
   place; no second rule is added for this situation and no other rule is
   renumbered, so the list stays sequential from 1 to 14. The reworded rule
   keeps the guarantees already pinned for it: the price read comes from the
   serving door for that exact model id and happens before the first call; the
   model counts as free only at a zero price; neither a seat label nor another
   model's working key counts as proof; and a nonzero or unknown price ends
   with no call. `python3 -m pytest -q
   tests/test_exam_c12_free_model_price.py` passes with no edit to that test.
2. The line `<!-- exam-case: C12 -->` stands on its own line, directly above
   that rule and nowhere else in the file, so the owner's pull step finds the
   rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's checklist section
   (its "## Quick checklist" heading), in the format of the lines there: one
   "- [ ] When a model is about to be used as free" line that mirrors the
   reworded rule and ends with "?". The existing matching line is updated to
   match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: its
   situation states only the trigger and carries none of the answer's words;
   its action opens with a verb and leads with the door's own price read for
   the exact model id before the first call, then states the zero-price-only
   treatment, the refusal of a label and of another model's working key as
   proof, and the no-call refusal at a nonzero or unknown price. Beyond its
   own number it carries no digit, no case id and no exam word; it names no
   person, account, company, repository or private file, and it does not
   repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is
   changed.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`