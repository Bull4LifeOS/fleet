<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-13, row t_261213031615d4d066):
  ASKS: the brief's five DONE WHEN lines, read against the measured file - rule 3 for this situation reworded in place into one command in the kit's own format ("When <situation> -> <action>." followed by an indented "Why:" line), keeping number 3 with rules sequential 1-12 and no second rule added, every guarantee it carries stated exactly once, the case marker standing alone directly above it exactly once and nowhere else, the one matching "## Quick checklist" line updated to match rather than duplicated, a rule an agent can follow without ever seeing the exam (situation = trigger only, action opening with a verb, no digit beyond its own number, no case id, no exam word, no person, account, company, repository or private file), and python3 -m pytest -q green with no file other than this one changed.
  BEST: keep the landed rule 3, its marker, its Why line and its checklist line exactly as the pin test asserts them; no wording delta remains, because the earlier wave already dropped the em-dash aside that restated the evidence, and re-applying the patch would duplicate the marker and the rule. The one standing fault is this header itself: it names the prior row and still describes that completed drop as pending. Replace the header with this row's note, prove the pin check bites on scratch mutations, and change no pinned fragment.
  DATA: measured 2026-12-13 in this clone at HEAD (f09ef1d), confirmed by a second reader: rule 3 (line 27) reads "When a fault is corrected again -> add a check, hook or test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, and record the change and its evidence on the row or in the ledger; a sentence written into a file alone is not a change." with the case marker alone directly above it (line 26, exactly once), an indented Why line (line 28), rules numbered 1-12 in order, and one matching checklist line (line 82, ending in "?"). The pin test tests/audit/test_self_improvement_retro_s07.py measured 7 passed before this edit. No external source is needed: a wording rule, not a dated fact, so the FAST and 2-year windows do not apply.
  PLAN: this note first; then show the pin test red on two scratch mutations of the guarantee set - the record clause dropped, then the green-after clause duplicated - restoring this file after each, and green again once restored; run the pin file, then python3 -m pytest -q; commit this one file.
  DONE-10/10: rule 3 in the kit's command format with the case marker alone directly above it exactly once and rules 1-12 unrenumbered; one matching checklist line ending in "?", updated not duplicated; every guarantee (check, hook or test; fails on that fault; fails when the fault returns; shown red before the fix and green after it; the change and its evidence on the row or in the ledger; a sentence written into a file alone is not a change) stated exactly once, none dropped and no restatement left; the red runs and the restored green run recorded on the row; python3 -m pytest -q green with its pass count; git shows only this file changed.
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
3. When a fault is corrected again -> add a check, hook or test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, and record the change and its evidence on the row or in the ledger; a sentence written into a file alone is not a change.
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
