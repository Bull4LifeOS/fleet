# SL-RESEARCH r6 Q21 SELF-BACKLOG: fleets that write their own next tasks, and what keeps junk out

Research cutoff: 2026-12-18. All sixteen primary sources below were published from 2026-10-18 through 2026-12-18, inclusive; every URL was opened in this run and the date written at each entry is the date its page displays. Every experimental number is quoted from the linked source, not calculated, averaged or paraphrased; where a source reports no number, this document says so. No product was run, no sign-up or paid trial was used, and no source outside the window was needed. Q5 (memory pages) and Q14 (scale, dispatch, idle accounting) are the closest landed rows; this row covers only what neither did: where a fleet's next rows come from, and what stops self-generated rows from being junk or duplicates.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Answer only Q21: how current agent fleets generate their own next tasks — self-proposed tasks, curricula, issue mining, test-gap or failure mining, a planner agent — so workers never wait on a human or a lead; what stops that backlog from filling with junk or duplicate work (scoring, a judge, acceptance tests, dedupe); and what share of self-generated tasks landed or helped, measured. Quote the numbers. Five-plus in-window sources, one "Take first".
- **BEST:** The strongest measured pattern is not a free-form planner. It is mining verified gaps — a failing check, a failed rollout, a measured capability hole — and admitting a proposed task only with the executable evidence that grounds it, then gating it again on sealed held-out evidence that did not produce it. The generator and the junk filter are the same mechanism in every source that reports a share.
- **DATA:** Sixteen in-window sources were opened: arXiv 2612.28290 (17 Dec), 2612.22933 (14 Dec), 2612.18048 (11 Dec), 2612.07138 (4 Dec), 2611.31873 (24 Nov), 2612.29132 (17 Dec), 2612.11856 (7 Dec), 2612.25282 (15 Dec), 2612.22670 (14 Dec), 2612.29446 (17 Dec), 2612.22689 (14 Dec), 2612.23467 (14 Dec), 2612.00191 (30 Nov), 2612.28759 (17 Dec), 2612.23623 (15 Dec), plus the GitHub repository behind 2612.22689 with commits dated 2026-12-14. None of these is cited by the landed Q1-Q19 files; Q14 already covers dispatch of given rows, idle accounting, and self-dispatch fallback, and Q5 covers memory-layer consolidation and promotion gates, so this row does not re-argue either.
- **PLAN:** Verify each abstract page's visible date and quote each measured number from the abstract fetched in this run; map every source to one kit file by line (queue, wake, board, landing gate, meter, retro); separate generation mechanisms from junk filters and collect the measured landing shares into one table; state where a source reports no number; have a checker re-run the suite and a reader re-read the diff against the brief; commit only `docs/research/sl-q21.md`.
- **DONE-10/10:** Sixteen eligible sources each carry a working URL, a page-visible date, a two-line mechanism, exact quoted measurements (or an explicit "no measured number"), and a one-line fleet mapping; all four generation families and the scoring/judge/acceptance/dedupe filters are answered with numbers; the document is well over 6 KB and ends with a three-line "Take first"; a checker runs the suite and a reader checks the diff against the brief; only `docs/research/sl-q21.md` is committed.

## Direct answer

A fleet that never idles does not wait for a lead to file a row; it mines its own verified gaps and proposes a row only with the executable evidence that grounds it. Three findings decide the whole question and all three are quoted below:

1. **Where the next task comes from:** the measured generators are gap miners, not free-form planners. SHARP "grows by filling its measured capability gaps" (arXiv:2612.07138); the search agent trains "using its own searches to refine the questions it trains on next" through a screening loop plus "a verification-guided loop [that] checks each clue against its source" (arXiv:2612.28290); RepoEviAgent mines "8,477 open-source repositories and approximately 2.48 million pull request records" through "semantic alignment, complexity constraints, and multidimensional quality assessment" (arXiv:2611.31873). A planner agent that invents work from an objective alone appears in Zevo (arXiv:2612.22933), but Zevo's own bill is "139 training iterations using 3,224 GPU-hours", and the controlled comparison in arXiv:2612.28759 finds that on current backbones "SAS match or beat every MAS across our benchmarks" and counsels adding agents "only when a controlled comparison shows that they help".
2. **What keeps junk out:** the same executable gate. RSI-Audit requires that "Every unfair-test label is backed by a concrete valid solution ... without relying on LLM-judge prompts or cross-model voting" (arXiv:2612.22670); PESCO-RSI keeps an immutable verification kernel with "a single-exposure holdout ledger ... and seven fail-closed kill-switches" (arXiv:2612.11856); Recurva evaluates each candidate on a "sealed held-out evaluation (Y)" separate from "method-visible feedback (X)" (arXiv:2612.29132); the grounded-curriculum paper shows self-voting is itself a failure mode, with "unanimous errors account for 14.5% to 76.7% of wrong majority answers" (arXiv:2612.29446).
3. **What share lands:** most of it does not, and that is the normal operating point. "three of the 15 method-benchmark pairs with candidates tested in both runs used fewer tokens at equal or higher mean test quality" (arXiv:2612.22689); PDBench's self-curating agents produced "54.55 versus 50.00" on the aggregate reference score with the specialist beaten "in five of eight tasks", and only "13.36--23.04% of the available improvement over chance" on ranking, where "five pools accounted for 66% of the net gain" (arXiv:2612.18048). A fleet that generates its own backlog must therefore be built around the gate, with the generator sized to feed it.

