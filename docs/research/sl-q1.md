# Q1 — ROW-STATE: what survives a compaction or a hand-off?

## Question and current-kit baseline

Which mechanisms let a coding-agent row resume without losing its branch and checkout, live processes or waits, verified results, outstanding effects, and ownership lease? This note covers only that live-state question; no survey of memory, planning, model choice or communication.

The kit keeps useful pieces but no single live-state record. `superleader/precompact.py:375-389` writes one prose handoff file (rows, claims, decisions, next step; rendered at `:268-351`) and has no caller outside tests, while its direct truncating write is pinned red at `tests/test_git50_precompact_torn_write_cycle516_1215.py:156-209`. `superleader/landing_queue.py:85-91` stores only row, branch, worktree, status and sha. `superleader/agent_run.py:134` claims a row with no owner identity or lease and posts one final note (`:147-151`). The board claim carries no TTL (`burst/supervisor.py:94-102`; `studies/claim-lease-lifecycle-1210.md:80`), the only staged reality check is the head-sha compare in `superleader/land_gate.py:110-159`, and nothing in-tree records a running process, a wait, or an effect's committed state. A receiver today recovers intent and some checkout/result state from prose plus branch, and cannot establish whether a process still runs, a result is still valid, or an old claimant may still act.

All nine pages below were opened and read on 2026-12-18. Each page displays the date quoted here, inside the requested inclusive window 2026-10-18 through 2026-12-17. Every number is quoted from its own source; no cross-paper comparison and no kit performance claim is inferred.

## Evidence

### Source 1 — Structured handoff state, benchmarked

**URL:** https://arxiv.org/abs/2610.36523v1
**Date:** 2026-10-27 — the page displays "[Submitted on 27 Oct 2026]" for v1.
**Mechanism:** The benchmark's handoff representation separates established facts, commitments, completed actions and remaining work, so the receiving model inherits typed state instead of a transcript.
Its scoring pairs recovery of repository evidence with checks of follow-up responses and actions, testing whether the receiver honors established commitments and completed work rather than merely recalling context.
**Measured result:** "comprising 1,039 tasks"; across "six receiving models", "structured handoff state improves repository evidence recovery for every model and continuation performance for most models".
**Design change:** Type the precompact handoff into fields (completed actions, commitments, evidence, remaining work) so compaction cannot turn an already-done action back into fresh work.

### Source 2 — A transfer journal the harness owns

**URL:** https://arxiv.org/abs/2611.23346v1
**Date:** 2026-11-17 — the page displays "[Submitted on 17 Nov 2026]" for v1.
**Mechanism:** At every state-transfer boundary the harness emits a minimal hash-chained record binding internal context, memory, inference-server cache state and external actions, so what crossed the boundary can be audited rather than inferred.
The same records supply the durable state that "obligation monitors, and transactional recovery across multi-agent and infrastructure pipelines" run on.
**Measured result:** The reference middleware was evaluated across "240 multi-step fault-injection trajectories", "showing that transfer records localize root causes and catch cross-transfer violations missed by lifecycle and tool-only logs at microsecond deterministic overhead".
**Design change:** Append a transfer record at claim, compaction, hand-off and rollback binding row, head sha, obligations and lease, making the harness — not the prose summary — the state of truth.

### Source 3 — Compaction distorts task state, not just detail

**URL:** https://arxiv.org/abs/2611.25673v1
**Date:** 2026-11-19 — the page displays "[Submitted on 19 Nov 2026]" for v1.
**Mechanism:** The benchmark inserts compaction boundaries into successful agent trajectories, compresses the working context with the model under evaluation, and lets the same executor continue the original task, scoring the downstream effect.
It covers information-seeking, software-engineering and workspace tasks: "BrowseComp, SWE-bench, and an internal CompanyBench evaluation".
**Measured result:** "working-context compaction remains highly lossy even for frontier models"; "Claude- and GPT-family models perform strongest overall, yet substantial degradation in downstream task accuracy persists under aggressive compaction"; failures include "distorted task state, such as turning unresolved issues into apparent conclusions or forgetting previously established results".
**Design change:** At resume, re-read verified results and open issues from the durable record (board notes, gate sha) instead of trusting the summary's restatement of what was established.

### Source 4 — Git as the single store for every kind of state

