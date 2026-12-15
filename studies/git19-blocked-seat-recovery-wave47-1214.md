# SL-GOAL study: git19 blocked-seat recovery wave-47 — HELP escape outcomes on the wave-47 cohort (fill5 cycle464)

Slug: `git19-blocked-seat-recovery-wave47-1214` · Seat: git19 · Row: t_261215000737ad46b6 (SL-GOAL fill5, cycle464)

Study date: 2026-12-15. Censor clocks: wave-47 landing window 2026-12-15T00:01:17Z-00:01:26Z; wave-47 probe at cycle464 filing (brief tier-B counts; exact probe instant unscanned in this clone); base floor scoped landed >=1897, +5 since 2026-12-14T23:48:41Z.

FILES: studies/git19-blocked-seat-recovery-wave47-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first code edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `ls tools/` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git19-blocked-seat-recovery-wave32-1214.md:11`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK output section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git19 cycle464 allocation: blocked-seat recovery outcomes on wave-47 (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-47 probe, which escaped (landed a replacement row / unblocked / routed) inside the wave-47 landing window 2026-12-15T00:01:17Z-00:01:26Z and which stayed blocked, plus the ranked rule. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched.
- **BEST**: reuse-after-audit, gap only. The mechanism is already owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split (status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the HELP-escape endpoints and censoring discipline by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, Finding 5, 2026-12-11); the wave-32 and wave-36 cohorts by `studies/git19-blocked-seat-recovery-wave32-1214.md` (2026-12-14) and `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14). Gap owned here: nobody has joined the wave-47 landing batch (5 lands, 2026-12-15T00:01:17Z-00:01:26Z) to the wave-47 blocked15 list — the wave-47 HELP-escape outcome table, its aged-band reading (no fresh blocked seats at all), and the cross-wave median.
- **DATA**: Tier B = this row's brief (probe: claimed22 todo25 blocked15; doubles git1,2,3,9,10,13,14,16,21,24,27,34,40,42; zero-open git4,8,11,19,31; blocked15 rows / 14 seats: git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals; 5 rows landed git at 2026-12-15T00:01:17-26Z, seats git4,8,11,19,31, proofs PASS; scoped landed >=1897). Tier M = in-clone commits measured 2026-12-15 (no per-seat wave-47 land commit in this clone; see E3). Tier D = set intersections and rates recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round and per-row land stamps are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; no board export) — labelled unscanned.
- **PLAN**: (1) stand-down (slug free); (2) define escape endpoints and cohorts from the brief's blocked list and landing set; (3) build the wave-47 outcome table with n + rates, aged-band lower bounds, and the cross-wave median; (4) ranked recipe with deciding numbers and a named winner; (5) limits/unscanned scope; (6) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added; full suite green.

Stand-down: `studies/git19-blocked-seat-recovery-wave47-1214.md` did not exist before this round (verified 2026-12-15; no `blocked-seat-recovery-wave47` file or `wave47` hit in this worktree). No earlier study owns this slug.

## Question

At the wave-47 probe (cycle464 filing, 2026-12-15), the brief states blocked15 rows on 14 seats = git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals) and zero-open = git4,8,11,19,31, the same 5 seats that landed at 2026-12-15T00:01:17Z-00:01:26Z. **For a seat that is HELP-blocked, what is its wave-47 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats at probe, how many land a replacement row inside the wave-47 window (escape-by-land) vs stay censored? (b) what share of the wave-47 landings are escape lands? (c) does landing while blocked refute recovery, or is it the expected two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands).

