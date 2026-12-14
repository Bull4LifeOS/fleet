# SL-GOAL study: git36 pulse-to-landed lag - decomposition of pulse -> claim -> SEEN -> READY -> LANDED on the 2026-12-14 09:34Z batch (fill4 cycle387)

Slug: `git36-pulse-to-landed-lag-1214` · Seat: git36 · Row: t_261214093648117e2e (SL-GOAL fill4, cycle387) ·
Study date: 2026-12-14 · Subject case: git36 row t_261214080618b5b3cc (cycle379), pulse 2026-12-14T09:11:52Z,
SEEN 2026-12-14T09:17:13Z, LANDED 2026-12-14T09:34:04Z (brief, tier B) · Cohort: the four rows that LANDED
2026-12-14T09:34:04Z-09:34:17Z — git36 t_261214080618b5b3cc, git27 t_2612140835084c0c65,
git19 t_261214083506202a44, git13 t_261214083501620155 (brief, tier B).

FILES: studies/git36-pulse-to-landed-lag-1214.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14: no such file, per `studies/git36-lander-sweep-share-1214.md:11-14`
precedent), so the note ships inside the deliverable and no door pass is claimed.

- **ASKS:** One study (15-60 min) for seat git36, fill4 cycle387. Decompose the
  AGENT-PULSE release -> claim -> SEEN -> READY -> LANDED lag on the git36 case
  (pulse 2026-12-14T09:11:52Z, SEEN 2026-12-14T09:17:13Z, LANDED 2026-12-14T09:34:04Z,
  per brief) and its 09:34Z landing cohort (+3 rows): which leg owns the lag, what
  the cohort medians are per leg, and the ranked rule for reading a pulse-to-landed
  time without mixing seat-wait, agent work and sweep wait. End in a ranked recipe
  with deciding numbers. Deliverable: this one file only; no code, no other study.
- **BEST:** Reuse-after-audit, extend the gap. Predecessors already settled:
  `studies/git32-pulse-claim-lag-1214.md` (2026-12-14: re-offer pulse -> claim,
  median 818.79 min, n=4, all routed non-git claimants — a pulse to a silent todo),
  `studies/git36-lander-sweep-share-1214.md` (2026-12-14: sweep verdict shares,
  escaped-pair commit -> hub median 320.5 s, n=2; ground-first queue rule),
  `studies/own-pulse-chain-wave18-1210.md` (2026-12-11: own SEEN -> LANDED 11568 s
  against a commit-split band of 854-1029 s, median 970 s),
  `studies/pulse-reoffer-dynamics-1210.md` (2026-12-11: a pulse is a prompt to read
  live, not a lease expiry; no in-tree pulse consumer),
  `tests/test_git16_blocked_seat_workload_1214.py` (2026-12-14: fill6 filed -> branch
  lags 180-224 s, median 191.5 s, n=4; cycle372 filed -> branch median 763.5 s, n=4).
  Gap owned here: nobody split one fully stamped pulse -> LANDED chain into its
  legs (dispatch, agent build, SEEN posting, sweep-to-squash, squash-to-hub-record)
  or set the three legs against cohort bands measured the same morning.
