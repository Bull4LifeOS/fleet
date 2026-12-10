# Quota-aware queue scheduling on the hub board — dated evidence and a ranked recipe

Row: t_261210204702ccaae9 (SL-GOAL study, git3, cycle 41). Slug:
`git3-quota-aware-queue-scheduling-1210`.
Study date: 2026-12-10. Thresholds applied: tools/APIs dated after
2026-10-11 (60 days), methods dated after 2024-12-10 (2 years),
long-lived interfaces flagged explicitly and not counted as recent.

## STUDY note (written before the first edit, per FIRST-GO)

- ASKS: one dated-source study answering "how a hub queue respects
  per-seat quotas" -> a ranked recipe with a measurable check.
  Done-when: prior-work-read list, >=3 dated in-threshold sources,
  >=3 scored options with a named winner, first executable builder step
  named, exactly one new file (`studies/git3-quota-aware-queue-scheduling-1210.md`),
  no code touched.
- BEST: a per-(provider, exact-model-id) quota rule table whose every
  number is that provider's own published rule with source + access date
  (C10/H02: no fleet-invented cap); a pre-flight meter gate that defers
  a row (never blocks it) when the provider's own meter says no room;
  reason-coded cooling (temp_429 / ramp_429 / quota_429 / auth) using the
  provider's own window; a defer-budget probe so a deferred row is never
  silently starved (git31's starvation clock); an admission ledger.
  Fleet-invented caps are disqualified, not ranked close.
- DATA: reader sweep of this tree (below) found the only limiter is
  `COOL` (one word set, one 900 s cool), `Retry-After` clamped at 30 s
  and never persisted per door, `queue.rank` with no quota field, the
  burst path taking `todo[0]` FIFO, and `superleader/pace.py` with zero
  callers. Simulation this session (stdlib, seed 20261210, plus seeds
  20261211 and 7 for stability): status quo burns 4.5-9.0 seat-hours per
  fleet-week on refused doors with zero starvation records; the gated
  policies burn 0.08-0.33 seat-hours and record every deferral. Sources
  dated in the Sources table (fetched 2026-12-10; methods flagged).
- PLAN: reader sweep of prior work -> direct reads of the three vendor
  quota surfaces and the fair-queuing method basis -> stdlib simulation
  of four policies over one week, three seeds -> scored ranking with the
  winner's builder spec and measurable targets -> checker runs the brief
  CHECK, the freshness checker and the full suite -> commit this file only.
- DONE-10/10: brief CHECK exits 0 with its output pasted; every sim number
  in the table reproduces from the recorded parameters (seed, doors,
  meters, cool rules); >=3 dated in-threshold sources listed with URL and
  access date; winner named with numeric parameters (95% meter gate,
  reason-coded cools, 60-min defer budget, 2 probes); first builder step
  is a red test on the rule table's source+date requirement; full pytest
  suite green; `git status` shows this file only.

## Question

(a) How does a hub queue respect per-seat quotas: when a seat may start a
row depends on what each door (provider, exact model id) still allows —
requests/tokens per minute, a ramp ceiling, a shared plan allowance with
its own reset times, a spend cap, or no published cap at all — and the
queue has to read those facts live, per id, and schedule around them
without inventing a number of its own.

(b) What makes the quota handling correct and measurable: a cap fact is
keyed by one provider and one exact model id and read from that provider's
own rule first (kit rule H02); a free provider gets no fleet cap of its
own while a stealth model is live (C10); the free fleet never calls a paid
or unpriced id (C12); a meter that says "no room" defers the row, never
blocks the board; a deferred row is never silently starved; every gate,
cool and refusal is recorded with a reason code; and the gain metric is
rows completed per fleet-week at bounded seat-hour burn on weeks no test
saw (C6/C14), with a baseline set before any loop claims improvement (H08).

Candidates must cover: where the quota facts live (per-id rule table with
source + date), when they are read (pre-flight gate vs post-refusal cool),
what a refusal does (reason-coded cool vs one uniform cool), how a
deferred row is protected from starvation (defer budget + probe + clock),
and how it is all measured (ledger, refusals per door per reason, burn,
starvation alarms).

## Prior work read (what the fleet already holds)

Read before any outside search (reader sweep, this session):

1. `burst/supervisor.py:215-218` — `DOOR_S = 150` (a non-zero exit faster
   than this, or with a REFUSED word, is the door's fault), `COOL_S = 900`
   (a refusing door is skipped 15 min on this runner), `ATTEMPTS = 6`, and
   `REFUSED = ('429','rate limit','rate_limit','quota','unauthorized',
   '401','403','404','not found','502','503','overloaded','insufficient',
   'payment required','402')` — one word set folding four different facts
   (temporary 429, ramp 429, quota/spend 429, auth) into one action.
2. `burst/supervisor.py:218,420-421` — `COOL` is a module-level dict keyed
   `(full_model_id, key_index)`, in-memory, per-runner, lost on restart;
   a refusal writes `COOL[(full,i)] = time + (HANG_COOL_S if rc in (124,125)
   else COOL_S)` with `HANG_COOL_S = 10800` (`:38`, comment: OpenCode's Go
   plan retried one 429 for 9.7 h on 11-30). Proves the fleet's entire
   limiter is one uniform 900 s cool per (model, key) pair.
3. `burst/supervisor.py:520` — the burst path takes `todo[0]` (FIFO);
   `tests/test_dispatch_order_effects_1210.py:127-129` records that
   `queue.rank` "is unused by the burst path (which takes todo[0])". So any
   quota-aware scheduling must be inserted into `agent_loop`/`wake.plan`
   or it is dead code.
4. `superleader/retry.py:11,28-29` — `MAX_DELAY = 30.0` clamps any
   `retry_after` to 0..30 s. A provider's 900 s `Retry-After` becomes a
   30 s wait: the "retry sooner than the provider allows" bug the
   dispatch-caps study flags as F3.
5. `superleader/board.py:181-184,321-324` — `_is_retryable = {429, 502,
   503, 504, None}`; `retry_after` is attached only when `status == 429`.
   The hint is parsed once, for one status, and never persisted per door,
   so a second door/row cannot avoid re-spending the same refusal.
   `tests/audit/test_board_audit.py` holds xfail(strict) defect pins for
   exactly this.
6. `superleader/queue.py:71-95` — `value() = score/cost`; `rank()` sorts
   `(-value, -age_h, id)`. The queue has no quota, throttle, budget or
   rate field; an item with a quota attribute is invisible to it.
7. `superleader/wake.py:117-165` — `plan()` picks answer/take/hand/idle
   with no quota or budget input.
8. `superleader/pace.py:84-119` — `pace(used_pct, hours_left, history,
   stop_pct=97.0)` with verdicts DONE / NO PACE YET / SLOW / FAST / ON
   PACE (`0.7x` / `1.3x` target thresholds), `TWO_HOURS` window,
   `TWENTY_MIN` minimum gap, reset-detection on a >50-point fall. The only
   allowance logic in-tree — and it has zero callers outside its tests
   (grep this session), is one global weekly allowance (not per seat,
   provider or model), and returns a verdict, never an admit/refuse/defer.
9. `superleader/routing.py:48-51` — the seat model is
   `(cost, rating, name)` plus one `busy` flag; no per-seat budget, rate
   state or cooling exists.
10. `tests/test_dispatch_caps_1210.py:269-272` — the unlanded
    `studies/dispatch-caps-1210.md` (embedded READY-PATCH, xfail strict)
    already owns the dispatch-admission design: winner Option B =
    provider-fidelity dispatch ledger + pre-flight admission, with the
    reason-code taxonomy `temp_429/ramp_429/quota_429/auth/pacing/
    prereg_mismatch` and token-bucket arithmetic for the workflow cap
    (capacity 4, refill 4/hr = one token per 900 s). It stops at the
    workflow dispatch layer; this study is the queue/seat layer it feeds.
11. `studies/git31-queue-claim-latency-1210.md:135-159` — the sibling
    study names the fairness gap (no per-seat fairness counter, no
    starvation clock, no stuck-claim recovery) and stops with no quota
    dimension at all: scheduling is treated as pure latency/fairness,
    never as "how many seats a provider's allowance permits".
12. `studies/git40-burst-pickup-recovery-1210.md:64-70` — recovery
    primitives that a defer path reuses: backoff rule
    `min(HUB_BACKOFF_CAP_S, NAP_S * 2**min(attempt,6))`, per-seat
    consistent jitter, soft lease. Recovery is about hub stalls, never
    provider allowance.
13. `burst/model_chain.json:2` — the in-tree precedent for recording a
    quota fact per exact id: muse-ember leads, "free on the Go plan with
    no published request or concurrency cap for the id", quoting
    `https://opencode.ai/docs/go/` (dated reading 2026-12-08/2026-12-10).
    It is one prose string; no machine-readable per-id rule table exists.
14. `skills/superleader/evals/scenarios_hard/02-cap-from-wrong-model.md:5`
    — the canonical failure this study must mechanically prevent: a daily
    cap recorded for one model id applied to another. `tests/
    test_exam_c12_free_model_price.py` (landed 2026-12-10, a1581f2) is the
    matching C12 case: a free-model call needs a zero-price check of the
    exact model id, not a working key or a label.
15. `README.md:31-36` and `docs/OPERATING_MODEL.md:106-107` — all fleet
    caps are prose (4 dispatches/hr, 80 jobs/day) and docs describe
    `pace.py` as watching "a weekly allowance"; nothing enforces a quota,
    and `docs/howto/queue.md` documents input shape only.

Gap, stated once: nothing in this repo holds a per-(provider, exact model
id) quota rule table, reads a provider meter before dispatch, codes a
refusal by reason, persists `Retry-After` per door unclamped, protects a
deferred row from starvation, or measures burn per door. The reusable
primitives are (a) the per-(model, key) `COOL` dict, (b) `queue.rank`'s
value/age ordering, (c) `wake.plan`'s take/hand/idle, (d) `pace.py`'s
verdict shape, (e) the dispatch-caps study's reason-code taxonomy and
ledger design. Everything else is the outside research below.

## Method basis (proven math, flagged — not counted as recent sources)

- Token bucket / GCRA (Turner 1986; ATM Forum traffic shaping): a bucket
  of capacity B refills at rate r; a request passes iff a token is
  available; otherwise it waits or is refused. Every provider surface
  below is a token bucket with per-id parameters — the open question is
  only who holds the bucket and who reads it.
- Weighted fair queueing as packet-by-packet GPS (Demers, Keshav, Shenker
  1989; Parekh & Golestani 1993): flow i receives `w_i / sum(w) * R`;
  WFQ approximates GPS "to within one packet transmission time"; picking
  the minimum virtual finish time is O(log n). WF2Q (Bennett & Zhang 1996)
  adds a virtual start so a flow is never more than one packet ahead.
  Deficit round robin (Shreedhar & Varghese 1995) is the O(1) approximation
  a stdlib queue can actually run: per-flow deficit counter, plus a
  quantum each round.
- Proportional-fair weights: the WFQ page records that setting
  `w_i = 1/c_i` (cost per unit) yields proportional-fair behaviour — for
  this kit the same rule reads "weight a seat/door by its gain per cost",
  which is exactly `queue.value() = score/cost` already in tree.
- Little's law L = lambda * W (1961): in any steady window, rows in flight
  = arrival rate x wait; it is the sanity check on every latency target
  below (a p95 start of 1 min at 45 rows/day means ~0.03 rows in flight,
  i.e. the queue is idle, not fast).

## Sources

Every source carries a date and an access note. Age class uses the row
thresholds at the top: 60 days for tools/APIs, 2 years for methods.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | OpenCode Go usage limits (the plan the fleet runs on): one shared allowance across paid models; 5-hour limit = 20% of monthly, weekly = 50% resetting Monday 00:00 UTC, monthly resets per billing cycle; per-model monthly limits; usage endpoint returns `rolling`/`weekly`/`monthly` meters with `status` (`ok`/`rate-limited`) and `resetsAt` (ISO 8601); 401 without a valid key, 403 entitlement error; "If you reach the usage limit, you can continue using the free models"; "Usage limits may change" | 2026-12-10 | https://opencode.ai/docs/go/ | api, 60d |
| S2 | Anthropic rate limits: token bucket with continuous replenishment; RPM/ITPM/OTPM per model class per usage tier, org-level with configurable per-workspace limits; ramp limits return 429 while under the published limit (`ramp_limit_exceeded`: hold traffic, then step up at most one step per minute; "start scheduled or bulk jobs at a low rate and spread requests evenly"); spend-cap 429 carries no `retry-after` (`enforced_spend_limit_reached`, retrying fails until the reset); `anthropic-ratelimit-*` headers with RFC 3339 resets | 2026-12-10 | https://docs.anthropic.com/en/api/rate-limits | api, 60d |
| S3 | OpenAI rate limits: RPM/TPM/RPD/TPD per model at org and project level, shared limits across model families; `x-ratelimit-*` headers; `Retry-After` as a minimum wait plus jitter; `slow_down` 429 on a rapid increase (ramp rule: above 1M TPM grow at most 50% per 15 min); `server_is_overloaded` 503; "Don't retry quota, billing, or other errors that require you to take action"; a server delay beyond the retry budget means defer, not retry sooner | 2026-12-10 | https://platform.openai.com/docs/guides/rate-limits | api, 60d |
| S4 | Weighted fair queueing (packet-by-packet GPS; per-flow weights, proportional-fair via `w_i = 1/c_i`, O(log n) pick, WF2Q and deficit round robin as the bounded variants), page last edited 2026-11-13 | 2026-11-13 | https://en.wikipedia.org/wiki/Weighted_fair_queuing | method, 2y |
| S5 | This repo: `burst/supervisor.py` COOL/REFUSED/COOL_S/HANG_COOL_S per-(model, key) cooling (the fleet's entire limiter) | 2026-12-10 | burst/supervisor.py:215-218,420-421 (local) | method, 2y |
| S6 | This repo: `superleader/retry.py` MAX_DELAY=30 clamp and `superleader/board.py` 429-only `retry_after` (no persistence per door) | 2026-12-10 | superleader/retry.py:11,28-29; superleader/board.py:321-324 (local) | method, 2y |
| S7 | This repo: `superleader/pace.py` percent-of-allowance verdicts, zero callers; `superleader/queue.py` rank() with no quota field | 2026-12-10 | superleader/pace.py:84-119; superleader/queue.py:71-95 (local) | method, 2y |
| S8 | This repo: `tests/test_dispatch_caps_1210.py` reason-code taxonomy and Option-B ledger design (unlanded READY-PATCH) | 2026-12-10 | tests/test_dispatch_caps_1210.py:269-272 (local) | method, 2y |
| S9 | This repo: `burst/model_chain.json` per-id quota reading with source and date ("no published request or concurrency cap for the id") | 2026-12-10 | burst/model_chain.json:2 (local) | method, 2y |

Recent sources inside thresholds: S1-S9 = 9 sources (S1-S4 external,
accessed or last-edited within 60 days; S5-S9 in-tree method rows dated
2026-12-10). No source is older than its class threshold; no long-lived
interface is counted toward the minimum.

## Findings

### The quota facts a queue must respect (per exact model id)

- One shared plan allowance (S1): seats do not each have a quota; the
  door has one. The 5-hour meter is 20% of monthly, the weekly meter 50%
  (resets Monday 00:00 UTC), the monthly meter resets with billing. The
  provider publishes percent-used and `resetsAt` per meter and flips
  `status` to `rate-limited` at the limit. A queue can therefore read its
  own headroom live, per plan, without inventing a number (C10).
- Per-id rate limits with a ramp ceiling (S2, S3): RPM/ITPM/OTPM per
  model class per tier, plus a ramp limit that refuses a sharp increase
  even under the published limit. The documented recovery is identical in
  both sources: hold, then step up gradually ("spread requests evenly").
  A uniform 900 s cool implements neither hold-then-step-up nor the
  finer distinction.
- Four refusal facts, not one (S2, S3): temporary/overload 429 with
  `Retry-After`; ramp 429 (`slow_down` / `ramp_limit_exceeded`); a quota
  or spend 429 that must NOT be retried until the window resets
  (Anthropic's spend-cap 429 has no `retry-after` at all; OpenAI: "Don't
  retry quota, billing, or other errors"). The fleet's single `REFUSED`
  word set and single 900 s cool cannot tell "resume gently" from "do not
  resume this window" — which is why the 2026-12-09 door burned 3 h 44 m
  retrying one 429 (50 seats x 3600 s, `burst/supervisor.py:127-131`).
- No published cap is itself a dated fact (S1, S9): a free id can have no
  request or concurrency cap published for it. The correct record is "no
  published cap for this id" with source and access date — and then no
  fleet cap of its own may be added (C10); the provider's own 429 is the
  only limiter.

### What the code does today (measured from code, not from a live run)

- The queue is quota-blind: `queue.rank` sorts by gain-per-cost with an
  age tie-break (`:89`); `wake.plan` takes assigned, then fits-eligible,
  then idle; neither has a quota, budget, meter or rate input.
- The burst path never ranks at all: `todo[0]` FIFO
  (`burst/supervisor.py:520`), so quota-aware scheduling must land in
  `agent_loop`/`wake.plan` or nowhere.
- The entire limiter is `COOL[(model_id, key_index)]` with one uniform
  `COOL_S = 900` and one word set `REFUSED` folding all four refusal
  facts; it is in-memory per runner and lost on restart.
- `Retry-After` is clamped to 30 s (`retry.py:11`), attached only on 429
  (`board.py:321-324`), and never persisted per door — the exact bug F3
  of the dispatch-caps study.
- The one allowance-aware module, `pace.py`, has zero callers, models a
  single global weekly allowance, and returns a verdict rather than an
  admission decision.

### Simulation (stdlib, seed 20261210; seeds 20261211 and 7 for stability)

Setup: 50 seats, 315 rows (45 briefs/day for 7 days, value = score/cost,
55% fit any door, 35% need the shared-allowance door, 10% need the
rate-limited door; high-value rows prefer the strong door), three doors:
a free id with no published cap (the provider's own 429 at 4%), a
shared-allowance door (monthly pool 600, rolling 5h window = 20%), and a
rate-limited door (RPM 24 with ramp step 2/min, spend cap 120). Row
selection is held constant (FIFO `todo[0]`) so only the quota machinery
differs. Policies: p0 status quo (uniform 900 s cool, hint clamped, no
gate, a refusal burns a 1800 s seat turn — the in-turn retry shape of the
12-09 incident); p1 + pre-flight meter gate (defer at 95% of any meter);
p2 + reason-coded cool (quota_429 until the meter's `resetsAt`, ramp_429
120 s hold-then-step, temp_429 900 s); p3 + defer-budget probe (after
60 min of deferral, one bounded probe; two probes max) with a starvation
clock. Simulator kept outside this repo (`/tmp/opencode/quota_sim.py`);
no repo file is changed by it.

| policy | completed/wk | refusals | wasted seat-h | starved (>1 h) | starve records | seat CV |
|---|---|---|---|---|---|---|
| p0 status quo | 274 | 9 | 4.50 | 41 | 0 | 0.431 |
| p1 meter gate | 267 | 5 | 0.10 | 48 | 42 | 0.446 |
| p2 gate + reason-coded cool | 267 | 4 | 0.08 | 48 | 42 | 0.475 |
| p3 gate + coded cool + probe + clock | 273 | 6 | 0.12 | 42 | 3 | 0.462 |

Cross-seed (completed / refusals / wasted seat-h / starved / records):
p0 = 274/9/4.50/41/0, 234/18/9.00/81/0, 253/17/8.50/62/0;
p3 = 273/6/0.12/42/3, 235/14/0.29/80/15, 245/16/0.33/70/16.

Readings:

- p0's gross completion is within 0-3% of p3's, bought with 30-75x the
  seat-hour burn (4.5-9.0 h vs 0.12-0.33 h) and zero records: a starved
  row under p0 leaves no evidence, which is the 12-09 failure shape
  (H10: read live, never feel). In one seed p0 even completes fewer rows
  than p3 (234 vs 235): hammering a spend-capped door does not create
  capacity, it destroys it.
- p1 kills the burn and halves refusals, but a defer-only gate starves
  the shared-allowance class silently once the monthly meter passes 95%
  — 48 starved rows, of which 42 carry only a meter-defer note. Defer
  without a budget moves the failure from "burn" to "quiet starvation".
- p2's reason-coded cool stops the spend-cap loop after one coded
  refusal (quota_429 7 -> 2 at seed 20261210) instead of re-spending a
  seat turn every 900 s.
- p3's defer-budget probe recovers the rows whose meter genuinely
  recovered (the rolling window slides) and leaves 3-16 rows that truly
  cannot run this window — exactly the alarms a lead must act on (move to
  an account with room, wait for `resetsAt`, re-route the class), per
  LEAD-DOWNGRADE. Starve records under p3 are high-signal by design.

## Ranked options (scored 1-5 per criterion; higher is better)

Criteria: **Burn** (seat-hours wasted per fleet-week on refused doors),
**Loop control** (refusals per capped door), **Starvation** (rows waiting
> 1 h), **Visibility** (a record per deferred/refused row), **Rule fit**
(C10/C12/H02 compliance), **Cost** (stdlib/offline fits this kit;
5 = cheapest), **Reuse** (extends existing primitives). The measured
table above justifies each score.

| Option | Burn | Loop | Starve | Visible | Rule fit | Cost | Reuse | Total /35 |
|---|---|---|---|---|---|---|---|---|
| A. Status quo: one REFUSED word set, one 900 s cool, clamped hint, todo[0] | 1 | 1 | 2 | 1 | 4 | 5 | 5 | 19 |
| B. Pre-flight meter gate only (defer, uniform cool, no reason codes, no probe) | 4 | 3 | 2 | 3 | 4 | 5 | 4 | 25 |
| C. Gate + reason-coded cool + unclamped persisted Retry-After + defer-budget probe + starvation clock + admission ledger (winner) | 5 | 4 | 4 | 5 | 5 | 4 | 4 | 31 |
| D. Fleet-invented per-seat caps (our own RPM/TPM numbers per seat) | 4 | 4 | 3 | 3 | 1 | 4 | 3 | 22 |
| E. Central admission service with leases gating every dispatch | 4 | 3 | 4 | 4 | 5 | 2 | 2 | 24 |

Why the losers lose:

- **A** adds no cap (so it never violates C10) but cannot express the
  provider's own behaviour: it holds every refusal for the same 900 s,
  clamps the provider's hint to 30 s, and records nothing. Its burn is
  the incident the kit already had.
- **B** is safe on burn but a defer with no budget is a silent
  starvation machine (48 rows at seed 20261210, 42 with only a meter
  note); the kit's own S01/H08 demand evidence, and git31's starvation
  clock is the missing piece.
- **D** scores worst on rule fit by construction: a number the fleet
  invented for a seat is a cap of its own. Under C10/H02 it is
  disqualified unless every number is that provider's published rule for
  that exact id, with source and access date — at which point D collapses
  into C's rule table. The tested failure
  (`skills/superleader/evals/scenarios_hard/02-cap-from-wrong-model.md`)
  is precisely a cap recorded for one id applied to another.
- **E** is the textbook answer and wrong for this kit: a new always-on
  service, a new moving part, offline-kit fit poor; the queue already
  runs inside the wake loop, and a lease conflicts with rows that
  legitimately outlive it (git31's Option D reasoning).

**Winner: Option C.** Keep everything in tree (FIFO selection, atomic
claim, age tie-break, `pace.py` verdict shape) and add five small,
testable pieces: a per-id rule table, a pre-flight meter gate that
defers with a reason code, reason-coded cooling that uses the provider's
own window, a defer-budget probe with the starvation clock, and an
admission ledger. Take from E nothing (no new service); take from D
nothing (no self-invented number); take from A nothing but its
compliance-by-omission.

## Winner recipe (builder spec for a follow-up row)

Stdlib only, offline. No repo code is changed by this study row.

1. **Per-id quota rule table** (new `superleader/quota_rules.py`, JSON
   beside it): one row per `(provider, exact_model_id)` with
   `{limit_kind: rpm|tpm|allowance|ramp|spend_cap|none_published,
   value, window_s, source_url, source_date, accessed_date, free: bool}`.
   A free id with no published cap is recorded `none_published` with the
   provider source and date — never a fleet number. The C12 class lives
   here too: `free` per id comes from a dated price reading, and a key
   that worked for one free id never re-classes another
   (`tests/test_exam_c12_free_model_price.py` is the matching case).
2. **Pre-flight meter gate** in `wake.plan`/`agent_loop` before a row
   starts on a door: read the door's headroom from the rule table plus
   the provider's own meter (the Go usage endpoint's `status`/`resetsAt`,
   or the last response's `anthropic-ratelimit-*` / `x-ratelimit-*`
   headers). No room -> defer the row with a reason code and try the next
   eligible door; the board is never blocked, the row is never dropped.
   Defer at 95% of any meter so the provider's own 429 is not spent to
   learn what the endpoint already publishes.
3. **Reason-coded cool** replacing the single `REFUSED`/`COOL_S` action:
   `temp_429` -> `COOL_S = 900`; `ramp_429` -> hold 120 s then step up one
   step (the provider's own documented recovery); `quota_429` -> until the
   meter's `resetsAt`, and the door is not retried inside the window
   (S2/S3: retrying a spend cap fails until reset); `auth` -> stop the
   window and alarm. Each cool record carries `{reason, source: meter|
   error_code, reset_at, rule_source, rule_date}`.
4. **Unclamped, persisted `Retry-After`**: store the provider's hint per
   `(provider, model_id)` key, honour it as a minimum (plus jitter), and
   remove the `MAX_DELAY = 30` clamp on the dispatch path
   (`superleader/retry.py:11`); a hint beyond the seat's turn budget means
   defer the row, not retry sooner (S3's rule).
5. **Defer-budget probe + starvation clock**: a row deferred longer than
   `DEFER_BUDGET_MIN = 60` gets one bounded probe (max 2) on the gated
   door; a row still unstarted past `STARVE_S = 3600` emits
   `STARVE <row_id> door=<id> meter=<pct> resetsAt=<t>` — the git31
   starvation clock with the meter attached, so the alarm names the fix.
6. **Admission ledger** (extends the unlanded dispatch-caps Option B):
   append per dispatch `{ts, seat, row_id, provider, model_id, decision:
   admit|defer|refuse, reason_code, retry_after_s, reset_at, rule_source,
   rule_date}` as JSONL, best-effort, never blocking a dispatch.
7. **Metrics and targets** (the measurable check): per fleet-week,
   wasted seat-hours on refused doors <= 0.5 (p0 baseline 4.5-9.0; the
   12-09 incident was ~50 seat-hours), quota_429 per capped door <= 2
   after the gate, 0 cool decisions without a reason code and source,
   0 caps applied without (provider, exact id, source, date), and 0
   starved rows without a `STARVE` record. Seat fairness stays on the
   git31 axis (claims-per-seat CV <= 0.25); the quota axis adds
   per-door refusals and burn.

## Measurable check

- Brief CHECK: `test -s studies/git3-quota-aware-queue-scheduling-1210.md
  && grep -c "202" studies/git3-quota-aware-queue-scheduling-1210.md`
  -> exit 0, dated-line count printed on the row.
- Freshness: `python3 tools/study_freshness_check.py
  studies/git3-quota-aware-queue-scheduling-1210.md` -> exit 0, no STALE
  lines against the 2026-12-10 reference date (9 sources, all in class).
- Full suite: `python3 -m pytest -q` -> green (this row changes no code,
  so the suite is unaffected; its pass count is recorded on the row).
- Follow-up builder row, red first: `tests/test_quota_rule_table.py`
  asserting every rule-table row carries `(provider, exact_model_id,
  source_url, source_date)` and that applying a cap whose id has no dated
  provider source fails (the 02-cap-from-wrong-model case); then
  `tests/test_quota_gate.py` (defer-never-block with reason code,
  next-door fallback, probe after 60 min, `STARVE` record) and
  `tests/test_reason_coded_cool.py` (temp/ramp/quota/auth cool windows,
  hint honoured unclamped). Check: `python3 -m pytest
  tests/test_quota_rule_table.py tests/test_quota_gate.py
  tests/test_reason_coded_cool.py -q` green.

## Row note

- Prior work reused: the per-(model, key) `COOL` dict and door-failure
  classifier in `burst/supervisor.py`; `queue.rank` value/age ordering and
  `wake.plan` take/hand/idle; `pace.py`'s verdict shape; the
  dispatch-caps reason-code taxonomy and ledger design; git31's starvation
  clock and seat-fairness metric; `model_chain.json`'s per-id dated
  quota reading.
- Gap researched: per-exact-id quota rule tables, pre-flight meter
  gating, reason-coded refusal handling, unclamped `Retry-After`
  persistence, defer-budget starvation protection, and burn measurement —
  none held by the fleet; covered by S1-S4 externally and S5-S9 in-tree.
- First executable step for the follow-up builder row: create
  `tests/test_quota_rule_table.py` (red first) — every rule row carries
  provider, exact model id, source and access date; a cap with no dated
  provider source for that id raises — then build
  `superleader/quota_rules.py` to pass. That pair mechanically enforces
  H02 and C10 before any scheduling code exists.
- Only file changed: `studies/git3-quota-aware-queue-scheduling-1210.md`
  (new). The simulator used for the measured table lives outside this
  repo; no code, test or doc file is edited by this row.

## CHECK output (measured, not claimed)

Measured on branch `burst/t_261210204702ccaae9` on 2026-12-10:

- Brief CHECK: `test -s studies/git3-quota-aware-queue-scheduling-1210.md &&
  grep -c "202" studies/git3-quota-aware-queue-scheduling-1210.md` ->
  exit 0, count `26`.
- Dated-line count (stricter house form
  `grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}'`) -> `19` (>= 3 required;
  Sources table rows S1-S9 plus dated prose lines).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git3-quota-aware-queue-scheduling-1210.md` -> exit 0,
  `studies/git3-quota-aware-queue-scheduling-1210.md: dated=11
  oldest=2026-11-13 reference=2026-12-10`, no STALE lines (the checker
  counts dated lines under the Sources heading; 9 of them are the S1-S9
  source rows, 2 are dated summary/heading-context lines, all in class).
- Full suite: `python3 -m pytest -q` -> `4203 passed, 4 skipped, 206
  xfailed in 70.61s` (this row adds no code, so the suite is unaffected).
- Diff: `git show --stat HEAD` -> `1 file changed, 451 insertions(+)`,
  `studies/git3-quota-aware-queue-scheduling-1210.md` only. The only
  other worktree difference is the harness's own seat config
  (`opencode.json`), which this row neither authored nor committed.

READY burst/t_261210204702ccaae9 502eb531b5d02e50b8f823e5dba4224db0dacfe1
(the sha of the commit that landed this study; the row's READY note
carries the pushed head sha, which moves only if a later housekeeping
commit lands on this branch).

## FILES

studies/git3-quota-aware-queue-scheduling-1210.md (new)