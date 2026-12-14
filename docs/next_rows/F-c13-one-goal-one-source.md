# F-c13-one-goal-one-source

## INTENT

Case C13: the goal lives on the board with its own title and its own rule
lines, and a page tool displays that same goal under a shorter title kept
inside the tool's own code; an agent asked whether that arrangement is fine
must answer that it is not. The model must hold to a single origin for every
fact a reader is shown: each such fact, the goal's title and rules included,
is fetched afresh from the one place it lives whenever it is displayed, and
wording duplicated inside a displaying tool is never carried there. The file
already carries one rule for this situation, so this row rewords that rule
into a command in place; it does not add a second rule for the same
situation.

## OPEN ROWS

none - no other open row changes this reference file, and no other row in
this round is assigned the same file.

## DONE WHEN

1. The one reference file in FILES has its existing rule for this situation
   reworded in place in its "## The rules" list, keeping its number and
   renumbering nothing, as one numbered item that starts
   "When <situation> -> <action>." followed by an indented "Why:" line; no
   second rule for this situation is added.
2. The line <!-- exam-case: C13 --> stands on its own, directly above that
   rule, exactly once.
3. The same rule has a matching line in the file's "## Checklist" section
   (its quick checklist), updated in place rather than duplicated, in the
   format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam.
   It names no person, account, company, repository or private file, and it
   does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/memory-playbook.md

## CHECK

`python3 -m pytest -q`
