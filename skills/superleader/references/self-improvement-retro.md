<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-15, row t_261215123932891c54):
  ASKS: this brief's five DONE WHEN lines, each held against this one file - the marker is present, so rule 3 is kept in place as the one command for a repeated fault ("When <situation> -> <action>." plus an indented Why line) with its number and rules 1-12 sequential, no second rule for this situation, no rule renumbered, every guarantee stated exactly once, the exam-case marker alone directly above the rule exactly once and nowhere else, one matching "## Quick checklist" line kept not duplicated and ending in "?", a command an agent can follow without ever seeing the exam (its situation states only the trigger and carries none of the answer's words; its action opens with a verb that ships the check, hook or test and states that it fails on that fault, fails when the fault returns, is shown red before the fix and green after it, and records the change and its evidence; beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file; and it does not repeat the situation's wording as its own answer), and python3 -m pytest -q green with no file other than this one changed.
  BEST: the landed sibling pattern (row t_261215105418778a16, 63cc4ea; tests/audit/test_self_improvement_retro_s07.py, 7 passed at HEAD): rule 3 already stands in the command form with each guarantee in one wording and its checklist line mirrored, so renew this note in its slot and keep the rule, marker and checklist byte-identical, never a second rule, a duplicated marker or an appended restatement - a reword now could only restate a guarantee, which is the very repeated fault S07 names.
  DATA: measured 2026-12-15 in this clone before this row's edit: baseline md5 b664d19b9337469273b71b9b3fdf237e, the pin test 7 passed, and the full suite 6099 passed, 4 skipped, 814 xfailed; rule 3 (line 28), the marker alone on line 27 directly above it (exactly once in the file), an indented Why on line 29, rules numbered 1-12 in order, and exactly one matching checklist line (line 84) ending in "?" mirroring the rule, with "fails on that fault", "fails when the fault returns", "shown red before the fix and green after it", "record the change and its evidence" and "a sentence written into a file" each stated once. Red proof this row: dropping "fails when the fault returns" from rule 3 turned the pin red (2 failed, 5 passed - test_s07_rule_answers_with_the_check_not_the_situation and test_s07_rule_3_states_each_guarantee_once); restoring this row's file byte-identical (md5 007a7369bc837e70adc2b7d50045d427) kept the pin green at 7 passed. git status shows opencode.json modified before this row and it stays unstaged. No external dated source is needed: a wording rule, not a dated fact, so the FAST and two-year windows do not apply.
  PLAN: renew this STUDY note in its slot for this row and keep rule 3, its checklist line, the marker, the Why line, the number 3 and the numbering byte-identical - the landed wording already meets every DONE WHEN line, so a further reword could only restate a guarantee; prove the pin bites by dropping "fails when the fault returns" from rule 3 and running it red, then restore byte-identical and run it green; run the full suite; the checker sub-agent re-runs the pin test and the full suite against the DONE WHEN lines; commit this file only (adding only this path, so the pre-existing opencode.json change stays out).
  DONE-10/10: rule 3 (line 28) keeps number 3, rules 1-12 sequential, no second rule for this situation, each guarantee once with no appended restatement, and it is a command whose situation is the trigger only and whose action opens with a verb that ships the check; the marker stands alone on line 27 directly above the rule exactly once and nowhere else; exactly one checklist line (line 84) mirrors the rule and ends in "?"; the pin test went red on the dropped guarantee and green once restored byte-identical, and the full suite is green at 6099 passed, 4 skipped, 814 xfailed; git shows only this file changed in this row's commit.
-->


# Self-improvement and retro

Every correction becomes a change in the environment, a check or a hook or a tool, not a promise. Keep a change only if its meter moved.

## When it applies

- When the same kind of fault is corrected twice.
- At the end of a work day or a long session.
- Before and after any change to the lead's own tools, rules or roster.

## The rules

1. Order the retro: hand-edits made today, corrections today, the rules-door report, the meters that are red, then the do-not-repeat ledger. When time is short -> do them in this order.
   Why: Corrections and hand-edits are the highest-signal evidence.
2. Rank repeated faults by minutes lost, not by count of mentions. When two faults compete -> fix the one that cost more time.
   Why: Minutes are the common currency of gain.
<!-- exam-case: S07 -->
3. When the same fault is corrected again -> add a check, hook or test that fails on that fault and fails when the fault returns - shown red before the fix and green after it - and record the change and its evidence on the row or in the ledger; a sentence written into a file alone is not a change.
   Why: A check runs every time; a rule is read once. A note does not run.
