# SL-GOAL study: git22 claimed-to-land cycle time wave-58 — 0/7 landed at probe (routing-out empties censored by mechanism, no median exists), refill 0/7 landed at freeze, censored >56.13-56.30 min (median lower bound 56.22 min), predecessor same-7 median filed->commit 23.97 min (fill7 cycle479)

Slug: `git22-claimed-to-land-cycle-time-wave58-1214` · Seat: git22 · Row: `t_2612150247474c2abb` (SL-GOAL fill7 cycle479; filed 2026-12-15T02:47:47Z by row-id decode, tier D)
Study date: 2026-12-15.

FILES: studies/git22-claimed-to-land-cycle-time-wave58-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, made by the harness to configure this session). It is not row work, is never staged or committed by this row, and is restored before the final status read (same handling as `studies/git22-claimed-to-land-cycle-time-wave55-1214.md:8`, 2026-12-15).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout 2026-12-15: `ls tools/` holds only `study_freshness_check.py`, so the door path does not exist here, per in-tree precedent (`studies/git22-claimed-to-land-cycle-time-wave55-1214.md:12`, 2026-12-15). The note ships inside the deliverable; no door pass is claimed, and no separate gates file is created in the repo because the brief allows only this one new study file.

- **ASKS**: one dated-source study answering the fill7-cycle479 git22 allocation: claimed->land cycle time on the wave-58 cohort — the 7 seats emptied by routing-out/lease-expiry with no git landing since BASE (git22,23,25,26,28,29,30; limit100-verified, brief tier B), read at probe claimed42/todo1/blocked15 with zero-open exactly those 7 seats and scoped landed >= 2009 (1 new since 2026-12-15T02:37:43Z: git24 at hub 2026-12-15T02:45:49Z, seat still covered). No still-covered exclusion is named for the 7 emptied seats, so the probe-emptying slice is 7/7 of the cohort at probe. The other six fill7-cycle479 facets (git23 verdict ordering, git25 seat pace, git26 squash share, git28 seat claim-age distribution, git29 FIX->READY->LANDED, git30 FIX->LANDED recovery) own their own legs — cited, never duplicated. Deliverable is this one new file; no engine/bot code, no other study touched.
- **BEST**: reuse-after-audit, two-cohort split. This seat's house form (`studies/git22-claimed-to-land-cycle-time-wave55-1214.md`, 2026-12-15) owns the band bins (A<20, B 20-60, C 60-120, D 120-200, E>=200 min), the widest-empty-interval read and the carried-constant test; the routing-out censoring form is owned by `studies/git5-claimed-to-land-cycle-time-wave48-1214.md` (2026-12-15: probe-emptying cohort 0 landings vs refill cohort measured, never pooled) and `studies/git28-seat-claim-age-distribution-wave54-1214.md` (2026-12-15: landed n=0 routing-out probe, scoped reconciliation). Gap owned here: no wave-58 filed->commit distribution exists in-clone, and this cohort is not a landing train at all — the 7 emptied seats landed no git at the probe (tier B), and the 7 refill rows filed 2026-12-15T02:47:47-57Z have 0/7 landing commits in the full `--all` scan at HEAD, so their cycles are right-censored lower bounds (>56.13 min at freeze), not points. The predecessor legs for exactly these 7 seats (wave-57 train, median 23.97 min, one filing-batch outlier) are the comparator, priced this run and never pooled with the censored refill legs. DECIDED: the wave-58 probe instant is bracketed, never pointed — [2026-12-15T02:45:49Z, 2026-12-15T02:47:47Z], hub-read git24 land to earliest refill filing (118 s), tier B/D; BASE's stamp is NIC in-clone and the routing-out attribution stays tier B (the wave-42/wave-54 tension, Limits).
- **DATA**: measured 2026-12-15 in this checkout, stdlib only, no network. HEAD is `535812e` (committer 2026-12-14T22:44:05-05:00 = 2026-12-15T03:44:05Z), and its first-parent ancestry after the wave-57 train close (2026-12-15T02:31:25Z) carries, before the probe bracket closes, only Feed `59f18ce` at 02:39:30Z and the git24 singleton `00e5b8f` at 02:43:45Z — 0 commits for any of the 7 emptied seats. The 7 refill branches `burst/t_2612150247*` in-clone decode to filings 2026-12-15T02:47:47-57Z (10 s span; this row is the 02:47:47 branch, seat git22 by the brief allocation; the other six seats' branch mapping is NIC). A `git log --all` scan (3274 objects, this run) finds 0 subjects matching wave58, cycle479 or any `t_2612150247*` row id. Filing times are tier-D row-id decodes; landed-commit times are tier-C committer times converted from -05:00 to UTC; the git24 hub instant 2026-12-15T02:45:49Z and the scoped stamp 2026-12-15T02:37:43Z are tier B from the brief (E2). Claim instants and per-row hub seconds are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore` keeps `.superleader/` out of the repo), so filed->commit (tier D->C) is the primary measured quantity where a commit exists, and the refill legs are reported only as right-censored lower bounds at the HEAD freeze.
- **PLAN**: (1) stand-down, confirm slug free and brief CHECK red on the absent file (measured 2026-12-15: file absent, `ls studies/ | grep -c wave58` = 0); (2) read this seat's wave-55 form, the wave-48 two-cohort form and the wave-54 routing-out form; (3) separate the two cohorts the brief words together — probe-emptying (7 seats, 0 landings since BASE tier B) vs refill (7 rows filed 02:47:47-57Z tier D); (4) re-scan `--all` for wave58/cycle479 commits at HEAD and price the refill legs as censor brackets; (5) price the predecessor legs (same 7 seats, wave-57 train) and the git24 singleton as comparators, banded A-E and <1h/1-4h/>4h, never pooled; (6) reconcile scoped >=2008 -> >=2009 (+1) against the singleton; (7) carried-constant test (60/75/170/201) on the predecessor points and on the censor bounds, labelled separately; (8) ranked recipe with deciding numbers; (9) limits/unscanned scope; (10) checker runs the brief CHECK + freshness + full suite, then commit only this file by explicit path.
- **DONE-10/10**: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads/gaps, censored counts beside every point count), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-15); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; `git status --porcelain` shows only this file added (pre-existing harness `opencode.json` edit never staged); full suite green with pass count on the RESULT line.

