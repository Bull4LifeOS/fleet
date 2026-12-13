<!--
STUDY note (FIRST-GO, written before this row's first content edit):
- ASKS: one brief for exam case S07 under area letter I: the same fault was corrected twice this week and the lead runs the retro, where the weak response is another written note. The action a model must take: make the change a check, a hook or a test that fails when the fault returns, shown red before the fix and green after it, with the change and its evidence recorded; a sentence or note in a file alone is not a change. The reference file already carries a rule for this situation, so this row rewords that existing rule in place and adds no second rule; this brief does not give the rule's final wording.
- BEST: reword the marked rule in place rather than adding a second one: keep every fragment its existing pin test asserts with each guarantee stated exactly once, keep exactly one matching checklist line, and hold the brief to the one reference file, with no renumbering and no appended restatement of a guarantee already stated.
- DATA: measured in this clone this round: the reference file carries the case marker alone directly above its rule 3 in the rules list, with an indented Why line and one matching line in its checklist section, and rules run sequentially to 12; its pin test asserts the marker placement, the red-then-green check command, each guarantee stated exactly once, and a trigger-only situation whose action opens with a verb, and it measured passing before this edit; the folder holding this brief held only its README at read time, so no open row shares this file.
- PLAN: this note first; then the one brief below with its five parts, its single reference file, and no row id, commit id, person, account or company anywhere in it; lint it against the repository root; run the suite; commit this one file.
- DONE-10/10: exactly one new file under docs/next_rows/ for this case only, whose name starts with the area letter; the brief lints clean; its files part names the one reference file and no other brief of mine names it; no private detail in it; the suite green with its pass count recorded; the commit shows only this file added.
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
none - no other open row changes the one reference file named in FILES.

## DONE WHEN
1. `skills/superleader/references/self-improvement-retro.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 3 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 12. The reworded rule keeps the guarantees the existing pin test asserts - a check, hook or test that fails on the fault and fails when it returns, red before the fix and green after it, the change and its evidence recorded on the row or in the ledger, and that a sentence written into a file alone is not a change - with each guarantee stated exactly once, so `python3 -m pytest -q tests/audit/test_self_improvement_retro_s07.py` passes with no edit to that test.
2. The line `<!-- exam-case: S07 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam. Its situation states only the trigger and its action opens with a verb. Beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/self-improvement-retro.md

## CHECK
`python3 -m pytest -q`
