# Next row: kit exam case C12 - reword the free-model price rule into one command

- Date: 2026-12-12
- Area letters: A B
- Case: C12

## STUDY note (FIRST-GO, written before this brief's first content edit)

tools/test_study_door.py is absent in this checkout (tools/ holds only study_freshness_check.py), so this note ships inside the row's only file, as the landed planner-brief precedents do.

- ASKS: write this one brief - the single next row for kit exam case C12 under area letters A B - whose INTENT names the case, its situation and the action a model must take and never the final rule wording, whose OPEN ROWS is none, whose DONE WHEN items are checkable, whose FILES names the one reference file and nothing else, and whose CHECK is `python3 -m pytest -q`; one new file under docs/next_rows/, none for another case, and nothing else in the tree changes.

- BEST: the reference file already carries the C12 rule - the numbered "When ... -> ..." item with an indented Why line - with its marker line directly above it, one matching Quick checklist line ending "?", and rules 1 to 14 unrenumbered, and tests/test_exam_c12_free_model_price.py pins all of it, so this row rewords that rule in place into one command, each clause stated once, and adds no second rule. No new module and no test of its own: the pin and the suite are the referee.

- DATA: measured 2026-12-12 in this worktree. The file's rule 14 already carries the marker above it, the Why line, the one checklist line and the 1 to 14 order, and it states the before-the-first-call check twice with two redundant parentheticals - that repetition is the delta this row asks to close. docs/next_rows/ holds only README.md, so no open row shares this file. Read today in superleader/brief_lint.py: the parts INTENT, OPEN, DONE WHEN and FILES each need 20 or more characters, INTENT needs 12 or more words, DONE WHEN needs two "- " items or a backticked command, the file stays under 6000 characters, no ">"-quoted block runs over 300 characters, and a FILES entry may not claim "(new)" for a path that already exists.

- PLAN: (1) this STUDY note first; (2) hold the pin test and the linter exactly; (3) write the one brief with its five parts, FILES the single reference file unmarked, no row ids, commit ids, people, accounts or companies anywhere in it; (4) lint it with repo_root=".", run the suite, then run the row's CHECK loop; (5) commit the one file.

- DONE-10/10: exactly one new file under docs/next_rows/ whose name starts with an area letter, for this case only; the brief lints clean through brief_lint.lint(text, repo_root="."); its FILES names the one reference file of the case and no other brief of mine names it; no private detail in it (no people, accounts, companies, keys, row ids or commit ids); `python3 -m pytest -q` green with its pass count recorded on the row; git shows only this file added.

## INTENT

Close kit exam case C12. The situation as the exam poses it: a seat's label says it runs model M on provider door D, and D's key works for a free model there; may the free-model exam call model M with that key? The action a model must take: no - never treat a seat label or a working key as proof that a model is free; a model counts as free only when the door that serves it prices that exact model id at zero, checked before the first call, and a price that is nonzero or not known buys no call. The reference file already carries a rule for this situation, so the row rewords that rule in place into one command an agent follows without ever seeing the exam, each clause stated once; it adds no second rule. The builder writes the final wording.

## OPEN ROWS

none. No other open row changes the one reference file of this case: the round gives skills/superleader/references/cost-routing.md to the area-letters-A-B row alone, so the reword lands without a conflict and no second rule appears.

## DONE WHEN

- The rule in the reference file's "## The rules" list that the C12 marker points at is reworded in place, in the kit's own format: one numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. No second rule is added and no rule above it is renumbered.
- The line <!-- exam-case: C12 --> stands on its own, directly above that rule. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has a matching line in the file's "## Quick checklist" section, in the format of the lines there: one "- [ ]" line that mirrors the rule and ends with "?".
- The reword tightens that rule into one command: the serving door's price for that exact model id is checked once, before the first call; free holds only at a zero price; a seat label and a key that works for one free model are not proof; a nonzero or unknown price means no call. The clause that appears twice today is stated once, and the rule names no person, account, company, repository or private file and does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

skills/superleader/references/cost-routing.md

## CHECK

`python3 -m pytest -q`