## Our exact backlog baseline

The kit can consume, rank, claim, report and expire rows; it has no component that produces a row, and nothing dedupes rows.

- **The queue ranks given rows; it does not create them.** `superleader/queue.py:71` `value(item)` is "gain per cost of one item", `:79` `rank(items)` sorts unblocked items "the highest gain per cost first", and `:92` `biggest(items)` picks the one to take now. `superleader/wake.py:202` `plan(inbox, rows, me, evidence, now)` only decides "answer / take / hand / idle" over rows that already exist; `superleader/loop.py:148` `run_once` claims what `plan` chose. Row creation exists only as the generic board call: `superleader/board.py:376` `create`, `superleader/sqlite_board.py`, `superleader/github_board.py:614` `create`. Nothing calls `create` from evidence.
- **Idle is measured but has no work generator behind it.** `superleader/meter.py:140` `idle_minutes(events, now)` meters per-agent idle time, `superleader/status.py:486`/`:490` report `no_work` (roster agents with nothing claimed), `superleader/scale_sim.py:255` computes `idle_share`, and `superleader/fleet_waiting.py:78` `waiting(...)` counts READY rows waiting on a lead. The row's premise, measured on 12-18: only 12 % of runner seats were working at 09:40Z because rows come only from the two leads.
- **Dedupe of rows does not exist.** The kit relies on backend id uniqueness (issue numbers, board ids); the nearest dedupe logic is elsewhere: `superleader/landing_branch.py:929` dedupes landing-queue branch records, `superleader/model_pipeline.py:143` `_dedupe(ids)` dedupes model id lists. Scope collision prevention exists at the file level — `superleader/shards.py:56` `Shard` with `_overlap_count` at `:49`, and `superleader/scope_lease.py` fenced leases — but no overlap check runs before a new row is created.
- **The retro and the memory store propose checks, not tasks.** `superleader/retro.py` and `superleader/memory_pages.py:110` `propose` write candidate checks and claims through the existing promotion gate; K6's landed promotion gate (`superleader/memory_pages.py:110-137`, `:178-198`) is the trust core a generated row inherits. Q14 already proposed self-dispatch (an idle seat taking the top-ranked unclaimed row) and duplicate-claim counters; Q5 already covers memory consolidation and the promotion gate. The unclaimed space this row studies is exactly: **which rows exist in the first place, and the acceptance test that admits one.**

## How fleets generate the next task (four families, all in-window)

| Family | In-window source | Mechanism in the source's words | Measured result |
|---|---|---|---|
| Failure/gap mining | SHARP, arXiv:2612.07138 | "grows by filling its measured capability gaps ... locates coverage gaps where its tools perform worst and decision gaps where it overlooks suitable tools"; new work is admitted only after "staged admission" | Source reports no measured number for the gap-mining gain; it states the agent "outperforms state-of-the-art all-in-one models and restoration agents" without a quoted figure |
| Self-refining task synthesis | Cirrus-Search-35B, arXiv:2612.28290 | The agent "us[es] its own searches to refine the questions it trains on next"; "A high-throughput loop screens drafts in batches, while a verification-guided loop checks each clue against its source" | "the first RL round raises accuracy from 46.8% after SFT to 69.6%. After the updated policy guides further synthesis, a second RL round brings it to 73.1%" |
| Issue mining | RepoEviAgent, arXiv:2611.31873 | Mines "8,477 open-source repositories and approximately 2.48 million pull request records" with "semantic alignment, complexity constraints, and multidimensional quality assessment" | A curated benchmark of "334 tasks across five programming languages" — the yield of the filters is 334 tasks from ~2.48M PR records |
| Planner agent | Zevo, arXiv:2612.22933 | A self-improving multi-agent system that, "Given a user-defined objective ... coordinat[es] the full lifecycle of model improvement, adapting experimental strategies across successive iterations based on validation feedback and accumulated execution experience" | "Across 14 runs involving 7 starting models and 50 evaluation sets, Zevo completes 139 training iterations using 3,224 GPU-hours"; held-out: "+11.79 and +4.57 percentage points" over starting models and human-trained references; successive rounds "+5.12 percentage points on held-out tests" |
| Proactive preparation (what idle seats do instead of waiting) | Scaling Proactive Compute, arXiv:2612.00191 | Agents "use this time to anticipate the task and prepare for it" before it arrives | "a 128k-token study lets a solver at T=64 reach accuracy that otherwise takes a 15x larger test budget on SWE-QA-Pro and 7x on StudyBench"; "a 16k-token study more than halves test-time reasoning and cuts tool calls tenfold at matched performance" |

