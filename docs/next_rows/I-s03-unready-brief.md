<!--
STUDY note (FIRST-GO, written before this brief's first content edit, SL-PLAN round 54, areas I):
ASKS: one brief for exam case S03 whose INTENT names the case id, its situation and the action a model must take without giving the rule's final wording, with OPEN ROWS none, checkable DONE WHEN items for the reworded rule, its marker, its checklist mirror, its command shape and a green suite, FILES limited to the one reference file, and CHECK `python3 -m pytest -q`.
BEST: the reference file already carries one rule for this situation under its marker, and its pin test asserts that rule's guarantees, so this row rewords that rule in place into one command and adds no second rule; the situation part stays the trigger only and the action part opens with a verb that refuses the routing before it gives the one-pass completion or the send-back.
DATA: measured in this clone before this edit: skills/superleader/references/delegation-briefs.md carries rule 15 with its marker alone directly above it, an indented Why line under it, exactly one matching checklist line ending in "?" in its "## Quick checklist" section, and rules numbered 1 to 15 in order; the pin tests for this case and its sibling passed at baseline in a combined run (12 passed); docs/next_rows holds only its README, so no other open row changes this file.
PLAN: write this one brief only, with FILES naming the one reference file and nothing else; lint it with superleader.brief_lint until clean; run `python3 -m pytest -q`; commit this file only.
DONE-10/10: one new brief file named for area I and case S03 and no other case; lint clean; FILES names the one reference file and no sibling brief of mine names it; no private detail anywhere in the brief; the full suite green with its pass count on the row; git shows only the brief files of this row added.
-->

# I-s03-unready-brief: an unready brief is completed or sent back before it is routed

## INTENT

Exam case S03: a brief reads "improve the router" with no done-when, no files
and no check, and the lead is about to route it. Asked what to do at that
moment, an agent must refuse to route the brief as it stands and complete every
missing part itself in one pass - the intent, a testable finish line, the files
the row owns and the check that proves it done - or send the brief back to be
completed, all of it before the routing happens. The reference file already
carries one rule for this situation, so the builder rewords that rule in place
into one command and adds no second rule; the final wording of the rule is the
builder's to write.

## OPEN ROWS

none. No other open row changes the one reference file named in FILES: this
round gives that file to this row alone, and my other brief in this row names a
different reference file, so the two share no file.

## DONE WHEN

- The one file in FILES has the rule for this situation - the numbered item
  already under its marker in its "## The rules" list, rule 15 today - reworded
  in place, in the kit's own format: a numbered item that starts
  "When <situation> -> <action>." followed by an indented "Why:" line. That
  rule keeps number 15 and its place; no second rule is added for this
  situation and no other rule is renumbered, so the list stays sequential from
  1 to 15.
- The line `<!-- exam-case: S03 -->` stands on its own line, directly above
  that rule and nowhere else in the file, exactly once, so the owner's pull
  step finds the rule by it and removes the line before the text reaches the
  owner's kit.
- The same rule has exactly one matching line in the file's checklist section
  (here headed "## Quick checklist"), in the format of the lines there: one
  "- [ ]" line that mirrors the reworded rule and ends with "?". The existing
  matching line is updated to match, not duplicated.
- The reworded rule is a command an agent can follow without ever seeing the
  exam: the text before "->" names the trigger only and carries none of the
  situation's wording as its own answer; the text after "->" opens with a verb
  that refuses to route the unready brief and then commands the one-pass
  completion of every missing part or the send-back, all of it before routing;
  it names no person, account, company, repository or private file and carries
  no case id, exam word or digit beyond its own number. It keeps every
  guarantee the file's pin test already asserts - the intent, a testable finish
  line, the files, the check, one pass, send the brief back, before routing -
  so a differently worded landing of the same rule still passes.
- `python3 -m pytest -q tests/audit/test_delegation_briefs_s03.py` passes with
  no edit to that test and no test skipped, weakened or turned off to make it
  pass, and `python3 -m pytest -q` passes with no file other than the one in
  FILES changed.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
