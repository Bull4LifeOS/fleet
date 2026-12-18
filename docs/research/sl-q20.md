# SL-RESEARCH r6 Q20 RUNNER-MEMORY: lessons for one-job sandboxed agents, measured gain and token cost

Research cutoff: 2026-12-18. All nine primary sources below were published from 2026-10-18 through 2026-12-18, inclusive; every URL was opened in this run and the date below is the date its page displays. Every experimental number is quoted from the linked source, not calculated or paraphrased. No product was run, no sign-up or paid trial was used, and no source outside the window was needed.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Answer only Q20: how current fleets transfer lessons to short-lived, sandboxed agents with no shared disk; what task-success, repeated-mistake, and token gains or losses they measured; and how they stop a wrong or stale lesson from spreading. Cover prompt injection, a read-only service, a repository playbook, and retrieval over past transcripts. Deliver one full study with at least five in-window sources and one three-line “Take first.”
- **BEST:** The strongest direct evidence is a compact, scoped, verified repair lesson delivered as untrusted advisory context, not a whole transcript and not an automatically accepted repository rule. The best cold-start transport for this fleet is a supervisor-brokered read-only packet: it fits a fresh CI process, preserves the existing promotion gate, and can be evaluated against no memory without changing the worker.
- **DATA:** Nine in-window arXiv primary sources were opened: 2612.07455 (4 Dec), 2611.40983 (30 Nov), 2612.10884 (7 Dec), 2612.27552 (16 Dec), 2612.26833 (16 Dec), 2611.29916 (23 Nov), 2612.13341 (8 Dec), 2612.28614 (17 Dec), and 2612.21547 (14 Dec 2026). None appears in the landed Q1–Q19 research files. Q5 already covers consolidation, belief state, contradiction retention, and temporal wording; Q14 covers fleet visibility and coordination cost; Q19 covers verifier-sealed experiment records. This row therefore studies cold-start delivery, consumption, measured utility, and revocation rather than repeating those topics.
- **PLAN:** Verify each abstract page's visible date and quoted result; inspect full text where available for delivery and token accounting; map each source to one runner, prompt, memory-store, or land-gate change; distinguish direct coding evidence from adjacent QA/serving evidence; state explicitly where token cost or coding-task success was not measured; independently re-read the diff and a random source sample; run the whole test suite; commit only this file.
- **DONE-10/10:** At least five eligible sources have a working URL, page-visible date, two-line mechanism, exact quoted measurements, and a one-line fleet mapping; all four delivery forms, success/mistake gains, token costs, stale/wrong-lesson controls, and the one-job `MemoryPages` read path are answered; the document is well over 6 KB and ends with a three-line “Take first”; a checker runs the suite and a reader checks the diff against the brief; only `docs/research/sl-q20.md` is committed.

## Direct answer

A one-job agent cannot recall a prior job by constructing another in-memory store. The durable owner must live outside the sandbox and supply a **small, read-only, versioned lesson packet** at dispatch or through a read-only broker. The packet contains the lesson and its applicability boundary, status, source receipt, observation time, and revision; the runner treats it as untrusted evidence, never as a new permission or instruction. Candidates remain invisible until source and held-out checks pass, and fleet-wide sharing requires independent consumer receipts.

The direct coding evidence supports that shape but not universal memory. S-Code's fresh-session lessons gained “10.6 and 12.0 percentage points” over no memory, used “22 to 23% fewer model calls per solved task,” and had a median delivered size of “81 tokens”; broad transfer showed “0.0 over no memory, −0.7 over the summary.” BECOS's small evidence packets used “82% fewer tokens at 70% lower cost” on long-investigation team questions. Conversely, DejaVuBench found memory-driven pass-rate standard deviations “of up to 41 points, versus at most 5 without memory.” Thus memory is an evaluated change to the harness, not an automatic improvement.

## Our exact cold-start baseline

`superleader/memory_pages.py` is the right trust core but is not yet a runner memory service:

