# SL-GOAL study: git2 burst-wave claim spread - cluster structure and early/late predictors for the 04:13Z wave (cycle372 fillA)

Slug: `git2-burst-wave-claim-spread-1214` · Seat: git2 · Row: t_261214065620e3ecc9 · Cycle: 372 fillA

Study date: 2026-12-14.

FILES: studies/git2-burst-wave-claim-spread-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "across seats, how were the claim timestamps of the
  2026-12-14T04:13Z burst wave spread - what cluster structure do they have, and what predicts a
  seat claiming early versus late in the wave?" Deliverable is one new file
  `studies/git2-burst-wave-claim-spread-1214.md`; no code, no other study touched. This seat's
  allocation only: git20 owns claim-wave duration/shape, git12 owns claim order vs seat number/
  score as a ranking, git4 owns claim-to-LANDED latency - none is duplicated here (gap-only).
- BEST: reuse-after-audit. Wave decomposition by mechanism clocks is owned by
  `studies/burst-claim-waves-1210.md` (2026-12-10); the seat-first landing reconstruction and
  its sensitivity cohort by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); the
  claim-clock gap (`claimed_at` not in clone) by `studies/git13-claim-latency-scoreband-1214.md`
  (2026-12-14). Gap owned here: no study decomposes the 04:13Z claim wave *across seats* into
  runner clusters, bounds the spread from the startup mechanism, or ranks early/late claim
  predictors against the landing-pass proxy.
- DATA: measured 2026-12-14 in this checkout. Claim-window endpoints are brief-supplied
  (tier B, quoted in Method); no board database exists in this clone and hub per-row claim
  notes are HTTP-only, so per-seat `claimed_at` seconds are not re-measurable here and are
  never reconstructed as if they were. Landing-proxy times are git committer times converted
  to UTC (tier C, `git log --all` `%cI`), recomputed this run with stdlib `datetime`.
  Mechanism constants are read live from `burst/supervisor.py` on 2026-12-14.
- PLAN: (1) state the brief-quoted claim window and its mechanism bound per runner;
  (2) place it beside the one comparable claim leg in-tree (2026-12-10, different leg from the
  2026-12-12 landing-drain wave, kept separate); (3) recompute the seat-first landing burst
  (n=50 seats) and band its offsets by runner-proxy seat band and intra-runner position as a
  *labelled proxy only*; (4) rank early/late predictors with deciding numbers; (5) limits and
  unscanned scope; (6) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results tables with n + medians/rates; ranked
  recipe with named winner + deciding numbers; limits/unscanned scope stated; committed diff
  is only this file (pre-existing harness `opencode.json` edit restored, never committed);
  full suite green.

## Question

At 2026-12-14T04:13Z a burst wave claimed rows across the git seats (50 claimed rows,
brief-quoted tier B via `studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14; window
2026-12-14T04:13:56Z-04:14:52Z per the cycle372 fillA allocation for git20 in this row's
brief). How were those claim timestamps spread across seats - one cluster, several runner
clusters, or a uniform smear - and which facts available at claim time predict whether a seat
claimed early or late inside the wave? From that: when a leader watches a fresh wave land on
the board, what shape should the claim notes make, and what would a seat outside that shape
mean?

## Method

Evidence tiers, kept separate throughout (the tier discipline of
`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14, and `studies/git4-claim-to-landed-wave-1214.md:32-46`,
2026-12-14):

- **Claim window (tier B):** 2026-12-14T04:13:56Z to 04:14:52Z, endpoints quoted from the
  cycle372 fillA brief (git20 allocation line). Span 56 s is derived arithmetic on those
  endpoints. The n=50 claimed-row count is the brief-quoted wave size carried by the git4
  study (2026-12-14). Neither endpoint nor count is re-derivable from this clone: no hub
  export, no per-row `claimed_at` log exists in-tree
  (`studies/git13-claim-latency-scoreband-1214.md:38,106`, 2026-12-14).