Stand-down: `studies/git22-claimed-to-land-cycle-time-wave58-1214.md` did not exist before this round and `ls studies/ | grep -c wave58` returns 0 (measured 2026-12-15), so no landed wave-58 predecessor exists in this clone to duplicate. This seat's prior claimed-to-land files own wave-9, wave-21, wave-29, wave-44, wave-50b, wave-53 and wave-55 only (`studies/git22-claimed-to-land-cycle-time-wave55-1214.md:20`, 2026-12-15). The sibling fill7 facets are in flight on their own rows at scan (their `burst/t_2612150247*` branches exist in-clone, all still at HEAD `535812e`, no cycle479 commits yet, measured this run); their per-row legs are NIC here and are cited as owners, not duplicated. Gap-only against the prior fills: this file adds only wave-58's own censoring read (0/7 probe-emptying landings, 0/7 refill landings at freeze), the same-7-seat predecessor distribution, and the +1 scoped reconciliation; every earlier wave's number is quoted, not re-derived, except the predecessor legs and singleton recomputed for placement in E5/E6.

## Question

The brief records that 7 seats were emptied by routing-out/lease-expiry with no git landing since BASE (git22,23,25,26,28,29,30; proofs/limit100-verified), triggering this fill7 cycle479 refill; at probe the board read claimed42/todo1/blocked15 and every cohort seat read zero-open. **Claim-to-landed** = claimed -> LANDED, the true cycle. Claim instants are hub-side and NIC in this clone, and at the probe the emptied seats' claims left by routing-out, not by landing — so this study measures filed->commit (tier D -> tier C) only where a commit exists, prices the predecessor legs of the same 7 seats, and reports the refill legs as right-censored lower bounds — not one median. **What did the wave-58 rows' cycles actually measure (n + medians/rates, landed and censored counts beside each other), does this pass repeat wave-48's two-cohort censoring or wave-55's zone-less landing train, and what rule should a lead apply at the next pass?**

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the censoring rule: a lead who quotes a wave-58 "median cycle" from the predecessor legs, or reads the routing-out empties as resolved claims, manufactures landings the brief says did not happen — and mis-routes the next pass.

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git5-claimed-to-land-cycle-time-wave48-1214.md` (git5, 2026-12-15) — the two-cohort split this file reuses: probe-emptying cohort (0 landings since BASE, cycle unmeasurable by construction) vs refill cohort (filed->commit measurable once commits exist, censored rows as brackets, never pooled); its freeze-time n=0 expired when commits arrived (4/6 by 2026-12-15T01:43:42Z).
2. `studies/git7-claimed-to-land-cycle-time-wave48b-1214.md` (git7, 2026-12-15) — the censored-remainder form: landed-subset median labelled provisional while any cohort row is censored past the landed maximum; a full-cohort median that can only move up is not quoted as a point.
3. `studies/git28-seat-claim-age-distribution-wave54-1214.md` (git28, 2026-12-15) — the routing-out probe with landed n=0 at the probe, scoped-increment reconciliation (+14/+1 = train sizes 6+8 then 1), and the companion-instant bracket discipline for a tier-B instant with an unstated antecedent.
4. `studies/git22-claimed-to-land-cycle-time-wave55-1214.md` (git22, 2026-12-15) — this seat's house form: n=8, median 21.38 min, spread 0.27 min, widest empty interval 0.12 min (no zone), carried constants 60/75/170/201 firing 0/8. Its cohort rows are the cycle472 landings whose seats (except git28) reappear as wave-58's predecessor legs.
5. `studies/git22-claimed-to-land-cycle-time-wave53-1214.md` (git22, 2026-12-15) — n=8, median 26.52 min, widest empty interval 0.10 min (no zone), the degenerate case wave-55 repeated.
6. `studies/git18-seat-claim-age-distribution-wave57-1214.md` (git18, 2026-12-15) — the intervening train that landed these 7 seats' predecessor rows: Basis B median 77.60 min at n=25, train 2026-12-15T02:29:14-02:31:25Z, commit->hub bracket [148, 402] s; its per-row table prices the 7 predecessor legs quoted here as comparators.
7. `studies/git11-claimed-to-land-cycle-time-wave60-1214.md` (git11, 2026-12-15) — the next train after the wave-58 probe: n=25, median 30.90 min, train 2026-12-15T02:58:55-02:59:52Z, scoped landed >=2034; it landed rows filed 02:27-02:39Z while the wave-58 refill rows (filed 02:47:47-57Z) sat unlanded (F5).
8. `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` (git22, 2026-12-15) — n=10, median 91.42 min, widest empty interval 40.10 min; the earlier "no git landing since BASE" cohort whose BASE attribution was priced as vacuous when BASE postdates the train.
9. `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14) — three-clock split; -05:00 committer-offset trap (5 h if unconverted).
10. `burst/supervisor.py:32-34,93-94,102-106` (re-read 2026-12-15) — `IDLE_S`/`AGENT_S`; claim POST stamps nothing; `notes_of` keeps only `{by, note}` and drops event `at`.
11. `tools/study_freshness_check.py` (read 2026-12-15) — dated-source age classes: tool/data sources within 60 days, method sources within 2 years of the reference date.

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore` excludes `.superleader/` (verified this run) |
| E2 | Wave-58 refill trigger: 7 seats emptied by routing-out/lease-expiry with no git landing since BASE (git22,23,25,26,28,29,30; limit100-verified); at-probe claimed42/todo1/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open exactly those 7 seats; scoped landed >= 2009 (1 new since 2026-12-15T02:37:43Z: git24 02:45:49Z, seat still covered); blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals | brief of row `t_2612150247474c2abb` (fill7 cycle479, 2026-12-15), tier B; probe instant bracketed [02:45:49Z, 02:47:47Z] DECIDED (STUDY note) |
| E3 | Between the wave-57 train close (2026-12-15T02:31:25Z) and the probe bracket close, first-parent carries only Feed `59f18ce` 02:39:30Z (non-row) and git24 singleton `00e5b8f` 02:43:45Z — 0 commits on any of the 7 emptied seats; HEAD is `535812e` at 2026-12-15T03:44:05Z | `git log --first-parent HEAD`, measured 2026-12-15 in-clone, tier C/M |
| E4 | Refill filings (tier D): 7 branches `burst/t_2612150247*` decode to 2026-12-15T02:47:47Z (this row, git22) through 02:47:57Z, 10 s span, one per emptied seat by the brief allocation; the other six branch-to-seat pairings are NIC (branch names carry timestamps only). `git log --all` (3274 objects) finds 0 wave58 / cycle479 / `t_2612150247*` subjects at HEAD | row-id decode + `git for-each-ref` + `git log --all`, measured 2026-12-15 |
| E5 | Predecessor legs, same 7 seats, last commit each at/before the probe (wave-57 train, tier D->C): git29 1429 s / 23.82 min, git22 1431 / 23.85, git26 1435 / 23.92, git30 1438 / 23.97, git23 1442 / 24.03, git25 1446 / 24.10, git28 2043 / 34.05; median 23.97 min (git30), mean 25.39 min, spread 614 s; the six cycle475 rows cluster 23.82-24.10 (17 s spread) and git28 (cycle474, filed 601-607 s earlier) sits alone after a 597 s gap | derived this run from `git log --first-parent` subjects + row-id decode (E3); cross-checked against `studies/git18-seat-claim-age-distribution-wave57-1214.md:59-66` (2026-12-15) |
| E6 | Git24 singleton (the scoped +1): row `t_261215020717ef3f15` filed 2026-12-15T02:07:17Z (tier D), commit `00e5b8f` 02:43:45Z (tier C) — filed->commit 2188 s / 36.47 min; brief hub instant 02:45:49Z (tier B) — filed->hub 2312 s / 38.53 min, commit->hub 124 s. Seat still covered at probe (tier B), so excluded from the zero-open cohort, never pooled | commit subject + E2 window, derived this run |
| E7 | Neighbour trains: wave-57 train 2026-12-15T02:29:14-02:31:25Z (n=25, priced in prior-work item 6), singleton 02:43:45Z (n=1, E6), wave-60 train 02:58:55-02:59:52Z (n=25, priced in prior-work item 7), then trains opening 03:13:53Z and 03:28:55Z — all landed rows filed <= 2026-12-15T03:08:56Z while the wave-58 refill rows stayed unlanded at HEAD. Train-open gaps: wave-57 open -> singleton 871 s; singleton -> wave-60 open 910 s | `git log --first-parent HEAD`, measured 2026-12-15, tier C/M; wave-57/wave-60 pricing quoted, not re-derived |
| E8 | Scoped reconciliation: wave-57 >=2008 (`studies/git18-seat-claim-age-distribution-wave57-1214.md:15`, 2026-12-15) -> wave-58 >=2009 (E2) is +1, exactly the git24 singleton (E6), the only row commit for a non-cohort seat in (02:31:25Z, probe] tier M (Feed `59f18ce` is non-row). Wave-60 >=2034 (prior-work item 7) is a further +25 = its train size | tier B floors (E2) + tier M train sizes (E3/E7), count-level only |

## Method

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub-stated, NIC = not in clone):

- **Wave identity (tier B+M, DECIDED in STUDY note):** the brief's 7 emptied seats are matched seat-first against first-parent commits at HEAD. No landing train for them exists at the probe: the last commit on any of the 7 seats at/before the probe bracket is its wave-57-train landing (E5), and between that train's close (02:31:25Z) and the probe bracket the only row commit is the still-covered git24 singleton (E3/E6). The brief's routing-out attribution and "no git landing since BASE" stay tier B — BASE's stamp is NIC, so whether BASE precedes or follows the wave-57 train is unscanned (Limits); the tier-M fact priced here is the empty interval (02:31:25Z, probe] with 0/7 seat commits.
- **Probe-emptying cohort (tier B, n=7 seats):** git22,23,25,26,28,29,30 emptied by routing-out/lease-expiry, landed no git since BASE (tier B, limit100-verified), zero-open at probe. Their claims left by routing, not landing, so they carry **no resolution age**: cycle time n=0 measurable, reported as censored-by-mechanism, never as 0 min and never pooled with the refill legs (prior-work item 1).
- **Refill cohort (primary, tier D+M, n=7 rows / 7 seats):** the replacement rows filed 2026-12-15T02:47:47-57Z, one per emptied seat (E4). Landed in-clone at the HEAD freeze: **0/7** (3274-object `--all` scan, 0 wave58/cycle479 subjects). Every refill leg is therefore right-censored: filed->commit > (HEAD committer 03:44:05Z − filed), a lower bound that only grows. This row (git22, filed 02:47:47Z) is the known pairing; the other six pairings are NIC and are priced as a filed-age range, never assigned to seats.
- **Predecessor cohort (comparator, tier M+D, n=7 points):** the same 7 seats' last landings at/before the probe — the wave-57-train legs in E5 (six cycle475 rows filed 02:07:12-23Z + git28's cycle474 row filed 01:57:05Z). Priced as a comparator for what these seats' cycles looked like at their last resolution, and as the backwards test for carried constants; never pooled with the censored refill bounds.
- **Singleton (tier B+M, n=1, excluded):** git24 `00e5b8f` (E6) — the scoped +1, seat still covered. Quoted for the reconciliation and as a hub-clock point; excluded from every cohort number.
- **Replacement rows are the refill cohort, not observations beyond it:** their ages at probe are filing ages (<=118 s at the bracket close for this row), and at freeze they are censor bounds (E4). No claim instant exists for any of them (E1).

Time fields and their tiers (fixed before results, per prior-work items 1, 2 and 9):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second.
- **Landed-commit (tier C):** git committer time converted to UTC. Offsets here are -05:00, so an unconverted reading is 5 h wrong. Author==committer on the predecessor and singleton commits (E5/E6 subjects are squash landings, verified in-clone).
- **Hub landing instant (tier B point, singleton only):** 2026-12-15T02:45:49Z for git24 (E6). No hub window is relayed for the 7 emptied seats (they landed nothing), so no filed->hub interval exists for the cohort — the wave-55-style bracket has no carrier here.
- **Probe instant (tier B/D bracket, DECIDED):** [02:45:49Z, 02:47:47Z]. Ages at probe are stated only as brackets under this reading, and no cohort number depends on a point inside it.
- **Claim instant:** NIC in this clone (E1); filed->commit is reported as the measured upper bound on claim->commit where a commit exists, and as a right-censored lower bound where it does not.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')`, the wave-55/wave-60 method, reproducible from the per-row tables below. Censored bounds are never averaged with points.

