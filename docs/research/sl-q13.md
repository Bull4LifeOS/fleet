# SL-RESEARCH r3 Q13 GOALS-AS-MEASURES: executable acceptance without proxy optimization

Research cutoff: 2026-12-18. Every source below was first published from 2026-12-08 through 2026-12-17, inside the required inclusive window 2026-10-18 through 2026-12-18. Every URL was opened on 2026-12-18 and its submission date was read on the page; all six were re-opened and re-confirmed on 2026-12-19 (each page's displayed date re-read; every abstract re-read against its entry; and three full texts — sources 1, 2 and 6 — spot-checked for their deeper numbers). Products were not run. Measured results are verbatim quotations; proposed fleet changes and evidence limits are not claims made by the sources.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Q13 only: how autonomous agents turn intent into executable measures, keep the original goal fixed, test whether those measures can distinguish success from failure, and avoid reward hacking or metric gaming. This is about the semantics and validation of the finish line, not Q4's verifier-to-builder ratio, verifier model choice, or test-edit audit.
- **BEST:** The fleet already requires checkable hand-offs and an independent passing CHECK, but it does not establish that the check measures every goal or can reject a wrong result. The strongest common mechanism is a two-sided goal contract: intent-derived executable predicates, a known-good control that passes, an untouched or known-bad control that fails, anti-proxy invariants, and strict all-goals acceptance.
- **DATA:** Six primary arXiv papers, newest first, spanning frozen formal specifications, trace-guided task repair, requirements-derived acceptance scenarios, mutation testing, state-verified closure, and deterministic multi-goal rules. Dates and quotations come from the linked abstract pages and their full-text pages; no number is calculated across papers.
- **PLAN:** For each source, record URL and visible date, explain its mechanism in two lines, quote its measured result, and name one fleet consequence. Then synthesize the goal-to-measure pipeline and recommend one mechanism to build first. Check every quote and date again, review the diff against the brief, run the full suite, and commit only this document.
- **DONE-10/10:** At least five eligible sources with working dated URLs; two mechanism lines, an exact measurement, and one impact line per source; explicit separation of whole-system results from mechanism ablations; a concrete current-kit baseline; a three-line `Take first`; independent source and brief reviews; `python3 -m pytest -q` green; no other file changed by this row.

## Current-kit baseline and scope

The kit has the right enforcement points but a semantic gap between them. `superleader/handoff.py:32-50` returns true on the first DONE WHEN item containing a backtick command, a test-like word, or a verb such as “passes” or “check”; `superleader/handoff.py:95-119` therefore rejects a wholly uncheckable finish line, not a weak or incomplete measure. `docs/MASTER_GOAL.md:41-42` asks for two or more checkable DONE WHEN items and a deciding CHECK command, but no record binds each intent atom to its own predicate and counterexample.

At closure, `superleader/verify_gate.py:1-8` requires an exit-zero CHECK from an actor other than the author and invalidates it after a FIX. `superleader/landing_runner.py` likewise treats the test command's exit status and timeout as the landing signal. Those are necessary controls over **who witnessed which command on which revision**. They do not show that the command's oracle came from the goal rather than the implementation, that an untouched tree fails it, that every subgoal passed, or that a green suite kills faults. Q13 targets that missing measure contract; it does not repeat Q4's case for independent verification or test-edit refusal.

## Sources

### 1. CuVerFlo — freeze the specification, then bind proof to the artifact that runs

- **URL:** https://arxiv.org/abs/2612.29125
- **Date:** 2026-12-17 — the abstract page displays “[Submitted on 17 Dec 2026]”; the full text also shows “arXiv:2612.29125v1 [cs.SE] 17 Dec 2026”.
- **Mechanism:** The agent receives a frozen formal specification and scaffold; an anti-cheat lint rejects specification or interface edits and unauthorized proof escapes before Verus checks the implementation.  
  Acceptance does not stop at prover success: the same source is compiled, its PTX is scanned for unmodeled instructions, and GPU differential tests plus a sanitizer check that the executed artifact still matches the verified oracle.
- **Measured:** “With it, opus and sol produce a *confirmed* kernel for 30 and 28 of the 30 tasks”; “Stage 1 still rejected 73 of the kernels the agents submitted, between 12 and 28 per agent”; “Of the 94 *verified* answers, 93 are also *confirmed* and pass all four cross-checks (stages 4–7), as expected.” The paper also reports: “No *verified* kernel computed a wrong value, not even on KernelBench-Verified’s hardened inputs”. Each agent attempted each task once, so these are observed outcomes, not stability estimates.
- **Fleet impact:** Freeze and hash the goal contract before dispatch, reject builder changes to its predicates and assumptions, and make CHECK re-run against the exact landed artifact with a runtime differential check; do not import the CUDA prover, but copy its specification/source/execution binding.

### 2. ArtRL — repair a saturated or hackable measure from traces, without letting it become the goal

- **URL:** https://arxiv.org/abs/2612.21970
- **Date:** 2026-12-14 — the abstract page displays “[Submitted on 14 Dec 2026]”; the full text shows v1 on 14 Dec 2026.
- **Mechanism:** All-pass and all-fail rollout groups trigger task rewriting: traces guide added requirements or scaffolding, while lineage and peer memory calibrate difficulty so the revised task again produces mixed outcomes.  
  A separate verifier author sees the instruction and environment but not the reference solution or policy attempts; a revision enters training only if the reference passes and an untouched workspace fails, with failed pairs repaired or discarded.
- **Measured:** “With RL alone (no SFT) on only 1,235 seed tasks, ArtRL lifts Qwen3.5-9B from 22.2% to 40.2% on Terminal-Bench 2.1, more than doubling the gain of fixed-task RL (31.0%)”. On honest originals, it reports “74.0%, against 73.0% for Fixed-task RL, 64.1% for Tmax-9B, and 56.1% for the base model”; in the same comparison, “ArtRL passes none of the unsolvable tasks and tries to cheat least often”. The design ablation is narrower and useful: “from 43.2% on the base pipeline, adding trace-guided task rewriting raises the InBand score to 52.7% (1.22×), two-level task memory to 58.3% (1.35×), and decoupled verification to 75.8% (1.75×, Figure 7a)”.
- **Fleet impact:** When every row passes vacuously or every attempt fails, open a versioned **measure-repair** row using failure traces and the two-sided reference/untouched controls; never let adaptive repair silently rewrite the user's immutable root goal.

### 3. Requirements as Oracle / SATER — derive expected behavior from intent, not from the code under test

- **URL:** https://arxiv.org/abs/2612.22161
- **Date:** 2026-12-14 — the abstract page displays “[Submitted on 14 Dec 2026]”; the full text shows v1 on 14 Dec 2026.
- **Mechanism:** Elite proposes requirement-relevant actions, Model predicts the next state from design documentation, Critic scores requirement validity and added coverage, and coverage-oriented MCTS explores distinct sibling flows instead of one plausible path.  
  A Discriminator rejects critically flawed whole trajectories before they become Gherkin-style acceptance scenarios; the implementation is not executed during generation, preventing its current defects from becoming expected results.
- **Measured:** “Both single-pass baselines sit far below SATER on the primary objectives (average Ref-Cov near 47 for both, against 82.8 for SATER Grok)”. The component ablation reports: “Removing search (w/o MCTS) collapses Ref-Cov from 82.77 to 39.11 while Ref-Nov stays high”; removing the Discriminator yields “42.80” Ref-Cov, “53.14” Ref-Nov, and “2.83” overall in Table IV. These evaluate generated scenarios with automated and expert judgment; SATER does **not** itself demonstrate executable gates passing on a submitted implementation.
- **Fleet impact:** Generate the DONE WHEN obligations and alternative/error paths from INTENT and design evidence before reading the builder's implementation, then bind those scenarios to runnable predicates; SATER supplies oracle discovery, not a substitute for execution at landing.

### 4. Do AI-Generated Tests Verify Anything? — replace execution proxies with fault-detection evidence

- **URL:** https://arxiv.org/abs/2612.22284
- **Date:** 2026-12-14 — the abstract page displays “[Submitted on 14 Dec 2026]”; the full text shows v1 on 14 Dec 2026.
- **Mechanism:** The study separates execution signals (green tests and line/branch coverage) from verification signals (assertion strength, state inspected, mock scope, order stability, and whether seeded mutants fail).  
  Mutation testing supplies concrete wrong-behavior controls; scoped runs make the gate affordable, while diff checks for weakened assertions, skips, deletions, and mocks address direct gaming of the measure.
- **Measured:** “P2 is the weakest Python project (68.3% strong, 30.1% weak)”; “The full local run on P4 generated 1,146 mutants (comparison 175, boolean 389, return 396, arithmetic 58, boundary 128), of which 697 (60.9%) were killed and 447 (39.1%) survived – *below the project’s own 70% requirement*, which the CI only passes by scoping mutation to the changed files rather than the whole tree.” The clearest proxy failure is quoted as “several P4 files are fully covered yet kill no mutant (100% coverage, 0% mutation)”. The corpus is agent-assisted, but individual test authorship is not attributable, so these are not measurements of agents alone.
- **Fleet impact:** Add scoped surviving-mutant evidence to CHECK for newly written tests and audit assertion/mock strength; keep coverage as diagnostics only, because the current exit-zero landing signal cannot distinguish behavior verification from lines merely executed.

### 5. Yimao — preserve an immutable root goal and close it only against live state

- **URL:** https://arxiv.org/abs/2612.19732
- **Date:** 2026-12-12 — the abstract page displays “[Submitted on 12 Dec 2026]”; the full text shows v1 on 12 Dec 2026.
- **Mechanism:** A persistent external goal tree holds an immutable user root, concrete subgoal success criteria, lifecycle states, and explicit return links; isolated Action segments return compact reports plus real tool receipts instead of letting execution logs redefine intent.  
  Subgoal closure requires a deterministic receipt gate and Goal-level criterion review, while root closure additionally enables only read-only tools and checks every user requirement against the live environment.
- **Measured:** The abstract reports “lifting strict AppWorld scenario completion to 85.6%, reaching 56.2% on Terminal-Bench 2.0, and sustaining 88.9 net active hours in MUD with zero human rescues”. In the Goal-layer ablation, “On AppWorld, Action-Only loses 16.0 percentage points in TGC and 30.9 percentage points in the stricter scenario-level SGC metric.” These are framework and whole-Goal-layer results, not an isolated ablation of the read-only root check.
- **Fleet impact:** Keep INTENT immutable outside the execution transcript, attach an observable success criterion and receipt to every open subgoal, and make final CHECK read-only over current repository/environment state rather than accepting the builder's completion narrative.

### 6. OfficeRL — certify every goal two-sidedly and require all goals, not an average, for success

- **URL:** https://arxiv.org/abs/2612.13448
- **Date:** 2026-12-08 — the abstract page displays “[Submitted on 8 Dec 2026]”; the full text shows “arXiv:2612.13448v1 [cs.AI] 08 Dec 2026”.
- **Mechanism:** Editing goals compile to deterministic OOXML rules with typed targets and properties; five whole-file integrity checks preserve unrelated content, reject fake markup and malformed packages, and require clean recalculation.  
  A synthesized task is kept only when every rule fails on the initial document and passes jointly on the gold document, including after repeated LibreOffice saves; partial rule score is separate from strict success, which requires every goal and integrity check.
- **Measured:** “Relative to Qwen3.5-9B, it improves the success rate on PPT-Eval by 20.0 percentage points and the pass rate on SpreadsheetBench Verified by 18.8 points.” On multi-goal difficulty: “As goal count increases from k=1 to k=6, the baseline’s strict success rate drops sharply from 48.5% to 1.9%. In contrast, OfficeRL-9B more than doubles its score margin to +30.2 points and lifts k=6 strict success rate by 6.6×.” Integrity outcomes also show the anti-proxy gate at work: “Zeroed episodes fall to 2.1% at step 16 and 1.0% (1/96, a single anti-imitation failure) at step 32, with preservation, XML, package, and recalculation failures all reaching zero.”
- **Fleet impact:** This is the direct template for the fleet: validate each DONE WHEN predicate red on the untouched row and green on a known-good fixture, add preservation/anti-imitation checks, report partial goal scores for diagnosis, but close only on strict all-goals success.

## Synthesis: the goal-to-measure pipeline

The sources converge on a pipeline rather than a single scoring trick:

1. **Intent before implementation.** SATER derives expected transitions from requirements and design; CuVerFlo freezes the specification before the agent starts; Yimao keeps the root goal outside mutable execution context. The builder's current output must never define its own expected result.
2. **Observable predicates per goal.** OfficeRL turns each requested edit into a typed saved-file rule; Yimao gives each goal a concrete criterion and evidence receipt. For our rows, the unit is not “tests pass” but `goal id → observable final state → executable predicate → required receipt`.
3. **Validate the measure in both directions.** OfficeRL requires initial-fail/gold-pass; ArtRL requires untouched-fail/reference-pass; CuVerFlo tests its grader with controls whose expected stage outcomes were written down first. A check that has never rejected a relevant wrong state is an unvalidated measure, even when independent.
4. **Attack the proxy deliberately.** Mutation asks whether wrong behavior survives; OfficeRL's anti-imitation and preservation gates ask whether the requested effect was faked or unrelated state destroyed; CuVerFlo checks proof escapes and proof-to-binary gaps. Coverage, aggregate reward, prover success, or a clean exit cannot stand in for these questions.
5. **Separate diagnosis from acceptance.** OfficeRL retains a partial rule score but uses strict all-goals success; Yimao's scenario metric exposes side constraints hidden by task-level averages. Partial scores can guide repair, while closure remains a conjunction over every required goal and invariant.
6. **Version measure changes without permitting goal drift.** ArtRL shows how traces can repair a defective or exploited training task, while Yimao and CuVerFlo show why the original intent/specification must remain fixed. In the fleet, a changed measure gets a new contract version and fresh two-sided evidence; easing the user's goal requires an explicit owner decision, not a builder rewrite.

The proposed contract record is therefore small but complete: immutable intent and version, goal atoms, executable predicates, positive and negative controls, preservation/anti-proxy checks, artifact identity, and per-goal outcomes. Independent CHECK remains the witness and FIX still invalidates stale evidence, but the record now explains **what the evidence proves**.

## Take first

Build a **two-sided goal contract** at hand-off admission: decompose INTENT/DONE WHEN into goal atoms, bind each to an executable state predicate plus preservation/anti-proxy invariants, and make strict all-atom success the acceptance condition.  
Before dispatch, require a known-good control to pass and the untouched or a known-bad control to fail; at landing, rerun both controls on the exact revision and attach contract version, goal IDs, commands, and outcomes to the existing independent CHECK.  
Take this first because the fleet currently verifies who ran a green command but not what that command proves; the two-sided contract closes that semantic gap at the source, before more monitoring, reviewers, or scalar scores can reward the wrong behavior.