The counterweight, measured on current backbones: arXiv:2612.28759 compares an optimized single-agent system against multi-agent systems on Claude Sonnet 4.6 and 5, Gemini 3.8 Flash, and Qwen3-235B and finds "With the newest models tested (Sonnet 5 and Gemini 3.8 Flash), SAS match or beat every MAS across our benchmarks, usually at lower cost (up to three times cheaper)", concluding "optimize a SAS first, and add agents only when a controlled comparison shows that they help". A permanent planner tier is therefore not the first build for our wake loop; a gap miner feeding the existing queue is.

## What keeps the backlog clean (the filters, with numbers)

| Filter | In-window source | The rule in the source's words | Measured strength or failure |
|---|---|---|---|
| Executable, solution-backed acceptance | RSI-Audit, arXiv:2612.22670 | "Every unfair-test label is backed by a concrete valid solution that satisfies the prompt, codebase, and domain conventions yet fails the test, without relying on LLM-judge prompts or cross-model voting" | Best auditor "reaches 57.5% Pass@1 but costs $111 per audit (1.27M output tokens)"; "fifteen models at 10.8%--22.5% (vs. 15.0% for an always-empty baseline)" — most models are near the empty baseline |
| Sealed held-out evaluation | Recurva, arXiv:2612.29132 | Loops separate "method-visible feedback (X) from sealed held-out evaluation (Y)"; each candidate is evaluated by executing the inner loop under immutable snapshots | "raises the reproduction rate on CyberGym from 28.47% to 42.87%, yet yields no significant gain on Harvey LAB"; "the filtering threshold falls within measurement noise and inner-loop updates overfit visible feedback without generalizing to held-out tasks" |
| Anchored regression + statistical gating | PESCO-RSI, arXiv:2612.11856 | "an immutable SHA-256-pinned verification kernel (Ring 0)" with "a single-exposure holdout ledger, dual predictable Online Newton Step betting martingales, SAFFRON online FDR control, an asymmetric regression-to-rescue bound, and seven fail-closed kill-switches" | "5/5 Ring 0 promotions on unseen cohorts at budget parity (K=27, +0.1832 mean utility gain, 0/48 anchor regressions)"; the control plane "intercepts a +14.06 pp truncation illusion concealing a −24.62 pp completed-response drop" |
| Acceptance on evidence that did not produce the task | RoVeRSI, arXiv:2612.25282 | "proposes changes from incoming feedback and evaluates their effects on subsequent tasks that did not inform their generation or selection. Evidence accumulated across these tasks guides merging" | "achieving higher held-out performance than the evaluated RSI baselines while preserving most of its clean-feedback gains" — no share quoted |
| No self-vote approval | Grounded learning curriculum, arXiv:2612.29446 | Names the two failure modes: "Proposer bias, where question rewards favor invalid or unhelpful tasks, and Solver bias, where agreement-based supervision reinforces shared errors as self-generated ground truth"; replaces consensus with "a frozen detector [that] grounds candidate questions in visual evidence" | "unanimous errors account for 14.5% to 76.7% of wrong majority answers"; grounding raises Qwen3.5-9B "from 75.58% to 78.61%", "outperforming majority-vote targets by 2.43 points" |
| Audit the records before mining them | FalseLead, arXiv:2612.23467 | An RSI system "uses the records of its past experiments to decide what to try next"; bad records make it "pursue unpromising ideas or abandon useful ones" | best auditor finds "an average of 38.9% of the reference problems per run" and "misses nearly two thirds of the errors that the research team later corrected"; recall rises "to 53.7%" over three runs and "to 84.6%" over all 18 runs |
| Quality gate that rejects, not cleans up | RSI-Efficiency, arXiv:2612.22689 | Self-revision methods run "under a quality constraint"; a candidate is accepted only at equal or higher mean test quality | "three of the 15 method-benchmark pairs with candidates tested in both runs used fewer tokens at equal or higher mean test quality"; "AFlow cut token use by 79.7% on HotpotQA"; "initial AFlow revisions missed the quality threshold in both runs. Subsequent revisions met it" |
| Dedupe of what is mined | RepoEviAgent, arXiv:2611.31873 / PDBench, arXiv:2612.18048 | RepoEviAgent's filters are "semantic alignment, complexity constraints, and multidimensional quality assessment"; PDBench imposes "task-specific data-source restrictions and mandatory sequence deduplication" | RepoEviAgent: "334 tasks" survive; PDBench: "All 72 runs produced evaluable models" and self-curation reaches "54.55 versus 50.00" against the specialist aggregate, winning "in five of eight tasks" |

