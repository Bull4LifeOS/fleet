<!--
STUDY note (FIRST-GO, written before this brief's first content edit, planner round 52, areas A B, 2026-12-14):
ASKS: One brief for exam case C12: a seat's label names model M on provider door D, and D's key also works for a free model there, so an agent might call M with that key; the row must make an agent read the serving door's own price for that exact model id before the first call and refuse a nonzero or unknown price. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule.
BEST: Keep the existing marker, rule number, Why line and every fragment the existing pin test asserts; reword only the action after "->" into commands, name a label and a key as separate non-proofs, and leave all other rules untouched.
DATA: Read in this clone on 2026-12-14: skills/superleader/references/cost-routing.md carries exactly one C12 marker directly above rule 14 in "## The rules" with an indented Why line, and exactly one matching line in "## Quick checklist"; tests/test_exam_c12_free_model_price.py pins the marker position, rules 1 to 14, the fragments (exact model id, zero price, before the first call, label, key, does not make another model free, nonzero or unknown, do not call) and the checklist mirror, and passed at baseline. docs/next_rows held only README.md at read time, so no other open row changes this file.
PLAN: Write this one brief only, with FILES limited to the one reference file; lint it with superleader.brief_lint and run the full suite.
DONE-10/10: one brief named for the area letter and the case; lint clean with no problems; every done-when item checkable against the reference file; no private detail anywhere; full suite green with its count recorded on this row.
-->

# A-c12-free-is-a-price-not-a-label: a free call needs the door's zero price, not a label or a key

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and D's key works for a free model there, so an agent may wrongly call M with that key as if M were free. The row must make an agent read the serving door's own price for that exact model id before the first call, count the model as free only at a zero price, and make no call when the price is nonzero or unknown. The reference file already carries a rule for this situation, so the builder rewords that rule in place into one command and adds no second rule; the final wording of the rule is the builder's to write.

## OPEN ROWS

none. No other open row changes the one reference file named in FILES: docs/next_rows held only its README at read time, and the rows planned beside this one write other reference files, so this row shares no file with any of them.

## DONE WHEN

- The one file in FILES, `skills/superleader/references/cost-routing.md`, has the rule for this situation - the numbered item already under its marker in its "## The rules" list - reworded in place, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 14 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 14.
- The line `<!-- exam-case: C12 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
- The reworded rule is a command an agent can follow without ever seeing the exam: its action after "->" opens with a verb, it names no person, account, company, repository or private file, carries no URL, path, key or case id, and does not repeat the situation's wording as its own answer. It keeps the fragments the existing pin test asserts - the exact model id, the zero price, the check before the first call, a label and a key as separate non-proofs, that a key does not make another model free, and that a nonzero or unknown price means no call - so a differently worded landing of the same rule still passes.
- `python3 -m pytest -q tests/test_exam_c12_free_model_price.py` passes with no edit to that test, and `python3 -m pytest -q` passes with no file other than the one in FILES changed.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
