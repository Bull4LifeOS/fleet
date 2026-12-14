<!--
STUDY note (FIRST-GO, written before this brief's first content edit, round 53, areas A B, 2026-12-14):
  ASKS: this brief's DONE WHEN lines read against the measured file: cost-routing.md carries rule 14 with the C12 marker directly above it, the rule in "When <situation> -> <action>." format with an indented Why line, the markers count is exactly 1, rules 1-14 are sequential, and the pin test tests/test_exam_c12_free_model_price.py passes 5 tests. The current rule already satisfies: exact model id, zero price, before the first call, label, key, does not make another model free, nonzero or unknown, do not call - all the guarantees the test asserts. This row verifies the rule is complete and no rewording is needed; the test file's STUDY note was written before the rule mentioned "label" explicitly, but the rule and marker already meet all guarantees.
  BEST: verify existing completeness rather than reword; the pin test already pins every guarantee; a second reword would churn pinned text for no gain.
  DATA: measured 2026-12-14 in this clone: rules 1-14 present in order at lines 1-51, marker <!-- exam-case: C12 --> at line 49 alone directly above rule 14 at line 50 with Why line at 51, checklist line at line 99 ending with "?", test file tests/test_exam_c12_free_model_price.py passes 5/5 on the keywords and structure, full suite 5709 passed, 4 skipped, 407 xfailed.
  PLAN: this file only. Write this brief first; verify the pin test and the lint; run python3 -m pytest -q; commit this file. No other file needs changes.
  DONE-10/10: rule 14 kept complete with number 14, markers 1 count at line 49, rules 1-14 sequential, checklist line present at line 99 ending "?", all test assertions pass, brief lints clean, and no file other than this one changed.
-->

# A-c12-free-model-price-check: a free model call needs the door's zero price for exact id

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and D's key works for a free model there; may the free-model exam call M with that key? The rule: no. A label never proves a model is free; a model counts as free only when the door that serves it prices it at zero, checked before the first call; when the price is not zero or not known, do not call. The reference file cost-routing.md already carries this rule as rule 14 with the C12 marker, so this brief verifies the rule is complete and no rewording is needed.

## OPEN ROWS

none. No other open row changes the one reference file named in FILES: this round gives that file to this row alone, and no other brief in this round names that file.

## DONE WHEN

- The one file in FILES, `skills/superleader/references/cost-routing.md`, carries the C12 rule as rule 14 in its "## The rules" list: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The rule keeps number 14 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 14.
- The line `<!-- exam-case: C12 -->` stands on its own line, directly above rule 14 and nowhere else in the file, exactly once. The rule names no person, account, company, repository or private file and carries no case id, exam word or digit beyond its own number.
- The same rule has exactly one matching line in the file's checklist section (its "## Quick checklist" heading), in the format of the lines there: one "- [ ] When a model is about to be used as free" line that mirrors the reworded rule and ends with "?".
- The rule is a command an agent can follow without ever seeing the exam: its action opens with a verb and commands reading the door's own price, treating the model as free only at a zero price, refusing a label as proof, refusing a key as proof for another model, and refusing at nonzero or unknown price; it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q tests/test_exam_c12_free_model_price.py` passes (5 passed) with no edit to that test and no test skipped, weakened or turned off to make it pass; and `python3 -m pytest -q` passes with no file other than the one in FILES changed.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`