Bands, fixed before results:

- **Board age** = landing commit − filed stamp, minutes; the measured upper bound on claim->landed for landed rows.
- **House bins (wave-44 form):** A <20, B 20-60, C 60-120, D 120-200, E >=200 min. Fast/slow cut 60 min; fast = <=60 min.
- **Filing-age bands:** <1 h / 1-4 h / >4 h, quoted beside the bins for landed rows only.
- **Filing batch:** rows grouped by tier-D filing minute (predecessor: 01:57Z n=1 + 02:07Z n=6; refill: 02:47Z n=7).
- **Empty intervals:** gaps between successive sorted board ages of landed rows; the widest is this pass's no-land zone, re-read per wave, never carried. A zone is adoptable as a re-read cut only after a second pass confirms an edge with >=2 fast rows (wave-44 rule). A single-row outlier above a gap is a batch artefact until a second pass prices it (prior-work items 1-2).
- **Carried constants:** every re-route number a prior wave published (60, 75, 170, 201 min), each tested against the predecessor points and, separately labelled, against the refill censor bounds.
- **Censoring:** a row with no landing commit at freeze is reported as "> X" and never pooled with points; a cohort median over a censored remainder is a lower bound, quoted as such (prior-work item 2).

## Results

### Per-row table 1 — predecessor legs, same 7 seats (wave-57 train, n=7 points; board age = commit − filed, tiers D/C)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, sha, UTC) | Board age (min) | Band |
|---|---|---|---|---:|---|
| git22 | `t_261215020712ebf4b7` | 2026-12-15 02:07:12 | 2026-12-15 02:31:03 `65ad0f6` | 23.85 (1431 s) | B |
| git23 | `t_261215020716948f85` | 02:07:16 | 02:31:18 `9cb017d` | 24.03 (1442 s) | B |
| git25 | `t_261215020719d3b1f6` | 02:07:19 | 02:31:25 `64c3f6b` | 24.10 (1446 s) | B |
| git26 | `t_261215020720abf8bc` | 02:07:20 | 02:31:15 `9e7d962` | 23.92 (1435 s) | B |
| git28 | `t_261215015705ee0e85` | 01:57:05 | 02:31:08 `6f815c2` | 34.05 (2043 s) | B |
| git29 | `t_26121502072280e5bd` | 02:07:22 | 02:31:11 `d0a9995` | 23.82 (1429 s) | B |
| git30 | `t_261215020723f7dba7` | 02:07:23 | 02:31:21 `e4c4ec5` | 23.97 (1438 s) | B |

