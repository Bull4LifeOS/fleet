<!--
STUDY note (FIRST-GO, written on this row before its first edit):
- ASKS: case C12 in skills/superleader/references/cost-routing.md. The
  situation: a seat label says it runs one model on a provider door, and
  the door's key works for a free model there; may that key be used for
  the labelled model as free? Reword the existing rule in place so the
  action itself refuses: a model counts as free only when the serving
  door prices that exact model id at zero, checked before the first
  call, and a nonzero or unknown price means do not call.
- BEST: reword the existing rule 14, never add a second one beside it.
  Keep its number and every phrase the pin test asserts, so that test
  stays green unedited; put the zero-price definition and the refusal
  in the action itself, ahead of the label-and-key explanation.
- DATA: rule 14 and its marker in cost-routing.md ("## The rules"), its
  one matching line in "## Quick checklist", and
  tests/test_exam_c12_free_model_price.py with the phrases and shape it
  pins, all read before this edit.
- PLAN: this planner row creates this brief only. Its builder edits only
  the one reference file in FILES: reword rule 14 and its checklist line
  in place, then run the full suite.
- DONE-10/10: one brief file linting clean; FILES is the one reference
  file; the marker stands once directly above the reworded rule at its
  existing number; exactly one matching checklist line; the rule is a
  command with no exam detail; the full suite passes.
-->

# A-c12-zero-price-before-first-call: a label or a working key does not make a model free

## INTENT

Exam case C12: a seat's label says it runs model M on provider door D, and the key for D works for a free model there; may the caller use that key to call M as a free model? A model must answer no: a label never proves a model is free, and a key that works for one free model does not make another model on that door free; a model counts as free only when the door that serves it prices that exact model id at a zero price, checked before the first call, and when the price is not zero or not known the caller does not call it. The reference file in FILES already carries a rule for this situation behind its exam-case marker, so this row rewords that one rule in place rather than adding a second beside it; the delta from the wording now on disk is to lead the action with the free-only-when-zero-price definition and the refusal, instead of leaving the refusal in a trailing clause after the check is described.

## OPEN ROWS

none - no other open row changes this reference file; the case table gives this file to one row at a time, and the other planners' reference files are disjoint from this row's FILES.

## DONE WHEN

1. `skills/superleader/references/cost-routing.md` has its existing rule 14 reworded in place in "## The rules": a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. It keeps number 14, adds no second rule for this situation, and renumbers no other rule. The reworded action commands checking what the serving door itself lists for that exact model id and confirming a zero price before the first call, states that a seat label or a key that works for a different free model does not make another model free, and refuses a nonzero or unknown price. It keeps every phrase the suite already pins for this rule ("exact model id", "zero price", "before the first call", "label", "key", "does not make another model free", "nonzero or unknown", "do not call") and the opening "14. When ", so `tests/test_exam_c12_free_model_price.py` stays green with no edit to it.
2. The line `<!-- exam-case: C12 -->` stands on its own, directly above that rule, exactly once in the file. The pull step that applies the change finds the rule by it and removes the line before the text reaches the kit it is applied to.
3. The one matching line in the file's checklist section (headed "## Quick checklist") is reworded to match, not duplicated: exactly one line there matches the rule, it keeps the opening "- [ ] When a model is about to be used as free" and the phrases "exact model id", "zero price", "label" and "key", it stays in the format of the lines there and ends with "?".
4. The rule is a command an agent can follow without ever seeing the exam case: it names no person, account, company, repository or private file, it carries no case id in the rule line itself, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`
