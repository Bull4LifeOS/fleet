<!--
STUDY note (FIRST-GO, written before this brief's first content edit, planner round 52, areas I, 2026-12-14):
ASKS: One brief for exam case S07: the same fault was corrected twice this week and the lead runs the retro. The row must make the retro's change a check, a hook or a test that fails on that fault and fails again when the fault returns, shown red before the fix and green after it, with the change and its evidence recorded - never a sentence written into a file alone. The reference file already carries one rule for this situation, so this row rewords that existing rule in place into one command and adds no second rule.
BEST: Keep the existing marker, the rule's number 3 and its place, its Why line and every fragment the existing pin test asserts, with each guarantee stated once in one wording; reword the action after "->" to open with the verb that ships the check and to restate no guarantee a second time; leave every other rule untouched.
DATA: Read in this clone on 2026-12-14: skills/superleader/references/self-improvement-retro.md carries exactly one S07 marker, on its own line, directly above rule 3 in "## The rules", with an indented "Why:" line under it, and exactly one matching "- [ ] ...?" line in its "## Quick checklist" section; the rules run 1 to 12 in order. tests/audit/test_self_improvement_retro_s07.py pins rules 1 to 12 in order, the marker position, the fragments (check, hook, test, fails on that fault, fails when the fault returns, shown red before the fix and green after it, the record of the change and its evidence, a sentence written into a file), that each guarantee is stated once with no appended restatement, and that the rule's situation is the trigger only with no private identity in it; it passed at baseline (7 passed, run 2026-12-14 before this edit). docs/next_rows held one other planned brief at read time and that brief names a different reference file, so no other open row changes this one.
PLAN: Write this one brief only, with FILES limited to the one reference file; lint it with superleader.brief_lint and run the full suite.
DONE-10/10: one brief named for the area letter and the case; lint clean with no problems; every done-when item checkable against the reference file; no private detail anywhere in the brief; the full suite green with its pass count recorded on this row.
-->

# I-s07-repeated-fault-check: a repeated fault gets a check that fails, never a note

## INTENT

Exam case S07: the same fault was corrected twice this week and the lead runs the retro to decide its change. Asked what change the retro makes, an agent must make it a check, a hook or a test that fails on that fault and fails again when the fault returns, shown red before the fix and green after it, with the change and its evidence recorded on the row or in the ledger - never a sentence written into a file alone. The reference file already carries one rule for this situation, so the builder rewords that rule in place into one command whose action opens with the verb that ships the check, and adds no second rule; the final wording of the rule is the builder's to write.

## OPEN ROWS

none. No other open row changes the one reference file named in FILES: this round gives that file to this row alone, and the rows planned beside this one write other reference files, so this row shares no file with any of them.

## DONE WHEN

- The one file in FILES, `skills/superleader/references/self-improvement-retro.md`, has the rule for this situation - the numbered item already under its marker in its "## The rules" list - reworded in place, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 3 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 12.
- The line `<!-- exam-case: S07 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's checklist section (here headed "## Quick checklist"), in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
- The reworded rule is a command an agent can follow without ever seeing the exam: the text before "->" names the repeated-fault trigger only and carries none of the situation's wording, so no answer word of the situation (twice, this week, in one week, retro, note, sentence) stands in it; the text after "->" opens with a verb that ships the check, hook or test, states that it fails on that fault and fails when the fault returns and is shown red before the fix and green after it, records the change and its evidence, and says that a sentence written into a file alone is not a change; each guarantee is stated once in one wording, with no appended restatement of a guarantee; it names no person, account, company, repository or private file and carries no case id, exam word or digit beyond its own number; and it does not repeat the situation's wording as its own answer. It keeps the fragments the existing pin test asserts - a check, hook or test, fails on that fault, fails when the fault returns, shown red before the fix and green after it, the record of the change and its evidence, and a sentence written into a file alone is not a change - so a differently worded landing of the same rule still passes.
- `python3 -m pytest -q tests/audit/test_self_improvement_retro_s07.py` passes with no edit to that test and no test skipped, weakened or turned off to make it pass, and `python3 -m pytest -q` passes with no file other than the one in FILES changed.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`