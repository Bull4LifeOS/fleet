<!--
STUDY note (FIRST-GO, written 2026-12-13, before the brief content below):

ASKS: Case RESTART-MIDTURN - a seat sent a safe-restart request to its lead and
then went on working in the same turn, and the lead now wants to restart it.
This row's one job: write one planner brief whose builder lands one rule in the
one reference file that commands the action a model must take - read the seat's
live turn state before any restart, wait for an open turn to end, restart only
after it closes, never cut a working turn short - with the exam-case marker
alone directly above that rule and one matching checklist line, the suite
green, and the rule's final wording left to the builder.

BEST: the case table gives the shape - when a reference file already carries a
rule for the situation, the row rewords that rule into a command and adds no
second one. So the first DONE WHEN line is "reworded in place (a new rule only
when the file carries none), the rule keeps its number, no other rule is
renumbered", which is what the landed rule and its pin test already satisfy and
what keeps one rule per situation in the file. The brief names the case, the
situation and the action; it never writes the final wording.

DATA: measured in this clone on 2026-12-13 before this edit -
skills/superleader/references/loop.md carries the exam-case marker alone on
line 55 directly above rule 17 (line 56, opening "17. When you are about to
restart a seat -> ") with its indented Why line (line 57, carrying "mid-turn")
and exactly one matching checklist line (line 109, starting "- [ ] Before
restarting a seat", ending "?" with "no turn is still open"); the rules list
runs sequential 1-17 with no second rule for this situation; the case's pin
test tests/test_exam_restart_midturn_loop.py passes (5 passed in 0.14s, run
2026-12-13); docs/next_rows holds README.md only, so this file is new and
disjoint from the other planners' files; the only working-tree change before
this edit is the harness's own opencode.json (1 insertion, 1 deletion), left
unstaged. tools/test_study_door.py does not exist in this clone (measured
2026-12-13), so this note is the row's FIRST-GO record. No external source is
used: an internal wording rule, not a dated fact.

PLAN: this one new file only. Write this note first, then the five-part brief
below it (INTENT, OPEN ROWS, DONE WHEN, FILES, CHECK); run the brief lint on
this file, run the full suite, then commit this file only and leave the
harness's opencode.json unstaged and uncommitted.

DONE-10/10: (1) this note is written before the brief content below it; (2) the
brief passes superleader.brief_lint.lint with no problems; (3) its FILES name
the one reference file of the table and nothing else, and no other brief of
this row names that file; (4) it carries no private detail - no person,
account, company, key, row id or commit id, and tests/test_docs.py's leak sweep
finds none; (5) its INTENT carries the case id, the situation and the action
without the final wording of the rule; (6) its DONE WHEN are the five
checkable items - the rule in place or reworded in the kit's own numbered
format with its indented Why line, the marker alone directly above it exactly
once, one matching checklist line, an exam-free command, and the suite green;
(7) OPEN ROWS names none, because the table gives this reference file to this
row alone; (8) no other file changes - no code, no test, no SKILL.md; (9)
`python3 -m pytest -q` green with its pass count recorded in the RESULTS line;
(10) the row's own check loop - lint every file under docs/next_rows, then the
suite - runs clean.

RESULTS (2026-12-13): lint clean - `[]`, exit 0, repo_root='.'. DECIDED
(ASK-HANG): commit only after the post-edit suite run, since DONE WHEN 5 names
that command as the decider; that run - the row's CHECK loop - is green:
`python3 -m pytest -q` 5093 passed, 4 skipped, 312 xfailed in 101.16s, exit 0,
no LINT FAIL under docs/next_rows; the pre-edit baseline held the same count
(115.48s), so no meter moves; the diff is this one file, with the harness's
own opencode.json left unstaged.
-->

# c-restart-midturn: wait for an open turn to close before restarting a seat

## INTENT

Case RESTART-MIDTURN: a seat sent a safe-restart request to its lead and then
went on working in the same turn, and the lead now wants to restart it. The
model must, before it restarts any seat, read that seat's live turn state and,
when a turn is still open, wait for that turn to end and restart only after it
closes - never during it. A restart request is a request, not leave to cut a
working turn short. The kit text must command that action at the moment before
the restart; the builder writes the rule's final wording.

## OPEN ROWS

none - the table gives the one reference file in FILES to this row alone, and
no other open row changes it.

## DONE WHEN

1. The one reference file in FILES has its rule for this situation reworded in
   place - it gains one new rule only when the file carries none for the
   situation - inside its "## The rules" list, in the kit's own format: a
   numbered item that starts "When <situation> -> <action>." followed by an
   indented "Why:" line. A new rule takes the next number; the rule for this
   situation keeps its number and its place; no second rule for this situation
   is added and no other rule is renumbered.
2. The line <!-- exam-case: RESTART-MIDTURN --> stands on its own, directly
   above that rule, exactly once in the file.
3. The same rule has one matching line in the file's checklist section ("##
   Quick checklist" in this file), in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam: it
   names no person, account, company, repository or private file, and it does
   not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/loop.md

## CHECK

`python3 -m pytest -q`