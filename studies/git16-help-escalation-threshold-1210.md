# When repeated HELP becomes needs_lead

Study date: 2026-12-10
Row: t_26121020472149da9f (SL-GOAL, seat git16 replacement, cycle 41, slug `git16-help-escalation-threshold-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git16-help-escalation-threshold-1210.md` answering one question end to end: when does a row's repeated HELP stop being worker/lead retry work and become needs_lead. Done-when: question with defined terms; prior-work-read list (fleet holdings first, with file:line); dated sources table (>=3 in-threshold dated sources, more landed); findings tied to those sources; ranked recipe (>=3 scored options, named winner, arithmetic shown) with a measurable check and a check line. No code files changed; no other study or doc edited (prior rounds own their slugs; two earlier HELP studies exist only as unlanded READY-PATCHes and are cited, not merged).
- BEST: reuse-after-audit, research only the gap. The fleet already holds: the DM ask-word gate (`superleader/dm_rules.py`), the wake answer priority with HELP at 3 (`superleader/wake.py:8-14`), the stall counter that forces re-plan at 3 stalled cycles (`superleader/stall.py:13-14`), retry-with-backoff exhaustion (`superleader/retry.py:33`), row-age measures (`superleader/fleet_aging.py:419-432`, `superleader/fleet_waiting.py:78-83`), and two unlanded studies on this exact topic (git16 lander FIX->HELP rounds; git50 HELP-blocked taxonomy + 4th-failure draft). Verified by grep on the study date: `needs_lead`, `help_count` and any repeated-help machinery exist nowhere in `superleader/`, `burst/`, `tools/`, `skills/` or `docs/`. The gap: no definition of a *repeat*, no reset-by-repair rule, no clock on the ladder, no kind split on the threshold, and no measurable check. Those five are researched below.
- DATA: measured 2026-12-10 in this checkout by direct reads and by the arXiv API (`export.arxiv.org/api/query`, accessed on the study date; ids verified by `id_list` fetch, not recalled). In-tree state read: wake has no repeat handling (`superleader/wake.py:132-133` sorts by `(priority, seq)` only); 0 files land needs_lead. Reference date for age classes is the study date above: tool/API = 60 days, method = 2 years, an exactly-at-threshold date is fresh (fleet study-dating spec, `tools/study_freshness_check.py:73-78`). Baseline before edits: full `python3 -m pytest -q` run by the row's checker (this row adds no code and no tests).
- PLAN: (1) read fleet holdings first (done above, evidence in Prior work read); (2) research the gap externally with dated sources only; (3) write this file; (4) checker runs the brief CHECK, the freshness tool and the full suite; (5) hold each DONE-WHEN line against the file and fix gaps before READY.
- DONE-10/10: file exists and is non-empty; `grep -c "202"` >= 3 (actual 28 on the final file; the dated sources are the 18 source rows, recorded in Check lines); every dated source in the Sources and Prior tool sources tables is inside its age class per `tools/study_freshness_check.py` (exit 0, no STALE); question, defined terms, findings, ranked recipe with arithmetic and a named winner, measurable check, first executable step all present; the commit's diff vs base lists this one file only; full suite green with the same counts as the pre-edit baseline.

## Question

A **HELP ask** is a DM whose first word is the ask word HELP (`superleader/dm_rules.py:12`), i.e. a message that needs a reply from someone with authority the sender lacks. A row is **HELP-blocked** while such an ask is open. The question: when does a *repeated* HELP stop being work the worker or the lead's own loop can do (retry, re-plan, swap the owner) and become **needs_lead** - a row state that surfaces in the lead's inbox at HELP priority 3 (`superleader/wake.py:8-14`) and is answered before any new take, without ever being a DM to a person?

Three terms decide the whole answer, and none of them exists in tree today (grep-verified):

- **Repeat**: the same row, the same unresolved blocker, with no *repair* since the previous ask.
- **Repair (reset event)**: a state change on the row that answers the ask - a new tested sha, a note carrying evidence, a landed artifact. Progress in the `stall.py` sense (`superleader/stall.py:57-59`: count resets on progress), not a new wake cycle and not a re-worded ask.
- **needs_lead**: a row state, not a DM to a person: the ask is routed to the *lead itself* through the inbox, and only becomes a person-facing ask if the lead's decision names a human-only topic.

One-sentence answer: **a row becomes needs_lead when its counted asks - HELP asks that are neither self-doable nor ambiguous-brief and were not repaired by their answer - reach 4 on the retry/re-plan ladder (1-2 retry with a changed variable, 3 forced re-plan, 4 needs_lead), or when a single unrepaired human-only ask ages past 24 h; kinds 1-2 never count.**

## Prior work read (fleet holdings first, before any external search)

1. git16's own earlier row t_261210143858dd8194 - `tests/test_lander_help_escalation.py:70-314` (read 2026-12-10): the embedded, never-landed study `studies/lander-help-escalation-1210.md` defines the FIX -> HELP boundary across lander rounds 1-5 and ranks mirror sync vs seat rework vs lander change (winner: lander change). Its boundary is *authority*: HELP only when the next action is outside the builder's authority or outside the repository, "never because a round count got high" (`:155-158`). That is the single-ask rule; it says nothing about the *second* or *fourth* ask. Gap left: the repeat rule.
2. git50's row t_26121019485120f616 - `tests/test_help_blocked_taxonomy_1210.py:14-234` (read 2026-12-10): the embedded, never-landed study `studies/git50-help-blocked-taxonomy-1210.md` gives a five-kind taxonomy (self-doable, ambiguous brief, capability gap, external dependency, repeated failure) and a drafted threshold: counted failures 1-2 retry, 3 re-plan, 4 needs_lead (`:104-129`, recipe `:171-190`). Three defaults are unproven drafts: the counter resets on "any progress event" (undefined), the count is kind-uniform, and there is no clock. Gap left: define repeat (repair), split the threshold by kind, bound the wait, and make it falsifiable.
3. DM gate - `superleader/dm_rules.py:12,138-169`: ask words HELP/ANSWER/FIX/MERGE/ALARM/STOP; the self-doable gate refuses an ask that hands back an everyday step (restart, rerun, run, install, open, check, push, merge, retry, delete) and names no human-only topic; human-only topics are payment, money, key value, account, public post, live bot. This is the fleet's classifier for *whether an ask should exist at all* - the input to the threshold, not the threshold.
4. Wake plan - `superleader/wake.py:8-14` (HELP priority 3, below STOP/ALARM/FIX, above MERGE), `:117-133` (`answer` sorts by `(priority, seq)`): no dedup, no per-row counter, no suppression of an unanswered ask, so one blocked row re-fires its ask every wake. Gap left: exactly the state this study's first builder step creates.
5. Stall counter - `superleader/stall.py:13-14,57-76`: `STALL_LIMIT = 2`; counts 0-2 retry, count > 2 forces re-plan; resets on progress. This is the fleet's only per-row failure ladder and its reset rule is already "progress", which this study reuses for the repair definition.
6. Retry budget - `superleader/retry.py:33` (`attempts=3`, exponential backoff, exhaustion propagates): the shape "bounded attempts, then a terminal action" already exists for a *call*, not for a *row*.
7. Row age - `superleader/fleet_aging.py:419-432` (`overdue(..., max_hours=24)`) and `superleader/fleet_waiting.py:78-83` (`waiting(..., min_minutes=30)`): the fleet already reasons in row-age terms and has a 24 h overdue default and a 30 min waiting default; the clock half of the threshold reuses them instead of inventing new numbers.
8. Operating model - `docs/OPERATING_MODEL.md:91-98` (answer order STOP, ALARM, FIX, HELP, MERGE) and `:110-119` (ask words, no acks; DONE/READY/LANDED belong on the row). Routing only; no escalation policy.
9. Exam cases - `evals/cases/README.md:42-55`: the 12 failure classes (Scope, Reuse, Bypass, Wrong evidence of done, Repeat, Wrong finish line, Idle, Self-block, Thin hand-off, Weak route, Invented rule, Done without evidence). The threshold rule must not skate on class 8 (self-block: escalate instead of doing the step), class 7 (idle: an unbounded wait loop), class 11 (invented rule) or class 4 (a "done" with no evidence).
10. Scenario 02 - `skills/superleader/evals/scenarios/02-row-loops-three-cycles.md:5-19`: 3 stalled cycles -> re-plan; repeating the same step a 4th time is the FAIL, and no evidence recorded for the decision is also a FAIL. This pins the ladder's 3rd rung and forbids a 4th same-step retry.
11. Sibling studies in `studies/` (30 files, read 2026-12-10): format precedent only - e.g. `studies/git40-burst-pickup-recovery-1210.md` (detection + ranked recipe + measurable TTR), `studies/kelly-uncertainty-1210.md`. None covers help escalation; none is edited here.

Gap researched externally: the *repeat* definition and its threshold - what a repeat should count (and reset on), where the count boundary sits against the two error rates, whether the threshold should be kind-uniform, whether a clock is needed, and what makes the rule falsifiable. Covered by sources 1-11 below.

## Sources

External sources, all fetched live from the arXiv API on the study date (2026-12-10) and cited by arXiv id and published date; every date is inside its age class: methods within 2 years, tools/APIs within 60 days.

| # | Source | Published | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | method, 2026-11-24: Learning When a Robot Should Ask For Help - adaptive intervention requests in human-robot teaming; requesting too frequently raises operator workload, delayed requests cause prolonged downtime and unrecoverable failures; help policy trained on past helpfulness and progress | arXiv:2611.31925 | method (2y) | Both error sides of a repeated-ask threshold: too many asks cost the reader, too few cost the row |
| 2 | method, 2026-11-23: Language models seek help despite guaranteed score losses - help-seeking rates 20.8% to 94.1% across models; fine-tuning cut decision regret 59-87% | arXiv:2611.29981 | method (2y) | Uncalibrated agents over-consult; a deterministic count rule is the calibrated fallback until a learned policy has fleet data |
| 3 | method, 2026-11-20: Learning When to Ask - advisor-aware post-training for SLM agents (ADAPT); ~1.0-2.1 advisor calls per task after training | arXiv:2611.27443 | method (2y) | The healthy per-row ask budget is tiny; four unrepaired asks is already pathological |
| 4 | method, 2026-12-07: Beyond Error Detection - uncertainty reveals repairability at tool-selection boundaries; escalation value decomposes into Repair minus Damage net mass | arXiv:2612.11599 | method (2y) | The definition of a repeat: an escalation with net negative value (no repair) is the thing being counted |
| 5 | method, 2026-12-04: Alert-Bench - dismiss-or-escalate SOC triage; when revision changes a decision it usually overturns a correct one; no configuration is best everywhere | arXiv:2612.08243 | method (2y) | The verdict must be a stable function of public row state, not a per-wake re-judgement |
| 6 | method, 2026-12-02: Superlog Photon - two-stage triage with selective escalation; versus escalating every unseen template to an investigator, calls drop 39.5x (6,011 to 152), filtering 98.3% of benign templates | arXiv:2612.04258 | method (2y) | Escalate-everything costs 39.5x the reader load - the reason a counted threshold beats a DM per HELP |
| 7 | method, 2026-12-08: MariBench - over-escalation is the dominant failure; 16 of 17 tool-using models label benign cases anomalous, median 87% of benign controls | arXiv:2612.12986 | method (2y) | The same failure mode a fleet has when workers escalate every stall; the gate must demand evidence, class 4/12 |
| 8 | method, 2026-12-05: FieldMedic - risk-tiered escalation in fleet repair: low/medium risk decided locally, high risk escalated to human engineers; 91% of unseen runs made no harmful decision | arXiv:2612.09227 | method (2y) | Tiered (kind-based) escalation routes each ask to the level that can actually resolve it |
| 9 | method, 2026-12-08: Choosing the Second Check - provenance-guided verification formalised as a cost-sensitive decision problem; break-even selector fidelity 79% | arXiv:2612.13974 | method (2y) | A threshold is a cost-sensitive boundary with a measured break-even, not a taste |
| 10 | method, 2026-11-26: Argus - bounded per-session retry budget; escalate to session termination only when the budget is exhausted | arXiv:2611.36530 | method (2y) | Retry budget -> terminal action is the shape of the count ladder itself |
| 11 | method, 2026-12-04: From Safety Signals to Enterprise Actions - a policy-decision layer that aggregates prior violations against configurable severity thresholds and maps them to graded actions (Allow, Safety Escalation, Block, Terminate); macro-F1 improved 0.4150 to 0.8920 | arXiv:2612.08332 | method (2y) | Accumulated prior events plus a configurable threshold beats single-event judgement |

## Prior tool sources (in-tree reads, accessed 2026-12-10)

Fleet's own material is a tool source for this study (accessed on the study date, 0 days old, tool 60d class):

| # | Source | Accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 12 | tool, 2026-12-10: DM ask-word gate and self-doable refusal (human-only topics list) | 2026-12-10 | `superleader/dm_rules.py:12,138-169` | tool (60d) | Classifier for whether an ask counts at all; kind 1 and kind 2 never count |
| 13 | tool, 2026-12-10: wake answer plan, HELP priority 3, `(priority, seq)` sort, no repeat handling | 2026-12-10 | `superleader/wake.py:8-14,117-133` | tool (60d) | Where a needs_lead item surfaces; proof no repeat state exists |
| 14 | tool, 2026-12-10: stall ladder, count resets on progress, count > 2 forces re-plan | 2026-12-10 | `superleader/stall.py:13-14,57-76` | tool (60d) | The existing 3-rung ladder and the progress-reset semantics the threshold extends |
| 15 | tool, 2026-12-10: retry-with-backoff exhaustion shape | 2026-12-10 | `superleader/retry.py:33` | tool (60d) | Bounded-then-terminal pattern source 10 also uses |
| 16 | tool, 2026-12-10: row-age measures, overdue default 24 h, waiting default 30 min | 2026-12-10 | `superleader/fleet_aging.py:419-432`, `superleader/fleet_waiting.py:78-83` | tool (60d) | The clock half of the threshold reuses existing fleet defaults |
| 17 | tool, 2026-12-10: prior HELP studies (unlanded READY-PATCHes), this row's exact topic | 2026-12-10 | `tests/test_lander_help_escalation.py:70-314`, `tests/test_help_blocked_taxonomy_1210.py:14-234` | tool (60d) | Prior work this study extends; defines the gap it researches |
| 18 | tool, 2026-12-10: operating model DM rules and answer order; exam 12 failure classes; scenario 02 | 2026-12-10 | `docs/OPERATING_MODEL.md:91-98,110-119`, `evals/cases/README.md:42-55`, `skills/superleader/evals/scenarios/02-row-loops-three-cycles.md:5-19` | tool (60d) | House rules the recipe must not violate (classes 7, 8, 11; scenario 02's 4th-repeat FAIL) |

## Findings

1. **A repeat is defined by repair, not by message count.** Source 4 decomposes escalation value into Repair minus Damage net mass: an escalation is worth its cost only when it changes the outcome. So the unit being counted is a HELP ask whose answer produced no repair, and the counter resets on repair. In-tree, `superleader/stall.py:57-59` already resets its count on progress, so the fleet's own semantics agree; a re-worded ask or a new wake cycle is not progress and must not reset. Consequence: a row that asks five times and gets a working answer each time is not repeating; a row that asks twice and gets two no-ops is.

2. **Both error sides of the threshold are measurable, and they set the boundary at 4, not 3.** If the lead's re-plan recovers a blocked row with probability p per attempt, the count ladder escalates a recoverable row with probability (1-p)^3 (three re-plans failed) and spends a geometric mean of (1-p)/p counted asks on rows that recover. p=0.5: 12.5% false escalation, mean 1.0 counted ask. p=0.25: 42%, mean 3.0. Escalating one rung earlier (at 3) doubles the false-escalation tail to (1-p)^2 (25% at p=0.5) to save one cycle of delay; escalating later shrinks the tail but every extra rung is a wasted ask on a human-only row (source 1: each wasted ask costs the reader; source 3: a healthy policy asks ~1-2 times per task). The 4th rung is where the ladder is still tight in both directions. This is the arithmetic behind git50's qualitative inbox-flood argument, and it is falsifiable: measure p on synthetic rows, then recompute the tail.

3. **The threshold must split by kind, because repair probability is kind-dependent.** Source 8 escalates by risk tier: low and medium risk are decided locally, only high risk goes to humans. Fleet mapping: self-doable asks (gate refuses them, `superleader/dm_rules.py:162-168`) and ambiguous-brief asks (the lead rewrites the brief per S03) have repair probability 1 *inside* the current loop - counting them escalates a rule violation as a row problem (class 8, and the false-escalation rate source 7 measures). Capability-gap and repeated-failure asks follow the count ladder. A human-only ask (payment, money, key value, account, public post, live bot per `superleader/dm_rules.py:125-126`) has repair probability 0 *by construction*: no count of asks moves a person. Waiting for the 4th ask spends three certain-wasted asks for zero information; the lead must decide once (needs_lead immediately) and the row's wait must then be bounded by the aging default (`superleader/fleet_aging.py:419-432`, 24 h) so the wait is never an idle loop (class 7, source 1's delayed-request cost caps the other side).

4. **A clock is needed as well as a count.** Four asks spread over four days with a repair between each pair never reach count 4, yet the row sat blocked for days. The aging half catches it: any row carrying an unrepaired counted ask older than 24 h is needs_lead regardless of count. The fleet already has both clock defaults to reuse - 24 h overdue (`superleader/fleet_aging.py:419-432`) and 30 min waiting (`superleader/fleet_waiting.py:78-83`) - so the recipe invents no new constant. Source 11 shows the same two-variable shape: prior events accumulated *and* a severity threshold, both configurable, both needed to separate an anomalous row from a benign one.

5. **The verdict must be a pure function of the row's public state.** Source 5: in dismiss-or-escalate triage, revision usually overturns a correct decision, and no single configuration is best everywhere - so re-evaluating the same row every wake degrades the verdict. The rule is therefore computed from (latest ask kind, counted unrepaired asks, age of the newest unrepaired ask) only - the same determinism `superleader/stall.py:69-76` already has - and it is asserted by re-running the same histories in shuffled order.

6. **The fleet has no state to count on, so the first built thing is the state.** `superleader/wake.py:117-133` sorts the inbox by `(priority, seq)` with no per-row counter, no dedup and no unanswered-ask tracking: one blocked row re-fires its ask every wake. There is no `needs_lead` status, no help counter and no repair flag anywhere in tree (grep-verified on the study date). The recipe therefore does not wire a new threshold into the wake plan first; it creates the smallest state and proves the rule on it.

7. **Escalation stays an inbox item at the existing priority.** A needs_lead row is routed as a HELP ask with text `needs_lead: <row id> - <kind>` in the wake answer plan at priority 3 (`superleader/wake.py:8-14`), below STOP/ALARM/FIX and above MERGE, per `docs/OPERATING_MODEL.md:91-98`. No notifier change is needed; the lead takes it before any new take (scenario 02's shape: a decision the worker cannot make is answered first, with the evidence written on the row).

## Proven math (flagged, any age - year-only dates, not counted as dated sources)

- **Geometric tail of the ladder** (proven math, flagged, 20th-c): for independent per-failure repair probability p, the count ladder escalates a recoverable row with tail (1-p)^3 and waits a geometric mean of (1-p)/p counted asks; the p=0.5 and p=0.25 rows in Finding 2 follow directly.
- **Renewal/reward framing** (proven math, flagged, 1950s): expected row cost = c_wait x E[unrepaired asks] + c_lead x P[escalate] + c_idle x P[unbounded wait]; a kind-split ladder dominates a kind-uniform one exactly when the human-only kind's repair probability is 0 (Finding 3).
- **Fixed-sample decision boundary** (proven math, flagged, 1940s): a threshold is a boundary trading a false-positive rate against a detection delay; the SPRT boundary logic is why "count only unrepaired asks" (conditioning the observations on repair) strictly improves both error rates versus counting raw messages.
- **Backoff exhaustion** (proven math, flagged, 2010s): a bounded budget followed by a terminal action is the shape `superleader/retry.py:33` already implements for a call; the count ladder is the same shape applied to a row.

## Ranked recipe

### Criteria (stated before scoring)

Each option is scored 1-5 per criterion (5 = best), weighted as shown. Weights reflect the fleet finish line: passing and gain on unseen weeks - here, "every blocked row gets the next action that can actually unblock it, and never an idle loop".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Verdict correctness | 0.30 | No escalation after a repair; self-doable and ambiguous-brief asks never count; the same public state always yields the same verdict |
| C2 Lead load | 0.20 | Escalations are rare and load-bearing; the inbox is not flooded (source 6: escalate-everything is 39.5x the reader load) |
| C3 Falsifiability | 0.20 | One synthetic-row harness pins the whole rule with numeric pass criteria |
| C4 Fleet reuse | 0.15 | Rides existing primitives - stall ladder, dm_rules gate, wake priority 3, aging/waiting defaults; stdlib only |
| C5 Human-only handling | 0.15 | A person-facing block escalates once and its wait is bounded; no unbounded idle loop |

### Options scored

| Option | C1 0.30 | C2 0.20 | C3 0.20 | C4 0.15 | C5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. Repair-reset count ladder with kind split and 24 h bound (winner) | 5 | 4 | 5 | 5 | 5 | **4.80** |
| B. Kind-uniform count ladder, escalate at 4 (git50's unproven draft) | 3 | 4 | 4 | 5 | 2 | 3.55 |
| C. Aging-only rule (needs_lead at 24 h, no count ladder) | 3 | 3 | 4 | 5 | 4 | 3.65 |
| D. Learned or uncertainty-gated policy (train when to escalate on fleet history) | 5 | 4 | 2 | 2 | 4 | 3.60 |
| E. Escalate every HELP immediately | 1 | 1 | 3 | 5 | 2 | 2.15 |

Arithmetic: A = 5x.30 + 4x.20 + 5x.20 + 5x.15 + 5x.15 = 1.50+0.80+1.00+0.75+0.75 = 4.80. B = 3x.30 + 4x.20 + 4x.20 + 5x.15 + 2x.15 = 0.90+0.80+0.80+0.75+0.30 = 3.55. C = 3x.30 + 3x.20 + 4x.20 + 5x.15 + 4x.15 = 0.90+0.60+0.80+0.75+0.60 = 3.65. D = 5x.30 + 4x.20 + 2x.20 + 2x.15 + 4x.15 = 1.50+0.80+0.40+0.30+0.60 = 3.60. E = 1x.30 + 1x.20 + 3x.20 + 5x.15 + 2x.15 = 0.30+0.20+0.60+0.75+0.30 = 2.15.

**Winner: Option A** - the repair-reset count ladder with a kind split and a 24 h bound. It wins C1 because a repeat is defined by repair (Finding 1) and self-doable/ambiguous asks never count (Finding 3); C2 because escalation needs four unrepaired asks (Finding 2, source 6); C3 because the rule is deterministic on public state (Finding 5); C4 because it only composes existing primitives (Finding 6); C5 because the human-only kind escalates once and its wait is bounded by the aging default (Finding 3, source 1).

How the runners-up are used (not built as alternatives):

- **B is the fallback** if the repair flag cannot be observed (no way to tell an answered-yet-useless ask from an unanswerable one): count every counted ask and escalate at 4. It loses C1 (it escalates a row whose 3rd failure would have recovered) and C5 (it lets a human-only block spend three certain-wasted asks first). B is exactly git50's draft, kept as the degraded mode.
- **C is merged into A** as the clock half (the 24 h bound on any unrepaired counted ask); alone it is blind to a row that fails four times in one hour, which needs the count half.
- **D is the v2 path, not now**: sources 1-3 show learned help policies cut regret and wasted asks, but the fleet has no labeled history of which asks actually repaired their row (no board export, log or JSONL is committed in tree), so D is not falsifiable today. A ships the deterministic rule and records the (ask, repair) pairs D would train on.
- **E is rejected**: it floods the inbox (source 6: 39.5x reader load; source 7: over-escalation is the dominant measured failure) and turns the lead into a worker (class 1 scope).

### Winner recipe (Option A), concrete defaults

Defaults are starting calibration points for the builder step's synthetic tests, not truths; each is asserted on synthetic rows first.

1. **Classify first.** On every open HELP ask, classify with `superleader/dm_rules.py` (`classify` then `gate`): self-doable -> kind 1, refuse, no count, never a person; a clarification traceable to a missing INTENT/DONE-WHEN/FILES/CHECK -> kind 2, lead rewrites the brief (S03), no count. Neither ever reaches needs_lead.
2. **Count unrepaired asks only.** Capability-gap (kind 3), external-dependency (kind 4) and repeated-failure (kind 5) asks increment the row's counter; the counter resets to 0 on any repair - a new tested sha, a note carrying evidence, or a landed artifact on that row (Finding 1). A re-worded ask is not a repair.
3. **Ladder.** Counted ask 1: retry (worker keeps the row, evidence on the row). 2: retry with a changed variable - new split, new owner or new method, never the same step (S02; `superleader/stall.py:69-76` already forces the change at count 3 for stalled cycles). 3: forced re-plan written on the row with its reason (scenario 02's 4th-repeat FAIL forbids a 4th same-step retry). 4: **needs_lead**.
4. **Kind 4 short-circuits.** A human-only ask (payment, money, key value, account, public post, live bot - `superleader/dm_rules.py:125-126`) goes needs_lead on the first such ask: no count of asks moves a person (Finding 3). The row then waits on the person, and the wait is bounded: an unrepaired kind-4 row older than `HELP_MAX_WAIT_H = 24` (the `superleader/fleet_aging.py:419-432` overdue default) is noted FIX/dropped by the lead, never left in an idle loop (class 7).
5. **Clock half.** Any row carrying an unrepaired counted ask older than 24 h is needs_lead regardless of its count (`HELP_MAX_WAIT_H`), so slow cycles are caught by the same constant. The 30 min waiting default (`superleader/fleet_waiting.py:78-83`) unchanged: it already reports READY rows waiting on a lead.
6. **Surface and hold.** needs_lead is a row state, not a DM to a person: it is written on the row and surfaced as a HELP ask with text `needs_lead: <row id> - <kind>` in the wake answer plan at priority 3 (`superleader/wake.py:8-14`), and the lead answers it before any new take. It becomes a person-facing ask only when the lead's decision names a human-only topic. One needs_lead item per row per wake - no duplicate ask fires (Finding 6).
7. **Never violates the house rules.** No self-doable ask ever reaches a person (class 8); no row waits unbounded (class 7); the verdict carries its evidence on the row (classes 4 and 12); the reset is progress, not a new cycle (class 11: no invented rule - every constant reuses an existing fleet default or the stated ladder).

### Measurable check (the check that proves the recipe)

The rule must be falsifiable on synthetic rows before any wake wiring exists. One harness, one file, all stdlib:

- **Input**: a table of synthetic row histories, each a list of events `(kind, repair_bool, hours_since_previous_ask)`, covering: self-doable asks (never count); ambiguous-brief asks (never count); a repair between counted asks (counter resets); 1, 2, 3 counted unrepaired asks (not yet needs_lead); 4 counted unrepaired asks (needs_lead); a single human-only ask (needs_lead immediately); 1 counted unrepaired ask aged > 24 h (needs_lead on the clock); 4 counted asks spread over 4 days with repairs between (not needs_lead).
- **Output asserted**: `needs_lead(row)` equals the rule table's verdict for every history (verdict match = 100%), and it is identical when the same histories are replayed in reverse order (determinism, Finding 5).
- **Rates**: false-escalation rate on the kind-1, kind-2 and repair-reset histories = 0; missed-escalation rate on the 4-count and human-only histories = 0; duplicate-ask count (same row producing two needs_lead items in one wake) = 0.
- **Threshold pin**: two negative cases, not one - 3 counted unrepaired asks must NOT escalate (the 4th rung is the boundary, scenario 02's FAIL), and 4 counted asks with an interleaved repair must NOT escalate (the reset is repair, not a cycle). A change of the constant from 4 to 3 must make the first negative case fail red, so the check fails if the threshold is silently weakened (class 3: it cannot be made to pass by an environment switch or a weaker assert).

## First executable builder step

Create `tests/test_help_escalation_1210.py` (red until the rule exists): the synthetic-row harness above with the exact history table and rates, plus one failing locator for the missing state (grep-verified today: no `needs_lead` status, no help counter, no repair flag in `superleader/`). Then build the smallest module that owns the state - `superleader/help_escalation.py` is the natural home because no existing module owns row triage (the stall counter counts cycles, the DM gate classifies single messages, the wake plan only sorts) - exposing `counted_ask(row)`, `needs_lead(row)` and the repair reset, composed from `superleader/dm_rules.py` (kinds), `superleader/stall.py` (ladder), and the aging/waiting defaults (clock), with no new constants invented (Finding 4). CHECK: `python3 -m pytest tests/test_help_escalation_1210.py -q`, then `python3 -m pytest -q`.

## Risks and open questions

- **The repair flag is the dependency.** The rule is only as good as the ability to see that an ask was answered and the answer changed the row. If no such event is recorded, the fallback is option B (count every counted ask), which is git50's draft - so the builder must prove the repair observation first, or degrade to B and say so on the row.
- **p=0.5 is a prior, not a measurement.** No board export, log or JSONL is committed in tree, so the measured per-failure repair rate does not exist yet. The builder step records (ask, repair) pairs per row on synthetic histories first; the census re-estimates p on live weeks and recomputes the (1-p)^3 tail. If measured p is near 0.9 the ladder could be tightened to 3; the check line pins the boundary either way so the change is visible, not silent.
- **needs_lead vs S06/H01 tension.** A needs_lead row waits for the lead by design; it must not hold a seat. The seat is released and the row re-enters the queue by score (C9) after the lead's answer, or is dropped by the lead. The row state must not be read as "keep the owner".
- **Kind can change mid-life.** A capability-gap row can become human-only when the fix turns out to need money or an account; the kind is re-read from the latest ask, and the counter keeps the kind each counted ask had, so kind-4's short-circuit still applies from the first such ask.
- **This rule touches no provider, door or model.** It adds no cap, quota or limit on any provider or model id (C10/C12 unaffected): it is a row-triage rule inside the fleet's own loop, and its only outputs are a row state and an inbox item at the existing priority.

## Row handoff note

- Prior work reused: `superleader/dm_rules.py`, `superleader/wake.py`, `superleader/stall.py`, `superleader/retry.py`, `superleader/fleet_aging.py`, `superleader/fleet_waiting.py`, `docs/OPERATING_MODEL.md`, `evals/cases/README.md`, scenario 02, and the two unlanded HELP studies in `tests/test_lander_help_escalation.py` and `tests/test_help_blocked_taxonomy_1210.py`. Gap researched: the repeat definition (repair-reset), the 4-vs-3 boundary arithmetic, the kind split, the 24 h clock, and the measurable check.
- Only file changed: `studies/git16-help-escalation-threshold-1210.md` (new).
- First executable builder step: `tests/test_help_escalation_1210.py` with the synthetic-row harness, then `superleader/help_escalation.py`; CHECK `python3 -m pytest tests/test_help_escalation_1210.py -q` then `python3 -m pytest -q`.

## Check lines

Recorded on the branch after the study commit; outputs quoted verbatim.

- Brief CHECK: `test -s studies/git16-help-escalation-threshold-1210.md && grep -c "202" studies/git16-help-escalation-threshold-1210.md` -> `28` on the final file (exit 0; 18 dated source rows - 11 external methods + 7 in-tree tool reads - plus the file's own dated prose and this section's dated lines; >= 3 required).
- Study freshness: `python3 tools/study_freshness_check.py studies/git16-help-escalation-threshold-1210.md` -> `studies/git16-help-escalation-threshold-1210.md: dated=26 oldest=2026-11-20 reference=2026-12-10` (exit 0; no STALE line; every dated source inside its age class).
- Full suite: `python3 -m pytest -q` -> `4203 passed, 4 skipped, 206 xfailed in 73.78s`, identical to the pre-edit baseline (`4203 passed, 4 skipped, 206 xfailed`), as required for a study row that changes no code.

## FILES

- studies/git16-help-escalation-threshold-1210.md (new)

## READY (row t_26121020472149da9f)

READY burst/t_26121020472149da9f 5efe6a2

(the study content is complete at 5efe6a2; the final commit on this branch adds only this READY note and the Check lines above)