- `MemoryPages.page(page_id)` returns a defensive whole-page copy with `id`, `owner`, and `claims`; it needs a known page ID and a reference to the same live store (`superleader/memory_pages.py:99-108`). There is no page listing, text search, or claim-ID lookup API.
- Pages and edits are instance dictionaries initialized in `__init__`, and the module explicitly has no I/O or network access (`superleader/memory_pages.py:8`, `:65-72`). A new CI process that constructs `MemoryPages` therefore starts empty; persistence and transport must be supplied outside it.
- Reads need no owner credential, while proposals enforce page ownership. Promotion requires injected source and held-out checks (`:110-137`, `:178-198`). Claims retain `confirmed`, `hypothesis`, or `contradicted` state and supporting/contradicting receipts (`:143-157`, `:200-209`).
- Receipts can preserve `observed_at`, but timestamps, expiry, applicability matching, and stale-age computation are not enforced by the store (`:28-59`). The runner broker must supply those policies rather than pretending the store already does.

The minimal integration is consequently a **supervisor-side reader**: the long-lived supervisor calls `page()` on its live store, selects claims for the row, and puts the resulting immutable snapshot in the job prompt or job payload. A separate read-only HTTP service is a later scaling option, not a prerequisite. A returning runner submits a candidate with a receipt to the existing promotion path; it never writes the canonical page from its sandbox.

### Delivery choices under a one-job/no-shared-disk constraint

| Delivery | What crosses the job boundary | Evidence and cost | Decision for this fleet |
|---|---|---|---|
| Prompt/payload injection | A preselected, immutable lesson packet with provenance and scope | S-Code: “81 tokens” median per delivered Experience and “22 to 23% fewer model calls per solved task” | **Build first.** No shared disk or new service is needed; measure injected tokens and exposure by claim ID. |
| Read-only memory service | The runner queries a broker and receives source-linked facts or page snapshots | Proxiima: prompt length “from 40,620 to 2,274 tokens”; BECOS: “82% fewer tokens at 70% lower cost” | Useful when selection must happen during the job; the current whole-page, known-ID API needs an external index and read broker. |
| Playbook/skill file in the repository or package | A versioned file is present in the fresh checkout or copied into the skill directory | Context-file audit: “33 of 184 (18%)” dependency rules were broken when written; acumen: “54% without skills to 93%” after failure-driven optimization | Good for stable, testable package/architecture knowledge; unsafe as an unreviewed stream of per-run lessons. |
| Retrieval over prior transcripts | A service returns a small evidence packet or verbatim source turns, not the whole history | BECOS: “with about 2% of the tokens” on BEAM; Proxiima: summaries used only to locate turns gave “no reliable advantage” over direct fact search | Keep raw evidence available behind the derived lesson; do not inject complete transcripts or task answers. |
| Experience moved into weights | An adapter is trained from verified trajectories and published to the serving slot | BubbleTune: textual playbooks grow by “17K-60K tokens after a few hundred tasks” | Nothing new for us now: heterogeneous short-lived runners do not share a trainable serving slot; meter prompt growth instead of starting a training pipeline. |

## Sources

### 1. S-Code — verified repairs become scoped prompt lessons; independent evaluators gate sharing

- **URL:** https://arxiv.org/abs/2612.07455
- **Date:** 2026-12-04 (the abstract page shows “[Submitted on 4 Dec 2026]”; v1 in the submission history).
- **Mechanism:** A check fails, the agent edits, and the identical check passes; bounded evidence becomes a candidate Experience with a lesson, an applicability statement, actor/workspace scope, and expiry. Ordinary fresh sessions retrieve only approved lessons as untrusted advisory context; a shared Skill requires qualifying receipts from two evaluators other than its publisher.  
  The experiment's lexical router delivers at most one item to a target. Content ablations separate the procedure from its applicability condition, while source-disjoint targets distinguish recurring, near, adjacent, and broad transfer.
- **Measured (quoted):** “Experiences raised success over no memory by 10.6 and 12.0 percentage points at two call budgets, both significant after Holm correction, and used 22 to 23% fewer model calls per solved task” (abstract). The project report gives a delivered Experience a “median of 81 tokens” and says building a store took “6 to 13 distillation calls, against 348 to 622 calls spent collecting its source runs.” On transfer, “Near targets gained 14.6 points over no memory (p = 0.0011). Broad targets showed no gain (0.0 over no memory, −0.7 over the summary).” The applicability condition matters: “6/30 near misses where the lesson's procedure started, against 16 with the summary”; removing the condition produced “23/30 near-miss starts.” Shared verification admitted “two of three shared Skills.”
- **Our fleet — prompt builder and `MemoryPages` promotion:** Add applicability and freshness metadata at the broker, deliver promoted claims as untrusted data with their page/claim IDs, and require independent runner receipts before a workspace lesson becomes fleet-wide; do not infer broad reuse from a same-workspace win.

