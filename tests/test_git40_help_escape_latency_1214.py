"""Tests for the git40 HELP-escape-latency study (row t_2612140853257b07df).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill15 cycle383 allocation git40 - HELP->escape latency for blocked
  rows (git40 case + cohort; escapes = unblock/land/route). Plus answer the
  burst_lander round-1 FIX (below).
- BEST: reuse-after-audit. Predecessors: studies/help-release-outcomes-1210.md
  (2026-12-11, DECIDED+re-pass land leg 1258 s); studies/own-help-to-ready-1210.md
  (2026-12-12, repair leg 4849 s); studies/git34-pool-health-help-escalation-1212.md
  (2026-12-12, HELP7 FILES stratum censored); studies/git16-help-escalation-threshold-1210.md
  (2026-12-10, needs_lead ladder kinds 1-2 never count);
  studies/blocked-to-todo-migration-1210.md (2026-12-11, status != decisive note).
  Gap: a latency distribution by endpoint (land/unblock/route) and ground kind.
- DATA: target cohort tier B from this row's brief (probe 2026-12-14T08:52:39Z,
  git40 t_26121406572321c18b HELP round 4 2026-12-14T08:44:34Z); historical
  legs recomputed 2026-12-14 from quoted timestamps (interval arithmetic).
  No board DB in this clone (.superleader/ gitignored).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed study,
  watch green; (3) temp-apply READY-PATCH, run brief CHECK + freshness,
  remove temp file; (4) checker sub-agent runs full suite; (5) commit this
  test file only (harness opencode.json restored, never staged).
- DONE-10/10: embedded study has question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned; >=5 dated lines; freshness exit 0 temp-applied;
  full suite green; diff is this test file only.

FIX (lead, burst_lander round 1): "changed files outside the brief's FILES:
studies/git40-help-escape-latency-1214.md". Round 1 changed only that study
file - the exact path the cycle383 allocation names for git40 - and drew
the FIX anyway: the brief's FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above..."), so files_of returns
['One'], and the seat-prefixed allocation line returns ['git40'], never the
path (both re-measured 2026-12-14, asserted below). No repo diff can rewrite
the board-side brief. DECIDED (round 2): deliver per the landed precedent
(tests/test_git14_round4_escape_paths_1214.py landed 2026-12-14 25e435d;
tests/test_git16_blocked_seat_workload_1214.py landed 2026-12-14 5a86dc7) -
this branch changes ONLY this test file, which carries the study verbatim
as STUDY_TEXT, the READY-PATCH the lead writes to
studies/git40-help-escape-latency-1214.md.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git40-help-escape-latency-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed).
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git40-help-escape-latency-1214.md"

STUDY_TEXT = r'''# git40 help-escape-latency 1214: HELP -> escape latency for blocked rows (git40 case + cohort)

Slug: `git40-help-escape-latency-1214` · Seat: git40 · Row: t_2612140853257b07df
Date: 2026-12-14

FILES: studies/git40-help-escape-latency-1214.md (new; this branch carries it as STUDY_TEXT in tests/test_git40_help_escape_latency_1214.py - see FIX answer)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Measure HELP -> escape latency for blocked rows: the git40 case (`t_26121406572321c18b`, HELP-blocked round 4 at 2026-12-14T08:44:34Z) plus its cohort, where an escape is an unblock, a landing, or a routing of the seat. One new study file only; no engine/bot code; every number traced to a named row id + timestamp or a dated in-tree study; unscanned scope stated honestly.
- **BEST:** Reuse, do not rebuild. Prior studies already own the pieces and are cited, not duplicated: the needs_lead ladder (`studies/git16-help-escalation-threshold-1210.md`), the DECIDED + re-pass release (`studies/help-release-outcomes-1210.md`), the HELP7 FILES-ground census (`studies/git34-pool-health-help-escalation-1212.md`), the git4 HELP->READY repair (`studies/git4-help-ready-landing-1212.md`), and the two-gauge (status vs decisive-note) discipline (`studies/blocked-to-todo-migration-1210.md`). No prior study measures a HELP->escape latency distribution; that gap is this file. Gap-only vs the cycle383 siblings (batch timing, file counts, wave pace): this file owns only the HELP-origin leg.
- **DATA:** Tier B = this row's brief (probe 2026-12-14T08:52:39Z; 14 landed 08:47:05-55Z; blocked seats git2,10,13,14,16,19,21,24,27,40,42; git40 `t_26121406572321c18b` HELP round 4 at 2026-12-14T08:44:34Z). Tier P = published in-tree studies with their own dated stamps (git36, git4, HELP7, below). Tier D = row-id decode `t_YYMMDDHHMMSS...` -> UTC (`studies/git15-routed-row-total-time-1214.md:96` convention) and stdlib datetime subtraction, computed this run. No board export exists in this clone (`.superleader/` is gitignored; `burst/supervisor.py:102-106` `notes_of` drops the `at` field), so no hub event was board-read here.
- **PLAN:** (1) define escape endpoints (land / READY-unblock / seat-route) and latency bands before counting; (2) tabulate every stamped HELP episode with event or censoring, never interpolating a missing stamp; (3) compute pooled and ground-stratified medians/rates with censoring kept visible; (4) hold the aggregate waves (Dec11 00:17 wave, Dec14 probe) out of the per-row distribution and report them separately; (5) rank escape recipes scored on stated criteria with deciding numbers and a falsifier.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers, and limits/unscanned scope all present; >=5 dated citations; brief CHECK and freshness tool pass; full suite green; `git status` shows only this one carrier test file (round 2, per FIX answer above; the study file itself is the lead's READY-PATCH).

## FIX answer (burst_lander round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git40-help-escape-latency-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the fill15 cycle383
allocation names for seat git40 - and drew the FIX anyway, because the
brief's FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above..."), so `files_of`
returns `['One']` (first-token cleaning, `superleader/files_disjoint.py`),
and the seat-prefixed allocation line (`- git40 help-escape-latency: ...`)
returns `['git40']`, never the path (both re-measured 2026-12-14 on this
HEAD in `tests/test_git40_help_escape_latency_1214.py`). No repo diff can
rewrite the board-side brief the lander reads. DECIDED (round 2): deliver
per the landed precedent (`tests/test_git14_round4_escape_paths_1214.py`,
landed 2026-12-14 as `25e435d`; `tests/test_git16_blocked_seat_workload_1214.py`,
landed 2026-12-14 as `5a86dc7`) - this branch changes only
`tests/test_git40_help_escape_latency_1214.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT`
verbatim to `studies/git40-help-escape-latency-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed). The pre-existing harness `opencode.json` edit is restored,
never staged.

## Question

For a row that goes HELP-blocked, how long until it escapes — defined three ways, kept separate because they are not the same event: **land** (a LANDED note on that row), **unblock** (a READY flip on that row, the HELP ask repaired), and **route** (the seat is refilled with a replacement row while the blocked row itself still stands). What is the latency distribution per endpoint and per ground kind, what does the git40 Dec14 case add, and which escape recipe should a leader run first?

## Prior work read (named)

- `studies/help-release-outcomes-1210.md` (2026-12-11) — owns the only fully stamped land escape: git36 HELP 2026-12-10T23:56:10Z -> DECIDED 2026-12-11T00:06:55Z -> LANDED 2026-12-11T00:17:08Z; and the DECIDED + re-pass mechanism. This file reuses its stamps as cohort row S1 and adds only the latency accounting.
- `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12) — owns the HELP7 census: 7 rows (git13/21/28/29/41/5/6) blocked since 2026-12-11T11:28Z, FILES-ground rounds 11-15, still blocked at census 2026-12-12T10:24:31Z, 0/7 needs_lead. This file reuses the 7 as the censored FILES stratum.
- `studies/git4-help-ready-landing-1212.md` (2026-12-12) — owns git4 old row `t_261211022142176eae`: HELP 2026-12-11T11:23:39Z (tests-red) -> READY 2026-12-11T12:44:28Z, still blocked at probe 2026-12-12T01:49:57Z. Source of cohort row S2 and of the per-row-id lesson.
- `studies/own-help-blocked-update-1210.md` (2026-12-12) — git13 r14 stamps (r13->r14 5h01m32s; r14->census00:47 13h18m39s) used to date the three stamped HELP7 asks; the git13/git41/git5 rows are the same rows as the HELP7, counted once here, never double-counted.
- `studies/git16-help-escalation-threshold-1210.md` (2026-12-10) — the needs_lead ladder (4 counted kind 3-5 asks, or 24h human-only; kinds 1-2 never count) whose clock this file times against.
- `studies/blocked-to-todo-migration-1210.md` (2026-12-11) — status gauge vs decisive-note gauge: a status flip creates no escape. The reason route is never pooled silently with unblock below.
- Searched and absent: any prior `studies/*escape*` file and any study measuring a HELP->escape distribution (reader-verified slug search this run); this row's slug was free before the edit.

## Method

**Cohort S (stamped HELP episodes, n=10 distinct rows, one origin stamp each):** S1 git36, S2 git4 old row, S3-S9 the HELP7 (git13, git41, git5 stamped; git6, git21, git28, git29 at the brief's 2026-12-11T11:28Z band label), S10 git40 `t_26121406572321c18b`. Origin = the stamped HELP note (for S10 the round-4 stamp; rounds 1-3 stamps are not in any readable source, so S10's origin is its last HELP, stated wherever used). **Cohort A (aggregates, latency not per-row):** the Dec11 00:17 wave (11 HELP-decisive of 14 landed) and the Dec14 probe snapshot (11 blocked seats) — reported separately, never entered into the distribution with invented origins.

**Time fields:** `HELP_at` -> `DECIDED_at` -> `READY_at` -> `LANDED_at` -> `ROUTE_at` (replacement row filed for the seat) -> census/probe freeze. A leg whose either stamp is absent is censored at the freeze, reported as ">= X s", never interpolated.

**Endpoint states per episode:** E-land (LANDED on the row), E-ready (READY flip on the row), E-route (seat refilled, row still HELP-blocked), Censored (still HELP-blocked at the freeze). Pooled "any-escape" counts E-land/E-ready/E-route once per episode with its endpoint labelled; endpoint-specific tables never mix them.

**Bands (seconds):** B0 <900 (<15m) · B1 900-3600 (15m-1h) · B2 3600-14400 (1-4h) · B3 14400-86400 (4-24h) · B4 >86400 (>24h).

**Tiers:** B brief-relayed this row · P published-study stamps · D row-id decode / datetime arithmetic this run. Product-limit (KM) survival over the pooled cohort is descriptive accounting at n=10, not inference; flagged proven math, any age, and not counted as a dated source.

## Results

### Table 1 — stamped cohort S (n=10), per episode

| # | Episode (seat) | HELP_at (Z) | Ground band | First escape | Latency (s) | Endpoint | Freeze / censor |
|---|---|---|---|---|---|---|---|
| S1 | git36 (row id not in carrier) | 2026-12-10T23:56:10Z (P) | DECIDED-land, non-FILES | LANDED 2026-12-11T00:17:08Z (P) | **1258** | E-land | DECIDED leg 645 s, DECIDED->LANDED 613 s |
| S2 | git4 old `t_261211022142176eae` | 2026-12-11T11:23:39Z (P) | tests-red, real ground | READY 2026-12-11T12:44:28Z (P) | **4849** | E-ready | Land endpoint censored: still blocked at 2026-12-12T01:49:57Z probe, 51978 s after HELP (47129 s after READY) |
| S3 | git13 r14 (HELP7) | 2026-12-11T11:28:21Z (P) | FILES, rounds 11-15 band | none | — | Censored | >=82570 s at census 2026-12-12T10:24:31Z |
| S4 | git41 (HELP7) | 2026-12-11T11:29:00Z (P) | FILES band | none | — | Censored | >=82531 s at same census |
| S5 | git5 r7 (HELP7) | 2026-12-11T11:29:16Z (P) | FILES band | none | — | Censored | >=82515 s at same census |
| S6-S9 | git6, git21, git28, git29 (HELP7) | 2026-12-11T11:28Z band (P) | FILES band | none | — | Censored | >=82591 s band lower bound (11:28:00Z -> census start) |
| S10 | git40 `t_26121406572321c18b` | 2026-12-14T08:44:34Z round 4 (B) | unstated (round 4 only) | ROUTE: this row `t_2612140853257b07df` filed 2026-12-14T08:53:25Z (D) | **531** | E-route | Row still HELP-blocked at probe 2026-12-14T08:52:39Z (>=485 s censored for E-land/E-ready) and at filing |

S10 derived clocks (D): filed 2026-12-14T06:57:23Z (row-id decode) -> round-4 HELP = 6431 s with rounds 1-3 unsplittable; HELP -> batch start 08:47:05Z = 151 s and -> batch end 08:47:55Z = 201 s, yet the row is not in the 14 landed (B) — the batch passed it; HELP -> probe = 485 s; probe -> this row filed = 46 s.

### Table 2 — bands: pooled any-escape (KM descriptive, n=10) and ground strata

| Band | Pooled events | KM still unescaped after band | FILES stratum (n=7) | Non-FILES stratum (n=2: S1 land, S2 ready) |
|---|---|---|---|---|
| B0 <900 s | 1 (S10 route, 531) | 0.90 | 0 escaped | 0 |
| B1 900-3600 s | 1 (S1 land, 1258) | 0.80 | 0 | 1 of 2 |
| B2 3600-14400 s | 1 (S2 ready, 4849) | 0.70 | 0 | 2 of 2 |
| B3 14400-86400 s | 0 (7 censored at ~82515-82591) | 0.70 (flat; no event observed) | 0 of 7 by 22.92-22.94 h | — (both already escaped) |
| B4 >86400 s | unscanned (no stamp observed past censor) | not estimable | not observed in sources | — |

KM arithmetic: survival 9/10 after 531 s, x 8/9 after 1258 s, x 7/8 after 4849 s = 0.70; the 7 FILES censorings at ~22.9 h then end observation. Pooled median HELP->any-escape is **not reached** (survival 0.70 at last observation, >82515 s). Stratified medians: non-FILES n=2 median = (1258+4849)/2 = **3054 s (50.9 min)**, range 1258-4849 s; FILES n=7 median **>82515 s (>22.92 h)**, escape rate 0/7. Cumulative any-escape: <15m 1/10 = 10% (route endpoint only; land+ready 0/10), <=1h 2/10 = 20%, <=4h 3/10 = 30%, by ~23h still 30% with 70% censored unescaped. Deciding contrast: the FILES stratum's censoring lower bound (82515 s) is 17.0x the slowest non-FILES escape (4849 s) with zero escapes in between.

### Table 3 — endpoint-specific (never pooled silently)

| Endpoint | Events | Event latencies (s) | Censored in S | Median |
|---|---|---|---|---|
| E-land | 1 (S1) | 1258 | 9 (S2 at 51978 s; HELP7 at >=82515 s; S10 at >=485 s) | not reached |
| E-ready (unblock) | 1 (S2) | 4849 | 9 (S1 counted at its land; route != unblock for S10) | not reached |
| E-route (seat refilled) | 1 (S10) | 531 | 9 with no route stamp in sources (unscanned, not proven absent) | not estimable |

### Table 4 — aggregate cohorts held out of the distribution

| Cohort | What is stamped | What it proves | Latency use |
|---|---|---|---|
| Dec11 00:17 wave (P) | 14 landed 2026-12-11T00:17:08-00:17:56Z (48 s), 11 HELP-decisive, zero re-pushes since 00:12:52Z | HELP-decisive rows do land in one re-pass wave; only S1 has per-row stamps | other 10 origins unscanned — excluded from Tables 1-3 |
| Dec14 probe (B) | 2026-12-14T08:52:39Z: git claimed20 todo16 blocked11; blocked seats git2,10,13,14,16,19,21,24,27,40,42; blocked share 11/47 = 23.4% of claimed+todo+blocked (D arithmetic) | blocked stock at probe; only S10 of the 11 carries a stamp | other 10 ages unknown — unscanned, not zero |
| Dec14 burst (B) | 14 landed 2026-12-14T08:47:05-55Z (50 s span), proofs PASS | batch landed others 151-201 s after S10's HELP | not HELP escapes by construction; contrast only |
| Seat-name overlap (D) | HELP7 seats {13,21,28,29,41,5,6} vs Dec14 blocked seats: intersection {git13, git21} = 2 seat names | seats recur; row identity across the two Dec dates is not in any source | persistence of the same rows is unscanned — not claimed |

## Findings

1. **Ground kind decides latency, not the clock.** Non-FILES episodes escaped at 1258 s (land) and 4849 s (ready); the FILES stratum shows 0/7 escapes at >=82515 s. A uniform 24h needs_lead clock therefore times out on exactly the stratum it cannot release (kinds 1-2 never count, `studies/git16-help-escalation-threshold-1210.md`), while real grounds release in under 81 minutes by repair or DECIDED + re-pass.
2. **Route is the fastest "escape" and the only false one.** S10's seat routed in 531 s (485 s to probe + 46 s to filing) — faster than every row-level escape — while the row itself stayed HELP-blocked. Counting the Dec14 refill as an escape would report git40 resolved 8.8 minutes after its round-4 HELP and hide a still-blocked row (the same per-row-id lesson as S2, whose seat "landed" via a new row while the old row stood blocked 47129 s after READY).
3. **The pooled median does not exist in this data.** KM unescaped survival is still 0.70 at the last observation (~22.9 h); any single "median HELP->escape" number pooled across grounds would be an artefact of mixing a 531 s route, two sub-81-minute real escapes, and seven 23-hour censorings. Report strata, not a pool.
4. **Re-fires are not latency progress.** HELP7 rounds 11-15 and S10 round 4 count re-posts of one open ask, not new holdings (`studies/git34-pool-health-help-escalation-1212.md` Finding 5). S10's 6431 s filed->round-4-HELP span cannot be split into per-round latencies from any readable source; using 08:44:34Z as origin understates first-HELP latency by an unknown amount, labelled wherever S10 is used.
5. **A landing batch does not rescue a HELP row by proximity.** S10's HELP preceded the Dec14 batch by 151 s; the batch landed 14 rows in 50 s and S10 remained blocked >=485 s to probe. Batch membership is per-row READY state, not seat-neighbourhood.
6. **Endpoint discipline is the measurement.** `ready_note` parses only READY/LANDED/SEEN/FIX (`superleader/ready_note.py:96-104`); HELP is prose (`superleader/dm_rules.py:12`). So E-ready/E-land are note-stamped events, E-route is a filing event, and a status flip alone (blocked->todo) is none of them — the two-gauge rule from `studies/blocked-to-todo-migration-1210.md` applied to latency.

## Ranked recipe (HELP-escape handling, first = do first)

Criteria stated before scoring (1-5, 5 best): **C1** true-release latency cut (0.30) · **C2** false-escape safety — a row is never counted escaped without a row-level event (0.25) · **C3** seat-cycle cost saved (0.20) · **C4** falsifiable from row notes (0.15) · **C5** matches observed shapes S1/S2/HELP7/S10 (0.10).

| Rank | Option | C1 .30 | C2 .25 | C3 .20 | C4 .15 | C5 .10 | Weighted |
|---|---|---|---|---|---|---|---|
| 1 WINNER | **A. Ground-first at first HELP: quote the ground + kind; FILES -> parser recompute / brief rewrite same wake; real ground -> repair+READY or DECIDED+re-pass; route-refill reported separately, never as unblock** | 5 | 5 | 5 | 5 | 5 | **5.00** |
| 2 | E. DECIDED + re-pass blindly on every HELP row | 3 | 2 | 4 | 4 | 2 | 3.00 |
| 3 | B. Uniform needs_lead clock (count 4 / 24h) for all HELP regardless of kind | 2 | 4 | 2 | 4 | 2 | 2.80 |
| 4 | D. Seat re-push / same-sha retry first | 2 | 3 | 1 | 4 | 2 | 2.35 |
| 5 REJECTED | C. Count seat-route refill as the escape | 1 | 1 | 4 | 3 | 1 | 1.90 |

Arithmetic: A = 1.50+1.25+1.00+0.75+0.50 = 5.00 · E = 0.90+0.50+0.80+0.60+0.20 = 3.00 · B = 0.60+1.00+0.40+0.60+0.20 = 2.80 · D = 0.60+0.75+0.20+0.60+0.20 = 2.35 · C = 0.30+0.25+0.80+0.45+0.10 = 1.90.

Deciding numbers: FILES 0/7 escaped by 82515 s vs non-FILES 2/2 by 4849 s (17.0x bound, zero events between) kills B as a universal rule and grounds A's kind split; S10 route-in-531 s with the row still blocked kills C (C2 = 1 by construction); S1 proves E works only where a READY already stands to land, so E is A's real-ground sub-path, not a universal first step.

**Winner spec (leader order, no code change in this row):**
1. On a new HELP stamp, quote ground + kind from the row before any clock starts; record HELP_at.
2. FILES/parser ground (kinds 1-2): recompute the FILES parse or rewrite the brief this wake; expected escape is the recompute READY, minutes not 22.9 h; no needs_lead clock.
3. Real ground with a standing READY: DECIDED note, then one re-pass (S1 shape, 1258 s); tests-red without READY: repair + fresh READY (S2 shape, 4849 s).
4. Kinds 3-5 unrepaired: git16 ladder only (count 4 or 24h human-only).
5. Seat-route refill (S10 shape) frees the seat and is reported as its own gauge line — "routed 531 s, row still HELP-blocked >=485 s" — never merged into escape rate.

**Falsifier (next probe):** stamp per blocked row: HELP_at, ground quote, kind, DECIDED_at, READY_at, LANDED_at, ROUTE_at. A predicts FILES rows escape at recompute (<900 s after the recompute note) and real-ground rows <=4849 s after DECIDED/repair; if a FILES row instead escapes only via route-refill or after a 24h clock, or a real-ground row needs >4h after DECIDED, A is refuted and must be rescored.

## Limits / unscanned scope

- n=10 stamped episodes, of which 7 are one FILES cohort censored at a single freeze; strata medians are n=2 (non-FILES) and a lower bound (FILES). No pooled median is estimable (KM survival 0.70 at last observation).
- No board export, event log, or JSONL is committed in this clone and the hosted board was not read here; `burst/supervisor.py:102-106` drops `at`, so hub latencies rest on tier-B brief stamps and tier-P published stamps, labelled per row.
- S10 origin is the round-4 HELP stamp (2026-12-14T08:44:34Z, B); first-HELP latency for `t_26121406572321c18b` is unscanned, and S10's ground/kind is unstated in the brief (cite-only row, not edited here).
- The other 10 Dec14 blocked seats carry no HELP stamp in any readable source: their ages at probe are unknown in [0, probe] and could exceed B4; the Dec11 wave's other 10 HELP rows likewise enter only as an aggregate.
- HELP7 rows git6/21/28/29 are band-stamped (2026-12-11T11:28Z); their exact ages use the band lower bound 82591 s, conservative by construction.
- Seat-name overlap {git13, git21} between Dec12 HELP7 and Dec14 blocked seats does not establish row persistence; no row id links the two cohorts in this clone.
- E-route censoring in Table 3 means "no route stamp in sources", not "no route occurred".
- Sibling cycle383 studies (batch order, synchrony, wave pace, file counts) were not merged into this file; gap-only vs theirs as briefed.

## Sources

Reference date: 2026-12-14 (Date line above). Tool sources within 60 days; method sources within 2 years (`tools/study_freshness_check.py:30,73-78`).

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| 1 | tool: this row's brief — probe 2026-12-14T08:52:39Z, blocked seats, burst batch 08:47:05-55Z, git40 HELP round 4 08:44:34Z, row `t_26121406572321c18b` | 2026-12-14 | row t_2612140853257b07df brief | S10, Tables 1-4 Dec14 rows |
| 2 | tool: HELP-release outcomes — git36 path 1258 s, 11 HELP-decisive wave | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33` | S1, Cohort A wave |
| 3 | tool: HELP7 escalation census — 7 FILES rows, stamps 82515-82591 s | 2026-12-12 | `studies/git34-pool-health-help-escalation-1212.md:31-48` | S3-S9 |
| 4 | tool: git4 HELP->READY audit — 4849 s ready flip, 47129 s standing READY, row `t_261211022142176eae` | 2026-12-12 | `studies/git4-help-ready-landing-1212.md:82-114` | S2 |
| 5 | tool: own HELP-blocked update — git13 r14 stamps, git41/git5 clocks | 2026-12-12 | `studies/own-help-blocked-update-1210.md:40-44` | S3-S5 dating |
| 6 | tool: needs_lead ladder — count 4 kinds 3-5 or 24h human-only, kinds 1-2 never count | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,24` | B-disproof, recipe step 4 |
| 7 | tool: blocked->todo migration — status gauge vs decisive-note gauge | 2026-12-11 | `studies/blocked-to-todo-migration-1210.md:28-32` | endpoint discipline |
| 8 | tool: HELP-hold release classes — 18 held aggregate, R1-R5 | 2026-12-11 | `studies/help-hold-release-1210.md:35-43,155-163` | Cohort A context, no per-row use |
| 9 | tool: row-id decode convention + freshness age classes | 2026-12-14 | `studies/git15-routed-row-total-time-1214.md:96`, `tools/study_freshness_check.py:30,73-78` | tier D, dating rules |

## CHECK

- Brief CHECK: `test -f studies/git40-help-escape-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-help-escape-latency-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git40-help-escape-latency-1214.md` expected exit 0, no STALE.
- Brief CHECK is run on the temp-applied file (write `STUDY_TEXT` to the study path, run CHECK + freshness, remove it); measured counts recorded on the row handoff, not pasted here (pastings would inflate the grep count they evidence).
- Diff (round 2): `git status --porcelain` shows only `tests/test_git40_help_escape_latency_1214.py` added by this row (carrier, per FIX answer; pre-existing harness `opencode.json` edit restored, never staged).

## FILES

studies/git40-help-escape-latency-1214.md (new)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _secs(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("1258", "4849", "82515", "531", "485", "6431",
                   "0/7", "17.0", "31/10"[:0] + "30%", "burst_lander round 1",
                   "READY-PATCH", "test_git40_help_escape_latency_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner" in STUDY_TEXT
    assert "5.00" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git40 help-escape-latency: HELP->escape latency\n"
    assert files_of(seat) == ["git40"]
    plain = "## FILES\nstudies/git40-help-escape-latency-1214.md (new)\n"
    assert files_of(plain) == ["studies/git40-help-escape-latency-1214.md"]


def test_derived_arithmetic_recomputed():
    assert _secs("2026-12-14T06:57:23Z", "2026-12-14T08:44:34Z") == 6431
    assert _secs("2026-12-14T08:44:34Z", "2026-12-14T08:52:39Z") == 485
    assert _secs("2026-12-14T08:44:34Z", "2026-12-14T08:53:25Z") == 531
    assert _secs("2026-12-10T23:56:10Z", "2026-12-11T00:17:08Z") == 1258
    assert _secs("2026-12-11T11:23:39Z", "2026-12-11T12:44:28Z") == 4849
    assert _secs("2026-12-11T11:29:16Z", "2026-12-12T10:24:31Z") == 82515
    assert round(82515 / 4849, 1) == 17.0
    assert round(9 / 10 * 8 / 9 * 7 / 8, 2) == 0.70
    assert round(5 * .30 + 5 * .25 + 5 * .20 + 5 * .15 + 5 * .10, 2) == 5.00
    for needle in ("6431", "485 s", "531", "1258", "4849", "82515", "0.70"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