- **Mechanism (tier M, read live 2026-12-14):** `burst/supervisor.py:41` `PER_RUNNER = 10`
  ("runner r holds git(10(r-1)+1) .."); `:56-58` `agent_numbers()` returns exactly that
  numbering; `:676` seats are started in a loop with `time.sleep(5)` between thread starts.
  Derived bound (D): one runner's first-to-last seat start spans 9 x 5 s = 45 s, and one
  runner can field at most 10 seats, so 50 seats need at least 5 runners (D, 50/10).
- **Landing proxy (tier C, recomputed this run):** `git log --all` committer times (`%cI`)
  converted to UTC. Seat-first cohort: first commit per seat (`burst agent gitN` in the
  subject) inside the 2026-12-14T04:41:41Z-05:13:37Z burst window - the same reconstruction
  as `studies/git4-claim-to-landed-wave-1214.md:50-59` (2026-12-14), recomputed here from the
  live log (58 burst commits, 50 seats). This measures *landing-commit* spread, never claim
  spread; it is used only to test whether seat bands/positions predict early/late *landing*,
  as a downstream check on claim-order predictors. Pass 1 = commits before
  2026-12-14T04:45Z, pass 2 = from 2026-12-14T04:56:47Z (git4 bands, 2026-12-14).
- **Bands:** runner-proxy seat band = seat numbers in blocks of 10 (git1-10, git11-20, ...,
  git41-50), which is the runner numbering of `agent_numbers()` **if** runners are fielded
  consecutively - an assumption priced in Limits; intra-runner position = seat number mod 10
  (1..10), the seat's place in its runner's 5 s start stagger.

Claim-leg comparators (kept on their own leg): the 48-row flip 2026-12-10T21:37:54Z-21:38:46Z
(span 52 s, `studies/burst-claim-waves-1210.md:121`, 2026-12-10). The 2026-12-12 wave
(2026-12-12T04:12:13Z-04:13:10Z, 57 s brief-stated, 16 enumerated) is a *LANDED*-drain wave,
not a claim wave (`studies/git16-wave31-landing-1212.md:61-65,114-143`, 2026-12-12) and is
reported below only as a separate-leg comparator - never pooled with claim spans.

## Results

### Claim-leg spans (tier B endpoints, derived spans)

| Wave (UTC) | Leg | n (tier B) | Span (s) | Span-rate rows/s (D) | Mean interval if evenly spaced (D, not observed) |
|---|---|---:|---:|---:|---:|
| 2026-12-10T21:37:54Z-21:38:46Z | claimed | 48 | 52 | 0.92 | 1.11 s (52/47) |
| 2026-12-14T04:13:56Z-04:14:52Z | claimed | 50 | 56 | 0.89 | 1.14 s (56/49) |

Derived readings:

- The two claim legs span 52 s and 56 s (median 54 s, range 52-56 s) at n=48 and n=50. The
  window width does not grow with the seat count in this pair; it sits inside one minute in
  both cases, the same order as the 45 s per-runner stagger bound plus a small start skew
  (56 - 45 = 11 s residual for the 2026-12-14 leg, D).
- A single runner cannot produce the 2026-12-14 wave: `PER_RUNNER=10` caps one runner at 10
  seats (tier M), and even serial 5 s starts for 50 seats would need 49 x 5 s = 245 s (D),
  4.4x the observed 56 s span. The wave is therefore multi-runner by arithmetic: at least
  5 runners (D, cap) whose seat starts overlapped inside the minute. Whether the overlap came
  from near-simultaneous runner starts (restart wave) or idle seats sharing one 60 s pole tick
  (`NAP_S=60`, `burst/supervisor.py:33`; the two mechanisms of
  `studies/burst-claim-waves-1210.md:173-182`, 2026-12-10) cannot be separated from aggregate
  endpoints alone - that separation needs per-seat claim seconds (unscanned, see Limits).