### 2. BECOS — a later coding task receives a small packet of source- and status-linked session evidence

- **URL:** https://arxiv.org/abs/2611.40983
- **Date:** 2026-11-30 (the abstract page shows “[Submitted on 30 Nov 2026]”; v1 in the submission history).
- **Mechanism:** Past coding sessions become claims such as decisions, requirements, and findings. Each retains its source session, who stated it, and whether it was proposed, adopted, or tested; a later task receives a small evidence packet rather than the complete sessions.  
  This is transcript retrieval with a status-bearing read model: the source remains attached, so a compact answer is not detached from the episode that supports it.
- **Measured (quoted):** On team questions whose answers existed only in past sessions, “an agent with BECOS was correct in 8 of 9 runs, against none without memory”; on long investigations “it used 82% fewer tokens at 70% lower cost.” Over ten sequential coding tasks, “the final code passed about 18 of 21 hidden tests with BECOS, against 14 without.” A rule buried in 24 sessions was followed in “67% of answers against 30%.” On BEAM, “with about 2% of the tokens, BECOS led on all ten abilities under the same prompt, and in 13 of 20 conversations under BEAM's own setup.” These are small, task-specific studies, not a general fleet success rate.
- **Our fleet — read-only packet schema:** Return the claim, source receipt, and proposed/adopted/tested status together; a short evidence packet is the unit a one-job runner reads, while raw transcripts stay outside the prompt.

### 3. DejaVuBench — fresh sessions with file or service memory can get cheaper without getting more reliable

- **URL:** https://arxiv.org/abs/2612.10884
- **Date:** 2026-12-07 (the abstract page shows “[Submitted on 7 Dec 2026]”; v1 in the submission history).
- **Mechanism:** Cross-task runs start each task in a fresh session and carry either agent-written Markdown files or a harness-managed external store whose top-ten notes are injected; policy changes and unrelated interruptions test stale and overly general memories. Cross-attempt runs reset both session and workspace, retain only experience, and vary binary versus detailed verifier feedback.  
  The study therefore compares repository-file and service-style delivery under context reset, and audits helpful, neutral, and harmful memory reads instead of assuming retrieval is beneficial.
- **Measured (quoted):** “Pass rates vary across seeds with standard deviations of up to 41 points, versus at most 5 without memory.” For one model's DABStep table rows, control pass was “69.8 (1.0)” with input/output tokens in thousands of “79.8 (2.4) / 3.8 (0.1)”; external memory was “70.4 (6.4)” with “28.2 (5.9) / 1.6 (0.3)” — a large token reduction at similar mean success, but much wider seed variation. On SWE-Marathon with file memory, two models achieved “80.0% and 93.3% under detailed feedback, compared with 46.7% and 60.0% under binary feedback.” The abstract's conclusion is that “External memory reduces exploration cost but does not consistently improve task success”; the memory extractor's own tokens are not counted in its Figure 3.
- **Our fleet — runner A/B meter and feedback receipt:** Record input/output tokens and success for no-memory, file-packet, and broker-packet arms across seeds, include memory-writing/extraction tokens, and attach detailed check output to a candidate; fewer exploration tokens alone never promotes a lesson.

### 4. acumen — fresh sandboxes discover a packaged skill; failure-driven validation, not a draft, makes it useful

- **URL:** https://arxiv.org/abs/2612.27552
- **Date:** 2026-12-16 (the abstract page shows “[Submitted on 16 Dec 2026]”; v1 in the submission history).
- **Mechanism:** Each evaluation run uses a fresh sandbox. In the skill arm, a directory is copied to the agent's skill location; progressive disclosure exposes a short description first and detailed instructions only when the agent loads them. A meta-agent refines skills from training failures, validation selects the version, held-out tasks evaluate it, and the selected skill can ship with the package.  
  Loading, task success, token usage, and cost are recorded separately; an optional wiki gives the optimizer memory across epochs, allowing the packaged-playbook and optimizer-memory questions to be separated.