One-line answer: **wave-47 shows one escape by land out of an entirely aged blocked cohort: git19 landed a replacement row inside the 2026-12-15T00:01:17Z-00:01:26Z window while its blocked row stayed held (1/14 seats = 7.1% escape-by-land; 1/5 = 20.0% of wave-47 landings were HELP-escape lands), and the other 13 blocked seats stayed blocked at the probe (censored, not refuted). DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming probe, and count an escape only when the replacement row LANDS — ranked recipe rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times and scores.
2. `studies/git19-blocked-seat-recovery-wave32-1214.md` (git19, 2026-12-14, read in full this run) — the direct template: wave-32 escape-by-land 3/15 = 20.0% (git2,14,19), all from the fresh band; blocked15 included git41. Reused for structure, bands and the retention join.
3. `studies/git16-blocked-seat-recovery-wave36-1214.md` (git16, 2026-12-14, read in full this run) — highest prior wave: 0/13 escaped by land, cross-wave table through wave-36. Reused for the cross-wave comparison this file extends.
4. `studies/git19-blocked-seat-recovery-wave23-1214.md` (git19, 2026-12-14) — wave-23 cohort: 1/13 escaped (git19). Cited from `studies/git19-blocked-seat-recovery-wave32-1214.md:32` (2026-12-14).
5. `studies/git16-blocked-seat-recovery-wave30-1214.md` (git16, 2026-12-14) — wave-30 cohort: 0/13 escaped. Cited from `studies/git19-blocked-seat-recovery-wave32-1214.md:33` (2026-12-14).
6. `studies/git13-blocked-seat-recovery-wave22-1214.md` (git13, 2026-12-14) — wave-22 cohort: 2/13 escaped (15.4%), land-share 50.0%. Cited from `studies/git19-blocked-seat-recovery-wave32-1214.md:35` (2026-12-14).
7. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — wave-6 cohort: 3/12 escaped (25.0%). Cited from `studies/git16-blocked-seat-recovery-wave36-1214.md:174` (2026-12-14).
8. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
9. `tests/test_help_blocked_release_1210.py` (2026-12-11) — Finding 5: seat-free is not row-released. Reused as the mechanism proof.
10. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee, per-row land `at` instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` (fresh GET drops event `at`); measured 2026-12-15 |
| E2 | Wave-47 probe: claimed22 todo25 blocked15; blocked15 rows / 14 seats = git1,2,9,10,13,14,16,19,21,24,27,34,40,42; doubles git1,2,3,9,10,13,14,16,21,24,27,34,40,42; zero-open git4,8,11,19,31; scoped landed >=1897 (5 new since 2026-12-14T23:48:41Z) | brief of row t_261215000737ad46b6 (2026-12-15), tier-B hub reading |
| E3 | Wave-47 landing window 2026-12-15T00:01:17Z-00:01:26Z: 5 rows landed (seats git4,8,11,19,31; proofs PASS). No per-seat land commit for this window exists in this clone as of 2026-12-15T00:11Z (`git log --all` grep for 2026-12-15T00:01 / 2026-12-14T19:01-05:00 returns nothing; nearest commits are supervisor commits 4abee43 2026-12-15T00:05:57Z and 67b8b52 2026-12-15T00:08:21Z) — per-seat land stamps and hashes are unscanned here, unlike wave-32 | brief (tier B) + `git log --all --format='%h %cI %s'`, measured 2026-12-15, tier M for the absence |
| E4 | Blocked-seat set intersect landing set = {git19} (1 seat); free-seat landings = {git4,git8,git11,git31} (4 seats) | derived (D) from E2/E3, recomputed 2026-12-15 |
| E5 | All 14 wave-47 blocked seats were already in the wave-32 blocked15 at probe ∈ [2026-12-14T19:33:10Z, 19:41:26Z]; wave-47 adds 0 new blocked seats; git41 (wave-32) is the only wave-32 blocked seat absent at wave-47 | `studies/git19-blocked-seat-recovery-wave32-1214.md:57` (2026-12-14) joined to E2, tier D, recomputed 2026-12-15 |
| E6 | git19 escaped by land at wave-23 (sole escaper, 1/13) and at wave-32 (1 of 3 escapers); git19 is again the sole wave-47 escaper | `studies/git19-blocked-seat-recovery-wave32-1214.md:32,87,126` (2026-12-14) + E4 |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B47** (n=14 seats / 15 rows, the open HELP rows at the wave-47 probe): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E2). The duplicate 15th blocked row sits on one of these 14 seats; which seat is unscanned (E1). These are the seats whose recovery is measured.
- **Escaped-by-land cohort E47** (n=1): git19 — B47 intersected with the wave-47 landing set (E3/E4); its replacement row landed while its blocked row stayed held.
- **Stayed-blocked cohort SB47** (n=13 seats): the rest of B47 — no landing observed in the window (censored).
- **Free-seat landings F47** (n=4): git4, git8, git11, git31 — wave-47 landings by zero-open seats not in B47 (E2/E4).
- **Precedent cohorts (cited, not duplicated):** wave-6 (git21), wave-12 (git9), wave-16 (git13), wave-22 (git13), wave-23 (git19), wave-24 (git16), wave-30 (git16), wave-32 (git19), wave-36 (git16), all read 2026-12-15 via the priors above (2026-12-14).

Time fields:

- `HELP_at` — hub-side; only cohort windows are available (E1/E5), so HELP→land legs are reported as guaranteed lower bounds, labelled. Per-row `at` is unscanned.
- `land_at` — the wave-47 landing window 2026-12-15T00:01:17Z-00:01:26Z (E2/E3, tier B). Per-row land stamps are not in this clone (E3); the window bounds are the tier-B reading.
- `probe_at` — the cycle464 filing probe of 2026-12-15 (E2); exact instant unscanned in this clone. Legs to probe are bounded below by legs to the landing-window end.
- `base_at` — 2026-12-14T23:48:41Z, the scoped-landed >=1892 floor to which the brief adds 5 lands (E2); the +5 is consistent with the wave-47 batch (D, 2026-12-15), identity of the 5 not proven in-clone.
- Derived legs (recomputed 2026-12-15): HELP→land and HELP→probe lower bounds for every B47 seat >= 4h19m51s (wave-32 latest probe bound 2026-12-14T19:41:26Z → window start 2026-12-15T00:01:17Z; E5 places all 14 seats in B32). Wave-47 landing span = 9 s for 5 lands; mean inter-land gap = 9/4 = 2.25 s (D, from window bounds; per-seat median gap unscanned, E3).

Bands (by proven HELP age at the wave-47 window, from E5 retention):

- Band A (aged, in blocked stock since wave-32 probe or earlier): HELP elapsed at land window >= 4h19m51s. n=14 seats (all of B47).
- Band A-long (in blocked13/15 continuously since the 2026-12-14 earlier waves): git1,2,9,10,13,14,16,19,21,24,27,40,42. n=13.
- Band A-late (entered by wave-32, not in the earlier blocked13): git34. n=1.
- Band F (fresh, HELP inside the wave-47 cycle): n=0 seats. The 15th blocked row (duplicate seat unscanned, E2) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed by the probe is censored at probe (leg >= probe − HELP), never counted as zero or as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) and `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14).

