<!--
STUDY note (FIRST-GO, written before this row's first content edit):
  ASKS: exam case S07 - the same fault was corrected twice and a retro is running; the change made must be a check, hook or test shown failing on that fault before the fix and passing after it, never only a note or sentence in a file. The reference file already carries a rule for this, so the builder row rewords that existing rule in place into one command, adds no second rule, keeps the marker directly above it and one matching checklist line, and names no person, account, company, repository or private file in the rule.
  BEST: reword the existing rule for this situation once, cleanly, keeping every phrase an existing test asserts for that rule, rather than adding a second rule or leaving stacked restatements of the same clause.
  DATA: read the reference file named in FILES - its rule list already carries a rule for a fault corrected again, with the exam marker directly above it and one matching line in its checklist section (headed "## Quick checklist" in that file); no other open row changes that file.
  PLAN: write this one brief only, holding its FILES to the one reference file; run the brief lint on it with repo_root set, then the full test suite, and hand both checks to the checker.
  DONE-10/10: lint clean, INTENT names the case, its situation and the required action without giving the rule's final wording, every DONE WHEN item is checkable, FILES names the one reference file only, and the full suite is green.
-->

## INTENT

S07: the same fault was corrected twice this week and the lead runs the retro; the change it makes must be a check, hook or test that fails on that fault when it returns, shown red before the fix and green after it, and writing a sentence or a note into a file is not a change.

## OPEN ROWS

none - no other open row changes the reference file named in FILES.

## DONE WHEN

- the one reference file in FILES gains one new rule, or has one existing rule for this situation reworded in place, keeping its number and keeping every phrase an existing test asserts for that rule, in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. A new rule takes the next number; no other rule is renumbered.
- the line <!-- exam-case: S07 --> stands on its own, directly above that rule, exactly once in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- the same rule has a matching line in the file's checklist section (the section headed "## Quick checklist" in this file), in the format of the lines there.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`
