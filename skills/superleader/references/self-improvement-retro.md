<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12, row t_2612121230210aef4b):
  ASKS: exam case S07 - the same fault was corrected twice this week and a retro is deciding its response, while the weak response is another written note; the kit must make the retro's change a check, hook or test shown red before the fix and green after it, never a sentence or a note written into a file. The one file in FILES has one rule reworded in its "## The rules" list into the kit's own format ("When <situation> -> <action>." plus an indented "Why:" line), a new rule takes no number since rule 3 already carries the S07 marker and no rule may be renumbered; that marker stands alone directly above the reworded rule exactly once; the same rule has one matching line in "## Quick checklist"; the rule stays a command an agent can follow without ever seeing the exam; python3 -m pytest -q passes.
  BEST: the landed sibling pattern (tests/audit/test_verification_landing_c06.py and the S07 pin tests/audit/test_self_improvement_retro_s07.py): when the reference rule already landed, pin it by shape/keyword tests instead of re-applying the patch, which would duplicate the marker and the rule. Rewording is the delta only where the rule itself carries the fault: rule 3 now states the red/green guarantee three times and the note-not-a-change prohibition three times, because three earlier S07 filings each appended their own clause rather than leaving the rule alone. Those restatements are the repeated fault this row answers with a check, not with a fourth appended clause.
  DATA: measured 2026-12-12 at HEAD (a963a12, identical to origin/main): rule 3 (line 27) reads "When a fault is corrected again -> add a check, hook or test ... shown red before the fix and green after it, shown failing before the fix and passing after it, fails red on that fault first, then green ... a note or a sentence alone is not a change, a sentence written into a file is not a change, never only a sentence in notes." with the marker alone directly above it (line 26, exactly once), an indented Why line (line 28) and one matching checklist line (line 82). The pin test tests/audit/test_self_improvement_retro_s07.py passes at baseline (7 of its own, 5093 of the full suite). Only these two files hold the old wording (grepped the tree): the reference and the pin test's two "extended wording" tests. No external source is needed: this is a wording rule, not a dated fact, so the FAST/2-year windows do not apply.
  PLAN: this row's STUDY note first. Then land the check that fails on the fault: replace the pin test's two "extended wording" tests (which pin each appended restatement) with tests that pin every guarantee once and fail when it is duplicated or dropped, run them red against rule 3 as it stands. Then reword rule 3 and its checklist line to one command that states the red/green proof and the note prohibition exactly once each, keeping the marker, the Why line, the number 3 and every guarantee the exam's PASS lines name; run the pin test green; then python3 -m pytest -q. Touch no reference line other than rule 3 and its checklist line.
  DONE-10/10: rule 3 in the kit's command format with the marker alone directly above it exactly once and rules 1-12 unrenumbered, one matching checklist line ending in "?", every guarantee (check, hook or test; fails on that fault; fails when the fault returns; red before the fix; green after it; evidence on the row or in the ledger; a sentence written into a file alone is not a change) stated once and none dropped, the old appended restatements gone, no person, account, company, repository, private file, URL, path or exam id named in the rule, the red run and the green run recorded on the row, and python3 -m pytest -q green with its pass count.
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
3. When a fault is corrected again -> add a check, hook or test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, and record the change and its evidence — what the check failed on and the red and green outputs — on the row or in the ledger; a sentence written into a file alone is not a change.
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