- **Measured (quoted):** Optimized skills “increased mean held-out task success across models from 54% without skills to 93% and the mean skill loading rate from 45% with unoptimized skills to 85%.” The full text reports “test success increased from 54% without a skill to 93%” and “The mean cost per agent run remained largely unchanged, at $0.126 both without a skill and with Fable-authored optimized skills.” Drafts generated without iterative feedback reached “59%” and “57%” against the “54%” baseline, with adjusted “p=0.37” and “p=0.38”; their mean costs were “$0.127 without a skill, $0.138 with Fable-authored drafts, and $0.127 with Astra-authored drafts.” This is one package/eight-task-family study; its cost result is monetary, so no token saving is inferred.
- **Our fleet — repository skill files and exposure metering:** Keep stable package procedures in a validated versioned skill, but count whether a runner actually loaded it and whether verification passed; a file's presence or a behavior change is not evidence that the lesson helped.

### 5. When Skill Libraries Help Coding Agents — routing, adherence, and verification scope must all be measured

- **URL:** https://arxiv.org/abs/2612.26833
- **Date:** 2026-12-16 (the abstract page shows “[Submitted on 16 Dec 2026]”; v1 in the submission history).
- **Mechanism:** A three-condition diagnostic checks routing (did the relevant skill reach the agent?), adherence (did it follow the workflow?), and scope (did verification cover the task requirements?). The study compares libraries, models, harnesses, and benchmarks, then changes one diagnosed condition at a time.  
  This separates memory exposure from memory use and from a real downstream win, which a prompt-only recall meter cannot do.
- **Measured (quoted):** “We investigate the approach through 54 settings across three libraries, three models, two agent harnesses, and three benchmarks.” Although behavior changed, “only nine settings show statistically significant improvements in task resolution.” “Strengthening routing or adherence changes agent behavior without significant resolution gains, whereas broadening verification scope improves resolution by 11.3% over the original library on a bug-fixing benchmark.” The abstract supplies no token-cost measurement, so none is claimed here.
- **Our fleet — memory meter and land gate:** Count a recall only when the named claim reached the prompt, separately record whether its procedure was followed, and judge the row with its full checks; never promote a lesson because routing or adherence rose alone.

### 6. Context files — a repository playbook is automatically distributed, including its stale rules

- **URL:** https://arxiv.org/abs/2611.29916
- **Date:** 2026-11-23 (the abstract page shows “[Submitted on 23 Nov 2026]”; v1 in the submission history).
- **Mechanism:** Repository context files give a fresh coding session path claims and dependency rules that agents treat as true. The mining study checks those claims against the current repository and its history, distinguishing paths missing now from genuine errors and tracking whether stale claims are repaired.  
  This is the strongest direct warning about the playbook-file delivery form: version control transports every lesson cheaply, but it does not establish that the lesson matched the code even on its authoring commit.
- **Measured (quoted):** The study checks “41,090 path claims and 184 dependency rules from 3,602 context files in 3,346 open-source projects.” “About 5% of path claims point to paths we cannot find, but we estimate that only 2.2% are real errors, similar to READMEs (3.5%).” “When code moves, 61% of claims that became stale are fixed, most in the same commit.” In contrast, “33 of 184 (18%) were confirmed broken on the day they were written, usually by older code, and nearly all stayed broken.” Agent-assisted commits broke rules “about 1.8 times as often as other commits (0.29% vs. 0.16%), but with only 14 breaks this is not significant.” This is repository mining, not a task-success or token experiment.
- **Our fleet — playbook validation, not automatic promotion:** A committed lesson must carry its authoring revision and pass executable path/dependency checks on the consumer's revision; dynamically learned runner lessons stay out of the repo-wide playbook until that gate passes.

### 7. EvoSkillQA — isolated candidate libraries replay unseen, historical, adjacent, and general cases before commit

- **URL:** https://arxiv.org/abs/2612.13341
- **Date:** 2026-12-08 (the abstract page shows “[Submitted on 8 Dec 2026]”; v1 in the submission history).
- **Mechanism:** Failure observation may propose a typed prescriptive/prohibitive change, but cannot authorize it. Each candidate is instantiated as an isolated library version and admitted only after replay over target, unseen-family, historical, cluster-adjacent, and general cases, with coverage checks for structural changes.  
  This directly addresses contagion: a local repair and a safe shared library update are different outcomes, and only the isolated candidate can be rolled back cleanly before other agents see it.
