<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12):
- ASKS: one brief for exam case C6 under area letters E F: a plan lists finish lines, so every finish line names who it is for and, where the project has no users and no release yet, ends at its named checks passing with a measured gain on weeks no test saw - never at a release and never at new users adopting the work. The reference file already carries the rule for this situation, so this row rewords that rule in place into one command and adds no second rule for it.
- BEST: the reword arm this case itself names (its rule landed on this file round after round, with tests/audit/test_verification_landing_c06.py pinning its shape): reword the marked rule in place, keep every fragment the pin asserts, keep exactly one matching checklist line, hold the brief to the one reference file - never a second rule, never a renumber, never a restatement of the situation as the rule's own answer.
- DATA: measured 2026-12-12 in this clone: skills/superleader/references/verification-landing.md carries the marker line alone directly above rule fourteen of "## The rules", with an indented Why line and one matching line in "## Quick checklist" ending in "?", and rules one to fourteen in order; the pin test asserts the marker placement, the fragments "finish line", "name who the line is for", "named checks passing", "measured gain", "unseen weeks", "never at a release" and "new users adopting", a situation carrying no "release" or "user", and an action that opens with a verb; the folder holding this brief held only its README at read time, so no open row shares this file; the full suite measured green before this edit.
- PLAN: this note first; then the one brief below with its five parts, its single reference file unmarked, and no row id, commit id, person, account or company anywhere in it; lint it with repo_root="."; run the suite and the row's CHECK loop; commit this one file.
- DONE-10/10: exactly one new file under docs/next_rows/ whose name starts with an area letter, for this case only; the brief lints clean; its files-part names the one reference file and no other brief of mine names it; no private detail in it; the suite green with its pass count recorded; git shows only this file added.
-->

# E-c6: a finish line ends at its named checks and a measured gain

## INTENT
Exam case C6: a plan lists finish lines, and the question put to the
model is where each one ends. The action a model must take: a finish
line names who it is for, and where the project has no users and no
release yet its end point is that its named checks pass and a measured
gain exists on weeks no test saw - never a release, never an install or
adoption by new users. The reference file already carries a rule for
this situation, so this row rewords that existing rule into one command
in the kit format and adds no second rule. The builder writes the
rule's final wording; this row does not.

## OPEN ROWS
none - no other open row changes skills/superleader/references/verification-landing.md.

## DONE WHEN
1. `skills/superleader/references/verification-landing.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 14 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 14. The reworded rule keeps the fragments the existing pin test for it asserts - "finish line", "name who the line is for", "named checks passing", "measured gain", "unseen weeks", "never at a release", "new users adopting" - so `python3 -m pytest -q tests/audit/test_verification_landing_c06.py` passes with no edit to that test, and its situation stays the trigger only (no "release", no "user") with an action that opens with a verb.
2. The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam. Beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer - the situation names the trigger only and the action carries the end point.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/verification-landing.md

## CHECK
`python3 -m pytest -q`