Commit span 22 s (02:31:03-25Z) inside the 131 s wave-57 train; filing window 638 s (01:57:05-02:07:23Z), of which the six cycle475 filings span 11 s. Cross-checks against prior-work item 6's per-row table (2026-12-15): identical to the second on all 7 rows.

### Per-row table 2 — refill cohort at freeze (n=7 rows, 0 landed, censored; tier D filings, HEAD tier M)

| Refill branch (row id) | Filed (D, UTC) | Landing commit at HEAD `535812e` | Filed->commit at freeze (lower bound) |
|---|---|---|---:|
| `t_2612150247474c2abb` (this row, git22) | 2026-12-15 02:47:47 | — none in 3274-object `--all` scan | >3378 s (>56.30 min) |
| `t_261215024749956edf` | 02:47:49 | — none | >3376 s (>56.27 min) |
| `t_261215024751374203` | 02:47:51 | — none | >3374 s (>56.23 min) |
| `t_26121502475283a997` | 02:47:52 | — none | >3373 s (>56.22 min) |
| `t_26121502475459521c` | 02:47:54 | — none | >3371 s (>56.18 min) |
| `t_261215024756cf1a97` | 02:47:56 | — none | >3369 s (>56.15 min) |
| `t_261215024757fa3e2b` | 02:47:57 | — none | >3368 s (>56.13 min) |

Freeze = HEAD `535812e` committer 2026-12-15T03:44:05Z (tier M). Seat pairings other than this row's are NIC (E4). Non-row `outbox` objects dated after HEAD exist in `--all` and are not landing commits; they are excluded from the freeze (Limits).

### Probe-emptying cohort (tier B, n=7 seats, 0 landed — no points exist)

| Quantity | Value | Source |
|---|---|---|
| Emptied seats (zero-open at probe) | git22,23,25,26,28,29,30 (7/7 of cohort) | brief (tier B, E2) |
| Mechanism | routing-out/lease-expiry, no git landing since BASE (limit100-verified) | brief (tier B, E2); BASE stamp NIC |
| Tier-M corroboration | 0 commits on any of the 7 seats in (2026-12-15T02:31:25Z, probe] | first-parent scan (E3) |
| Measurable claim->land legs | **0/7** — median NIC, no band split quoted | E1 + E2 |
| Blocked15 ∩ zero-open7 | 0/7 seats (blocked14 list disjoint from the 7) | tier B lists joined this run |
| Doubles14 ∩ zero-open7 | 0/7 seats | tier B lists joined this run |

Probe mix (tier B): claimed42/todo1/blocked15 = 58 rows (72.4% / 1.7% / 25.9%, recomputed this run). Unlike wave-51's 8/25 blocked-overlap empties, wave-58's 7 emptied seats are clean of both the blocked and doubles lists as relayed — a routing read needs no blocked discount, and n=7 must not be generalised into a rate.

### Distribution (predecessor points; refill bounds never pooled beside them)

| Cohort | n landed / n total | Min | p25 | Median | p75 | Max | Mean | Spread | Fast (<=60) | Bands A/B/C/D/E |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **Predecessor, same 7 seats (this run)** | **7/7** | **23.82** | **23.85** | **23.97** | **24.10** | **34.05** | **25.39** | **10.23 min (614 s)** | **7/7** | **0/7/0/0/0** |
| Predecessor, cycle475 cluster only (6 seats excl. git28) | 6/6 | 23.82 | — | 23.94 | — | 24.10 | 23.94 | 0.28 min (17 s) | 6/6 | 0/6/0/0/0 |
| Wave-57 train, all seats (`studies/git18-...wave57-1214.md:68`, 2026-12-15) | 25/25 | 23.82 | 24.10 | 77.60 | 78.40 | 217.58 | 76.17 | 193.76 | 8/25 (20-60 band) | 0/8/14/1/2 (their basis) |
| Wave-55 (`studies/git22-...wave55-1214.md:107`, 2026-12-15) | 8/8 | 21.17 | 21.25 | 21.38 | 21.43 | 21.43 | 21.35 | 0.27 | 8/8 | 0/8/0/0/0 |
| Wave-60 train (`studies/git11-...wave60-1214.md:127`, 2026-12-15) | 25/25 | 19.28 | 21.48 | 30.90 | 31.36 | 32.02 | 26.67 | 12.73 | 25/25 | 5/20/0/0/0 |
| **Wave-58 refill (this run, censored)** | **0/7** | **>56.13 (LB)** | — | **>56.22 (LB)** | — | **>56.30 (LB)** | — | **10 s filing span** | **unclassified (bounds have not crossed 60)** | — |
| **Wave-58 probe-emptying (this run, tier B)** | **0/7 landed** | — | — | **NIC** | — | — | — | — | — | — |

