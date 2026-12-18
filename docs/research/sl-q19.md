# SL-RESEARCH r5 Q19 PARALLEL-ATTEMPTS: when fleets run several attempts at one task in parallel, and how they pick the winner

Research cutoff: 2026-12-18. Every source below was published or substantively updated from 2026-10-18 through 2026-12-18, inclusive, and every URL was opened in this run: the date recorded here is the date the page itself shows. Every number is quoted from the page it is attributed to. No product was run, no sign-up or paid trial was used, and no names of people or accounts appear here.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Answer only Q19: when do current agent fleets run several attempts at one task in parallel (best-of-N, tournaments, different models on one task, speculative branches) instead of one attempt per task; how do they pick the winner (tests, a judge, a vote); what gain per extra attempt and what cost did they measure; and where does the gain stop.
- **BEST:** The strongest pattern in the window is not "more attempts" but "attempts plus a filter-then-judge arbiter with an abstain path": filter to the candidates that pass a cheap public check, judge only the survivors, and let the whole pool be rejected with a diagnosis instead of forcing a winner. The cost lesson is the same everywhere: the extra attempt is worth its price only where the cheap check leaves a real choice, and a deterministic check beats a model judge on cost.
- **DATA:** Pages fetched and dated in this run: arXiv:2610.27290 (19 Oct 2026), arXiv:2611.20983 (16 Nov 2026), arXiv:2611.36603 (26 Nov 2026), arXiv:2612.00191 (30 Nov 2026), arXiv:2612.05399 (3 Dec 2026), arXiv:2612.16094 (10 Dec 2026), arXiv:2612.16914 (10 Dec 2026, last revised 17 Dec 2026), and one dated engineering write-up (9 Nov 2026). The landed round-3 file `docs/research/sl-q14.md` is already on fleet main and covers parallel teams and coordination cost; this study builds on it and does not repeat its sources. On our side, read in this checkout: `burst/supervisor.py` walks a chain of model doors on one row (each door gets a fresh budget of up to `AGENT_S`, and since 12-18 each door end is pulsed onto the row with its rc and reason), `walk_doors(entries, offset, slow, limit=60)` takes the next door of the chain, the feeder hands one row to one seat, the lander takes a READY branch, and a refused door re-offers the same row.
- **PLAN:** Verify each page's date and numbers by opening it; write one file with one entry per source (URL, date the page shows, mechanism in two lines, the measured result quoted, and one line on which part of our fleet it changes); add a section on where the gain stops and one on our baseline; keep the diff to this single file; commit on a branch from the current fleet main, push to the desktop fleet mirror, publish the artifact and post READY with the commit and the artifact; then re-open three of my own URLs at random as my own check.
- **DONE-10/10:** A reviewer can open any three of the eight URLs at random and find both the date and the number written here; every source is dated inside the window; the file is a full study over 6 KB with a three-line "Take first"; the diff touches exactly one file; and the deciding number - a second attempt earns its cost where the cheap check leaves a choice, and not otherwise - is quoted from a page, not inferred.

## Our baseline for the design mappings

In this checkout, one runner row gets one attempt. `burst/supervisor.py` walks a chain of model doors for that row: `walk_doors(entries, offset, slow, limit=60)` takes the next door of the chain, each door gets a fresh budget (line 837: "each door gets a fresh budget of up to AGENT_S, so a row that walks doors was silent past" the previous budget), and since 12-18 the supervisor pulses every door end onto the row with the door, its rc and the reason (line 839). The row keeps its history, its commits and its notes, and when a door is refused the row is re-offered to the next door or the next runner.

Three gaps follow from that shape, and every source below lands on one of them:

1. **No pool.** A row has one attempt in flight at a time. There is no place that holds N candidates for the same row, so no comparison between attempts is possible.
2. **No arbiter between attempts.** The only arbiter is the lander, which takes a branch that passes the row's own checks. It never sees more than one candidate at a time, so it cannot compare, and it cannot say "none of these is defensible".
3. **No abstain path.** A row that cannot be defended is either repaired by another attempt of the same shape or parked. Nothing records a diagnosis that the next attempt could use.

The landed round-3 file `docs/research/sl-q14.md` (on fleet main) already covers how parallel teams are organised and what coordination costs; this study does not repeat it.

## Sources

### 1. GRACE - parallel best-of-N, judged on executed artefacts, with an abstain path