- **DATA:** Tier B (this row's brief, 2026-12-14): git36 pulse / SEEN / LANDED
  stamps; cohort LANDED window 2026-12-14T09:34:04Z-09:34:17Z. Tier M (measured
  2026-12-14 in this checkout): git36 worktree + branch reflog epochs
  (1797239363 = 2026-12-14T09:09:23Z branch creation; 1797239678 = 2026-12-14T09:14:38Z
  builder commit `2db79da`); `git log HEAD` main-boundary squashes `6684bfa`
  2026-12-14T09:30:15Z (git36), `e007ee5` 09:31:51Z (git27), `1d90afa` 09:31:56Z
  (git19), `b2e7a55` 09:32:01Z (git13); carrier commits `2db79da` 09:14:38Z (git36),
  `0f8573d` 09:19:28Z (git27), `2a03951` 09:20:14Z (git19), `1b0748d` 09:20:44Z
  (git13). Tier D: filed stamps decoded from row-id prefixes. Hub per-row
  claim / SEEN / READY stamps for the other three cohort rows are not in this clone
  (`burst/supervisor.py:102-106` drops note `at`; no board export exists here) and
  are never invented. All intervals recomputed with stdlib `datetime` this run.
- **PLAN:** (1) stand-down check (slug free — no `git36-pulse-to-landed-lag` file
  or test carrier existed at filing, 2026-12-14); (2) leg table for the git36 case
  with shares of pulse -> LANDED and filed -> LANDED; (3) cohort leg table (n=4)
  with medians/ranges; (4) bands against cycle372 (2026-12-14 morning), fill6
  dispatch (2026-12-14 08:35Z batch), git32 re-offer pulse (2026-12-13T12:04:16Z)
  and the own-pulse SEEN -> LANDED split (2026-12-11); (5) ranked recipe with
  deciding numbers; (6) dated sources (>= 5); (7) freshness + full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-pulse-to-landed-lag-1214.md`
  >= 5; `python3 tools/study_freshness_check.py` exits 0; results tables carry
  n + medians/rates per leg and band; ranked recipe (first = do first) with
  deciding numbers and a named winner; limits/unscanned scope stated; `git status`
  shows only this file added (the pre-existing harness `opencode.json` edit is
  left untouched and uncommitted); full suite green with the pass count carried.

Stand-down: `studies/git36-pulse-to-landed-lag-1214.md` did not exist before this
round (verified 2026-12-14), so no earlier study owns this slug.

## Question

The brief stamps one complete chain: git36's cycle379 row `t_261214080618b5b3cc`
was AGENT-PULSEd at 2026-12-14T09:11:52Z, SEEN at 2026-12-14T09:17:13Z and LANDED
at 2026-12-14T09:34:04Z, inside a four-row landing batch stamped
2026-12-14T09:34:04Z-09:34:17Z (git36, git27, git19, git13 — proofs sampled PASS).
So: **where does the pulse -> LANDED time actually sit — seat dispatch (filed ->
branch/claim), agent build (claim -> commit -> SEEN), or the lander sweep
(SEEN/READY -> squash -> hub LANDED record) — and what clock should a lead read
before calling a row slow?**

## Method

Row sets and time fields (all dates UTC, 2026-12-14 unless stated):

- **Case G36** (n=1, the only fully stamped pulse chain): row
  `t_261214080618b5b3cc`. Fields: `filed_at` 2026-12-14T08:06:18Z (tier D, row-id
  decode); `branch_at` 09:09:23Z (tier M, branch + worktree reflog epoch
  1797239363 — a dispatch proxy, **not** the board `claimed_at` stamp, which is
  hub-side and unscanned here); `pulse_at` 09:11:52Z (tier B, brief);
  `commit_at` 09:14:38Z (tier M, builder commit `2db79da`); `seen_at` 09:17:13Z
  (tier B, brief; the SEEN note is posted with the READY note in the same breath
  after a green pytest, `burst/supervisor.py:537-538`, so SEEN -> READY is one
  leg here); `main_at` 09:30:15Z (tier M, squash commit `6684bfa` on this HEAD);
  `landed_at` 09:34:04Z (tier B, brief).
- **Cohort C4** (n=4, the 09:34Z batch): G36 plus git27 `t_2612140835084c0c65`
  (filed 08:35:08Z, tier D), git19 `t_261214083506202a44` (filed 08:35:06Z, tier D),
  git13 `t_261214083501620155` (filed 08:35:01Z, tier D). Per-row legs measurable
  in-clone: filed -> branch (git13 184 s, git19 199 s — reflog lags in filed order
  04/01/06/02 = 180/184/199/224 s, `tests/test_git16_blocked_seat_workload_1214.py:146`;
  git27 branch reflog absent, NIC); filed -> first commit (git19 08:43:01Z = 475 s,
  git27 08:45:48Z = 640 s, tier M via `tests/test_git16_blocked_seat_workload_1214.py:215-218`
  and `tests/test_git27_fix_loop_exit_rules_1214.py:59-62`; git13 first commit NIC);
  carrier commit -> main squash (`0f8573d` 09:19:28Z -> `e007ee5` 09:31:51Z etc.,
  tier M); main squash -> hub LANDED (window 2026-12-14T09:34:04Z-09:34:17Z to
  window start, tier B lower bound; exact only for git36).
- **Baseline bands** (prior, dated): cycle372 filed -> branch median 763.5 s and
  filed -> first commit median 1447.5 s (n=4, 2026-12-14 morning);
  fill6 filed -> branch median 191.5 s (n=4, filed 2026-12-14T08:35:01Z-08:35:06Z);
  git32 re-offer pulse -> claim median 818.79 min (n=4, pulse
  2026-12-13T12:04:16Z); own-pulse SEEN -> LANDED 11568 s (n=1) vs commit-split
  band 854-1029 s median 970 s (2026-12-11); escaped-pair commit -> hub LANDED
  348 s / 293 s, median 320.5 s (n=2, 2026-12-14T08:04:21Z-08:04:23Z).
- **Legs named:** L1 filed -> branch (seat dispatch wait); L2 branch -> commit
  (agent build); L3 commit -> SEEN (pytest + push + note posting); L4 SEEN ->
  main squash (sweep wait); L5 main squash -> hub LANDED (record lag). Pulse
  position is reported against L1/L2, not assumed.
- **Medians** are ordinary medians of the stated n; a range is printed wherever a
  hub stamp is a window, never a midpoint dressed as a point.
- **Unscanned scope (stated honestly):** board `claimed_at` and per-row
  SEEN/READY stamps for git27/git19/git13; git27's branch reflog; git13's first
  commit; the hub-side meaning of the 2026-12-14T09:11:52Z pulse stamp (no
  in-tree pulse consumer exists, `studies/pulse-reoffer-dynamics-1210.md`,
  2026-12-11). C4 is a landed-commit cohort: landed share 4/4 by construction —
  usable for leg latency and order, never as a hub landing rate
  (`studies/git8-prefill-row-outcomes-1214.md`, 2026-12-14).

## Results

### Case G36: leg decomposition (pulse 2026-12-14T09:11:52Z -> LANDED 09:34:04Z)

| Leg | From -> to (UTC 2026-12-14) | Seconds | Share |
|---|---|---:|---:|
| L1 filed -> branch | 08:06:18 -> 09:09:23 | 3785 | 71.9% of filed -> LANDED (5266 s) |
| pulse position vs branch | branch 09:09:23 is **149 s before** pulse 09:11:52 | -149 (pulse -> branch) | — |
| L2a pulse -> commit | 09:11:52 -> 09:14:38 | 166 | — |
| L2 branch -> commit | 09:09:23 -> 09:14:38 | 315 | — |
| L3 commit -> SEEN | 09:14:38 -> 09:17:13 | 155 | — |
| pulse -> SEEN (L2a+L3) | 09:11:52 -> 09:17:13 | 321 | 24.1% of pulse -> LANDED (1332 s) |
| L4 SEEN -> main squash | 09:17:13 -> 09:30:15 | 782 | — |
| L5 main squash -> hub LANDED | 09:30:15 -> 09:34:04 | 229 | — |
| SEEN -> LANDED (L4+L5) | 09:17:13 -> 09:34:04 | 1011 | **75.9% of pulse -> LANDED** |
| pulse -> LANDED total | 09:11:52 -> 09:34:04 | 1332 | 100% |
| filed -> LANDED total | 08:06:18 -> 09:34:04 | 5266 | — |

Read: the pulse stamp does **not** precede dispatch in this case — the worktree
branch already existed 149 s earlier, and the builder commit landed 166 s after
the pulse. The stamp coincides with the agent's work turn, not with a pre-claim
release. Of the 1332 s pulse -> LANDED, the agent-owned part (pulse -> SEEN,
build + pytest + notes) is 321 s (24.1%); the sweep-owned part (SEEN -> hub
record) is 1011 s (75.9%, of which 782 s is wait-to-squash and 229 s is
squash-to-hub-record). Of the full 5266 s filed -> LANDED, the pre-dispatch wait
L1 is 3785 s (71.9%).

### Cohort C4: leg medians and ranges (2026-12-14)

| Leg | n | Values (s) | Median / range |
|---|---:|---|---|
| L1 filed -> branch | 3 of 4 staged (git13 184, git19 199, git36 3785; git27 NIC, no reflog) | 184 / 199 / 3785 | fill6 pair median 191.5; git36 = 19.8x that median |
| filed -> first commit | 2 (git19 475, git27 640) + git36 filed -> commit 4120 | 475 / 640 / 4120 | fill6 pair median 557.5 |
| carrier commit -> main squash (L4 proxy) | 4 | git36 937, git27 743, git19 702, git13 677 | **median 722.5, range 677-937** |
| carrier commit -> hub LANDED (to window start 09:34:04Z) | 4 | git36 1166 (exact stamp), git13 800, git19 830, git27 876 | median 853 (lower bounds for the three unstamped rows) |
| L5 main squash -> hub LANDED | 4 | git36 229 exact; others 123-146 within the 13 s window | 123-229 |
| filed -> hub LANDED | 4 | git36 5266 exact; fill6 three: 3536-3556 | fill6 median 3538-3551 (window) |

Spread at the boundary: the four main squashes sit in 106 s (09:30:15Z-09:32:01Z)
and the four hub LANDED stamps in 13 s (09:34:04Z-09:34:17Z) — verdicts are
recorded in a burst after the sweep, so L5 measures recording, not row work.
Filed -> LANDED compresses the cohort: three rows filed 3 s apart inside
08:35:01Z-08:35:08Z land inside 13 s, while git36 — filed 28 m 43 s earlier —
lands in the same burst only because its L1 wait (3785 s) absorbed the gap.

### Bands against prior waves

| Band | Leg | n | Median | Date |
|---|---|---:|---:|---|
| cycle372 morning | filed -> branch | 4 | 763.5 s | 2026-12-14 |
| fill6 batch | filed -> branch | 4 | 191.5 s (180-224) | 2026-12-14T08:35:01Z-08:35:06Z filings |
| git36 case | filed -> branch | 1 | 3785 s = 19.8x fill6 median | filed 2026-12-14T08:06:18Z |
| git32 re-offer pulse | pulse -> claim | 4 | 818.79 min (790.55-869.55) | pulse 2026-12-13T12:04:16Z |
| escaped pair | commit -> hub LANDED | 2 | 320.5 s (293-348) | 2026-12-14T08:04:21Z-08:04:23Z |
| own-pulse wave18 | SEEN -> LANDED | 1 own + band | own 11568 s; commit-split band median 970 s (854-1029) | 2026-12-11 |
| this cohort | carrier -> main squash | 4 | 722.5 s (677-937) | 2026-12-14T09:14:38Z-09:20:44Z carriers |

Two different pulses share one name: the git32 re-offer pulse precedes its
claims by a median 818.79 min on a silent todo row, while the git36 pulse stamp
sits 149 s **after** branch dispatch on a row whose seat was already turning.
Any single "pulse -> LANDED" number mixes those two phenomena.

## Deciding numbers

1. **The sweep leg owns pulse -> LANDED.** SEEN -> LANDED 1011 s = 75.9% of the
   1332 s pulse -> LANDED (2026-12-14T09:17:13Z -> 09:34:04Z); the agent leg
   pulse -> SEEN is 321 s (24.1%). Judging the agent on pulse -> LANDED misreads
   three-quarters of the clock.
2. **The pulse stamp is not a pre-claim release here.** Branch creation
   2026-12-14T09:09:23Z precedes the pulse 09:11:52Z by 149 s; the commit follows
   the pulse by 166 s. Contrast the 2026-12-13 re-offer pulse (median claim lag
   818.79 min, n=4): same word, opposite position in the chain.
3. **Filed -> LANDED is dominated by seat dispatch, not work.** L1 3785 s =
   71.9% of git36's 5266 s filed -> LANDED, and 19.8x the fill6 dispatch median
   (191.5 s, n=4, 2026-12-14T08:35:01Z-08:35:06Z filings). The fill6 three, filed
   within 7 s of each other, landed within a 13 s hub window (3543-3556 s filed
   lags) — the sweep compresses verdict time, so filed -> LANDED mostly reads
   "when was a seat free + when was the next sweep", in that order.
4. **Wait-to-squash is the cohort's steady leg.** Carrier -> main squash median
   722.5 s (677-937, n=4, 2026-12-14) vs the 08:04Z escaped pair's commit -> hub
   median 320.5 s (n=2): the same-morning sweep wait runs ~2.3x the earlier pair,
   while L5 recording lag stays small (123-229 s). SEEN -> LANDED 1011 s for
   git36 also sits inside the 2026-12-11 commit-split band (854-1029 s,
   median 970 s) and far under that wave's own 11568 s outlier.

## Ranked recipe: reading a pulse-to-landed time (first = do first; winner named)

Weights: wait avoided 0.30, measurability in-clone 0.30, yield (correct attribution) 0.25,
simplicity 0.15. Scores 1-5.

| Rank | Rule | Wait | Meas. | Yield | Simple | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Split the clock at SEEN.** Report pulse -> SEEN (agent leg) and SEEN -> LANDED (sweep leg) separately; act only on the leg that breached its band — agent leg against the 3600 s one-turn bound (`burst/supervisor.py:34`), sweep leg against ~2x the same-day carrier -> squash median (~1445 s on 2026-12-14: median 722.5 s, n=4). Deciding numbers: 321 s vs 1011 s on the git36 case (24.1% / 75.9% of 1332 s, 2026-12-14); the SEEN note exists per row (`burst/supervisor.py:537-538`). | 5 | 4 | 5 | 4 | **4.55** |
| 2 | **Log the four stamps per row in clone-readable form** (`pulse_at`, `claimed_at`, `seen_at`/`ready_at`, `landed_at` with the note `at` preserved — the supervisor path currently drops it, `burst/supervisor.py:102-106`). Deciding numbers: this study decomposed 1 of 4 cohort rows end-to-end (git36 exact stamps, tier B) and 3 of 4 only to window bounds; git27 has no branch reflog and git13 no first-commit stamp in-clone (2026-12-14). | 3 | 5 | 4 | 3 | 3.85 |
| 3 | **Flag filed -> branch outliers as seat-wait, not agent lag:** >4x the same-day dispatch median (fill6 median 191.5 s, n=4 on 2026-12-14 => threshold ~766 s) means "fill or free the seat" (H01), never "expedite the agent". Deciding number: git36 L1 3785 s = 19.8x the fill6 median, yet its agent leg was 315 s branch -> commit. | 4 | 4 | 4 | 4 | 4.00 |
| 4 (REJECTED) | **One pulse -> LANDED service-level clock.** Deciding numbers against: the 2026-12-14 case reads 1332 s with the pulse 149 s *after* dispatch, the 2026-12-13 re-offer case reads a median 818.79 min (n=4) — one metric, two phenomena, and 75.9% of the fast case is sweep wait the agent cannot move. | 2 | 3 | 1 | 5 | 2.50 |

Winner: rule 1. It spends the lead's attention on the leg that actually breached
a band: on 2026-12-14 neither leg breached (agent 321 s << 3600 s; sweep
1011 s < ~1445 s), so the correct verdict on the 09:34Z batch was "healthy chain,
slow-looking total" — filed -> LANDED 5266 s for git36 is 71.9% pre-dispatch
seat wait (L1), a dispatch problem, not a build or sweep problem. Rule 2 is the
instrument that makes rule 1 routine; rule 3 routes the L1 outliers to H01
fills. Falsifiable check for the winner: on the next landed batch, if a row's
SEEN -> LANDED exceeds ~2x that day's carrier -> squash median while its
pulse -> SEEN stays under 3600 s, rule 1 predicts the excess is sweep queueing
(verdict order / form class, per rules in
`studies/git36-lander-sweep-share-1214.md`, 2026-12-14) — if instead the excess
tracks agent identity or model, rule 1 is wrong and re-rank.

## Limits / unscanned scope

- **L1. Hub stamps unscanned for 3 of 4 cohort rows.** Per-row claim / SEEN /
  READY instants for git27/git19/git13 are hub-side and not in this clone
  (`burst/supervisor.py:102-106` drops note `at`; no board export). Their legs
  are bounded by the 2026-12-14T09:34:04Z-09:34:17Z hub window and tier-M
  commit stamps — never imputed points.
- **L2. Branch creation is a dispatch proxy, not `claimed_at`.** L1 measures
  filed -> worktree creation (reflog tier M). Board claim stamps could shift
  L1/L2 by the dispatch-to-claim gap, unscanned here; the -149 s pulse position
  is stated against the proxy, labelled as such.
- **L3. n=1 fully stamped pulse chain.** Only git36 carries pulse + SEEN + LANDED
  instants (tier B, this brief). Cohort medians rest on n=4 with per-leg n of
  2-4; rates are readings of one morning (2026-12-14), not fleet constants.
- **L4. Missing cohort legs.** Git27 branch reflog absent (no main-clone reflog
  at either 2026-12-14 scan, `tests/test_git16_blocked_seat_workload_1214.py:213-214`);
  git13 first-commit stamp NIC (carrier 2026-12-14T09:20:44Z is its earliest
  tier-M stamp here). Both legs stay censored, not zero.
- **L5. Pulse semantics hub-side.** What the 2026-12-14T09:11:52Z stamp flips is
  not defined in this repo (no in-tree AGENT-PULSE consumer,
  `studies/pulse-reoffer-dynamics-1210.md`, 2026-12-11). The decomposition uses
  the stamp as a timestamp only and asserts no causation.
- **L6. Landed-commit cohort circularity.** C4 landed 4/4 by construction at
  this HEAD (squashes `6684bfa`/`e007ee5`/`1d90afa`/`b2e7a55`,
  2026-12-14T09:30:15Z-09:32:01Z); usable for latency/order per
  `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14), never as a landing
  rate. Rows that never landed in the batch are unscanned here.