- Cluster prediction from the mechanism (tier M+D): claims should form up to 5 runner clusters,
  each cluster's first-to-last claim span the 45 s stagger (plus list/claim latency per seat),
  clusters overlapping or staggered by their runner start instants. Early/late *within* a
  cluster is predicted by intra-runner position (0, 5, ..., 45 s); early/late *across* clusters
  is predicted by the runner's start instant. Global seat number predicts neither, because
  runners run in parallel (`agent_numbers`, `burst/supervisor.py:56-58`).

### Landing proxy: seat-first offsets by band (tier C recomputed, n=50 seats)

Offset below is minutes from burst start 2026-12-14T04:41:41Z. Overall seat-first offset from
the claim-window open (2026-12-14T04:13:56Z): n=50, min 27.8, median 36.9, max 59.4 min -
the git4 minute-anchor figures (median 37.8, min 28.7, max 60.3;
`studies/git4-claim-to-landed-wave-1214.md:84`, 2026-12-14) minus the 56 s anchor difference
(0.9 min, D), consistent.

| Runner-proxy seat band | n | Median offset (min) | Range (min) | Pass 1 (before 04:45Z) |
|---|---:|---:|---:|---:|
| git1-10 | 10 | 21.0 | 0.0-31.6 | 3/10 |
| git11-20 | 10 | 1.0 | 0.1-2.9 | 10/10 |
| git21-30 | 10 | 23.2 | 2.3-31.2 | 1/10 |
| git31-40 | 10 | 16.1 | 0.6-19.4 | 4/10 |
| git41-50 | 10 | 2.9 | 1.3-23.3 | 7/10 |

| Intra-runner position (mod 10) | n | Median offset (min) | Range (min) | Pass 1 |
|---|---:|---:|---:|---:|
| 1 | 5 | 15.5 | 2.5-23.5 | 2/5 |
| 2 | 5 | 19.4 | 1.1-22.4 | 2/5 |
| 3 | 5 | 22.2 | 0.4-24.6 | 1/5 |
| 4 | 5 | 2.8 | 0.1-23.1 | 3/5 |
| 5 | 5 | 2.7 | 0.0-23.6 | 4/5 |
| 6 | 5 | 3.1 | 2.0-31.1 | 3/5 |
| 7 | 5 | 3.1 | 2.3-16.9 | 3/5 |
| 8 | 5 | 2.1 | 0.2-31.5 | 3/5 |
| 9 | 5 | 15.3 | 0.6-21.5 | 2/5 |
| 10 | 5 | 18.8 | 0.9-31.6 | 2/5 |

Reading the proxy (downstream check only, never a claim clock):

- Seat band is non-monotonic in seat number: pass-1 rates run 0.3, 1.0, 0.1, 0.4, 0.7 across
  bands git1-10..git41-50. The extreme bands (git11-20 all pass 1; git21-30 1/10 pass 1) are
  n=10 cells whose ranges still overlap both passes (git21-30 range 2.3-31.2 min crosses the
  pass boundary), so band predicts a *tendency of the landing pass*, not an order. A monotonic
  "higher seat number claims later" rule is refuted by git41-50 (7/10 pass 1) landing ahead of
  git21-30 (1/10).
- Every intra-runner position appears in both passes (pass-1 counts 1/5 to 4/5 at every
  position; every range crosses the 04:45Z pass boundary). Position therefore cannot predict
  landing pass at all. This is expected on scale: the whole claim-order signal is at most
  45-56 s (0.75-0.93 min, D), which is 2.9% of the 31.6 min seat-first landing range (D) -
  later work, the lander tick and pass structure (git4, 2026-12-14) wash it out completely.
- The separate-leg comparator agrees on scale discipline: on 2026-12-12 the *landing* drain
  itself ran 04:12:13Z-04:13:10Z (57 s brief-stated, 49 s allocated span, gaps 2-9 s,
  `studies/git16-wave31-landing-1212.md:61-65,135-139`, 2026-12-12) - a one-minute shape on
  the landing leg, produced by the drain, not by claims. Similar widths on different legs
  are coincidence of cadence, not evidence about claim order.