## What share of self-generated work landed or helped, measured

| Source | Share or result (quoted) |
|---|---|
| RSI-Efficiency, arXiv:2612.22689 | "three of the 15 method-benchmark pairs with candidates tested in both runs used fewer tokens at equal or higher mean test quality" |
| PDBench, arXiv:2612.18048 | Self-curated training beats the specialist aggregate "54.55 versus 50.00", wins "in five of eight tasks"; retrospective ranking gains are "13.36--23.04% of the available improvement over chance", with "five pools accounted for 66% of the net gain" |
| RSI-Audit, arXiv:2612.22670 | "Claude Fable 5.2 (max) reaches 57.5% Pass@1 but costs $111 per audit (1.27M output tokens)"; "seven models at 23.3%--30.0%, and fifteen models at 10.8%--22.5% (vs. 15.0% for an always-empty baseline)" |
| Cirrus-Search-35B, arXiv:2612.28290 | Self-refined tasks lift the policy "from 46.8% after SFT to 69.6%", then "to 73.1%" |
| Zevo, arXiv:2612.22933 | "139 training iterations using 3,224 GPU-hours" produce held-out gains of "11.79 and 4.57 percentage points" over starting models and human references, and "+5.12 percentage points" over the first checkpoint |
| Recurva, arXiv:2612.29132 | "from 28.47% to 42.87%" on the benchmark with online feedback, "no significant gain" where feedback is absent |
| PESCO-RSI, arXiv:2612.11856 | "5/5 Ring 0 promotions on unseen cohorts ... 0/48 anchor regressions"; curriculum co-evolution "from 41.67% to 100.00% (p = 4.4 × 10−5)" |
| FalseLead, arXiv:2612.23467 | "38.9% of the reference problems per run"; "53.7%" over three runs; "84.6%" over 18 runs |
| Scaling Proactive Compute, arXiv:2612.00191 | Idle-time study is worth "a 15x larger test budget on SWE-QA-Pro and 7x on StudyBench"; "1.6-2.0x sooner" to the median human score on eight MLE-Bench tasks |

## Sources

### 1. Cirrus-Search-35B — self-refined task synthesis with a verification loop

- **URL:** https://arxiv.org/abs/2612.28290
- **Date:** 2026-12-17 (the abstract page shows "[Submitted on 17 Dec 2026]"; v1 in the submission history).
- **Mechanism:** The agent trains on questions its own searches produce: evidence graphs from hyperlinked articles supply clues and local searches gauge difficulty. Two loops keep the questions honest — a high-throughput loop that screens drafts in batches, and a verification-guided loop that checks each clue against its source; RL reward is outcome-gated to correct answers only.  
  This is the closest in-window analogue to our rows: the generator is the previous cycle's own results, and a second pass verifies each generated item against its grounding source.
- **Measured (quoted):** "On our internal evaluation set, the first RL round raises accuracy from 46.8% after SFT to 69.6%. After the updated policy guides further synthesis, a second RL round brings it to 73.1%." and "Cirrus-Search-35B achieves 95.5% on fixed-corpus BrowseComp-Plus."
- **Our fleet — `wake.py:202` `plan` and `board.py:376` `create`:** a seat (or the wake loop) may add a row only with the executable artifact that grounds it — the failing check, the failing run's log line, or the measured gap — and a verification pass over that artifact runs before the row reaches the queue; ungrounded proposals are screened, not queued.

### 2. SHARP — a self-improving agent that builds its next task from measured capability gaps

- **URL:** https://arxiv.org/abs/2612.07138
- **Date:** 2026-12-04 (the abstract page shows "[Submitted on 4 Dec 2026]"; v1 in the submission history).
- **Mechanism:** The agent evaluates its own tools, locates "coverage gaps where its tools perform worst and decision gaps where it overlooks suitable tools", and has a coding agent construct the missing tools and coordinators. Admission is staged: new tools are recorded "once they pass staged admission", and the decision model is retrained "when selection regret reveals a decision gap".  
  This is gap mining as the task generator: the next work item is the measured hole, not an idea.
- **Measured (quoted):** The source reports no measured number for the gap-mining gain; it states the agent "outperforms state-of-the-art all-in-one models and restoration agents, while demonstrating generalization and real-world applicability".
- **Our fleet — idle-seat wake path in `loop.py:148` `run_once`:** rank capability gaps (failing suites, uncovered checks, repeated failures in the retro) as row candidates and admit a candidate row only through a staged admission check before `board.create`, so a seat's next claim comes from evidence rather than from a lead's memory.

