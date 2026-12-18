# SL-RESEARCH r1 Q2 STALL: telling a stalled agent or a stalled team (versus a slow one), and waking the right member

Research cutoff: 2026-12-18. Every source below was published or substantively revised from 2026-10-18 through 2026-12-17, inclusive. Products were not run. Every URL was opened and its date read off the page (2026-12-18) before this file was committed.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Q2 only: (1) how do the newest multi-agent systems tell a STALLED agent or team from a SLOW one, (2) how do they wake the RIGHT member, (3) how do they avoid hooks that force work.
- **BEST:** our own kit already counts stalled cycles per row (skills/superleader/SKILL.md:22-23, "Update the ledger with a stall counter. Count cycles with no progress per row."; "After more than 2 stalled cycles, re-plan") and has one clock for stale rows (superleader/fleet_waiting.py:78, default min_minutes=30) plus one pace verdict (superleader/pace.py:103-112). The gap: no liveness evidence at all — no lease, no heartbeat, no zombie reaper (a dead claimed row is never detected; board.py:181 only retries transport errors), and the wake plan has no cause vocabulary (wake.py:144,151,164 → loop.py:184,199-200; an 'idle' event is the only verdict).
- **DATA:** arXiv advanced search bounded to submitted dates 2026-10-18..2026-12-17 (queries: "stalled LLM", "stuck" agent, watchdog LLM agent, liveness detection multi-agent; cs.* cross-listed) plus vendor blog indexes (Anthropic engineering, Cognition blog, OpenAI index — nothing in-window on stall detection in any of them) and GitHub commit pages, fetched 2026-12-18; 7 sources inside the window, numbers quoted from each source only.
- **PLAN:** per source: URL, the date its page shows, the mechanism in two lines, the measured result quoted verbatim, and one line naming which part of our design it changes (or "nothing new for us").
- **DONE-10/10:** 7 in-window sources; every entry carries URL+date+mechanism+quote+design line; last section "Take first" names one mechanism in three lines; only docs/research/sl-q2.md changed; no person or account names; suite stays green.

## Sources

### 1. Maestro — provers report WHY they failed; the coordinator wakes the right member per cause
**URL:** https://arxiv.org/abs/2610.25920
**Date:** 2026-10-27 (page: "[Submitted on 19 Oct 2026 (v1), last revised 27 Oct 2026 (this version, v2)]" — counted in-window on the substantive v2 revision)
**Mechanism:**
A failed proof reports its failure cause, not just the failure: a lemma can resist proof for "insufficient guidance, a false statement, or a flaw in the decomposition" — one clock would misread all three alike.
A coordinator that sees the whole proof chooses a different response per cause: "guiding a stuck prover, correcting a false lemma, or retracting a flawed subtree and replanning it" — the member acted on is the one evidence names.
**Measured:** "It proves more targets than each model's native coding agent (Claude Code or Codex) on every benchmark the agent has not already saturated, with the largest gains on research-level mathematics."; "With Claude Opus 5, it discovers its own proofs of 34 of the 48 theorems in the June 2026 release of arXivLean, against 19 for the native agent."; "solving 669/672 PutnamBench, 59/60 Lean-IMO-Bench, and 6/6 IMO 2026".
**Design change — the wake plan's missing cause code:** our wake plan answers only take / hand / idle (superleader/wake.py:144,151,164; superleader/loop.py:184) — a stalled row is re-ranked by gain-per-cost (queue.py:92), never diagnosed. The response should be chosen from the row's own last evidence (answer the blocker, re-plan the row, retract the subtree), exactly as here.

### 2. CG-Lateral — stall-GATED interventions work; clock-gated forcing measures zero
**URL:** https://arxiv.org/abs/2612.17067
**Date:** 2026-12-10 (page: "[Submitted on 10 Dec 2026]")
**Mechanism:**
Interventions (de Bono Provocation Operations) are firewalled behind a detected stall, so a quiet worker is never disturbed and a trapped one is; the gate, not the intervention, is what the ablation isolates.
Controlled ablations hold the intervention fixed and change only its trigger, separating "wake on evidence" from "wake on a schedule" — the scheduled form did nothing.
**Measured:** "(ii) stall-gated de Bono Provocation Operations (PO)"; "static automated PO templates remain indistinguishable from zero"; "author-logged PO attribution on 10/28"; "median active wall-clock 3.8 h"; "Deployed on publicly available frontier Google Gemini, Anthropic Claude, and OpenAI GPT models (as of Dec. 6, 2026)".
**Design change — no forced nudges in our fleet:** any periodic nudge to a row or seat is the "static automated PO template" that measured indistinguishable from zero. Every wake note we post should carry its trigger evidence (which check saw the stall), so a no-evidence wake is visible on the board and can be refused — this is our ASK-HANG rule's shape for agents: evidence first, action second.