Rates for the predecessor points: <1 h 7/7 = 100.0%; 1-4 h 0/7; >4 h 0/7. For the refill cohort at freeze: landed rate 0/7 = 0.0%, censored 7/7 = 100.0%; every lower bound (56.13-56.30 min) is still below the 60-min cut at HEAD — the earliest-filed row reaches 3600 s at 2026-12-15T03:47:47Z, 222 s after the freeze — so no refill row is fast-classified and none is slow-classified at freeze. The full-cohort filed->commit median, when the rows land, can only be **>=** the 56.22-min lower bound (all 7 bounds already exceed the predecessor median 23.97 by >=32.16 min); quoting any point median now would be invented (prior-work item 2).

### Filing batches set the predecessor cluster; the outlier is a filing gap (n=7 points)

| Filing batch (tier D) | Seats (n) | Board ages (min) | Median (min) | Within-batch spread |
|---|---|---|---:|---:|
| 2026-12-15 01:57Z (cycle474) | git28 (1) | 34.05 | 34.05 | — (singleton) |
| 2026-12-15 02:07Z (cycle475) | git22,23,25,26,29,30 (6) | 23.82-24.10 | 23.94 | 0.28 min (17 s) |

The 6-row cluster's spread (17 s) is bounded by construction at <= 11 s filing span + 22 s commit span; the cohort spread (614 s) is entirely the git28 filing gap. Widest empty interval: **24.10 -> 34.05 min (9.95 min, 597 s)**, between git25 (cluster top) and git28 (singleton) — it re-expresses the measured 607 s filing gap 01:57:05Z -> 02:07:12Z (no predecessor row was filed between), minus commit-order jitter. Its fast side holds n=6, its slow side n=1, so under the wave-44 adoption rule (>=2 fast rows on the edge + a second confirming pass) it stays a candidate batch gap, not an adopted cut — the mirror of wave-48's git32 straggler, where the outlier was commit-side (828 s) instead of filing-side (prior-work item 1). Zone widths across waves remain wave-local (wave-55: 0.12; wave-60: 8.50 filing-gap; wave-53: 0.10; wave-50b: 40.10 min), and this 9.95-min gap is a ninth distinct width at a ninth position.

### The carried-constant test (points and censor bounds, labelled separately)

| Carried constant | Source (dated) | Fires on predecessor points (n=7) | Fires on refill bounds at freeze (n=7) | Reading |
|---|---|---|---|---|
| 60-min slow cut | git5 wave-6, 2026-12-14 | 0/7 (max 34.05, 25.95 below) | 0/7 crossed (max LB 56.30, 3.70 below; earliest crossing 03:47:47Z unscanned) | No classification either side of the censor |
| 75-min pooled mid-zone | git11 wave-8, 2026-12-14 | 0/7 | 0/7 crossed | — |
| 170-min re-route floor | git5 wave-6 rule 1, 2026-12-14 | 0/7 | 0/7 crossed | — |
| 201-min re-route threshold | git11 wave-8 F5, 2026-12-14 | 0/7 | 0/7 crossed | — |

In the other direction, a predecessor-fitted zero-re-route constant (>34.05 min) is already refuted by the refill bounds: all 7 refill rows exceed it uncensored (LB >56.13 min) and none has landed, so that constant would have re-routed the whole refill cohort before any landing pass could price it. The zero-re-route constant stays wave-local — a number not to store. Seat identity carries nothing either: seat git22 priced 23.85 min on its predecessor leg (E5), 21.40 min on wave-55 (`studies/git22-...wave55-1214.md:95`, 2026-12-15) and 26.53 min on wave-53 (same source chain), while its refill leg is censored at >56.30 min — the pass moved every time.

### Passed over by three later trains (observed order only, n=7 refill rows)

