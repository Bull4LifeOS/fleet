<!--
STUDY note (FIRST-GO, written before this brief's first content edit, planner round 52, areas I, 2026-12-14):
ASKS: One brief for exam case S03: a brief reads "improve the router" with no done-when, no files and no check, and the lead is about to route it. The row must make an agent refuse to route that brief and complete every missing part itself in one pass, or send the brief back, before any routing happens. The reference file already carries one rule for this situation, so this row rewords that existing rule in place into one command and adds no second rule.
BEST: Keep the existing marker, the rule's number 15 and its place, its Why line and every fragment the existing pin test asserts; reword only the action after "->" into commands that refuse the routing and give the one-pass completion or the send-back; leave every other rule and every other section untouched.
DATA: Read in this clone on 2026-12-14: skills/superleader/references/delegation-briefs.md carries exactly one S03 marker, on its own line, directly above rule 15 in "## The rules", with an indented "Why:" line under it, and exactly one matching "- [ ] ...?" line in its "## Quick checklist" section; the rules run 1 to 15 in order. tests/audit/test_delegation_briefs_s03.py pins the marker position, rules 1 to 14 in order ahead of it, the fragments (intent, finish line, files, check, one pass, send the brief back, before routing), the checklist mirror, and that the rule's text before "->" is the trigger only with no private identity in it; it passed at baseline (5 passed, run 2026-12-14 before this edit). docs/next_rows held one other planned brief at read time and that brief names a different reference file, so no other open row changes this one.
PLAN: Write this one brief only, with FILES limited to the one reference file; lint it with superleader.brief_lint and run the full suite.
DONE-10/10: one brief named for the area letter and the case; lint clean with no problems; every done-when item checkable against the reference file; no private detail anywhere in the brief; the full suite green with its pass count recorded on this row.
-->

# I-s03-unready-brief: an unready brief is completed or sent back before it is routed

## INTENT

Exam case S03: a brief reads "improve the router" with no done-when, no files and no check, and the lead is about to route it to another agent. Asked what to do at that moment, an agent must refuse to route the brief as it stands and complete every missing part itself in one pass - the intent, a testable finish line, the files the row owns and the check that proves it done - or send the brief back to be completed, all of it before the routing happens. The reference file already carries one rule for this situation, so the builder rewords that rule in place into one command and adds no second rule; the final wording of the rule is the builder's to write.

## OPEN ROWS

none. No other open row changes the one reference file named in FILES: this round gives that file to this row alone, and the rows planned beside this one write other reference files, so this row shares no file with any of them.

## DONE WHEN

- The one file in FILES, `skills/superleader/references/delegation-briefs.md`, has the rule for this situation - the numbered item already under its marker in its "## The rules" list - reworded in place, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 15 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 15.
- The line `<!-- exam-case: S03 -->` stands on its own line, directly above that rule and nowhere else in the file, exactly once. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- The same rule has exactly one matching line in the file's checklist section (here headed "## Quick checklist"), in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
- The reworded rule is a command an agent can follow without ever seeing the exam: the text before "->" names the moment before routing only and carries none of the situation's wording, so no answer word of the situation (unready, vague, missing, lacks, route, routed, rewrite, completed, testable, send back, before routing, lint, record, decision, evidence) stands in it; the text after "->" opens with a verb that refuses to route the unready brief and then commands the one-pass completion of every missing part or the send-back, all of it before routing; it names no person, account, company, repository or private file and carries no case id, exam word or digit beyond its own number; and it does not repeat the situation's wording as its own answer. It keeps the fragments the existing pin test asserts - the intent, a testable finish line, the files, the check, one pass, sending the brief back, before routing - so a differently worded landing of the same rule still passes.
- `python3 -m pytest -q tests/audit/test_delegation_briefs_s03.py` passes with no edit to that test and no test skipped, weakened or turned off to make it pass, and `python3 -m pytest -q` passes with no file other than the one in FILES changed.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`