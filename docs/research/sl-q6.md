# Q6: Turn written agent rules into checks, then prune by counterfactual evidence

Scope: primary sources first submitted or revised between 2026-10-18 and 2026-12-17, newest first. Measurements are verbatim quotations; the design-v2/Q6 implications are proposals for this kit, not claims made by the sources.

## Evidence

### 1. AI Agent Governance with Formal Verification

- **URL:** https://arxiv.org/abs/2612.19882
- **Date:** 2026-12-12
- **Mechanism 1:** Write each standard operating procedure as a formal contract; a coding agent produces a guard and a machine-checked proof that it permits exactly the compliant tool calls.
- **Mechanism 2:** Translate the proved guard into the deterministic agent harness, differential-test the translation, and check every tool call before execution rather than trusting the model to comply.
- **Measurement:** “100% constraint satisfaction on 680 held-out tasks across the seven SOPBench domains”.
- **Design-v2/Q6 implication:** Compile deterministic invariants into pre-execution gates and test the guard/implementation pair; retain the prose as the specification, not as the enforcement point.

### 2. RSIGames-PlayBench: Versioned Real-Time Game Evaluation Data, Score Recalculation, and Evidence Boundaries

- **URL:** https://arxiv.org/abs/2612.17023
- **Date:** 2026-12-10
- **Mechanism 1:** Let a learner revise a rule pack, freeze that pack, and retest it through a shared executor at the same starts so rule versions and episode scores remain traceable.
- **Mechanism 2:** Add an executor-only control to decompose the apparent gain into executor and rule effects, then evaluate rule packs individually instead of treating the aggregate gain as proof for all of them.
- **Measurement:** “+3.08 of the +3.94 to the executor and +0.86 to the rules (95% CI [-2.11, 4.29])”; “Three rule packs credibly beat no rules, and one credibly hurts.”
- **Design-v2/Q6 implication:** Require every rule receipt to include a matched no-rule control with the same executor and inputs; aggregate improvement cannot justify keeping every rule.

### 3. A Seed Agent That Improves Its Own State: Guidance and Invention Across Seven Areas, with a Ten-Seed Replication and Preregistered Ablations

- **URL:** https://arxiv.org/abs/2612.12330
- **Date:** 2026-12-08
- **Mechanism 1:** Accept a state change only when its paired interval on held-out worlds is positive, require shared changes to pass cross-area regression limits, and freeze the protocol, gates, and seeds.
- **Mechanism 2:** Preregister ablations that compare acceptance with cheaper keep-everything rules, measure harmful retained changes as well as growth, and report self-setting changes that altered no outcome.
- **Measurement:** “The acceptance test did not earn its cost in growth”; “10 of 117 kept changes lowered their own area, against 58 of 210 and 42 of 194 under cheaper rules”; “nine seeds adopted 13 such changes, twelve from tests in which the change altered no outcome.”
- **Design-v2/Q6 implication:** Prune only after an ablation records both task gain and harm prevented; zero headline gain can still justify retaining a protective check.

### 4. Controlled Autonomy for Agentic AI: A Layer-by-Layer Evaluation of Policy Enforcement, Cryptographic Identity and Isolation

- **URL:** https://arxiv.org/abs/2611.41714
- **Date:** 2026-11-30
- **Mechanism 1:** Let the agent propose actions while an external control plane verifies identity, evaluates policy and contextual risk, and checks attestation before any tool executes.
- **Mechanism 2:** Use layer-wise ablation on synthetic requests and replayed tasks to attribute marginal prevention and false denials to each control; this evaluates the decision path, not end-to-end robustness.
- **Measurement:** “against a tenant-aware baseline, policy adds 2.3 points at a false-denial rate of about 4%.”
- **Design-v2/Q6 implication:** Keep execution authority outside the model and retain per-layer attack ablations with a false-denial budget, so pruning cannot erase protection invisible on ordinary tasks.

### 5. Fixed or Deleted? External Feedback Lets Cheaper AI Coding Agents Repair Rule Violations

- **URL:** https://arxiv.org/abs/2611.29162
- **Date:** 2026-11-25 (v2; v1 submitted 2026-11-22)
- **Mechanism 1:** An external checker turns a project-rule violation into a structured finding containing its location and a repair goal, which the coding agent uses for another repair attempt.
- **Mechanism 2:** Count success only when the violation is gone, the code compiles, and the feature survives; a separate deleted-file guard largely prevents an agent from clearing a finding by deleting the feature.
- **Measurement:** Repairs rose “from 39% to 84% over all runs”; with deletion protection disabled, “removals rose from 9 to 65 out of 375 runs”.
- **Design-v2/Q6 implication:** Make checks emit actionable failures, but include build/tests and feature survival in the success oracle; a rule that stops firing is not evidence of a repair.

### 6. EfficientSkill: Learning Skills for Token-Efficient Multi-Turn Agents

- **URL:** https://arxiv.org/abs/2611.19823
- **Date:** 2026-11-15
- **Mechanism 1:** First learn a reliable skill without token penalties and record its anchor validation accuracy; then warm-start pruning that compresses instructions, bounds turns, and offloads deterministic helpers into executable utilities.
- **Mechanism 2:** Commit a pruned candidate only when it lowers output cost, or Pareto-improves accuracy and cost, while satisfying a validation floor of `0.90 A*`; deterministic verifiers score the held-out test.
- **Measurement:** “cuts output tokens over unconstrained EvoSkill on 11 of 12 configurations (by up to 80%) while raising mean accuracy on every benchmark”.
- **Design-v2/Q6 implication:** Establish a passing baseline before pruning, accept removals only with a held-out quality floor and measured cost reduction, and prefer executable helpers to repeated prose.

### 7. SCOPE: Compiling Natural-Language Policies into Neurosymbolic Predicate Programs

- **URL:** https://arxiv.org/abs/2610.31062
- **Quoted from:** https://arxiv.org/html/2610.31062v1, section 5 (the full text: the abstract page above does not carry the measurement sentence below; found by SL-VERIFY r1 q6 v2, source 7)
- **Date:** 2026-10-22
- **Mechanism 1:** Compile a written policy into an executable program of narrow neural predicates, deterministic extractors, and Python composition, leaving a trace of the predicate outputs behind every verdict.
- **Mechanism 2:** Local and systemic adversaries generate counterexamples where the program diverges from the policy; search may add, remove, or reword predicates and returns the best candidate on a fixed seed pool.
- **Measurement:** “Scope attains the highest accuracy, or ties for it, in 10 of the 12 task-executor cells.”
- **Design-v2/Q6 implication:** For semantic rules that resist static checks, compile explicit subchecks with adversarial and known-bad fixtures; keep a fixed holdout so simplification cannot gain by deleting coverage.

## Take first

Build one mechanism—a counterfactual rule-to-check ledger mapping each written rule to an executable gate or explicit semantic subcheck, a passing fixture, and a known-bad fixture.
For every proposed removal, rerun matched with-rule/without-rule trials on frozen held-out cases and record task outcome, harm prevented, false refusals, and cost; retain a rule that prevents harm even without headline gain.
Take this first because it combines external enforcement, adversarial fixtures, and guarded ablation into one auditable receipt, making pruning an evidence decision rather than prose deletion.