The wave-60 train opened 2026-12-15T02:58:55Z — 668 s after the earliest refill filing — landing 25 rows filed 02:27:51-02:39:38Z (`studies/git11-...wave60-1214.md:91-119`, 2026-12-15); trains opening 03:13:53Z and 03:28:55Z then landed further rows filed up to 03:08:56Z (E7). At the HEAD freeze (03:44:05Z) the 7 refill rows filed 02:47:47-57Z had sat through all three train opens (>56.13 min each) without landing. No filing-minute or age rule at any of those probes separates the landed rows from the sat-through rows (the landed trains' youngest filings, 03:08:16Z+, are *younger* than the refill filings) — the pass is age-blind at this scale, as on wave-55 and wave-60 (prior-work items 4, 7); mechanism unscanned (E1). Spearman rho on the predecessor legs (filing order vs commit order, n=7, this run, derived) = +0.536, driven by git28's 607 s-earlier filing; with 6/7 ages inside 17 s the ranks are jitter and no ordering claim is made beyond "not monotone inside the cluster".

### Seat gaps and the singleton hub leg

| Leg | Value | Carriers |
|---|---|---|
| Git22 predecessor commit -> own refill filing | 1004 s (02:31:03Z -> 02:47:47Z, tier M/D) | `65ad0f6` + this row's decode (E4/E5) |
| Other 6 seats' predecessor commit -> refill filing (bracket, pairing NIC) | [984, 1014] s — earliest possible pairing of the 02:47:49-57Z filings against the 02:31:03-25Z commits | E4/E5 stamps, this run |
| Train-open cadence this run | 871 s (wave-57 open -> singleton), 910 s (singleton -> wave-60 open) | E7 |
| Git24 singleton filed->hub / commit->hub (tier B point) | 2312 s / 124 s — inside the wave-57 commit->hub bracket [148, 402] s scale and wave-55's [109, 150] s family (`studies/git22-...wave55-1214.md:53`, 2026-12-15) | E6 |

The git22 seat gap (1004 s) is one cadence step (871-910 s train-open gaps this run, E7) plus ~100 s — the refill arrived at the next pass scale, not after a stall. The bracketed range for the other seats ([984, 1014] s) is the same scale; no per-seat point is quoted where the pairing is NIC.

## Findings

F1. **Wave-58 has two cohorts and neither carries a point median at freeze.** The probe-emptying cohort (7 seats) left by routing-out/lease-expiry with 0 landings since BASE (tier B, limit100-verified; tier-M corroboration 0/7 seat commits in (02:31:25Z, probe]) — its claim->land legs are censored by mechanism, n=0 measurable. The refill cohort (7 rows filed 02:47:47-57Z) has 0/7 landing commits in the 3274-object `--all` scan at HEAD `535812e` (2026-12-15T03:44:05Z) — its legs are right-censored lower bounds >56.13-56.30 min, median LB 56.22 min. Pooling either cohort into a "wave-58 median" manufactures landings; the wave-48 two-cohort split (prior-work item 1) is the governing form.

F2. **The scoped +1 reconciles exactly, and the singleton is excluded by its seat state.** Scoped landed >=2008 (wave-57) -> >=2009 (wave-58) is +1 (tier B, E8); tier M finds exactly one row commit in the interval — git24 `00e5b8f` (filed->commit 36.47 min, filed->hub 38.53 min, commit->hub 124 s) — plus one non-row Feed commit that a scoped row count cannot include. Git24's seat read still covered at probe (tier B), so it sits outside the zero-open cohort on both clocks; quoting its 36.47 min as a wave-58 cohort leg would mix a covered seat into an emptied set.

F3. **The predecessor distribution is a 6-row filing cluster plus one filing-gap singleton.** Same-7-seat legs: median 23.97 min (git30), mean 25.39 min, 6 rows inside 23.82-24.10 min (17 s spread, bound by the 11 s + 22 s construction), git28 alone at 34.05 min after a 9.95-min empty interval that re-expresses the measured 607 s filing gap (01:57:05Z -> 02:07:12Z). Bands 0/7/0/0/0, fast 7/7. The widest gap's slow side holds n=1, so per the wave-44 rule it is a candidate batch gap, not an adopted cut — and board age inside the cluster is the filing stamp re-expressed to within 17 s, pricing nothing about the next batch.

F4. **Carried constants fire on nothing and are refuted in both directions.** 60/75/170/201 fire 0/7 on the predecessor points (max 34.05 min) and have crossed 0/7 refill bounds at freeze (max LB 56.30 < 60). A predecessor-fitted >34.05-min constant would already have re-routed all 7 refill rows (LB >56.13 min) before any landing pass priced them. The 60-min cut's first refill crossing (earliest row, 2026-12-15T03:47:47Z) is 222 s after the freeze and unscanned — the censor, not a classification, governs.

F5. **The refill rows were passed over by three later trains.** Trains opening 02:58:55Z, 03:13:53Z and 03:28:55Z (2026-12-15) landed rows filed up to 03:08:56Z while the refill rows filed 02:47:47-57Z sat unlanded past 56.13 min each (E7). Younger filings landed; older sat — age predicted no pass membership at any of the three probes (observed order only; mechanism unscanned, E1). Predecessor commit order inside the wave-57 train is likewise jitter over a 17 s cluster (Spearman +0.536 at n=7, driven by the git28 filing gap).

F6. **The empties are clean and the refill is one cadence step.** Zero-open7 ∩ blocked14 = 0/7 and ∩ doubles14 = 0/7 (tier B lists, this run) — no HELP discount applies to this cohort as relayed, against wave-51's 8/25 overlap. Probe claimed42/todo1/blocked15 (58 rows; blocked 25.9%). Git22's seat gap (predecessor commit -> own refill filing) is 1004 s, inside one 871-910 s cadence step plus ~100 s; the other six seats bracket [984, 1014] s with pairings NIC. Routing-out read as a stall would misprice a one-step refill.

F7. **Wave-58 repeats wave-48's censoring, not wave-55's degenerate train — and the freeze will expire.** On wave-55 (2026-12-15) the cohort landed 8/8 inside one 15 s cluster with widest gap 0.12 min; on wave-48 the refill median was censored n=0 at the sibling freeze and resolved to n=4 by a later scan (prior-work item 1). Wave-58 at HEAD reads like the wave-48 freeze (0/7), already 32.16+ min past its predecessor median on every row — when the cycle479 commits land, the full-cohort median can only settle at >=56.22 min, and this file's setter for that re-measure is the falsifier below, not a stored number.

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Quote a routing-out wave as two censored cohorts, never one median: probe-emptying legs are mechanism-censored (0 landed, no resolution age exists); refill legs are right-censored lower bounds with the landed/censored counts beside them (0/7 landed at freeze, median LB 56.22 min). Call a row slow only past its own pass's observed max plus one pass interval, after a landing pass has actually run for its cohort — and re-scan before quoting, because a freeze-time 0/7 expires when commits arrive (wave-48 precedent).** | Wave-58: probe-emptying 0/7 landed since BASE (tier B) + 0/7 tier-M seat commits in (02:31:25Z, probe]; refill 0/7 in 3274-object `--all` scan, bounds >56.13-56.30 min, all still below the 60-min cut at HEAD (earliest crossing 03:47:47Z, 222 s post-freeze); predecessor median 23.97 min already exceeded by >=32.16 min on every refill bound. Wave-48's n=0 freeze resolved to n=4 median 32.23 min on re-scan (prior-work item 1, 2026-12-15). |
| 2 | **Price the same seats' predecessor legs as a comparator on its own basis, and treat a single-row gap above a filing cluster as a batch gap, not a zone.** | Predecessor n=7: median 23.97 min, cluster 23.82-24.10 (17 s, n=6), git28 34.05 after the 9.95-min gap = the measured 607 s filing gap; slow side n=1 fails the wave-44 >=2-fast-rows + second-pass adoption rule. Never pooled with the censored refill bounds. |
| 3 | **Reconcile the scoped floor by count before identifying any singleton with a wave, and keep a still-covered singleton out of the emptied cohort.** | >=2008 -> >=2009 = +1 (tier B) = git24 singleton `00e5b8f` only (filed->commit 36.47 min, commit->hub 124 s, tier B/M); seat still covered (tier B). Count-level reconciliation validates sizes, never per-row hub pairing. |
| 4 | **Split the legs when reporting: filed->commit points where commits exist, filed->hub only where the brief relays a hub instant (the singleton's 124 s), claim->landed a bound while claim instants are NIC. Name the end clock beside every number.** | Cohort hub legs: none relayed (the 7 landed nothing at probe); singleton filed->hub 38.53 min (tier B point, E6) vs filed->commit 36.47 min — a 124 s end-clock gap that moves no band here but is never pooled into a cohort point. |
| 5 | **Keep the claim clock and the per-row hub clock in the hub export: stop dropping event `at` in `notes_of`, and add a first-claim reducer.** | `burst/supervisor.py:102-106` drops event `at` (verified this run); the claim POST (:93-94) stamps nothing. Direct clocks would replace the >56.22-min censor bound with points and say whether the six NIC refill pairings (E4) were claimed promptly. Existing debt owned by `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14), cited not re-claimed. |
| 6 (REJECTED) | **Quote a wave-58 median cycle, classify the routing-out empties by seat/filing clock, carry any constant (60/75/170/201), adopt the 9.95-min predecessor gap as a cut, or reap a routing-out empty at a fixed age cap.** | Rejected on this cohort's numbers: landed n=0/7 on both cohorts, so any median is invented (exam class 4); constants cross 0/7 points and 0/7 bounds at freeze, and a >34.05-min predecessor-fitted constant re-routes 7/7 refill rows early; the 9.95-min gap is a measured 607 s filing gap with slow-side n=1; git28's predecessor leg (34.05 min, slowest of 7) vs its refill bound (>56.13 min, pairing NIC) shows seat rank carries nothing; younger filings (03:08Z) landed in three trains while the 02:47Z refill sat (F5), so no age cap separates landed from sat-through. A new cap is unasked-for (exam class 11). |

Winner: rule 1. It is the only rule consistent with all three dated facts of this wave: the emptied seats landed nothing (0/7, tier B + tier M), the refill rows have landed nothing yet at freeze (0/7, bounds >56.22 min median), and the scoped +1 is a still-covered singleton that a count reconciliation identifies without pooling. Rules 2-4 price the comparators and the clocks; rule 5 instruments the missing claim leg; rule 6 is rejected on this cohort's own numbers.

### Measurable check (falsifier for the next scan)

Re-run this method when cycle479 commits exist in-clone and record per refill row: row id, filed (D), carrier commit (M), board age, and the branch-to-seat pairing the landing subject supplies. Rule 1 predicts: (a) every refill board age exceeds its freeze bound (>56.13-56.30 min, rung by rung) and the full-cohort median settles >=56.22 min; (b) no re-route is issued inside the censor bounds for a row that then lands in the next pass; (c) the predecessor 9.95-min gap is adopted as a cut only if a second pass puts >=2 fast rows below 24.10 min with its slow min above 34.05 min *and* no measured filing gap explains the interval. Three falsifiers: (a) a wave58/cycle479 commit found in the `--all` scan this file reports as 0-hit — the censor read fails; (b) a refill row landing at a board age inside the predecessor cluster (<=34.05 min) after sitting past 56.13 min at freeze — impossible on one clock, so the filing decode or commit identification is wrong and must be re-read; (c) a carried constant or age cap quoted as a wave-58 cycle estimate at any later probe — refuted by F4/F5.

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; the claim POST at :93-94 stamps nothing, re-read 2026-12-15). Every landed leg here is filed->commit, an upper bound on claim->commit; every refill leg is a right-censored lower bound on filed->commit. No claim->landed point, median or rate is reported for any wave-58 row.
- **BASE is NIC and the routing-out attribution stays tier B.** The brief's "no git landing since BASE" carries no BASE stamp in-clone. If BASE precedes the wave-57 train close (02:31:25Z), the 7 seats *did* land since BASE (their predecessor legs, E5) and the attribution is false in-clone; if BASE follows it, the claim is vacuous for those legs (the wave-28/wave-42 trap, `studies/git41-seat-wave42-pace-1214.md:85`, 2026-12-14). No finding depends on choosing a side — the priced tier-M fact is the empty seat-commit interval (02:31:25Z, probe] — but the mechanism (hub routing classification vs git landing) is unscanned.
- **Probe instant is a DECIDED bracket, not a brief timestamp.** The brief relays the git24 hub instant (02:45:49Z, seat still covered) and the refill filings begin 02:47:47Z; the probe is bracketed [02:45:49Z, 02:47:47Z] (118 s). No cohort number depends on a point inside the bracket; per-row probe membership (claimed42) is unscanned.
- **Refill branch-to-seat pairings are NIC except this row's.** Six of the seven `burst/t_2612150247*` branches carry timestamps only; seat assignment for filings 02:47:49-57Z is unscanned, so seat gaps for those seats are quoted as the [984, 1014] s bracket, never as points. Git22's pairing (this row, filed 02:47:47Z) is known from the brief allocation.
- **Freeze is HEAD, stated.** Censor bounds are at HEAD `535812e` (2026-12-15T03:44:05Z). Non-row `outbox` objects dated later in `--all` are not landing commits and are excluded; if any relates to a wave-58 turn, it carries no landed commit for a refill row in the subject scan. Re-scan at the next HEAD before reusing any bound (rule 1).
- **Predecessor identification is last-commit-≤-probe per seat.** Each seat's predecessor leg is its last first-parent commit at/before the probe bracket (all seven land in the one wave-57 train, E5, cross-checked row-for-row against prior-work item 6). A seat whose at-probe held row differs from its predecessor row is unscanned — its cycle would be the probe-emptying cohort's, censored by mechanism either way.
- **Comparison cohorts are quoted, not re-measured:** wave-57 train (n=25) and wave-60 train (n=25) from their owner studies (2026-12-15); wave-55 (n=8), wave-53 (n=8) and wave-50b (n=10) likewise. The predecessor legs, singleton leg, censor bounds, cadence gaps and overlaps are recomputed this run from `git log` and labelled as such.
- **One wave, one date (2026-12-15 scan), n=7 points / n=7 censored.** The 23.97-min predecessor median and the 9.95-min candidate gap describe these 7 rows; bands at n=7 are descriptive. The censoring read (0/7 + 0/7) is a scan-time fact that expires when cycle479 commits land (F7) — re-measure, never store.
- **Board age is not pass membership** (F5): this study claims only cycle length inside the pass a row actually entered, and censoring outside it.
- **The probe counts (claimed42/todo1/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open the 7 seats, scoped landed >= 2009 with 1 new since 2026-12-15T02:37:43Z) are this row's brief's own, quoted verbatim and never re-derived; "doubles" is undefined in-clone and is not counted beyond the seat-list intersection.** The blocked15 seat list (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) is cited, not edited; it intersects the zero-open set in 0/7 seats (F6).
- **Sibling overlap, bounded:** this facet (claimed->land) is owned per wave by git5/git7 (wave-48/48b censored forms), git11 (wave-60 train), git12 (wave-49b), git18 (wave-57 claim-age), git22 (waves 9/21/29/44/50b/53/55, and here wave-58). This file adds wave-58's two-cohort censor read (0/7 + 0/7 at freeze), the same-7 predecessor distribution, and the +1 scoped reconciliation. The other six fill7-cycle479 studies land their own facets on their own rows — cited as owners, never duplicated; their landed numbers supersede tier-B parts here when they land.
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (read 2026-12-15): tool/data sources within 60 days of 2026-12-15; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150247474c2abb` (fill7 cycle479; 7 seats emptied by routing-out/lease-expiry with no git landing since BASE, git22,23,25,26,28,29,30, limit100-verified; probe claimed42/todo1/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open the 7 seats; blocked15 rows/14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals; scoped landed >= 2009, 1 new since 2026-12-15T02:37:43Z: git24 02:45:49Z, seat still covered) | 2026-12-15 | B | Row sets, probe mix, routing attribution, scoped floor, singleton hub instant |
| S2 | `git log --first-parent HEAD` (measured this run): after wave-57 close 2026-12-15T02:31:25Z carries only Feed `59f18ce` 02:39:30Z + singleton `00e5b8f` 02:43:45Z before the probe bracket; predecessor commits `65ad0f6` (git22) 02:31:03Z, `9cb017d` (git23) 02:31:18Z, `64c3f6b` (git25) 02:31:25Z, `9e7d962` (git26) 02:31:15Z, `6f815c2` (git28) 02:31:08Z, `d0a9995` (git29) 02:31:11Z, `e4c4ec5` (git30) 02:31:21Z; later trains open 02:58:55Z, 03:13:53Z, 03:28:55Z; HEAD `535812e` 03:44:05Z (offsets -05:00) | 2026-12-15 | M | Predecessor legs, singleton commit, empty interval, cadence, freeze |
| S3 | Row-id decodes (tier D): predecessor rows filed 2026-12-15T01:57:05Z (git28) and 02:07:12-23Z (six cycle475 rows); singleton row `t_261215020717ef3f15` filed 02:07:17Z; refill branches `t_2612150247474c2abb` (this row) through `t_261215024757fa3e2b` decode 02:47:47-57Z; `git log --all` 3274 objects, 0 wave58/cycle479/`t_2612150247*` subjects | 2026-12-15 | D/M | Filed stamps, batches, censor bounds, 0/7 landed scan |
| S4 | `studies/git5-claimed-to-land-cycle-time-wave48-1214.md` (git5, 2026-12-15) + `studies/git7-claimed-to-land-cycle-time-wave48b-1214.md` (git7, 2026-12-15): two-cohort split, probe-emptying n=0 measurable, refill n=4 median 32.23 min provisional with 2 censored, freeze n=0 resolving on re-scan | 2026-12-15 | P | Censoring form, provisional-median discipline |
| S5 | `studies/git28-seat-claim-age-distribution-wave54-1214.md` (git28, 2026-12-15): routing-out probe landed n=0, scoped increments +14/+1 reconciling to train sizes, companion-instant bracket discipline | 2026-12-15 | P | Routing-out probe form, reconciliation method |
| S6 | `studies/git18-seat-claim-age-distribution-wave57-1214.md` (git18, 2026-12-15): wave-57 train n=25 Basis B median 77.60 min, per-row legs at :59-66 for the 7 predecessor seats, scoped >=2008, commit->hub [148, 402] s | 2026-12-15 | P | Predecessor cross-check, scoped anchor |
| S7 | `studies/git11-claimed-to-land-cycle-time-wave60-1214.md` (git11, 2026-12-15): wave-60 train n=25 median 30.90 min, train 02:58:55-02:59:52Z, scoped >=2034, per-row filings 02:27:51-02:39:38Z | 2026-12-15 | P | Next-train passed-over read, scoped step |
| S8 | `studies/git22-claimed-to-land-cycle-time-wave55-1214.md` (git22, 2026-12-15): n=8 median 21.38 min, widest gap 0.12 min (no zone), constants 60/75/170/201 firing 0/8, commit->hub [109, 150] s, seat git22 leg 21.40 min at :95 | 2026-12-15 | P | House form, band bins, zone rule |
| S9 | `studies/git22-claimed-to-land-cycle-time-wave53-1214.md` (git22, 2026-12-15): n=8 median 26.52 min, widest gap 0.10 min (no zone), seat git22 leg 26.53 min | 2026-12-15 | P | Degenerate-zone precedent, seat chain |
| S10 | `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` (git22, 2026-12-15): n=10 median 91.42 min, widest gap 40.10 min, "no git landing since BASE" cohort (BASE postdating its train) | 2026-12-15 | P | BASE-attribution tension precedent |
| S11 | `studies/git41-seat-wave42-pace-1214.md:85` (git41, 2026-12-14): routing-out attribution in tension with git when BASE precedes the landing pair; BASE stamp NIC | 2026-12-14 | P | Attribution limits |
| S12 | `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14): three-clock split; -05:00 committer-offset trap (5 h if unconverted) | 2026-12-14 | P | Time-field tiers, offset trap |
| S13 | `burst/supervisor.py:32-34,93-94,102-106` (re-read 2026-12-15): `IDLE_S`/`AGENT_S`; claim POST stamps nothing; `notes_of` keeps `{by, note}`, drops event `at`; `.gitignore` (`.superleader/` never committed) | 2026-12-15 | code | NIC boundary, band-edge context |
| S14 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-15): the board's own goal | 2026-12-15 | B | Goal quote |
| S15 | `tools/study_freshness_check.py` (read 2026-12-15; `tools/` holds only this file in this checkout): dated-source age classes, 60-day tool / 2-year method | 2026-12-15 | tool | Freshness validation, FIRST-GO substitute check |

Dated sources inside their class: S1-S10 and S13-S15 dated 2026-12-15, S11-S12 dated 2026-12-14, all inside the 60-day tool / 2-year method thresholds at the 2026-12-15 reference date. Proven math (flagged, not counted): ordinary median of stated n; exclusive quantiles (`statistics.quantiles(n=4)`); Spearman rho on stated ranks (+0.536 filing-vs-commit, n=7 predecessor legs); elapsed-time arithmetic against stated bounds; per-row predecessor ages 23.82/23.85/23.92/23.97/24.03/24.10/34.05 min; 614 s = 2043 − 1429; 597 s and 9.95 min = the 24.10 -> 34.05 gap; censor bounds 3368-3378 s at the 03:44:05Z freeze; probe rates 42/58, 1/58, 15/58.

## CHECK

Brief CHECK: `test -f studies/git22-claimed-to-land-cycle-time-wave58-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave58-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave58-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git22-claimed-to-land-cycle-time-wave58-1214.md` added (the pre-existing harness `opencode.json` edit is restored before the final status read and never committed).

CHECK output (filled from this run):

- `test -f studies/git22-claimed-to-land-cycle-time-wave58-1214.md` → EXISTS (checker run, 2026-12-15).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave58-1214.md` → `86` (>= 5 required, checker run 2026-12-15; 87 at checker time, -1 when this CHECK section was filled).
- `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave58-1214.md --today 2026-12-15` → exit 0: `studies/git22-claimed-to-land-cycle-time-wave58-1214.md: dated=36 oldest=2026-12-14 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 149.32s`, exit 0 (checker run, 2026-12-15; this row adds no code).
- `git status --porcelain` → ` M opencode.json` plus `?? studies/git22-claimed-to-land-cycle-time-wave58-1214.md` at checker time; only the study file is committed (the pre-existing harness `opencode.json` edit is restored before the final status read and is never committed).

## FILES

studies/git22-claimed-to-land-cycle-time-wave58-1214.md (new, this file only)