- **URL:** https://arxiv.org/abs/2611.20983
- **Date:** 2026-11-16 (the page shows "[Submitted on 16 Nov 2026]").
- **Mechanism:** N agents run concurrently under a strict, machine-checkable output contract, diversified by persona hints, per-retry rotation, and a two-regime temperature schedule. Rather than vote, GRACE judges the executed artefacts: a pairwise tournament pre-filters the pool and a domain-specialised guardrail either selects the best candidate or, when none is defensible, rejects the whole pool and abstains with a diagnosis (an option voting structurally lacks), which in turn drives an adaptive retry with per-agent feedback.
- **Measured:** On InfiAgent-DABench (DAEval, M = 246), with a 35B backbone, GRACE "raises answer match from 39% for a single-rollout baseline to 71% (+32 pp, 1.8x), recovering 53% of previously wrong answers"; the smaller dense 9B model "lifts answer match from 38% to 63% (+25 pp, 1.7x)". A controlled 3 x 3 study sweeping the number of parallel agents against the retry budget "finds, on the 35B backbone, the two levers largely substitutable: once either one is generous, the other adds little, identifying a cheap operating point for deployment". On an independent benchmark the same backbone's "answer match rises by 15 percentage points (from 70% to 85%) across 400 sampled questions".
- **Fleet change - pool with an abstain path:** Give a runner row a pool of attempts and let the row's check reject the whole pool with a diagnosis; a rejected pool becomes a retry carrying that diagnosis, not the same row shape again.

### 2. TEX - parallel attempts that cross-execute each other's tests

- **URL:** https://arxiv.org/abs/2610.27290
- **Date:** 2026-10-19 (the page shows "[Submitted on 19 Oct 2026]").
- **Mechanism:** TEX parallelizes agents to generate tests and patches, cross-executing each test against every patch to form a K x K feedback matrix; agents use their matrix slices for refinement, which gives objective validation without verbose trace sharing.
- **Measured:** On SWT-Bench Verified, "TEX achieves 86.4%, establishing a new state-of-the-art and improving +9.0% over single-agent baselines"; and, the number that decides the selection question, "even random selection from TEX outputs (84.4%) surpasses the previous SOTA (84.0%), showing collaborative execution feedback improves solution quality, not just best-case samples".
- **Fleet change - make attempts check each other:** When we run more than one attempt on a row, let each attempt's own test run against the other attempts' outputs (we already have a checker role) instead of comparing summaries; most of the measured gain came from the shared execution feedback, not from the picking step.

### 3. What code judges add beyond public tests and generator priors

- **URL:** https://arxiv.org/abs/2612.05399
- **Date:** 2026-12-03 (the page shows "[Submitted on 3 Dec 2026]").
- **Mechanism:** Code generation systems often write several programs for one problem, run them on public examples and must return one; the study holds each candidate pool fixed, changes only the chooser, and scores every choice on hidden tests that no chooser sees, so what a language-model judge adds beyond the public tests and the generator prior is measured directly.
- **Measured:** "In a prospective study of 1,450 Codeforces and contest-jury problems, DeepSeek judging raises acceptance from about 74% to 78% on the 1,057 problems with a public passer; part of this gain depends on the time limit. The gain is small because most pools leave little choice." Where the pool mixes accepted and rejected programs, "DeepSeek picks an accepted program 87-97% of the time when it judges, against 56-67% for uniform choice". "In every collection where we ran this comparison, restricting the choice to public passers was not worse than judging the whole pool, and unfiltered choice lost up to 17.45 percentage points." On retrospective mixed-generator pools, "preferring the generator with the best public pass rate, with no model calls, recovers 61-75% of the judge gain, and judges keep a paired advantage over this rule of about 3-4 points".
- **Fleet change - filter before judging:** Filter our attempts to the ones that pass the row's own check before any judge runs, and expect the judge's own edge over that filter to be small (about 3-4 points): buy more attempts with the budget a judge would have spent.

### 4. UNAGI - concurrent agent workspaces and test-verified milestones