**URL:** https://arxiv.org/abs/2611.40368v2
**Date:** 2026-11-30, revised 2026-12-07 — the page displays "[Submitted on 30 Nov 2026 ([v1]), last revised 7 Dec 2026 (this version, v2)]".
**Mechanism:** Every turn, workspace snapshot, offloaded tool output and subagent branch becomes an immutable Git object in an isolated namespace, so one store covers session trees, snapshots, compaction, subagent worktrees and memory folders together.
That single store yields "atomic conversation-and-code rewind, append-only prompt prefixes, exact recall of compacted history, and single-file Git bundle reproducibility".
**Measured result:** On the "89-task Terminal-Bench v2.1 sweep" it "matches Pi ($79/89$ vs. $76/89$, $p = 0.549$), runs at $68.5\,\mathrm{s}$ vs. $72.9\,\mathrm{s}$ median duration, and lowers mean API cost by $16\%$ ($0.238 vs. $0.282; median $0.150 vs. $0.141)"; "It adds only $0.55\%$ median Git overhead and exports valid forensic bundles on all 89 runs"; across "240 cross-harness trials spanning four frontier models" it "remains competitive".
**Design change:** Keep the one-worktree-per-row binding and freeze each hand-off as an immutable commit-plus-bundle, so a resumed row recalls its exact pre-compaction state instead of a mutable overwritten summary.

### Source 5 — Fenced leases and bounded reconcile after a lost result

**URL:** https://arxiv.org/abs/2611.39728v3
**Date:** 2026-11-29, revised 2026-12-14 — the page displays "[Submitted on 29 Nov 2026 ([v1]), last revised 14 Dec 2026 (this version, v3)]".
**Mechanism:** A fenced work lease stops an obsolete worker from committing after ownership moves, while a bounded settle-and-reconcile step handles a response lost during an uncertain commit instead of retrying or escalating blindly.
Transactional verification checks the resulting state, so success is never inferred from the last observation.
**Measured result:** "CommitJIT adds a fenced work lease and bounded settle-and-reconcile; TLC2 verifies TLA+ safety and liveness, and 96/96 real traces conform"; "static CommitJIT gets 23/32 verified commits and 0/32 duplicates against 8/32 and 8/32 for never-retry read-back-and-escalate"; "With LLM agents, lost-response duplicates fall from 8/32 to 0/32 (p=0.0078)"; under mixed lost/late writes two model pipelines "lift pooled verified commits from 8/32 to 15/32 (p=0.0156)".
**Design change:** Add a monotonic lease generation to claims and to every result write (note, READY, send-back), reject stale generations, and bound settle-and-reconcile before any retry after a lost result.

### Source 6 — Rules survive compaction but stop being obeyed

**URL:** https://arxiv.org/abs/2612.09551v3
**Date:** 2026-12-06, revised 2026-12-16 — the page displays "[Submitted on 6 Dec 2026 ([v1]), last revised 16 Dec 2026 (this version, v3)]".
**Mechanism:** The study executes owner-supplied policies in a live coding-agent harness and separates policy retention from policy adherence, adding a small runtime policy checker with confidence-based deferral.
It varies where the policy sits in the conversation and how many compactions happen before execution.
**Measured result:** "Across 1,138 experimental runs using OpenClaw and gpt-oss-120b, executed policy violations occurred in 32.8% of runs when policies were placed earlier in the conversation and in 38.1% when supplied through AGENTS.md in the system prompt"; "Presenting the same policies immediately before task execution yielded a substantially lower observed violation rate of 1.7%"; "Violation rates reached 49.4% and 84.4% in the one- and two-compaction conditions, respectively, approaching 90.0% in the absence of a policy"; with the 4B checker, over "20 contemporaneous matched session-task pairs", "runs with executed violations decreased from 11 to 2".
**Design change:** Re-assert scope, checks and gate rules immediately before the resumed agent's first action and enforce them in the harness, instead of trusting their presence in the handoff text.

### Source 7 — A summary tuned for now loses what later questions need

