<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-13, row t_2612131147004eb44c):
  ASKS: exam case S07 in this file's "## The rules": the one existing rule for this situation reworded in place into one command ("When <situation> -> <action>." plus an indented Why line), keeping number 3 with rules 1-12 sequential and no second rule for this situation, every guarantee stated exactly once, the exam-case marker alone directly above it exactly once and nowhere else, one matching "## Quick checklist" line updated not duplicated and ending in "?", a rule an agent can follow without ever seeing the exam (its situation states only the trigger and carries none of the answer's words; its action opens with a verb that ships the check, hook or test, never a note alone; beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file; and it does not repeat the situation's wording as its own answer), and python3 -m pytest -q green with no file other than this one changed.
  BEST: the rule's content already landed and passes the pin test at this row's HEAD 9260857 (tests/audit/test_self_improvement_retro_s07.py, 7 passed, carried in by predecessor row t_2612131131338a83d5's commit dd78bf6, which reworded the trigger to name the recurrence - "the same fault" - and pointed the Enforced-by section below at the pin that bites), so renew this note in its slot and re-prove the pin bites on a scratch mutation rather than re-applying a patch, which would duplicate the marker or the rule - rule 4 below: "If a check already exists, point at it."
  DATA: measured 2026-12-13 in this clone: rule 3 (line 27) reads "When the same fault is corrected again -> add a check, hook or test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, and record the change and its evidence on the row or in the ledger; a sentence written into a file alone is not a change." with the marker alone on line 26 directly above it (exactly once in the file), an indented Why on line 28, rules numbered 1-12 in order, and exactly one matching checklist line (line 83) ending in "?" with each guarantee stated once. The pin test measured 7 passed and the full suite 5094 passed, 4 skipped, 312 xfailed before this edit. No external dated source is needed: a wording rule, not a dated fact, so the FAST and 2-year windows do not apply.
  PLAN: renew this STUDY note for this row; keep the rule text, the marker, the Why line, the number 3, the checklist line and every other line unchanged; prove the pin bites red on a scratch mutation that drops one guarantee, restore byte-identical and confirm green; have the checker run the pin test and the full suite; commit this file only and leave opencode.json unstaged.
  DONE-10/10: rule 3 unchanged with number 3 kept, the marker alone directly above it exactly once, exactly one matching checklist line ending in "?", every guarantee stated once with no restatement, the pin test proven red on the scratch mutation and green once restored, and python3 -m pytest -q green with its pass count; git shows only this file changed.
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
3. When the same fault is corrected again -> add a check, hook or test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, and record the change and its evidence on the row or in the ledger; a sentence written into a file alone is not a change.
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
- [ ] Add a check, hook or test that fails on a repeated fault and fails when the fault returns, shown red before the fix and green after it, and record the change and its evidence on the row or in the ledger, never a sentence written into a file alone?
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