### 3. Zevo — a planner-agent fleet that plans its own next experiments

- **URL:** https://arxiv.org/abs/2612.22933
- **Date:** 2026-12-14 (the abstract page shows "[Submitted on 14 Dec 2026]"; v1 in the submission history).
- **Mechanism:** A self-improving multi-agent system takes a user-defined objective and coordinates the whole improvement lifecycle, "adapting experimental strategies across successive iterations based on validation feedback and accumulated execution experience", with four defined levels of training autonomy and separate validation and held-out suites.  
  This is the planner-agent family: the backlog is the system's own plan, refreshed every iteration from validation feedback.
- **Measured (quoted):** "Across 14 runs involving 7 starting models and 50 evaluation sets, Zevo completes 139 training iterations using 3,224 GPU-hours." Held-out, evolved models "outperform their corresponding starting models and human-trained references by an average of 11.79 and 4.57 percentage points, respectively", and "successive experimentation yields further improvements over the first trained checkpoint in all 14 runs, with an average gain of 5.12 percentage points on held-out tests."
- **Our fleet — the wake loop behind `loop.py:148` `run_once`:** let the wake loop draft the next row from the last landed verdicts and the retro, but budget it — Zevo's 139 iterations cost 3,224 GPU-hours — so planning stays a bounded step inside an existing seat, never a new standing tier.

### 4. RepoEviAgent — issue mining with quality filters, and the yield ratio to expect

- **URL:** https://arxiv.org/abs/2611.31873
- **Date:** 2026-11-24 (the abstract page shows "[Submitted on 24 Nov 2026]"; v1 in the submission history).
- **Mechanism:** A scalable SWE data framework mines GitHub at scale — "Starting from 8,477 open-source repositories and approximately 2.48 million pull request records" — and keeps only what passes "semantic alignment, complexity constraints, and multidimensional quality assessment", then synthesizes tasks in a sandbox with execution validation and evidence-grounded Q&A.  
  The filters are the product: the mined pool is enormous and the usable set is tiny.
- **Measured (quoted):** The resulting benchmark comprises "334 tasks across five programming languages".
- **Our fleet — mining our own logs for row candidates:** apply the same shape to our failure records (ledger, retro, stale checks): a candidate row survives only with semantic alignment to a goal row, a complexity bound, and a quality assessment, and the mined-to-usable ratio is the junk ratio the generator must be sized for.

### 5. PDBench — self-curating agents: what share of self-generated work helped

- **URL:** https://arxiv.org/abs/2612.18048
- **Date:** 2026-12-11 (the abstract page shows "[Submitted on 11 Dec 2026]"; v1 in the submission history).
- **Mechanism:** Nine agent configurations "curated their own training data and adapted a shared ProteinMPNN checkpoint across eight design tasks, subject to task-specific data-source restrictions and mandatory sequence deduplication", then ranked 12,970 previously tested designs retrospectively with assay outcomes withheld.  
  This is the measured share question for self-generated work: self-curation helps, unevenly and bounded.
- **Measured (quoted):** "All 72 runs produced evaluable models. One configuration exceeded the aggregate reference score set by published specialist models (54.55 versus 50.00) and outperformed the corresponding specialist on the primary metric in five of eight tasks." On ranking, all nine configurations beat chance, "achieving Ranking Scores of 13.36--23.04% of the available improvement over chance, yet five pools accounted for 66% of the net gain."
- **Our fleet — `status.py:486` `no_work` and landed-row accounting:** measure landed rows per shard and per generator, expect the PDBench concentration pattern (a few sources of most of the gain), and never quote a fleet-level gain without the per-shard split.

### 6. Recurva — sealed held-out evaluation for anything the fleet generates

- **URL:** https://arxiv.org/abs/2612.29132
- **Date:** 2026-12-17 (the abstract page shows "[Submitted on 17 Dec 2026]"; v1 in the submission history).
- **Mechanism:** An RSI research infrastructure where each loop layer "encapsulates a self-contained self-improvement loop" and the outer layer evaluates candidates by executing the inner loop, with "modular loop layers that separate method-visible feedback (X) from sealed held-out evaluation (Y)", immutable snapshots and persistent event logs.  
  The generated work is judged only where it was not produced — the same discipline as reading a ship on weeks no test saw.
- **Measured (quoted):** "it raises the reproduction rate on CyberGym from 28.47% to 42.87%, yet yields no significant gain on Harvey LAB, where objective online feedback is absent"; A/B testing a held-out retention rule "reveals that the filtering threshold falls within measurement noise and inner-loop updates overfit visible feedback without generalizing to held-out tasks".
- **Our fleet — the landing gate (`landing_queue.py:202` `LandingQueue`, `landing_apply`):** a generated row's value is read on sealed evidence (the check set that did not produce it), and a proposed generator change that only improves the visible numbers is treated as noise, not as a win.