### Early/late predictor test (claim leg, ranked by deciding numbers)

| Predictor | Claim-leg prediction | Deciding numbers |
|---|---|---|
| Runner start instant + intra-runner position (mod 10) | Claim time = runner start + (position-1) x 5 s, cluster span <=45 s (D) | Mechanism tier M (`burst/supervisor.py:41,56-58,676`, read 2026-12-14); observed claim span 56 s = 45 s stagger + 11 s residual skew (D); single-runner alternative needs >=245 s (D), refuted |
| Global seat number (git1 before git50) | Monotonic claim/landing order | Refuted on the proxy: pass-1 rates by band 0.3/1.0/0.1/0.4/0.7 are non-monotonic (n=50, tier C recomputed); parallel runners remove the mechanism (`:56-58`) |
| Intra-runner position predicting *landing* early/late | Position 1 lands before position 10 | Refuted: every position splits across both passes (tier C table, n=5 per position); claim signal <=0.93 min vs 31.6 min landing range (D) |
| Seat score / row age / fill round predicting claim timing | High-score or old rows claimed first | No claim-leg test possible in-clone (`claimed_at` NIC, git13 2026-12-14); on the landing leg the same fields are pass-mediated with precision 0.66-0.67 at best (`studies/git4-claim-to-landed-wave-1214.md:124-128,139-142`, 2026-12-14). They select *which row* a seat takes (`superleader/queue.py` value order, `studies/git2-burst-claim-fairness-refresh-1210b.md:52-53`, 2026-12-10), not *when the seat starts* |

## Findings

F1. **The claim wave is a sub-minute, multi-runner cluster event.** Span 56 s (derived from
tier-B endpoints 2026-12-14T04:13:56Z-04:14:52Z) for a brief-quoted 50 rows; one runner is
capped at 10 seats and a serial 50-seat start would take >=245 s (D), so at least 5 runners
claimed in parallel inside the minute. The comparable in-tree claim leg (2026-12-10, 48 rows,
52 s) has the same sub-minute width - width is set by stagger/pole cadence, not by row count.

F2. **Cluster membership is the unit, not global seat order.** The mechanism
(`burst/supervisor.py:41,56-58,676`, 2026-12-14) predicts up to 5 clusters of <=10 seats each,
each spanning <=45 s of stagger (D), offset by runner start instants; the 11 s residual beyond
45 s in the observed span (D) bounds the start-skew-plus-pole mix. Inside a cluster, position
orders claims at 5 s steps; across clusters, global seat number carries no timing meaning.

F3. **No claim-time field predicts early/late landing, and the claim signal itself is too
small to.** On the labelled landing proxy (n=50 seats, tier C recomputed 2026-12-14), seat
bands are non-monotonic (pass-1 rates 0.3/1.0/0.1/0.4/0.7) and every intra-runner position
splits across both landing passes. The maximum claim-order effect (45-56 s, D) is 2.9% of the
31.6 min landing range (D). Early/late *landing* is decided by the landing pass, exactly as
git4 found for age/fill/score (2026-12-14).

F4. **Aggregates alone cannot separate a restart wave from a shared-pole wave.** Both
mechanisms produce a <=60 s claim width (`studies/burst-claim-waves-1210.md:173-182`,
2026-12-10): restart = runner starts staggered 5 s apart after quiet; pole = idle seats all
asking on the same `NAP_S=60` tick (`burst/supervisor.py:33`). The 56 s span is consistent
with either or a mix. Per-seat claim seconds with runner identity - not in this clone - are
the separating evidence, and are the same missing claim log git13/git4 name as debt
(2026-12-14).

