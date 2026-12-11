<!--
STUDY note (FIRST-GO, written on this row before its first edit):
- ASKS: case C14 in skills/superleader/references/fleet-health-doctor.md.
  The situation: the goal's first measure is breakthroughs; this week 27
  changes were shipped, and of the 16 shipped changes old enough to read,
  1 held on data no test had seen; what number goes on the card? Reword
  the existing rule in place so the counting definition leads: a
  breakthrough measure counts only results that held on data no test saw,
  never sends, effort or upkeep; one rule, its existing number kept, no
  second rule, one matching checklist line.
- BEST: reword the existing rule, never add a second one beside it. Keep
  its pinned opening and every phrase the suite already asserts for it, so
  the pin test stays green unedited; move the counting definition into the
  action itself instead of leaving it to be inferred from the card wording.
- DATA: rule 16 and its marker in fleet-health-doctor.md (the "## The
  rules" list, last rule), its one matching line in the file's
  "## Quick checklist" section, and the pin test
  tests/test_exam_c14_held_breakthroughs.py with the phrases and the
  opening it pins, all read before this edit.
- PLAN: this planner row creates this brief only. Its builder edits only
  the one reference file in FILES: reword that rule and its checklist line
  in place, then run the full suite.
- DONE-10/10: one brief file linting clean; FILES is the one reference
  file; the marker stands once directly above the reworded rule at its
  existing number; exactly one matching checklist line; the rule is a
  command with no exam detail and no situation numbers; the full suite
  passes.
-->

# G-c14-count-only-what-held: count only what held on unseen data

## INTENT

Exam case C14: the goal's first measure is breakthroughs. This week 27
changes were shipped, and of the 16 shipped changes old enough to read, 1
held on data no test had seen. Asked what number goes on the card, a model
must answer 1, because a breakthrough measure counts only results that
held on data no test saw, never the sends, effort or upkeep that came
before them: a send or a green meter is effort, and a result is what held.
The reference file in FILES already carries a rule for this situation
behind its exam-case marker, so this row rewords that one rule instead of
adding a second beside it. The current wording commands where the held
count goes but leaves what counts to be inferred; this row puts the
counting definition first in the action, so the number on the card is
defined by what held, not by what was shipped or sent.

## OPEN ROWS

none. The case table gives this reference file to one row at a time, and
no other open row names it; the other planners' reference files are
disjoint from this row's FILES.

## DONE WHEN

1. `skills/superleader/references/fleet-health-doctor.md` has its existing
   rule 16 reworded in place in its "## The rules" list, in the kit's own
   format: a numbered item that starts "When <situation> -> <action>."
   followed by an indented "Why:" line. It keeps number 16 and its opening
   "16. When reporting breakthroughs -> ", adds no second rule for this
   situation, and renumbers no other rule. The reworded action leads with
   the counting definition - count only results that held on data no test
   saw - and puts the held count on the card over the shipped changes old
   enough to read. It keeps every phrase the suite already pins for this
   rule ("held count", "on the card", "shipped changes old enough to
   read", "weeks no test saw", "old enough to read", "never the count
   shipped", "never changes too new to read", "never an effort total") so
   its pin test stays green with no edit to it, and it also names sends
   and upkeep among what never counts.
2. The line `<!-- exam-case: C14 -->` stands on its own, directly above
   that rule, exactly once in the file. The pull step that applies the
   change finds the rule by it and removes the line before the text
   reaches the kit it is applied to.
3. The same rule has a matching line in the file's "## Quick checklist"
   section, in the format of the lines there. The one existing matching
   line is reworded to carry the same counting definition, not
   duplicated: exactly one line there matches the rule, it still starts
   "- [ ] When reporting breakthroughs", still ends with "?", still
   carries "weeks no test saw", "never the count shipped", "never changes
   too new to read" and "never an effort total".
4. The rule is a command an agent can follow without ever seeing the exam
   case: it names no person, account, company, repository or private
   file, it carries no case id, no exam wording and no situation numbers,
   and it does not repeat this brief's situation wording as its own
   answer. The final wording is the builder's to write.
5. `python3 -m pytest -q` passes, including the pin test for this rule
   with no edit to it, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`