### 7. PESCO-RSI — the anti-junk machinery: verification kernel, holdout ledger, anchor regressions

- **URL:** https://arxiv.org/abs/2612.11856
- **Date:** 2026-12-07 (the abstract page shows "[Submitted on 7 Dec 2026]"; v1 in the submission history).
- **Mechanism:** A constitutional RSI architecture separates "an immutable SHA-256-pinned verification kernel (Ring 0)" from mutable proposer archives, with promotions "governed by a single-exposure holdout ledger, dual predictable Online Newton Step betting martingales, SAFFRON online FDR control, an asymmetric regression-to-rescue bound, and seven fail-closed kill-switches".  
  This is the fullest in-window specification of what stops self-generated work from being junk: every promotion carries a holdout ledger entry and an anchor-regression bound.
- **Measured (quoted):** "an archive with compositional AST predicate synthesis achieves 5/5 Ring 0 promotions on unseen cohorts at budget parity (K=27, +0.1832 mean utility gain, 0/48 anchor regressions)"; "verifier-grounded curriculum co-evolution lifts unseen algorithmic solve rate from 41.67% to 100.00% (p = 4.4 × 10−5)"; the control plane "intercepts a +14.06 pp truncation illusion concealing a −24.62 pp completed-response drop".
- **Our fleet — the landing gate's regression anchor:** give every generated row the anchor check: the row lands only when its own check passes AND the anchor set it names shows zero regressions, with one holdout ledger entry per row so a repeated proposal cannot be re-admitted on the same evidence.

### 8. RSI-Audit — acceptance tests must be executable, and a judge alone is near the empty baseline

- **URL:** https://arxiv.org/abs/2612.22670
- **Date:** 2026-12-14 (the abstract page shows "[Submitted on 14 Dec 2026]"; v1 in the submission history).
- **Mechanism:** A benchmark for autonomous auditing of self-generated RL environments: 40 long-horizon software engineering environments "where grader rejections can be verified by code execution", and the agent "is tasked with outputting the exact set of unfair tests" — "Every unfair-test label is backed by a concrete valid solution that satisfies the prompt, codebase, and domain conventions yet fails the test, without relying on LLM-judge prompts or cross-model voting".  
  The design rule for our rows: a DONE-WHEN check is an executable test with a valid counter-solution behind it, never a rubric or a model vote.
- **Measured (quoted):** "Claude Fable 5.2 (max) reaches 57.5% Pass@1 but costs $111 per audit (1.27M output tokens), followed by Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), and Gemini 4 Carbon (high) at 45.0%, 45.0%, and 43.3% Pass@1"; "seven models at 23.3%--30.0%, and fifteen models at 10.8%--22.5% (vs. 15.0% for an always-empty baseline)".
- **Our fleet — row checks (`wake.py` planning and the landing gate):** when a generated row's check fails to reject a known-bad case, the row is not done; and any judge-based acceptance we add is measured against the empty baseline before it is trusted.

### 9. Grounded learning curriculum — self-vote is the failure mode, grounding is the fix

- **URL:** https://arxiv.org/abs/2612.29446
- **Date:** 2026-12-17 (the abstract page shows "[Submitted on 17 Dec 2026]"; v1 in the submission history).
- **Mechanism:** In a self-evolving Proposer/Solver loop the paper identifies "Proposer bias, where question rewards favor invalid or unhelpful tasks, and Solver bias, where agreement-based supervision reinforces shared errors as self-generated ground truth"; the fix is a frozen detector that "grounds candidate questions in visual evidence and constructs supported answer sets in place of Solver consensus", with the Proposer earning credit only on separate probe images.  
  A fleet that lets seats approve their own proposed rows is running the Solver-bias experiment on purpose.
- **Measured (quoted):** "Across seven checkpoints on POPE and HallusionBench, unanimous errors account for 14.5% to 76.7% of wrong majority answers"; the grounded curriculum "raises Qwen3.5-9B's average accuracy from 75.58% to 78.61%", with "Evidence-grounded targets ... outperforming majority-vote targets by 2.43 points, while a learned Proposer adds a consistent 1.30-point gain over a frozen one."
- **Our fleet — row admission (no seat-vote approval):** a proposed row is admitted on external grounding (a failing check, a logged failure, a dated source), never on consensus among seats; seat agreement is treated as evidence of bias, not of value.

### 10. FalseLead — audit the records before mining them for new rows

- **URL:** https://arxiv.org/abs/2612.23467
- **Date:** 2026-12-14 (the abstract page shows "[Submitted on 14 Dec 2026]"; v1 in the submission history).
- **Mechanism:** A benchmark built from a real training project's records at successive points in time: "The agent must identify misleading claims and support each finding with evidence available at that time", testing exactly the RSI pattern where a system "uses the records of its past experiments to decide what to try next" and bad records make it "pursue unpromising ideas or abandon useful ones".  
  A self-generated backlog mined from a corrupted record set propagates the corruption.