- **URL:** https://arxiv.org/abs/2612.16094
- **Date:** 2026-12-10 (the page shows "[Submitted on 10 Dec 2026]").
- **Mechanism:** The framework defines the unit of observation, context variables, executable progress criteria and comparisons between self-assessed and observed performance, and its tooling provides task bundles, concurrent agent workspaces, sequential test-verified milestones, event logging and questionnaires - so a fleet running several agents at once is measured on verified progress rather than on code produced.
- **Measured:** "We demonstrate UNAGI in a 24-participant experiment comparing developers' perceived sustainable workload with their task performance across different numbers of parallel coding sessions. Most participants scored highest with more simultaneous sessions than they believed they could sustain without quality loss. Self-reported limits varied widely, from one to more than ten sessions. Sustainable workload limits and short-term task output gains should therefore be evaluated separately."
- **Fleet change - measure load, not only output:** Count concurrent sessions per seat separately from throughput, and treat a seat's self-reported capacity as a weak signal; our feeder already assigns one row per seat, so this is the number we would need before we assign a second.

### 5. StackEvolve - concurrent attempts on top of a verifier-sealed record of earlier experiments

- **URL:** https://arxiv.org/abs/2612.16914
- **Date:** 2026-12-17 (the page shows "[Submitted on 10 Dec 2026 (v1), last revised 17 Dec 2026 (this version, v2)]"; the v2 revision is inside the window and is the version this study quotes).
- **Mechanism:** Rather than sampling one-shot patches or keeping a flat archive of accepted diffs, concurrent coding agents synthesize improvements from prior techniques, targeted profiling and hardware microprobes, and a verifier-sealed record of earlier experiments - a loop the paper calls grounded compounding; preserving scoped failure boundaries alongside verified wins lets later agents "distinguish a failed experiment from a failed idea and a local gain from a transferable mechanism", while a small frozen verification core keeps shared context trustworthy despite cluster drift, order bias and silent contract regressions.
- **Measured:** Deployed "across 8-GPU training and serving stacks (verl, Slime, vLLM, and SGLang) on Qwen3.5-35B-A3B", it "accelerates live 262k coding-agent RL by 2.32x in paired runs, and more than halves 60-step cumulative training time at comparable SWE-Pro accuracy"; on fixed-replay RL at matched precision "the evolved stack outperforms default upstream verl by up to 1.64x" and "reaching 1.53x with full recipes over upstream speculative decoding"; "five agent-discovered SGLang optimizations - spanning kernels and session-aware routing - ported onto upstream SGLang 0.5.23+ raise multi-turn SWE-Pro serving throughput by +15.6%".
- **Fleet change - make failed attempts legible:** Keep a verifier-sealed record of each failed attempt on the row, with the failure scoped, so a re-offer after a refused door is a different experiment rather than the same one again; our rows today re-offer the same shape with the same brief.

### 6. Scaling proactive compute - the cost side of extra agents (adjacent)

- **URL:** https://arxiv.org/abs/2612.00191
- **Date:** 2026-11-30 (the page shows "[Submitted on 30 Nov 2026]").
- **Mechanism:** Agents often hold the context of their environment before the task arrives, so they can spend proactive compute on it; the paper scales that compute at the token level with budget forcing and measures performance, computational cost and test-time efficiency, and when the context outgrows one window (a 112M-token legal filesystem) it designs structured and multi-agent studying methods whose test-time efficiency keeps improving as proactive compute grows.
- **Measured:** "a 128k-token study lets a solver at T=64 reach accuracy that otherwise takes a 15x larger test budget on SWE-QA-Pro and 7x on StudyBench"; "a 16k-token study more than halves test-time reasoning and cuts tool calls tenfold at matched performance"; and, for agents that keep working while their commands run, "reach the median human score 1.6-2.0x sooner on eight MLE-Bench tasks".
- **Fleet change - count what an attempt costs:** Measure the token and tool-call cost of an attempt on the row before scheduling a second one, so "more attempts" is a budget decision with a number on it instead of a policy.

### 7. Sample-efficient ranking by pairwise comparisons

- **URL:** https://arxiv.org/abs/2611.36603
- **Date:** 2026-11-26 (the page shows "[Submitted on 26 Nov 2026]").
- **Mechanism:** Pairwise comparison of candidates is formulated as a sequential hypothesis-testing problem with an e-process-based procedure; a sampling distribution is derived for actively selecting the evaluation prompts, a complete ranking is built by using that pairwise procedure as a black-box comparison inside a sorting algorithm, and the error budget is allocated adaptively across the comparisons.
- **Measured:** "Empirically, across both synthetic and real-world setups, we observe that our approach can efficiently rank LLMs using only ~7-22% of the total evaluation budget." The paper ranks language models rather than agent attempts, so the number is about the cost of the comparison step, not about agent success.
- **Fleet change - do not compare every pair:** When a row has several candidate attempts, choose which pairs to compare and how many comparisons, instead of an all-pairs vote or a single summary; the measured cost of a full ranking is a small fraction of the naive budget.