### 3. Think Again — the periodic self-challenge, measured with its inconsistency
**URL:** https://arxiv.org/abs/2612.01040
**Date:** 2026-12-01 (page: "[Submitted on 1 Dec 2026]")
**Mechanism:**
An agent stuck making small local changes is periodically asked to challenge a central assumption of its current approach and implement an alternative architecture — the trigger is the loop itself, not a calendar nudge to a healthy agent.
The same harness measures what the intervention does to exploration (new architectural states visited) rather than to one final score, so a stalled agent and a slow one are separable in the data.
**Measured:** "Across six optimization tasks, two search strategies, 108 runs, and 832 interventions, runs with self-challenging interventions explore more architectural component states on average and show greater mean best-so-far improvement from the pre-intervention baseline."; "the exploration effect is consistent across task-strategy strata (probability of superiority 0.83, 95% CI [0.75, 0.91])"; "the improvement effect is significant when pooled (0.72, 95% CI [0.62, 0.82]) but inconsistent across strata"; "Later ordinary proposals explicitly reference rejected interventions."
**Design change — our stall counter stays evidence-triggered:** skills/superleader/SKILL.md:22-23 already counts stalled cycles per row and re-plans after 2; this source says the self-challenge form helps exploration consistently but its improvement effect is inconsistent across strata, so keep our trigger on repeated evidence (the same action committed twice, no new result), not on a cycle count alone.

### 4. FieldMedic — a stuck process is declared from the machine's state, never from confidence
**URL:** https://arxiv.org/abs/2612.09227
**Date:** 2026-12-05 (page: "[Submitted on 5 Dec 2026]")
**Mechanism:**
A deterministic risk assessor rates each proposed action from the machine's live state; a kill counts low-risk only when there is verifiable evidence the process is stuck, so slow-but-working processes are never killed.
The safety layer shares no code with the acting model, and both model confidence and a second model's review are measured and rejected as stall/safety signals.
**Measured:** "With rules that rate a kill as low-risk only when there is evidence that the process is stuck, FieldMedic made no harmful decisions in 91% of runs on unseen incidents and successfully resolved 82% of them."; "model confidence is a poor indicator of safety because it cannot distinguish harmful decisions from correct ones"; "a second model reviewing the first model's proposals failed to catch any harmful ones."
**Design change — read liveness live, at the seat:** this is H10 in measured form. Our zombie gate already takes the right inputs (evals/cases/c07-idle-open-rows.json:9-10: module "zombie", function "gate", inputs session_live / last_seen_at / now): a row's seat must be read live (pid, start time, cmdline — H07's confirmation set) before a re-claim is allowed, and neither the agent's own "I'm fine" nor a second agent's opinion counts as that evidence.

### 5. FleetRSI — team-scale: idle bubbles are detected and filled without disturbing in-flight work
**URL:** https://arxiv.org/abs/2612.16214
**Date:** 2026-12-10 (page: "[Submitted on 10 Dec 2026]")
**Mechanism:**
Statically bound parallel agents "leave GPUs idle during LLM decision bubbles" — the team-level stall is measured as idle capacity while members wait on their own model calls, not as one member's slowness.
Disaggregation decouples trunk-level macro planning from snapshot-pinned local optimization, so filling an idle member never resynchronizes or restarts a working one; stateful entity reuse prevents the restart storm a naive fix causes.
**Measured:** "Evaluated on production LLM serving workloads scaling up to 128 agents and 64 GPUs, FleetRSI sustains up to 86% GPU pool occupancy, scales verified evaluation throughput by up to 55x, and reaches target serving throughput 1.58x faster than statically bound multi-agent RSI while outperforming stock SGLang by 35.9% within one hour."; "statically bound parallel agents leave GPUs idle during LLM decision bubbles".
**Design change — stall vs idle, at fleet scale:** our only fleet-level signal is the 'idle' event (superleader/loop.py:199: nothing to take, nothing to answer) and the READY-wait list (superleader/fleet_waiting.py:78, oldest-first, report-only — no reclaim, no re-claim). Fill idle seats from the queue by gain-per-cost (superleader/queue.py:92) without touching a claimed, in-flight row's state, and measure idle-seat share as its own number (C6's shape for a stalled team).