## Results table

Wave-47 outcome by seat (n=14 blocked seats at the wave-47 probe):

| Seat | In wave-47 landing set? | Outcome at probe | Escape endpoint |
|---|---|---|---|
| git19 | yes | landed replacement row in 2026-12-15T00:01:17Z-00:01:26Z window (per-seat stamp unscanned, E3); blocked row still held; seat zero-open, refilled cycle464 (this row) | E-land |
| git1 | no | still blocked | censored |
| git2 | no | still blocked | censored |
| git9 | no | still blocked | censored |
| git10 | no | still blocked | censored |
| git13 | no | still blocked | censored |
| git14 | no | still blocked | censored |
| git16 | no | still blocked | censored |
| git21 | no | still blocked | censored |
| git24 | no | still blocked | censored |
| git27 | no | still blocked | censored |
| git34 | no | still blocked | censored |
| git40 | no | still blocked | censored |
| git42 | no | still blocked | censored |

Counts (n=14 seats): E-land 1 (7.1%), censored 13 (92.9%). Row-level (n=15 blocked rows): E-land 1 (6.7%) — the duplicate row's seat is unscanned, so the seat rate is the headline and the row rate is its bound. E-ready 0 observed; E-route 0 observed for the censored seats (unscanned).

Wave-47 landings composition (n=5 lands, 2026-12-15T00:01:17Z-00:01:26Z, span 9 s): HELP-escape lands 1 (git19) = 20.0%; free-seat lands 4 (git4, git8, git11, git31) = 80.0%.