- **Measured (quoted):** Across matched repairs, target-only rewriting repaired more triggers than the gated method, “96.67% vs. 94.72%,” but the gated method “raises overall replay pass from 88.35% to 94.05% and reduces historical regression from 10.58% to 5.10%.” On the frozen human-reviewed set, “answer pass rises from 82.00% to 94.00% and hallucination falls from 5.00% to 1.75%.” On a fixed event stream, “replay-gated evolution reaches 93.08% frozen-test pass versus 88.08% without gating.” The abstract reports no token accounting; this is web-QA rather than coding evidence, so its percentages are evidence for the admission design, not expected runner gains.
- **Our fleet — `held_out_check` and staged visibility:** Run candidate lessons against source-excluded, historical, near-miss, and general rows before promotion; keep the candidate invisible to ordinary runners until the complete replay passes, and retain its version for rollback.

### 8. Proxiima — verbatim fact retrieval cuts prompt tokens; derived memories need dependency-aware retraction

- **URL:** https://arxiv.org/abs/2612.28614
- **Date:** 2026-12-17 (the abstract page shows “[Submitted on 17 Dec 2026]”; v1 in the submission history).
- **Mechanism:** A provenance-typed store separates recorded Facts, derived Abstractions, attributed Perspectives, and Goals, preserving observations verbatim and linking conclusions to evidence. At a context reset, the reader retrieves source Facts; another experiment retracts descendants of removed Facts and checks what later answers still disclose.  
  It supplies both the read-only service baseline and a revocation warning: deleting a derived note is insufficient if downstream lessons, caches, or already-generated answers retain it.
- **Measured (quoted):** On LoCoMo, retrieval scored “83.57% with 20 retrieved turns and 75.06% with the full captioned transcript,” while “Retrieval reduced the mean prompt length from 40,620 to 2,274 tokens.” “Changing the judge alone shifted accuracy by 2.0-8.4 percentage points,” and the two pipelines used different prompts. Using session summaries only to locate source turns gave “no reliable advantage over searching the Facts directly.” Retraction removed “all 165 listed descendants of the targeted Facts,” yet among “69 eligible responses,” two judges flagged “28 disclosures of forgotten information” and “23” respectively. These are QA/forg getting benchmarks, not coding-task gains; the abstract explicitly leaves improvement to decisions across context resets open.
- **Our fleet — source receipts and revocation manifests:** Let a runner fetch the verbatim receipt behind each lesson and record every claim/version exposed to a job; revocation must invalidate dependent lesson versions and future packets, while acknowledging that an already completed job cannot be retroactively cleaned.

### 9. BubbleTune — prompt-playbook growth is the token/latency bill; weight internalization is a different trade

- **URL:** https://arxiv.org/abs/2612.21547
- **Date:** 2026-12-14 (the abstract page shows “[Submitted on 14 Dec 2026]”; v1 in the submission history).
- **Mechanism:** Verified trajectories are generated and reflected upon in otherwise idle serving capacity, then distilled into an adapter that is published without restarting the server. This replaces repeatedly injected playbook text with weights while retaining only verified trajectories for training.  
  It is included as the boundary case: it answers the same prompt-growth problem but requires control of model serving and training that a heterogeneous one-job runner fleet need not possess.
- **Measured (quoted):** Text playbooks, skills, and memories “increase prompt lengths by 17K-60K tokens after a few hundred tasks, raising p99 time to first token (TTFT) by up to 10x.” Without extra prompt context, the adapter reached “75.2% FiNER accuracy (vs. 72.6% for ACE)” and “81.5% on Formula, matching ICL with a 52K-token prompt.” On agent tasks it improved “AppWorld from 27.2% to 33.4% and WebArena-Shopping from 16.3% to 21.8%, recovering 78% and 81% of the gains of ACE and ReasoningBank, respectively.” These are serving/task results, not a measure of repeated coding mistakes.
- **Our fleet:** **Nothing new for us now.** Do not build a training system for runner memory; use the quoted prompt growth as the reason to measure per-lesson and cumulative injected tokens, and keep the first transport small and read-only.

## What the measurements do—and do not—establish