4. If a rule was shown and still broken, enforce it with a hook. If a check already exists, point at it. Only if neither exists, propose a new check.
   Why: Three branches keep the retro from piling up prose.
5. Change one thing at a time and name its meter. When the meter did not move -> the change was wrong; revert it.
   Why: A change with no measure is a guess.
6. Keep an archive of every variant with its lineage and score, and branch from any promising one, not only the newest. When a new version scores lower -> keep the old one as the base.
   Why: An archive of variants with empirical validation lifted benchmark scores from 20.0% to 50.0% on one test and 14.2% to 30.7% on another, with sandboxing and human oversight.
7. Test a self-change in a sandbox first, on the real data shape. When the sandbox is red -> the change does not ship.
   Why: Self-modification without validation drifts.
8. Write the failed approach into the ledger with the cause. When a refuted idea resurfaces -> the ledger answers it.
   Why: Refuted work repeated is pure loss.
9. Treat the tool you improve as the product: measure, then change. When a tool is used wrongly by agents -> change its description before its code.
   Why: Description rewrites gave a large time cut in a published run.
10. Never grow caps on yourself. When a meter and a fix are in reach -> use them instead of a cap.
   Why: Caps hide the cause.
11. End each retro with the line for the next one: what to change next time, or "nothing to change".
   Why: A retro that does not queue the next change is a diary.
12. Hard limits are few and named: money, keys, the live system, a new paid service. Everything else is guidance and may be changed the same turn when it blocks the task, with its own selftest.
   Why: Over-wide hard rules block the very improvements the loop exists for.

## Anti-patterns

- "I will be more careful next time."
- A new rule added with no check behind it.
- Keeping every variant but never branching from the old good one.
- Changing three things and crediting one.
- A retro written once a month.
- A guard added that blocks the lead's own improvement.

## Evidence

- Darwin Godel Machine, https://arxiv.org/abs/2505.22954: an archive of agent variants plus empirical validation; SWE-bench 20.0% to 50.0%, Polyglot 14.2% to 30.7%; sandboxing and human oversight were used.
- ACE, https://arxiv.org/abs/2510.04618: delta updates beat full rewrites; +10.6% agent tasks, +8.6% finance.
- Anthropic research system, https://www.anthropic.com/engineering/multi-agent-research-system: the agent can rewrite its own tool descriptions; 40% faster task completion afterwards.
- Failure study, https://arxiv.org/abs/2503.13657: failure-mode counts as the ranking input.

## Enforced by

- retro (scripts/superleader/retro.py): ranks repeated faults by minutes lost; `python <skill>/scripts/sl.py retro FILE`.
- ledger (superleader/ledger.py): the failed-approach ledger. (built: the kit package superleader/ at the root of the fleet kit repository)
- S07 rule 3: pinned by tests/audit/test_self_improvement_retro_s07.py - the marker, the command wording, the red-then-green proof and the one matching checklist line.
- Not yet enforced: keep-or-revert by meter with a lineage archive - see docs/next_rows/H-pass-ledger.md.
- Not yet enforced: the eval runner that scores the lead itself - see docs/next_rows/H-eval-runner.md.

## Worked example

The lead was corrected twice for closing a row on a branch push. Retro: step 1 shows two corrections. The default fix is a check: the verify gate that blocks a close with no passing check (a brief is filed). The meter to watch is "rows closed without evidence", expected to fall to zero in a week.
A week later the meter did not move. The change is reverted and the ledger records "message reminder, no effect".

## Quick checklist

Read before closing a pass; each line is a yes or no.

- [ ] Order the retro: hand-edits made today, corrections today, the rules-door report, the meters that are red, then the do-not-repeat ledger?
- [ ] Rank repeated faults by minutes lost, not by count of mentions?
- [ ] Add a check, hook or test that fails on a repeated fault and fails when the fault returns - shown red before the fix and green after it - and record the change and its evidence on the row or in the ledger, never a sentence written into a file alone?
- [ ] Change one thing at a time and name its meter?
- [ ] Keep an archive of every variant with its lineage and score, and branch from any promising one, not only the newest?
- [ ] Test a self-change in a sandbox first, on the real data shape?
- [ ] Write the failed approach into the ledger with the cause?
- [ ] Treat the tool you improve as the product: measure, then change?
- [ ] Never grow caps on yourself?

## Related references

- memory-playbook.md
- verification-landing.md
- loop.md
- Back to the index in SKILL.md.
