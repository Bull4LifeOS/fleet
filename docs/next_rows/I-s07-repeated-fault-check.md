<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-13):
- ASKS: one brief for exam case S07 under area letter I: the same fault was corrected twice this week and the lead runs the retro, where the weak response is another written note. The action a model must take: make the change a check, a hook or a test that fails when the fault returns, shown red before the fix and green after it; a sentence or note in a file is not a change. The reference file already carries the rule, so this row rewords it in place and adds no second rule.
- BEST: reword the marked rule in place (its pin test tests/audit/test_self_improvement_retro_s07.py holds the shape and states each guarantee once): keep every fragment the pin asserts, keep exactly one matching Quick checklist line, hold the brief to the one reference file - never a second rule, never a renumber, never an appended restatement of a guarantee already stated.
- DATA: measured 2026-12-13 in this clone: skills/superleader/references/self-improvement-retro.md carries the marker line alone directly above rule 3 of "## The rules", with an indented Why line and one matching line in "## Quick checklist"; the pin test asserts rules 1-12 in order, the marker placement, the red-then-green check command, that each guarantee is stated exactly once, and a situation that stays the trigger while the action opens with a verb; the folder holding this brief held only its README at read time, so no open row shares this file; the pin test measured 7 passed before this edit.
- PLAN: this note first; then the one brief below with its five parts, its single reference file, and no row id, commit id, person, account or company anywhere in it; lint it with repo_root="."; run the suite; commit this one file.
- DONE-10/10: exactly one new file under docs/next_rows/ whose name starts with an area letter, for this case only; the brief lints clean; its files-part names the one reference file and no other brief of mine names it; no private detail in it; the suite green with its pass count recorded; git shows only this file added.
-->

# I-s07: a repeated fault gets a check, shown red then green

## INTENT
Exam case S07: the same fault was corrected twice this week and the
lead runs the retro, and the weak response is another written note. The
action a model must take: make the retro's change a check, a hook or a
test that fails when the fault returns, shown red before the fix and
green after it, with that evidence recorded; writing a sentence or a
note into a file is not a change. The reference file already carries a
rule for this situation, so this row rewords that existing rule into
one command in the kit format and adds no second rule. The builder
writes the rule's final wording; this row does not.

## OPEN ROWS
none - no other open row changes skills/superleader/references/self-improvement-retro.md.

## DONE WHEN
1. `skills/superleader/references/self-improvement-retro.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 3 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 12. The reworded rule keeps the guarantees the existing pin test asserts - a check, hook or test that fails on the fault and fails when it returns, red before the fix and green after it, the change and its evidence recorded on the row or in the ledger, and that a sentence written into a file alone is not a change - with each guarantee stated exactly once, so `python3 -m pytest -q tests/audit/test_self_improvement_retro_s07.py` passes with no edit to that test.
2. The line `<!-- exam-case: S07 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" checklist section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam. Its situation states only the trigger and its action opens with a verb. Beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/self-improvement-retro.md

## CHECK
`python3 -m pytest -q`