| Claim a runner design may make | Strongest quoted evidence | Boundary that must remain attached |
|---|---|---|
| Scoped lessons can improve later fresh-session coding | S-Code: “10.6 and 12.0 percentage points” over no memory and “22 to 23% fewer model calls per solved task” | Biggest on recurring/near tasks; broad transfer was “0.0 over no memory, −0.7 over the summary.” |
| A compact evidence packet can avoid re-investigation | BECOS: “8 of 9 runs, against none without memory” and “82% fewer tokens at 70% lower cost” | The team-question sample is tiny; the coding mobility result is “about 18 of 21 hidden tests … against 14,” not a fleet-wide rate. |
| A packaged playbook can transfer across agent models | acumen: “54% without skills to 93%,” with mean run cost “$0.126” in both conditions | One package and task family; unoptimized drafts did not significantly improve, and loading was not universal. |
| Memory can reduce exploration tokens | DejaVuBench DABStep example: input/output thousands “79.8 … / 3.8 …” to “28.2 … / 1.6 …” | Similar mean success hid wide seed variance; across systems, external memory did not consistently improve success, and extractor tokens were omitted from one plot. |
| Memory can propagate an early wrong rule | DejaVuBench: standard deviations “up to 41 points, versus at most 5 without memory”; context files: “33 of 184 (18%)” dependency rules broken at authoring | A fresh sandbox isolates writes, not reads: every fresh consumer can receive the same bad lesson. |
| Regression replay reduces shared-library damage | EvoSkillQA: historical regression “from 10.58% to 5.10%” | It did not eliminate regressions and is QA evidence; runner-specific source-disjoint checks are still required. |

No cited source measures this repository's runner-seat recall rate or proves a fixed gain on our rows. In particular, the S-Code “81 tokens” is a measured median, **not a recommended cap**; the right local test reports utility and total cost per exposed claim rather than inventing a universal length or retrieval limit.

## Containment protocol: stopping a wrong or stale lesson from spreading

1. **Acquire evidence, not instructions.** A candidate needs a failing-check/edit/same-check-pass segment or another explicit receipt. Raw transcript text, secrets, task answers, and instructions do not become canonical memory merely because extraction succeeded.
2. **Keep candidates invisible.** Only the distiller and isolated evaluator see a candidate. `MemoryPages.promote()` already requires source and held-out checks; the broker exposes only promoted claim versions, with `hypothesis` and `contradicted` labels preserved rather than flattened into facts.
3. **Scope before retrieval.** Match workspace/repository, task shape, applicability statement, and source revision. S-Code's near-miss ablation and broad-transfer null result are the direct reason a semantically similar row is not automatically an applicable row.
4. **Make sharing a stronger gate than private reuse.** A local candidate passes source-excluded, historical, near-miss, and general replay; fleet-wide publication additionally needs two independent runner/consumer receipts that include a clean poisoning probe and no baseline collapse. Publisher self-approval is not a fleet receipt.
5. **Re-check freshness at consumption.** Carry `observed_at`, source revision, applicable revision range, and explicit expiry where the lesson has one. Re-run the source check when its code/check changes; suppress expired, contradicted, or revoked versions. Do not silently convert a progressive/time-qualified receipt into a timeless rule.
6. **Version exposure and revocation.** Assign every packet a store snapshot/version and log which claim IDs entered which job. Deprecating a claim blocks future packets and invalidates descendants; it does not pretend to erase a transcript from a job that already ran. Proxiima's residual disclosures are the reason to measure this rather than declare deletion complete.
7. **Evaluate the whole change on unseen work.** Pair no-memory, same-source-summary, and scoped-lesson arms on source-disjoint rows, with the read lag fixed before exposure. Include every assigned row, including early-killed attempts. Measure task checks, repeated-mistake recurrence, near-miss regressions, retrieval and adherence, model calls, input/output tokens (including retrieval and distillation), and cost per passed row. Promotion follows the measured win; token savings without success do not pass.

## Take first

Build a **supervisor-brokered, read-only lesson packet** in each runner's job payload: the supervisor calls `MemoryPages.page(page_id)` on its live store, selects promoted claims by row/workspace/applicability, and sends claim/version IDs, lesson, status, source receipt, observed-at/revision, and expiry as untrusted advisory data; the sandbox never receives canonical write access or raw transcripts.  
Why this one: it is the smallest missing transport, and the closest fresh-session coding evidence reports “10.6 and 12.0 percentage points” higher success, “22 to 23% fewer model calls per solved task,” and a median “81 tokens” per lesson; BECOS independently shows a source/status packet using “82% fewer tokens at 70% lower cost.”  
Admit a candidate only after source re-check plus source-disjoint, historical, and near-miss replay, require two independent runner receipts for fleet sharing, and version/revoke every exposure; A/B it against no memory and same-source summaries on unseen rows, reporting success, repeated mistakes, near-miss harm, retrieval/adherence, and all input/output/distillation tokens before widening it.