### 8. A practitioner measurement: two clean branches and a deterministic judge

- **URL:** https://tappers.hashnode.dev/e13-parallel-tournament
- **Date:** 2026-11-09 (the page shows "Updated November 9, 2026").
- **Mechanism:** One engineering team's benchmark series compares a single persistent session retrying in place against two independent clean-context one-shot branches, each candidate handed to a deterministic judge (a functional suite, an AST nested-loop detector and a latency benchmark) that selects the winning branch; the write-up argues the judge should be deterministic because the two candidates differ in a machine-checkable way.
- **Measured:** "Both modes passed 20 / 20 (100%) on the hidden grading suite", yet the parallel mode "cut LLM calls by -50.0% (4 ➔ 2 calls)", "slashed cumulative input tokens by -67.2% (13,822 ➔ 4,537 tokens)", "lowered API cost by -29.2% ($0.0232 ➔ $0.0165)" and "cut serial wall-clock time by -22.1% (37.28s ➔ 29.04s, or ~14.5s when run concurrently)". The judge "caught that Branch 1's conservative patch left the O(n^2) loop intact (202.952 ms, score 80/100) and automatically promoted Branch 2's single-pass O(n) hash-map redesign (0.962 ms - 211x faster, score 100/100)". This is one team's own series on one model, one virtual machine and one three-module task: it is a practitioner measurement, not a fleet-wide rate, and it is quoted here as such.
- **Fleet change - deterministic judge, clean context:** Use the row's own check as the judge between attempts, and let a second attempt start from a clean context instead of continuing a session whose history already anchors it.

## Where the gain stops

The six measured statements above put a boundary on "just run more attempts", and the boundary is the same from three directions:

- **The levers substitute.** GRACE's controlled sweep of parallel agents against retry budget "finds, on the 35B backbone, the two levers largely substitutable: once either one is generous, the other adds little, identifying a cheap operating point for deployment". Buying more attempts and buying more retries are the same purchase.
- **Most pools leave little choice.** The code-judge study is explicit that the judge's gain "is small because most pools leave little choice"; when only one candidate passes the cheap public check, no arbiter can add anything.
- **Most of the gain was not the picking step.** In TEX, "even random selection from TEX outputs (84.4%) surpasses the previous SOTA (84.0%)" - the shared execution feedback did the work, and the selection was nearly free to do.
- **A cheaper rule already takes most of the judge's gain.** Preferring the generator with the best public pass rate, with no model calls, "recovers 61-75% of the judge gain", and judges keep only "about 3-4 points" on top of that rule.
- **The comparison step has its own budget.** A full pairwise ranking can be had with "~7-22% of the total evaluation budget", so the arbiter is cheap only if it is chosen, not run exhaustively.
- **The gains that compound come from the record, not the attempts.** StackEvolve's speedups came from a verifier-sealed record of earlier experiments with scoped failure boundaries, where a later agent could "distinguish a failed experiment from a failed idea"; the parallel attempts alone are not what compounded.
- **The cost of an attempt is not free but is measurable.** The practitioner series paid for two branches and still cut input tokens by 67.2% and API cost by 29.2% against retrying in place, and the proactive-compute study shows a prepared agent can cut tool calls tenfold at matched performance - so the right question is what an attempt costs on our rows, which we do not yet measure.

## Take first

Give every runner row a pool of two attempts instead of one, with the row's own check as the arbiter: both candidates run the check, only the passing ones are compared, and a second attempt starts from a clean context rather than continuing an anchored session. Filter before judging, because the cheap filter recovers 61-75% of a judge's gain at no model-call cost and the judge's own edge over it is about 3-4 points, and let the pool be rejected with a diagnosis so the retry carries the reason instead of repeating the same shape. Spend the extra attempt only where one attempt already failed or scored below the row's check, and count concurrent load per seat separately from throughput, so the feeder spends the budget where it buys gains.