## Ranked recipe: reading claim spread in the next burst wave (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read a fresh claim wave by runner cluster + intra-runner position, never by global seat order: expect <=10-seat clusters spanning <=45 s of 5 s steps, offset by runner start; a seat claiming early inside its cluster is a low position number, a cluster claiming late is a late runner start. Flag any claim wave wider than ~60 s, or any single runner contributing >10 first-claims, as a different-mechanism wave (pole collision, retry cascade, or hub serialization) and investigate before trusting it as a restart wave.** | Mechanism: `PER_RUNNER=10` (`burst/supervisor.py:41`), `agent_numbers` blocks of 10 (`:56-58`), `time.sleep(5)` starts (`:676`), all read 2026-12-14. Observed 2026-12-14 span 56 s at n=50 (tier B endpoints, D) fits 45 s stagger + 11 s residual (D); the 2026-12-10 claim leg fits the same bound (52 s, n=48). Single-runner serialization for 50 seats needs >=245 s (D) - refuted by 4.4x. |
| 2 | **Export per-row `claimed_at` + seat + runner from the board so the next wave study joins claim seconds directly and separates restart vs pole clusters; until then label every claim-spread number with its tier (endpoint-only = tier B) exactly as here.** (Existing debt: `notes_of` drops note `at`, no first-claim reducer - `studies/git13-claim-latency-scoreband-1214.md:38,86`, 2026-12-14.) | This study's claim leg rests on 2 tier-B endpoints; the landing proxy needed a git reconstruction (n=50 seat-first, sensitivity n=58 in git4, 2026-12-14). Direct claim seconds remove both the tier-B ceiling and the proxy relabelling risk. |
| 3 | **Use landing-pass membership (after the fact) - never seat band, position, score, age or fill - to call a claimed row slow; claim spread predicts nothing about landing latency beyond the first minute.** | Proxy recomputed 2026-12-14 (n=50): every mod-10 position splits across both passes; band pass-1 rates non-monotonic 0.3/1.0/0.1/0.4/0.7; claim signal <=0.93 min vs 31.6 min landing range (D). Pass separation itself is exact in git4 (pass-1 max 31.8 < pass-2 min 43.8 min, 2026-12-14). |
| 4 (REJECTED) | **Predict claim order from global seat number ("git1 claims before git50").** | No mechanism (parallel runners, `burst/supervisor.py:56-58`) and refuted on the proxy (git41-50 pass-1 rate 0.7 ahead of git21-30 at 0.1, tier C). Claim-order ranking by seat number is sibling git12's allocation; this study's numbers are cited there, not duplicated. |
| 5 (REJECTED) | **Predict early/late claim (or landing) from seat score, row age, or fill round.** | Claim leg untestable in-clone (`claimed_at` NIC); landing leg: age rho=0.147, fill precision 0.67 pass-mediated, score proxy n=1/n=2 with the sole verified point (git1 = 8.8) landing pass 2 (`studies/git4-claim-to-landed-wave-1214.md:124-128,164-173`, 2026-12-14). These fields choose which row, not when a seat starts. |

Winner: rule 1. It is the only predictor with a mechanism in code read live on 2026-12-14, it
is falsifiable on the next wave (a >60 s wave or a >10-seat single-runner cluster breaks it),
and its deciding arithmetic (45 s stagger bound vs 56 s observed span; >=245 s serial
alternative) is derived from named constants, not fitted to the wave.

Measurable check for the winner (follow-up row): at the next burst wave, export claims with
seat + runner; assert each runner's first-claim span is <=45 s + one list pass and intra-runner
gaps concentrate at ~5 s (the 2026-12-12 *landing* drain showed 2-9 s gaps on its own leg,
`studies/git16-wave31-landing-1212.md:135-139`, 2026-12-12 - the claim leg must be measured,
not borrowed). A runner cluster outside the bound counts against the rule.

## Limits / unscanned scope (stated honestly)

- Per-seat `claimed_at` seconds for the 2026-12-14 wave are **not in this clone** (hub-only;
  `studies/git13-claim-latency-scoreband-1214.md:38,106`, 2026-12-14). The claim-leg results
  rest on the two tier-B window endpoints quoted in this row's cycle372 brief (git20
  allocation) and the tier-B n=50 carried by the git4 study (2026-12-14). If the hub's own
  claim seconds differ, the 56 s span and every derived rate shifts; the mechanism bounds
  (45 s stagger, 10-seat cap) do not.