- **Measured (quoted):** "Claude Opus 5.5 in Claude Code scores highest, finding an average of 38.9% of the reference problems per run. It also misses nearly two thirds of the errors that the research team later corrected"; "recall rises to 53.7% when we combine Opus's three runs per task, and to 84.6% when we combine all 18 runs from the six systems."
- **Our fleet — `retro.py` and the ledger before the miner runs:** audit the retro and ledger records for unsupported conclusions first, and combine multiple audit passes before treating them as row sources, because a single pass misses most bad records.

### 11. RSI-Efficiency — the quality gate is the product; most self-revisions do not pass

- **URL (paper):** https://arxiv.org/abs/2612.22689 — **URL (repository, commits in window):** https://github.com/junle-li/RSI-Efficiency
- **Date:** 2026-12-14 (the abstract page shows "[Submitted on 14 Dec 2026]"; the repository's commit list shows the initial release and the README update dated 2026-12-14, e.g. commit 785c196).
- **Mechanism:** Five representative RSI methods revise agent harnesses with the model fixed, and "select low-cost revisions under a quality constraint" — a candidate counts only at equal or higher mean test quality, so the gate rejects rather than cleans up afterwards.  
  This is the measured share for self-generated improvements in an agent harness, the layer our wake loop is.
- **Measured (quoted):** "three of the 15 method-benchmark pairs with candidates tested in both runs used fewer tokens at equal or higher mean test quality"; "AFlow cut token use by 79.7% on HotpotQA by sending fewer repeated demonstrations, while RRSI cut it by 22.7% on ALFWorld by shortening checker responses"; "On HotpotQA, initial AFlow revisions missed the quality threshold in both runs. Subsequent revisions met it and cut token use further."
- **Our fleet — quality bar on any self-generated change to the wake loop or landing gate:** plan for the gate keeping roughly three of fifteen candidates; a generated row that cannot fail first does not enter, and the reuse of an existing gate (K6's promotion path) beats a new one.

### 12. Scaling Proactive Compute — what an idle seat does instead of waiting for a lead

- **URL:** https://arxiv.org/abs/2612.00191
- **Date:** 2026-11-30 (the abstract page shows "[Submitted on 30 Nov 2026]"; v1 in the submission history).
- **Mechanism:** Agents hold environment context before the task arrives and spend it as "proactive compute": offline study of the repository or filesystem before the task, and continued work while commands run once it arrives.  
  For our idle seats the first move is preparation of the next claimable row, not generation of new rows — the cheaper fix for the 12 % occupancy.
- **Measured (quoted):** "a 128k-token study lets a solver at T=64 reach accuracy that otherwise takes a 15x larger test budget on SWE-QA-Pro and 7x on StudyBench"; "a 16k-token study more than halves test-time reasoning and cuts tool calls tenfold at matched performance"; online, agents "reach the median human score 1.6-2.0x sooner on eight MLE-Bench tasks".
- **Our fleet — `meter.py:140` `idle_minutes` and the wake path:** when `wake.plan` returns idle, the seat pre-studies the top-ranked next row's files and checks (bounded, metered), so the wait converts into cheaper execution instead of a poll loop or an invented row.

### 13. What Do Additional Agents Buy? — do not add a planner tier by habit

- **URL:** https://arxiv.org/abs/2612.28759
- **Date:** 2026-12-17 (the abstract page shows "[Submitted on 17 Dec 2026]"; v1 in the submission history).
- **Mechanism:** A controlled comparison of optimized single-agent systems against multi-agent systems across reasoning, business automation, document research, and software engineering on Claude Sonnet 4.6 and 5, Gemini 3.8 Flash, and Qwen3-235B, with an optimizer free to build either.  
  The measured default is the cheaper topology until a controlled comparison says otherwise.
- **Measured (quoted):** "With the newest models tested (Sonnet 5 and Gemini 3.8 Flash), SAS match or beat every MAS across our benchmarks, usually at lower cost (up to three times cheaper) and up to three times lower median latency"; "A MAS outperforms the best SAS only on the older or weaker backbones"; "optimize a SAS first, and add agents only when a controlled comparison shows that they help."
- **Our fleet — the wake loop's shape:** extend the existing seat's wake path to propose rows from gaps before funding any standing planner or generator agent, and compare the two under matched budgets on our own idle and landing meters.

### 14. RSI-Index — the measurement discipline a self-generated backlog inherits

- **URL:** https://arxiv.org/abs/2612.23623
- **Date:** 2026-12-15 (the abstract page shows "[Submitted on 15 Dec 2026]"; v1 in the submission history). The paper powers a live leaderboard at https://rsi-index.sh/ whose results are the same 728 runs; the dated artifact cited here is the paper.
- **Mechanism:** A versioned evaluation index that "aggregates 104 long-horizon tasks from 13 benchmarks across five categories onto a difficulty-weighted 0-100 scale", with grading in "isolated containers separate from the research workspace" and a difficulty weighting knob (R) so rankings can be re-derived without rerunning models.  
  This is how a fleet would score its own generated work: a small, versioned, difficulty-weighted set graded in isolation.
- **Measured (quoted):** "Across 728 runs evaluating seven frontier models"; "Opus 5.5 (60.89) and Sonnet 5.5 (60.75) lead a weighting-stable ranking that still masks 30-50 point divergences across individual benchmarks"; "isolated verification eliminates observed reference-answer leakage". The leaderboard's own reading: "Does a high score demonstrate recursive self-improvement? No."
- **Our fleet — row and ship scoring in `queue.py:79` `rank` and the landing gate:** keep one small versioned check set as the anchor for generated rows, grade submissions in isolation from the workspace that produced them, and treat "all checks pass" as an artifact score, never as a fleet-improvement claim — the same line as C14's weeks no test saw.

### 15. RoVeRSI — accept a generated change only on later tasks that did not produce it

- **URL:** https://arxiv.org/abs/2612.25282
- **Date:** 2026-12-15 (the abstract page shows "[Submitted on 15 Dec 2026]"; v1 in the submission history).
- **Mechanism:** A rolling-verified workflow for RSI that "proposes changes from incoming feedback and evaluates their effects on subsequent tasks that did not inform their generation or selection. Evidence accumulated across these tasks guides merging, while continued verification of merged changes supports their retention, revision, or removal", using the same noisy feedback stream for learning and verification.  
  This is the lag rule for a generated row: its verdict comes from the tasks that follow it, not the ones that suggested it.
- **Measured (quoted):** "achieving higher held-out performance than the evaluated RSI baselines while preserving most of its clean-feedback gains" — the source quotes no percentage share.
- **Our fleet — `landing_apply` retention:** after a generated row lands, keep verifying it on the next cycles' rows before it is counted as gain, with retention, revision, or removal driven by that later evidence.

### 16. Software Engineering 3.0 — the row shape a generator must emit (conceptual, no measurement)

- **URL:** https://arxiv.org/abs/2612.25996
- **Date:** 2026-12-16 (the abstract page shows "[Submitted on 16 Dec 2026]"; v1 in the submission history).
- **Mechanism:** A specification-driven agentic-engineering paradigm with a meta-model connecting "intent, specifications, constraints, tasks, agents, execution episodes, artifacts, verification obligations, evidence, risks, and decisions", with "verifiable evidence" supporting quality decisions and humans retaining decision authority.  
  A generated row is not a sentence; it is intent plus a verification obligation plus the evidence that grounds it — the same triple our rows already carry as goal, DONE WHEN, and CHECK.
- **Measured (quoted):** None. The paper states it "is proposed as an integrative conceptual framework; its effectiveness remains an empirical question rather than an established result."
- **Our fleet — the row schema itself:** a self-generated row must land in the same schema as a lead-written row (intent, DONE WHEN, files, check) or it is not a row; nothing new for us beyond keeping that schema mandatory for generated rows too.

## Take first

Build **gap-mined rows with executable grounding** into the existing wake path: a seat or `wake.py:202` `plan` may call `board.create` only by attaching the executable artifact that generated the row — a failing check, a failing run's log line, or a measured capability gap — and the row is claimable only while that artifact still fails and its DONE WHEN check rejects a known-bad case, with scope-overlap refusal against open rows (`shards.py:56` `Shard._overlap_count` is the existing collision check to extend, since nothing dedupes rows today).  
Why this one: it is the single mechanism that serves both halves of the question with one build — the grounding pass that attacks the measured 12 % seat idleness is the junk filter (Cirrus's verification-guided loop lifted its policy "from 46.8% after SFT to 69.6%" then "to 73.1%"; SHARP admits work through "staged admission"; RSI-Audit backs every label with "a concrete valid solution"), and RSI-Efficiency's "three of the 15 method-benchmark pairs" shows the gate, not the generator, is what makes self-generated work land.  
Guard and measure it like the sources do: a proposal enters only when its grounding evidence still fails and the acceptance check kills a known-bad case, never by seat consensus; meter landed rows per shard and per generator (expect PDBench's concentration, "five pools accounted for 66% of the net gain"), reuse the K6 promotion gate and the landing gate rather than adding a tier, and A/B gap-mined rows against lead-filed rows on unseen weeks before widening — arXiv:2612.28759's controlled comparison says the extra planner agent is not owed until a measurement asks for it.