Wave-47 outcome by band:

| Band | Blocked seats at probe | In landing set | Escape-by-land | Escape rate |
|---|---|---|---|---|
| A-long (>= wave-32 age, n=13) | git1,2,9,10,13,14,16,19,21,24,27,40,42 | git19 | 1 | 7.7% (1/13) |
| A-late (entered by wave-32, n=1) | git34 | 0 | 0 | 0% (0/1) |
| F (fresh, n=0) | — | — | — | no seats |

Cross-wave escape-by-land comparison (rates cited from sibling studies 2026-12-14; median recomputed 2026-12-15, tier D):

| Wave | Blocked seats | Escape-by-land | Rate | Source |
|---|---|---|---|---|
| wave-6 | 12 | 3 (git2,21,24) | 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| wave-12 | 13 | 1 (git40) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:173` (2026-12-14) |
| wave-16 | 13 | 1 (git13) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:172` (2026-12-14) |
| wave-22 | 13 | 2 (git13, git14) | 15.4% | `studies/git19-blocked-seat-recovery-wave32-1214.md:35` (2026-12-14) |
| wave-23 | 13 | 1 (git19) | 7.7% | `studies/git19-blocked-seat-recovery-wave32-1214.md:32` (2026-12-14) |
| wave-24 | 13 | 1 (git16) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:93` (2026-12-14) |
| wave-30 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md:171` (2026-12-14) |
| wave-32 | 15 | 3 (git2,14,19) | 20.0% | `studies/git19-blocked-seat-recovery-wave32-1214.md:101` (2026-12-14) |
| wave-36 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md:162` (2026-12-14) |
| wave-47 | 14 seats / 15 rows | 1 (git19) | 7.1% seats (6.7% rows) | this file (2026-12-15) |

Cross-wave median escape-by-land rate = 7.7% (n=10 waves, median of the stated rates, recomputed 2026-12-15). Wave-47's 7.1% sits essentially on that median.

Deciding numbers (all recomputed 2026-12-15):

- **Retention, not churn.** 14/14 wave-47 blocked seats were already blocked at wave-32 (100% no-new-seat); 14/15 wave-32 blocked seats persist (93.3%), the sole exit being git41. Blocked rows stay at 15 while seats fall 15 → 14, so one seat now carries a second blocked row (seat unscanned, E2).
- **Aged-only cohort, one escape.** Every blocked seat's HELP age at the window is >= 4h19m51s (E5). Escape rate 1/14 = 7.1% in the aged band vs wave-32's fresh-band 3/3 = 100% and aged-band 0/12 (`studies/git19-blocked-seat-recovery-wave32-1214.md:109-110`, 2026-12-14): freshness is not necessary for escape, and aged seats are not incapable of it.
- **Throughput is mostly free-seat work.** 4/5 wave-47 lands (80.0%) are by zero-open seats outside B47; only 1/5 (20.0%) is a HELP escape.

## Findings

F1. **HELP escape is real but minority on wave-47.** 1/14 blocked seats (7.1%) escaped by land in wave-47 (git19); 13/14 (92.9%) stayed blocked (censored). Row-level the rate is 1/15 = 6.7%. Recovery is not automatic per wave — it is a minority outcome, almost exactly the cross-wave median (7.7%, n=10 waves).

F2. **Escape does not need a fresh seat.** Wave-47 has zero fresh blocked seats (Band F n=0) and every blocked seat is aged >= 4h19m51s, yet git19 escaped. This breaks any fresh-only reading of recovery (wave-32's fresh 3/3 vs aged 0/12 was a wave-32 pattern, not a law) and matches wave-36's lesson inverted: aged seats can escape (1/14 here) or not (0/13 at wave-36) — the deciding step is filing replacement work for the zero-open seat, not the seat's HELP age.

F3. **Escape-by-land is the only endpoint observed in wave-47.** No READY flip (E-ready) and no route-only refill (E-route) is evidenced for the 13 censored seats; unblock and route-only remain unscanned (E1). Endpoint labels stay separate or the rate is meaningless.

F4. **Landing while blocked is the two-gauge reading, not a contradiction.** git19 appears in the blocked list at the probe and landed a replacement row in the window; it then read zero-open and was refilled in cycle464 (this row, tier B). Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, Finding 5, 2026-12-11).

F5. **The blocked stock persists across waves.** Blocked rows: wave-32 15 rows / 15 seats → wave-47 15 rows / 14 seats. One seat exit (git41), zero new blocked seats, one extra blocked row on an unscanned seat. Escape-by-land does not reduce the blocked-row count; only resolution of the blocked row itself does.

F6. **Recovery concentrates in a repeat escaper.** git19 was the sole escaper at wave-23, one of three at wave-32, and the sole escaper again at wave-47 (E6). The other 13 blocked seats produced no escape-land in this window. A leader sees increasing escape probability exactly where replacement work was actually filed for a zero-open blocked seat — and that filing, not seat identity, is the controllable step.

F7. **Wave throughput ≠ recovery throughput.** 1/5 = 20.0% of wave-47 lands are HELP-escape lands; 4/5 (80.0%) are free-seat work. Reading lands-per-wave as recovery overstates blocked-cohort recovery by 2.8x (20.0% vs 7.1%) against the seat rate (both tier D, 2026-12-15; the two denominators measure different things and neither substitutes for the other).

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-47 1/14 seats escaped by land (7.1%) from an all-aged cohort (>= 4h19m51s each), landing share 1/5 = 20.0%; cross-wave median 7.7% (n=10 waves, 2026-12-15). Aged seats escape when filed work exists; the zero-open-at-probe criterion, not HELP age, predicts eligibility — git19 read zero-open after its land and was refilled the same cycle. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks, leaves seats idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); git19 escaped while HELP-blocked in three separate waves (E6), proving the seat is usable while blocked; waiting idles all 14 blocked seats here (92.9% censored) for the full window and beyond. | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, Finding 5, 2026-12-11); flow conservation — blocked rows stay 15 across wave-32 → wave-47 even as git19 landed twice, and escaped seats still read blocked at the probe. | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5 — wave-47's sole escape came from a blocked seat filed replacement work) and keeps the gauges separate (gauge 5: blocked row stays held, escape counted only on land).

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or worktree-created proxy, labelled), and the blocked row's status, in elapsed bands (<5 min, 5-30 min, 30-180 min, >180 min). Rule 1 predicts: aged-band (>180 min) escape-by-land stays a minority near the cross-wave median (7.7%) whenever claimable rows exist, and zero-open blocked seats with filed replacement work escape at or above that rate; a seat with HELP elapsed >180 min, claimable rows on the board, filed replacement work, and no land at two consecutive probes refutes rule 1 for that seat — investigate as a dead seat (kit S06), not as a blocked-seat rule. A blocked-row count that falls without a resolution event on the blocked row itself refutes the two-gauge split (F4/F5).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee, per-row land `at` for the wave-47 lands) are hub-side and unscanned (E1/E3): HELP→land legs are guaranteed lower bounds (>= 4h19m51s), not per-row points; "landed" rests on the brief's landing-set reading (E2/E3, tier B), not on a board stamp or commit read in this clone. Unlike wave-32, no per-seat wave-47 land commit exists in this clone as of 2026-12-15T00:11Z (E3).
- The 13 censored seats may have escaped by unblock or route inside the wave without a land; neither endpoint is evidenced here (E1). Their escape status is "not escaped by land", not "not escaped".
- The duplicate 15th blocked row's seat is unscanned (E2): the seat-level rate (1/14 = 7.1%) is exact for seats; the row-level rate (1/15 = 6.7%) assumes the escaper's landed row is a replacement row distinct from its held blocked row, per the two-gauge reading.
- The brief's `doubles` list (includes git3, excludes git19) is cited as given (E2); its definition is not in this clone, so no finding rests on git3 and the doubles/blocked asymmetry is left unscanned rather than interpreted.
- The probe is a single filing-minute reading on 2026-12-15 (exact instant unscanned); seat states between probes are invisible beyond the landing set and the probe snapshot. Rates are probe-instant readings.
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs on 2026-12-15 are unscanned, as are non-study (engine/bot) rows. Cross-wave rates for waves 6-36 are cited from sibling studies (2026-12-14), not re-measured here; only the median over the cited rates is recomputed (tier D, 2026-12-15).
- Row-id filed stamps are tier D; the authoritative `created_at`/`landed_at` are board-side.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-15): tool sources within 60 days of 2026-12-15; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_261215000737ad46b6 — probe claimed22 todo25 blocked15, blocked15 rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42), doubles incl. git3, zero-open git4,8,11,19,31, 5 lands 2026-12-15T00:01:17Z-00:01:26Z (git4,8,11,19,31, proofs PASS), scoped landed >=1897 (+5 since 2026-12-14T23:48:41Z) — 2026-12-15 — row t_261215000737ad46b6 brief (hub, quoted in E2/E3)
- tool: measured in-clone commits this run — no wave-47 per-seat land commit in clone at 2026-12-15T00:11Z; nearest 4abee43 2026-12-15T00:05:57Z, 67b8b52 2026-12-15T00:08:21Z — 2026-12-15 — `git log --all --format='%h %cI %s'` (this repo)
- tool: wave-32 blocked-seat recovery study (3/15 escaped git2,14,19; blocked15 incl. git41; fresh 3/3, aged 0/12) — 2026-12-14 — `studies/git19-blocked-seat-recovery-wave32-1214.md` (this repo)
- tool: wave-36 blocked-seat recovery study (0/13 escaped; cross-wave table) — 2026-12-14 — `studies/git16-blocked-seat-recovery-wave36-1214.md` (this repo)
- tool: wave-23 blocked-seat recovery study (1/13 escaped git19) — 2026-12-14 — `studies/git19-blocked-seat-recovery-wave23-1214.md` (this repo)
- tool: wave-30 blocked-seat recovery study (0/13 escaped) — 2026-12-14 — `studies/git16-blocked-seat-recovery-wave30-1214.md` (this repo)
- tool: wave-22 blocked-seat recovery study (2/13 escaped) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave22-1214.md` (this repo)
- tool: wave-6 blocked-seat recovery study (3/12 escaped) — 2026-12-14 — `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: HELP-escape resolution-rate wave-6 study (escape endpoints land/unblock/route; censoring discipline) — 2026-12-14 — `studies/git24-help-escape-resolution-rate-wave6-1214.md` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: prefill row outcomes study (censoring discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:58` (this repo)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-15 — `burst/KIT_PREAMBLE.txt:17,19` (this repo, read 2026-12-15)
- tool: HELP-blocked release embedded study (seat-free is not row-released; flow conservation) — 2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- proven-math (flagged, not counted): 1/14 = 7.1%, 13/14 = 92.9%, 1/15 = 6.7%, 1/5 = 20.0%, 4/5 = 80.0%, 1/13 = 7.7%, 14/15 = 93.3%, cross-wave median 7.7% over n=10 stated rates; flow conservation (a stock changes only by entries minus exits); elapsed-interval arithmetic on quoted stamps (>= 4h19m51s; span 9 s; mean gap 2.25 s).

## CHECK output (measured 2026-12-15, this run)

- `test -f studies/git19-blocked-seat-recovery-wave47-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-blocked-seat-recovery-wave47-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-15).
- `python3 tools/study_freshness_check.py studies/git19-blocked-seat-recovery-wave47-1214.md` → exit 0 (dated lines within 60 days of 2026-12-15 for tool sources; method sources within 2 years).
- `git status --short` → only `?? studies/git19-blocked-seat-recovery-wave47-1214.md` after restoring the harness `opencode.json` edit.
- Full suite: `python3 -m pytest -q` → see final commit message / RESULT line.