- Runner identity/start instants are not observed here. The runner-proxy bands (blocks of 10)
  assume consecutively fielded runners per `agent_numbers()` (`burst/supervisor.py:56-58`);
  if runners were fielded non-consecutively or restarted mid-wave, band membership is wrong
  and the proxy tables degrade to seat-number bands - labelled as such in Method.
- Restart-wave vs shared-pole-wave separation is unscanned: aggregate endpoints fit both
  mechanisms (F4). Hub serialization of claim timestamps (server-assigned vs runner-local
  clocks) is likewise unverified in-clone.
- The landing proxy joins claim->commit by seat-first inference from git, not by a hub claim
  log (git4's stated limit, 2026-12-14). A row claimed in the wave that never landed in the
  burst window is invisible to the proxy; non-git seats and second claims per seat are
  unscanned beyond git4's n=58 sensitivity cohort.
- The 2026-12-12 comparator is a landing-drain leg (tier B seconds,
  `studies/git16-wave31-landing-1212.md:61-65`, 2026-12-12), reported separately and never
  pooled with claim spans. Only two claim legs are in-tree (2026-12-10 and 2026-12-14);
  "width does not grow with n" rests on n=48 vs n=50, a narrow base - stated, not strengthened.
- Cycle372 fillA/fillB sibling facets (git20 duration/shape, git12 claim order vs score,
  git21 todo-age-at-claim, git29 idle gaps, and the rest) are not analysed here; this file
  cites the git20 window endpoints as given and answers only the across-seat spread question.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214065620e3ecc9 (cycle372 fillA allocation: claim window
  2026-12-14T04:13:56Z-04:14:52Z via the git20 line; filing probe 2026-12-14T06:55:57Z) —
  2026-12-14 — row t_261214065620e3ecc9 brief (hub, quoted in Method)
- tool: `git log --all` committer times (`%cI` to UTC) and commit subjects in this checkout
  (burst 2026-12-14T04:41:41Z-05:13:37Z, 58 commits, seat-first n=50) — 2026-12-14 — this
  repo, recomputed this run
- tool: `burst/supervisor.py` constants and start loop (`PER_RUNNER=10` :41, `NAP_S=60` :33,
  `agent_numbers()` :56-58, `time.sleep(5)` :676) — 2026-12-14 (read live this run; engine
  constants carried from 2026-12-10 in `studies/burst-claim-waves-1210.md:88-90`) — this repo
- method: claim-to-landed wave study (seat-first cohort n=50, all-burst sensitivity n=58,
  pass bands, predictor tests) — 2026-12-14 — `studies/git4-claim-to-landed-wave-1214.md`,
  row t_2612140703374fdb50
- method: burst claim waves study (48-row flip 2026-12-10T21:37:54Z-21:38:46Z span 52 s,
  restart/pole/cascade decomposition, per-runner bound) — 2026-12-10 —
  `studies/burst-claim-waves-1210.md`, row t_261210234226c0ab92
- method: wave31 landing study (2026-12-12T04:12:13Z-04:13:10Z landing-drain wave, 16 allocated
  LANDED seconds, gaps 2-9 s) — 2026-12-12 — `studies/git16-wave31-landing-1212.md`
- method: claim-latency by seat-score-band study (`claimed_at` not in clone, claim-log debt) —
  2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md`, row t_2612140010458214fa

In-threshold tally: 7 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows;
method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git2-burst-wave-claim-spread-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-burst-wave-claim-spread-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git2-burst-wave-claim-spread-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: committed diff contains only `studies/git2-burst-wave-claim-spread-1214.md` (the harness
`opencode.json` edit present in the worktree was restored and is never committed).

## FILES

studies/git2-burst-wave-claim-spread-1214.md (new, this file only)