- Fleet repo only; no engine/bot code, keys or account ids; this study file only.

## Dated sources (reference date 2026-12-14; tool sources within 60 d, method within 2 y)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_261214093648117e2e): git36 pulse 2026-12-14T09:11:52Z, SEEN 09:17:13Z, LANDED 09:34:04Z; cohort LANDED window 2026-12-14T09:34:04Z-09:34:17Z (git36/git27/git19/git13) | 2026-12-14 | tool (60 d) | Case pulse/SEEN/LANDED stamps, cohort set |
| S2 | git36 worktree + branch reflogs for t_261214080618b5b3cc: epochs 1797239363 = 2026-12-14T09:09:23Z (branch), 1797239678 = 09:14:38Z (commit `2db79da`), measured this run | 2026-12-14 | tool (60 d) | L1, branch -> commit, pulse position -149 s |
| S3 | `git log HEAD` tier-M stamps: squashes `6684bfa` 2026-12-14T09:30:15Z, `e007ee5` 09:31:51Z, `1d90afa` 09:31:56Z, `b2e7a55` 09:32:01Z; carriers `2db79da` 09:14:38Z, `0f8573d` 09:19:28Z, `2a03951` 09:20:14Z, `1b0748d` 09:20:44Z | 2026-12-14 | tool (60 d) | L4/L5 legs, cohort medians |
| S4 | `tests/test_git16_blocked_seat_workload_1214.py:146,182,189,213-218` (fill6 lags 180/184/199/224 s; cycle372 medians 763.5/1447.5 s; git19 commits 08:43:01Z/09:02:39Z; git27 no reflog) | 2026-12-14 | tool (60 d) | Dispatch bands, L1 cohort legs |
| S5 | `tests/test_git27_fix_loop_exit_rules_1214.py:59-62` (git27 commits `2d3bbac` 2026-12-14T08:45:48Z, `5675563` 09:04:47Z) | 2026-12-14 | tool (60 d) | filed -> first commit (git27) |
| S6 | `studies/git32-pulse-claim-lag-1214.md` (re-offer pulse 2026-12-13T12:04:16Z; pulse -> claim median 818.79 min, n=4; 0/4 git-seat claims) | 2026-12-14 | tool (60 d) | Re-offer pulse band, rule 4 rejection |
| S7 | `studies/git36-lander-sweep-share-1214.md` (escaped-pair commit -> hub 348/293 s, median 320.5 s n=2, 2026-12-14T08:04:21Z-08:04:23Z; ground-first queue winner) | 2026-12-14 | tool (60 d) | Sweep band, falsifiable check ref |
| S8 | `studies/own-pulse-chain-wave18-1210.md` (own SEEN -> LANDED 11568 s; commit-split band 854-1029 s median 970 s, 2026-12-11) | 2026-12-11 | method (2 y) | SEEN -> LANDED band |
| S9 | `burst/supervisor.py:34` (AGENT_S 3600 s one-turn bound), `:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY after green pytest) | 2026-12-14 | tool (60 d) | Agent-leg threshold, why hub stamps are unscanned, SEEN/READY single leg |
| S10 | `studies/git8-prefill-row-outcomes-1214.md` (landed-commit cohorts circular for landing rates; commit time is not hub LANDED time) | 2026-12-14 | method (2 y) | Cohort discipline, L6 |

In-threshold tally: 10 dated sources, 2026-12-11 to 2026-12-14 (all within 60 days).

## CHECK

`test -f studies/git36-pulse-to-landed-lag-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-pulse-to-landed-lag-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git36-pulse-to-landed-lag-1214.md`
must exit 0 with no STALE line.

Scope: `git status --porcelain` shows only `studies/git36-pulse-to-landed-lag-1214.md`
added (pre-existing `opencode.json` harness edit excluded, never committed).

## FILES

- studies/git36-pulse-to-landed-lag-1214.md (new, this study only)