**URL:** https://arxiv.org/abs/2612.16320v1
**Date:** 2026-12-10 — the page displays "[Submitted on 10 Dec 2026]" for v1.
**Mechanism:** Downstream agents must answer the immediate question and held-out questions using only the compressed handoff, comparing query-aware against generic summaries of the same full record.
Extractive selection is tested as a middle option between the two.
**Measured result:** "query-aware summaries outperform generic summaries on the immediate question", yet "they consistently underperform them on held-out questions"; "simply increasing word budgets fails to close this gap"; "Extractive sentence selection narrows the gap but yields lower absolute performance".
**Design change:** Keep the handoff as pointers to the full record (board notes, branch, diff, test output) rather than a summary optimized for the next step alone.

### Source 8 — Which obligations a hand-off must carry, and how widely

**URL:** https://arxiv.org/abs/2612.18401v1
**Date:** 2026-12-11 — the page displays "[Submitted on 11 Dec 2026]" for v1.
**Mechanism:** A monitor applies each executor's permissions during its call and carries forward the quota already spent and the labels on private or untrusted inputs when control passes and returns.
The paper derives the minimum number of states a handoff must distinguish when neither executor can consult earlier records, and replays recorded tool calls to test over- versus under-carrying.
**Measured result:** "In a four-recipient example, the minimum rises from 5 states with no steps after return to 41 with one step and 626 with four"; predicted partitions confirmed across "728 uniform-quota and 7,680 restricted-return configurations"; on "97 AgentDojo tasks", "permanently retaining each executor's restrictions blocks both schedules on 28 tasks", while "Limiting those restrictions to each call preserves both schedules on all 28".
**Design change:** Carry obligations on the row record (open FIX obligations, waits, spent budgets) with an explicit scope and expiry, so a receiver inherits what binds it without inheriting everything forever.

### Source 9 — A production deployment resumes paused work from preserved state

**URL:** https://arxiv.org/abs/2612.27705v1
**Date:** 2026-12-16 — the page displays "[Submitted on 16 Dec 2026]" for v1.
**Mechanism:** A production platform unifies heterogeneous coding agents behind a hub with stateful delegation, so a stage boundary carries "execution context, permission boundaries, and human control" forward instead of restarting from scratch.
Deployment records show interventions used as explicit transitions that unblock and resume a paused workflow.
**Measured result:** "Over 12 weeks, weekly active users increased from 430 to 1,336"; "Of the 382 Hub downloads with identifiable uploaders and downloaders, 64.14% involved different accounts"; "Live production requirement records showed that human interventions primarily unblocked execution and allowed paused workflows to resume from their preserved state".
**Design change:** Nothing new for us: it validates the board-note model and the explicit send-back unblock we already run (`burst/supervisor.py:131-143`); its numbers measure adoption, not state design.

## Synthesis

The sources separate four kinds of state a summary cannot safely collapse into prose. **Place** is the row's branch, head and worktree — already durable in our kit, best kept exact by making each hand-off an immutable commit plus bundle (Source 4) rather than an overwritten file. **Execution** is the process or watch, completed sub-steps and remaining obligations — the part our kit lacks entirely, and the part the compaction benchmark shows even frontier models distort when it is left inside the summary (Source 3). **Evidence** is the verified result and the checkout that established it — it must be re-read from the durable record at resume, never recalled through it (Sources 3 and 7). **Authority** is the lease generation and whether an externally visible action is unattempted, in flight, committed or safely retryable — closed by fenced leases with bounded settle-and-reconcile, the only mechanism here that measured duplicate prevention on failures (Source 5).

Two cautions bound the pattern. Structure alone is not enough: the handoff benchmark shows receivers still drop completed work (Source 1), and rules that survive text are still disobeyed after compaction, needing immediate re-assertion plus runtime enforcement (Source 6). And the carried obligations must be scoped: carrying every restriction forward blocks valid work, while carrying each obligation with its scope preserves it (Source 8).

## Take first

Build a generation-fenced row-state journal on the board: at claim, compaction, hand-off and result, append branch, head sha, watch or process identity, verified evidence, obligations, effect status and a monotonic lease generation (Sources 2, 4 and 5 combined).
It fits the fleet with no new runtime: it extends the fields `superleader/landing_queue.py:85-91` already stores and the lease-less claim at `superleader/agent_run.py:134`, and the measured wins it copies are exactly our gaps (0/32 duplicates with fencing, 0.55% Git overhead, microsecond journal cost).
The resumed agent must prove the current lease and reconcile the record against real head sha, processes and effects before acting, so a stale holder or a lost result becomes one bounded reconcile instead of duplicate work.