### 6. MGraph — slow and stalled are different measurements, not one timeout
**URL:** https://arxiv.org/abs/2612.11421
**Date:** 2026-12-10 (page: "[Submitted on 7 Dec 2026 (v1), last revised 10 Dec 2026 (this version, v2)]")
**Mechanism:**
One critical-path timing model "separates execution time, host launch delays, and wait delays" onto a dependency graph, so a worker that is executing, launching, or blocked-on-something gets a different classification from the same wall clock.
Faults are isolated to the one machine they belong to (clock throttling vs host-side interrupt stalls), so the response is aimed and the rest of the team is never touched.
**Measured:** "A single critical-path timing model separates execution time, host launch delays, and wait delays for bottleneck observation, root-cause diagnosis, and what-if simulation."; "In two live production slowdowns, diagnosis isolates each fault to one machine, distinguishing GPU clock throttling from host-side interrupt stalls."; "MGraph has guided optimizations raising per-GPU effective TFLOPs by over 15% cumulatively"; "In production runs, sampling every 20 steps adds under 0.1% overhead".
**Design change — split our one pace verdict into executing vs waiting:** superleader/pace.py:103-112 turns burn rate into DONE/SLOW/FAST/ON PACE — one number that calls a blocked row "slow". Our fleet_waiting.py already tracks the waiting kind separately; keep the two verdicts apart (a row waiting on a READY or a dependency is not SLOW; a row with no executing evidence IS), so the wake action differs per class.

### 7. GitHub: cg-lateral (the shipped artifact of source 2, with commits inside the window)
**URL:** https://github.com/mfischetti-arch/cg-lateral/commits/main
**Date:** 2026-12-16 (this commits page shows "Commits on Dec 10, 2026", "Commits on Dec 11, 2026", "Commits on Dec 16, 2026" — repo root github.com/mfischetti-arch/cg-lateral, commits in the window)
**Mechanism:**
The research ship rule itself is versioned: the intervention protocol is a standalone agent-skill file, and the newest commit hardens the logging the protocol depends on ("mandatory verbatim PO & descendant provenance logging").
Every intervention is logged verbatim with its provenance, so a later retro can score which stall response worked on which rows instead of counting nudges.
**Measured:** "Update CG-Lateral-SKILL.md to v2.7 (mandatory verbatim PO & descendant provenance logging)"; "Initial public release v1.0: Consensus-Gated Lateral Prompting (CG-Lateral)".
**Design change — S07 for interventions:** when the stall verdict lands in our kit, its log format ships in the same change: every wake/intervention records its trigger evidence and its target row verbatim, so the retro (superleader/retro.py) scores responses by outcome, and a wake with no logged trigger fails by itself.

## Answers to the question

- **Stalled vs slow:** every in-window source separates the two by an evidence class, never one clock: failure-cause codes (source 1), trigger-gated vs calendar interventions (sources 2, 3), machine-state evidence for the kill decision (source 4), execution-vs-wait separation (source 6), and idle-bubble detection at team scale (source 5). Our kit today has one clock (fleet_waiting.py:78) and one burn-rate verdict (pace.py:103-112) and no liveness evidence at all — the verdict exists, the vocabulary does not.
- **Waking the right member:** the response is chosen per cause and aimed at the member evidence names — guide the stuck prover, retract the flawed subtree, fill the idle bubble (sources 1, 5) — and the two measured failure modes are forcing and confidence: a template intervention forced on schedule measured "indistinguishable from zero" (source 2), and confidence "cannot distinguish harmful decisions from correct ones" (source 4). For us: read the seat live (H10), then route the wake by cause; a wake with no trigger evidence is a refused wake.

## Take first

Build the evidence-coded stall verdict into the wake plan: for every claimed row the loop emits exactly one class with its evidence — seat gone (live pid/uptime read at that seat, H10/H07), alive-with-no-progress (no new event while the row's own measured pace expects one), waiting (a named blocker), looping (the same action committed twice) — and routes the wake per class (answer / hand / take / idle), never a blanket re-claim and never a nudge without a logged trigger (source 2's measured zero, sources 1/4/6's per-cause wins).
It is first because it is the only one of the six open parts the fleet feels hourly — today a dead claimed row is never detected (board.py:181 retries transport only) and every stalled row gets the same re-rank — and because the two in-window measurements agree: per-cause, evidence-gated response works (sources 1, 4, 6), scheduled forcing measures zero (source 2).
It lands as one verdict function plus its log inside the existing wake step (loop.py:199-200's 'idle' event becomes the verdict's first consumer) and its own committed check, red on a no-evidence wake and green on the four-class verdict (S07), reusing the zombie gate's inputs already fixed in evals/cases/c07-idle-open-rows.json:9-10.