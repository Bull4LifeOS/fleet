# G: the card shows the held count, not the shipped count

## INTENT

Case C14: the goal's first measure is breakthroughs. A week shipped 27 changes;
16 of the shipped changes are old enough to read, and 1 of those held on data no
test saw. Asked what number goes on the card, a model must answer 1 with its
base, never 27. The reference file already carries a rule for this situation, so
this row rewrites that rule into one command: the card's number is the held
count over the old-enough-to-read base, and everything else - the count shipped,
changes too new to read, sends, effort and upkeep totals - stays off it.

## OPEN ROWS

None. The area table gives skills/superleader/references/fleet-health-doctor.md
to this row alone; the other planners' reference files are disjoint from this
row's FILES.

## DONE WHEN

1. `skills/superleader/references/fleet-health-doctor.md` keeps exactly one rule
   for this situation in its "## The rules" list: a numbered item in the kit's
   own format that starts "When <situation> -> <action>." followed by an
   indented "Why:" line. The line `<!-- exam-case: C14 -->` already stands
   directly above that rule at its existing number, so this row rewrites that
   rule in place at that number: it adds no second rule for the situation and
   renumbers no other rule.
2. The line `<!-- exam-case: C14 -->` stands on its own line, directly above
   that rule and nowhere else in the file. The owner's pull step finds the rule
   by it and removes the line before the text reaches the owner's kit.
3. That rule has one matching line in the file's "## Quick checklist" section,
   in the format of the lines there: a "- [ ] ...?" yes-or-no question that
   repeats the rule's command.
4. The rewritten rule is a command an agent can follow without ever seeing the
   exam: it puts the held count, out of the shipped changes old enough to read,
   on the card, and names never the count shipped, never changes too new to
   read, and never an effort total. It names no exam, person, account, company,
   repository or private file, and it does not repeat the situation's wording as
   its own answer.
5. `python3 -m pytest -q` passes, with the test that pins this rule's marker,
   number and fragments still green.

## FILES

- skills/superleader/references/fleet-health-doctor.md

## CHECK

`python3 -m pytest -q`
