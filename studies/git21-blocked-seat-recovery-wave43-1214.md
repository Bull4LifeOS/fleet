# SL-GOAL study: git21 blocked-seat recovery wave-43 — HELP escape outcomes on the wave-43 cohort (fill15 cycle458)

Slug: `git21-blocked-seat-recovery-wave43-1214` · Seat: git21 · Row: `t_261214225400c95752` (SL-GOAL fill15, cycle458)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T22:47:40-48:12Z (tier B, this row's brief); wave-43 landing batch same window, 15 rows landed, proofs PASS (tier B brief reading; carrier commits are not in this clone's HEAD history — measured 2026-12-14 at HEAD `6a29207`, so no tier-M stamps); this row filed 2026-12-14T22:54:00Z (row-id decode), after the probe window.

FILES: studies/git21-blocked-seat-recovery-wave43-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `ls tools/` holds only `study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave6-1214.md:10`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git21 fill15-cycle458 allocation: blocked-seat recovery outcomes on wave-43 (HELP escape) — of the 14 seats HELP-blocked at the 2026-12-14T22:47:40-48:12Z probe, which escaped by landing a replacement row inside the 15-row wave-43 batch and which stayed blocked, per HELP-age band; what share of the batch is HELP-escape land vs free-seat work; and the ranked rule with deciding numbers. Deliverable is this one new study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned: kit H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split (status vs decisive note) by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the seat-free proof by `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11); the blocked-seat escape-by-land framing and cross-wave table by `studies/git16-blocked-seat-recovery-wave36-1214.md:166-174` (2026-12-14); the wave-6 version of this exact allocation by `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14). The wave-43 row-level endpoint is owned by the landed sibling `studies/git10-help-escape-resolution-rate-wave43-1214.md` (2026-12-14: row resolution 0/15, route 3/14 seats) — cited here, never re-derived as this study's number. Gap owned here: nobody has read wave-43 in the blocked-seat (denominator = seats) framing — escape-by-land 3/14 seats, HELP-escape land share 3/15 of the batch, per-band seat outcomes, and the cross-wave seat-rate series extended to wave-43.
- **DATA**: Tier B = this row's brief (probe 2026-12-14T22:47:40-48:12Z: claimed13/todo22/blocked15; doubles git2,9,10,13,14,16,19,24,27,34,40,42; zero-open git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; blocked 15 HELP rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; 15 rows landed in the batch window on seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48, proofs PASS; scoped landed >=1863, 15 new since 2026-12-14T22:41:48Z). Tier M = in-clone commits measured 2026-12-14 at HEAD `6a29207`: wave-43 sibling studies git1/git4/git8/git10/git11 are in HEAD history; the git20 wave-43 and git19 wave-47 studies sit on off-HEAD branches (commits `2003615`, `d1461fa`, merged-base check 2026-12-14: NOT ancestors of HEAD) and are unscanned here. Tier D = row-id decode (this row filed 2026-12-14T22:54:00Z) and stdlib `datetime` arithmetic recomputed 2026-12-14. Hub `claimed_at`, per-row HELP `at`/ground and per-row LANDED instants are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned, never interpolated.
- **PLAN**: (1) stand-down (slug free: no `blocked-seat-recovery-wave43` file existed at filing, 2026-12-14); (2) define seat cohorts B14/E3/SB11/F12 from the brief's named sets; (3) per-seat outcome table + band rates + land composition, legs as bounds; (4) cross-wave seat-rate series with pooled/median lines; (5) ranked recipe with deciding numbers and a named winner; (6) limits/unscanned scope; (7) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits stated; `git status --porcelain` shows only this file added by this row (pre-existing harness `opencode.json` edit restored before commit, never staged); full suite green.

Stand-down: `studies/git21-blocked-seat-recovery-wave43-1214.md` did not exist before this round (verified 2026-12-14); no earlier study owns this slug. Sibling fill15 rows are separate files — cited as context only, never duplicated (brief: gap-only vs theirs).

## Question

At the 2026-12-14T22:47:40-48:12Z probe, 15 HELP rows sit blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) while 15 rows land in the probe's own window on seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48 (proofs PASS; scoped landed >=1863, 15 new since 2026-12-14T22:41:48Z). **For a seat that is HELP-blocked, what is its wave-43 recovery outcome — did it escape by landing a replacement row inside the batch (while its blocked row stayed held), or stay blocked — how much of the batch is HELP-escape land vs free-seat work, and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many escape by land vs stay censored, by HELP-age band? (b) what share of the 15 batch landings are HELP-escape lands? (c) does landing while blocked refute recovery, or is it the expected two-gauge reading (seat moves, blocked row stays held)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding it. An escape is defined three ways, kept separate because they are not the same event (`studies/git21-blocked-seat-recovery-wave6-1214.md:24`, 2026-12-14): **land** (a LANDED note on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). This study's denominator is **seats (14 faulty seats carrying 15 rows)**; the row-level resolution denominator (15 rows) belongs to the sibling `studies/git10-help-escape-resolution-rate-wave43-1214.md` (2026-12-14) and is cited, not pooled.

One-line answer: **wave-43 shows real, seat-level recovery — 3 of the 14 blocked seats (git1, git10, git21) escaped by landing replacement rows inside the 22:47:40-48:12Z batch while their blocked rows stayed held (3/14 = 21.4% escape-by-land; 3/15 = 20.0% of batch landings were HELP-escape lands, 12/15 free-seat work), and the other 11 seats stayed blocked at the probe (censored, not refuted). All 3 escapes are zero-open blocked seats (3/3 vs 0/11); the fresh round-4 band escaped 0/6. Landing while blocked does not unblock the old row — it is the expected two-gauge reading, and the blocked-row stock does not fall on a seat's land. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming probe, count an escape only when the replacement row LANDS, and print the row gauge beside the seat gauge — ranked recipe rule 1 below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "a READY or blocked row frees its seat, not its assignee." The rule this study times.
2. `studies/git10-help-escape-resolution-rate-wave43-1214.md` (git10, 2026-12-14, in HEAD) — the wave-43 row-gauge sibling: 0/15 rows resolved, 3/14 seats routed {git1,10,21}, route split 3/3 zero-open vs 0/11, band stamps F/A/S/E/W/U. This study cites its row numbers and owns the seat-gauge complement; the two denominators (15 rows vs 14 seats) are never merged.
3. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — this seat's wave-6 precedent for the exact slug: 3/12 escaped by land (git2,21,24), land share 3/13, median HELP→land lower bound >=151 min (n=3), ranked winner 4.60. Structural template reused; wave-43 cohort is new.
4. `studies/git16-blocked-seat-recovery-wave36-1214.md:166-174,197-208` (2026-12-14) — cross-wave seat table (wave-6 3/12, wave-12 1/13, wave-16 1/13, wave-24 1/13, wave-30 0/13, wave-36 0/13) and the scored recipe weights (utilisation 0.35 / gauge 0.25 / measurability 0.20 / cost 0.20). Reused as series + weights; wave-43 row added.
5. `studies/git27-help-landed-recovery-1214.md` (2026-12-14) — owns "landed a new row AND still holds the blocked row at one probe": 09:34:04Z-09:34:17Z lands, 5/5 topic seats still in blocked11 at 09:35:45Z. Direct precedent for the escape-vs-held reading.
6. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — status-gauge vs decisive-note split. Reused: a replacement land moves the status gauge, not the blocked row's note gauge.
7. `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11) — "seat-free ≠ row-released" (E7 precedent). Mechanism proof.
8. `tests/test_git16_blocked_seat_workload_1214.py:142-146` (2026-12-14, via git10 S10) — carrier stamps: aged HELP 2026-12-14T08:14Z-08:15Z (git2,10,24), fresh HELP 08:31:07Z-08:32:53Z round-4 (git13,14,16,19,27,42). Band origins for this study.
9. `studies/git16-blocked-seat-recovery-wave33-1214.md:44` (2026-12-14) — 11-seat stock first swept 2026-12-14T08:52:39Z (S band: git2,10,13,14,16,19,21,24,27,40,42); git1/git9 entered after the sweep (E band). Band origins for this study.
10. Searched and absent: any prior `studies/*blocked-seat-recovery-wave43*` file in this worktree (reader-verified 2026-12-14); the git20 wave-43 study exists only as off-HEAD commit `2003615` (2026-12-15 commit date, NOT in HEAD history, unscanned here); the git19 wave-47 study is likewise off-HEAD commit `d1461fa` (unscanned here).

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED `at`) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` (fresh GET drops event `at`); `.superleader/` board DB gitignored/absent (read 2026-12-14) |
| E2 | Probe 2026-12-14T22:47:40-48:12Z: claimed13/todo22/blocked15; blocked = 15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals, cite-don't-edit); batch = 15 landed, seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48, proofs PASS; zero-open = the batch seats; doubles git2,9,10,13,14,16,19,24,27,34,40,42; scoped landed >=1863, 15 new since 2026-12-14T22:41:48Z | this row's brief (t_261214225400c95752, 2026-12-14), tier-B hub reading |
| E3 | Intersection B14 ∩ batch = {git1, git10, git21} (3 seats); the other 11 blocked seats did not land in the batch; the other 12 batch seats hold no blocked row | derived (D) from E2, recomputed 2026-12-14; identical set in `studies/git10-help-escape-resolution-rate-wave43-1214.md:32` (2026-12-14) |
| E4 | Wave-43 carrier commits are not git objects in HEAD history, so no per-row landed seconds exist here | measured 2026-12-14 at HEAD `6a29207`: `git log --all` wave-43 carriers are sibling studies on merged branches; batch rows themselves tier B only |
| E5 | Band origins: A aged git2,10,24 HELP 08:14Z-08:15Z; F fresh git13,14,16,19,27,42 HELP 08:31:07Z-08:32:53Z; S stock swept 08:52:39Z; E entries git1 (13:06Z-13:15Z window), git9 (by 16:58:01Z probe); W git34 (named since wave-31 brief, age NIC); U 15th row (seat NIC) | `studies/git10-help-escape-resolution-rate-wave43-1214.md:41-46` (2026-12-14), tier B/D as marked there |

## Method

Row sets (all dates 2026-12-14 unless stated; B = brief hub reading, D = `datetime`-derived, recomputed 2026-12-14):

- **Blocked-seat cohort B14** (n=14 seats carrying 15 rows, the HELP-blocked seats at probe): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E2). These seats' recovery is measured. 15 rows on 14 seats forces exactly one doubly-blocked seat; its identity is NIC (E1), bounded to the 12 blocked ⋂ doubles seats if the brief's doubles list is exhaustive (`studies/git10-help-escape-resolution-rate-wave43-1214.md:34,149`, 2026-12-14).
- **Escaped-by-land cohort E3** (n=3 seats): git1, git10, git21 — B14 ∩ batch seats (E3). Each landed a replacement row in the batch window while its blocked row stayed held (mechanism per prior-work 5/7).
- **Stayed-blocked cohort SB11** (n=11 seats): git2,9,13,14,16,19,24,27,34,40,42 — in B14, not in the batch, no landing observed by probe (censored).
- **Free-seat landings F12** (n=12 seats): git3,4,8,11,18,20,26,30,35,39,45,48 — batch lands by seats holding no blocked row. Baseline for the wave's non-recovery throughput.
- **Precedent cohorts (cited, not duplicated):** blocked-seat wave-6 (3/12), wave-12 (1/13), wave-16 (1/13), wave-24 (1/13), wave-30 (0/13), wave-36 (0/13) via `studies/git16-blocked-seat-recovery-wave36-1214.md:168-174` (2026-12-14); wave-43 row gauge via `studies/git10-help-escape-resolution-rate-wave43-1214.md` (2026-12-14).

Time fields:

- `HELP_at` — hub-side; only cohort windows available (E5), so HELP→land legs are ranges over window bounds, labelled. Per-row `at` unscanned (E1).
- `land_at` — batch window 2026-12-14T22:47:40-48:12Z (32 s span, D from E2). Per-row land stamps not in this clone (E4).
- `probe_at` — same window (batch and probe coincide; tier B). `base_at` — 2026-12-14T22:41:48Z, the "15 new since" stamp for scoped landed >=1863 (E2).
- Derived legs: HELP→land for escaped seats as window ranges; HELP age at probe per band (>= where entry-censored); land→probe 0-32 s for any batch land — i.e. essentially no post-land observation inside this probe, unlike wave-6's 2-31 min.

Bands (by HELP origin, E5; seat-level, no double counting: the 14 seats partition as F 6 + A 3 + E 2 + S-only 2 + W 1 = 14; S is the overlapping stock-era band holding 11 of the 14 seats):

- **A aged** (HELP 08:14Z-08:15Z): git2,10,24 — age at probe 52360-52420 s (14h32m40s-14h33m40s), D.
- **F fresh round-4** (HELP 08:31:07Z-08:32:53Z): git13,14,16,19,27,42 — age 51287-51393 s (14h14m47s-14h16m33s), D.
- **S-only stock-era** (in the 08:52:39Z sweep, in neither A nor F): git21,40 — age 50101-50133 s over the probe window start-to-end (13h55m01s-13h55m33s), D.
- **E wave-entry** (entered after the 08:52:39Z sweep): git1 (HELP in 13:06Z-13:15Z window, age >=34360 s), git9 (HELP bounded by the 16:58:01Z probe, age >=20979 s), D lower bounds.
- **W wave-31-era entry**: git34, named blocked since the wave-31 brief; per-row HELP instant NIC (its bracket 33816 s land-to-rescue is cited in prior work 2, not an age here).

Censoring: a seat with no landing observed by the probe is censored at probe (leg >= probe − HELP), never counted as zero or as a point, per `studies/git21-blocked-seat-recovery-wave6-1214.md:81` (2026-12-14) and `studies/git16-blocked-seat-recovery-wave36-1214.md:140` (2026-12-14).

## Results table

Wave-43 outcome by seat (n=14 blocked seats at the 2026-12-14T22:47:40-48:12Z probe):

| Seat | Band (HELP origin) | In batch landing set? | Outcome at probe | Escape endpoint |
|---|---|---|---|---|
| git1 | E (13:06Z-13:15Z window) | yes | landed replacement row in batch; blocked row still held | E-land |
| git10 | A (08:14Z-08:15Z) | yes | landed replacement row in batch; blocked row still held; seat also doubled (kind NIC) | E-land |
| git21 | S-only (swept 08:52:39Z) | yes | landed replacement row in batch; blocked row still held | E-land |
| git2 | A | no | still blocked, age 52360-52420 s | censored |
| git24 | A | no | still blocked, age 52360-52420 s | censored |
| git13 | F | no | still blocked, age 51287-51393 s | censored |
| git14 | F | no | still blocked, age 51287-51393 s | censored |
| git16 | F | no | still blocked, age 51287-51393 s | censored |
| git19 | F | no | still blocked, age 51287-51393 s | censored |
| git27 | F | no | still blocked, age 51287-51393 s | censored |
| git42 | F | no | still blocked, age 51287-51393 s | censored |
| git9 | E (>=20979 s) | no | still blocked | censored |
| git34 | W (age NIC) | no | still blocked | censored |
| git40 | S-only (50101-50133 s) | no | still blocked | censored |

Outcome counts (n=14 seats): E-land 3 (3/14 = 21.4%), censored 11 (11/14 = 78.6%). E-ready 0 observed, E-route beyond the 3 lands 0 observed (route-only unscanned, E1). Escape-by-any observed rate = 3/14 = 21.4%. Row gauge (cited, not this study's denominator): 0/15 rows resolved by own LANDED flip (`studies/git10-help-escape-resolution-rate-wave43-1214.md:24,62`, 2026-12-14).

Batch composition (n=15 lands, 22:47:40-48:12Z): HELP-escape lands 3 (git1,10,21) = 20.0%; free-seat lands 12 (git3,4,8,11,18,20,26,30,35,39,45,48) = 80.0%. Batch span 32 s (D).

Escape rate by band (seat denominator; n<=6 per band, completeness only):

| Band | Blocked seats | Escaped by land | Rate | HELP age at probe (s) |
|---|---:|---:|---|---|
| A aged | 3 (git2,10,24) | 1 (git10) | 1/3 = 33.3% | 52360-52420 |
| F fresh round-4 | 6 (git13,14,16,19,27,42) | 0 | 0/6 = 0% | 51287-51393 |
| S-only stock-era | 2 (git21,40) | 1 (git21) | 1/2 = 50% | 50101-50133 |
| E wave-entry | 2 (git1,9) | 1 (git1) | 1/2 = 50% | >=34360 / >=20979 |
| W wave-31-era | 1 (git34) | 0 | 0/1 = 0% | NIC |
| **Total** | **14** | **3** | **3/14 = 21.4%** | — |

Medians (D, recomputed 2026-12-14): median HELP age at probe over the 11 stamped seats (S-only 2 at 50101-50133 s, F 6 at 51287-51393 s, A 3 at 52360-52420 s) falls in the F range, **51287-51393 s** (6th of 11 sorted) — stated as an interval, no midpoint assumed. The 15-row median is not point-identifiable (2 rows have lower-bound-only ages, 2 have NIC ages) and is not claimed. HELP→land legs for the escaped cohort (window ranges): git10 (A) 52360-52452 s; git21 (S-only) >=50101 s; git1 (E) >=34360 s — median of lower bounds (n=3) = **>=50101 s**, a censored bound, never a point duration. No filed→land median exists here (E4).

Probe recon (tier B except where marked D): claimed13/todo22/blocked15, blocked share 15/50 = 30.0% (D); zero-open blocked seats 3/3 escaped vs 0/11 others (`studies/git10-help-escape-resolution-rate-wave43-1214.md:110`, 2026-12-14); scoped landed >=1863.

Cross-wave escape-by-land comparison (cited series extended; waves 6-36 via wave-36 table, this row added):

| Wave | Probe | Blocked seats | Lands in wave | HELP-escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|---|
| wave-6 | 2026-12-14T11:17Z | 12 | 13 | 3 (git2,21,24) | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| wave-12 | 2026-12-14T13:16Z | 13 | 7 | 1 (git40) | 1/13 = 7.7% | via `studies/git16-blocked-seat-recovery-wave36-1214.md:173` (2026-12-14) |
| wave-16 | 2026-12-14T14:15:31Z-14:22:36Z | 13 | 6 | 1 (git13) | 1/13 = 7.7% | via wave-36 table :172 (2026-12-14) |
| wave-24 | 2026-12-14T16:46:00Z-16:58:01Z | 13 | 1 named | 1 (git16) | 1/13 = 7.7% | via wave-36 table :173 (2026-12-14) |
| wave-30 | ~2026-12-14T03:51:38Z | 13 | 0 named | 0 | 0/13 = 0% | via wave-36 table :171 (2026-12-14) |
| wave-36 | 2026-12-14T06:01:51Z | 13 | 5 | 0 | 0/13 = 0% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| **wave-43** | **2026-12-14T22:47:40-48:12Z** | **14** | **15** | **3 (git1,10,21)** | **3/14 = 21.4%** | **this file (2026-12-14)** |

Pooled prior waves 6-36: 6/77 = 7.8% escape-by-land (D from cited counts: denominators 12+13+13+13+13+13 = 77, escapes 3+1+1+1+0+0 = 6); median of the six prior wave rates = 7.7% (D). With wave-43: pooled 9/91 = 9.9% (D). Wave-43's 21.4% is the highest seat escape-by-land rate since wave-6 — and still a minority outcome: 11/14 seats stayed blocked.

Deciding numbers (recomputed 2026-12-14):

- **Escape-by-land 3/14 = 21.4% of blocked seats; 11/14 = 78.6% censored.** Recovery is real at the seat gauge and absent at the row gauge (0/15 rows, cited) — pooling the gauges would report either 21.4% or 0% as "the" recovery rate, both wrong alone.
- **All escapes are zero-open seats: 3/3 = 100% vs 0/11 = 0%** (E3). The refill loop reaches a blocked seat only when it reads zero-open; the 11 non-batch blocked seats got nothing, and of the 12 blocked ⋂ doubles seats only git10 escaped (same split as wave-15's 2/2 vs 0/11, cited in prior work 2).
- **Fresh band still never escapes: F 0/6** at ages 51287-51393 s (14h15m), while aged A is 1/3 and the two 2-seat bands are 1/2 each — band n too small to rank A vs E vs S-only (each band's rate is one seat), but F 0/6 replicates wave-30/36's fresh-band censoring. Escape is not a simple age ladder: git1 escaped on a >=34360 s entry age while F seats at >=51287 s did not — zero-open eligibility, not age, is the gate this wave.
- **Land share 3/15 = 20.0% HELP-escape, 80.0% free-seat.** Wave throughput overstates recovery by 15/3 = 5.0x if batch lands are read as blocked-seat recovery (15 lands vs 3 escapes).
- **No post-land observation window:** batch lands and probe coincide (32 s span), so "blocked row still held after the land" rests on the brief's blocked-originals reading at the same probe (E2), not on a lagged re-read as in wave-6 (2-31 min, prior work 3). Stated so the next probe can falsify it.

## Findings

F1. **Seat recovery is real and row recovery is zero — both at once.** 3/14 blocked seats escaped by land (git1,10,21) while 0/15 blocked rows resolved (cited row gauge). Landing while blocked does not unblock: the seat gauge moved, the blocked rows stayed held (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11).

F2. **Escape-by-land is the only observed endpoint this wave.** No E-ready (READY flip on a blocked row) and no route-only refill is evidenced for the 11 censored seats (E1 — unscanned, not refuted). Rates must carry their endpoint label; pooling land with route repeats the mixed-endpoint error.

F3. **Zero-open eligibility, not HELP age, gates the escape.** 3/3 zero-open blocked seats escaped, 0/11 others did not; git1 escaped at a lower-bound age (>=34360 s) below the F band's 51287-51393 s, where 6/6 stayed blocked. The aged-band escape story from wave-6 (prior work 3, F3 there) does not replicate as an age rule on wave-43.

F4. **Wave-43 is the strongest seat-recovery wave since wave-6 (21.4% vs 25.0%), after two 0% waves.** Series: 25.0%, 7.7%, 7.7%, 7.7%, 0%, 0%, now 21.4% (pooled 7.8% prior, 9.9% with wave-43). Recovery per wave is episodic, not a steady drain — most blocked seats stay blocked through any single wave.

F5. **Batch throughput is still mostly free-seat work (12/15 = 80.0%).** Reading the 15-land batch as "recovery" overstates blocked-seat escape by 15/3 = 5.0x in count terms (15 lands vs 3 escapes) and would hide that 11/14 blocked seats were untouched.

F6. **This study's own seat is an escape-by-land data point, not an exception.** git21 (S-only band, age 50101-50133 s) landed in the batch while holding its blocked row — the same two-gauge reading as git1 and git10, counted once in E3 like every other seat. No seat is excluded for being the author's.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights (reused from wave-36, prior work 4): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes; print seat gauge and row gauge side by side at every probe.** Deciding numbers: wave-43 3/14 escaped by land (21.4%), all 3 zero-open (3/3 vs 0/11); land share 3/15; row gauge 0/15 (cited); fresh band 0/6. The rule uses exactly the seats the loop can reach and never claims the row moved. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks/endpoints, but leaves zero-open seats idle — wave-43's 3 escapes required filed replacement rows, which measuring alone never creates. Adopted as rule 1's instrumentation, not its rival. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14); wave-43's 3 escapes (ages >=34360-52420 s) happened only because replacement work was filed while blocked; waiting idles the 3 zero-open blocked seats for their full HELP ages and beyond. | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Count the seat route/land as row resolution (or auto-release the blocked row when its seat lands).** Against: would report 3/14 = 21.4% "recovered" against 0/15 rows landed (cited row gauge) — the seat-vs-row error (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11); flow conservation — the blocked stock changes only on events on the blocked row itself. | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option consistent with all three wave-43 readings: 3/14 seats escaped by land while 0/15 rows resolved (seat gauge ≠ row gauge), the 3/3-vs-0/11 zero-open split (eligibility gates escape), and the cross-wave series (pooled 9.9% with wave-43 — recovery is episodic, so a rule must fire at the naming probe, not wait for a trend). DECIDED: rule 1, with rule 2's endpoint-labelled clocks as its instrumentation.

Measurable check (falsifier for wave-44+): at the next probe, for each B14 seat print HELP `at` (or band label), zero-open y/n, replacement filed `at`, land `at` (or worktree proxy, labelled), and blocked-row status. Rule 1 predicts: (a) any further escape-by-land comes from a zero-open blocked seat, never from a seat holding an open row; (b) the 11 censored seats stay row-blocked until a row-level mechanism (DECIDED+re-pass or repair+READY, prior work 2) — a censored seat landing a replacement row while reading non-zero-open, or a blocked count falling with no event on the blocked row itself, refutes the two-gauge split; (c) fresh-band seats (F) do not escape by land before rescues/tools change, replicating 0/6.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-row LANDED instants for the 15 batch lands, and gate states are hub-side, not in this clone (E1: `burst/supervisor.py:102-106` drops note `at`; no board export). HELP→land legs are window ranges and censored bounds, never points; no filed→land median is claimed.
- **Batch and probe coincide (32 s window).** "Blocked row still held after its seat's land" rests on the brief's same-probe blocked-originals reading (E2), not on a lagged re-read; unlike wave-6's 2-31 min post-land observation, there is no separation in time here. The next probe is the falsifier (recipe check).
- **15th row's seat NIC.** 15 rows on 14 seats forces one doubly-blocked seat; no in-clone source names it. Seat rates use the brief's explicit 14-seat denominator; if the doubled seat also escaped, its second row still counts censored at the row gauge (cited 0/15) — seat rate 3/14 is unaffected as stated.
- **"Doubles" semantics unscanned.** Brief-tier word, undefined in-clone (prior work 2). Only set bounds are drawn from it (candidates for the doubly-blocked seat); whether a doubled seat's second row is todo/claimed/blocked is not read here.
- **Small n, one evening, censored.** B14 n=14 seats (F 6, A 3, E 2, S-only 2, W 1): band rates of 1/2 or 1/3 are single seats and rank nothing; only the totals (3/14, 3/3 vs 0/11, F 0/6) carry. Rates are probe-instant readings of 2026-12-14T22:47:40-48:12Z, not fleet constants; seat states between probes are invisible.
- **Off-HEAD siblings unscanned.** The git20 wave-43 pulse study (commit `2003615`) and git19 wave-47 blocked-seat study (commit `d1461fa`, both 2026-12-15 commit dates) are NOT ancestors of HEAD `6a29207` (merge-base checked 2026-12-14); their numbers are not pooled or duplicated here. Cross-wave waves 12/16/24/30 are cited through the wave-36 table, not re-measured.
- **Row-resolution numbers are cited, not re-derived.** The 0/15 row gauge, band ages, and retention ledger belong to `studies/git10-help-escape-resolution-rate-wave43-1214.md` (2026-12-14); this study's own measurements are the seat partition, band seat-rates, land share, medians-as-intervals, and the cross-wave extension. Overlap of the {git1,10,21} intersection set is the brief's set arithmetic (E3), stated in both files because each gauge needs it — the interpretation (route vs escape-by-land) is endpoint-labelled separately in each.
- **Proven math (flagged, not counted):** flow conservation; set intersections B14 ∩ batch = {git1,10,21}, B14 \ batch = 11 seats; ordinary median of a stated n (11 stamped seats, 6th value); interval arithmetic over the probe window (51287-51393, 52360-52420, 50101-50133 s); censoring as lower bound; ratios 3/14 = 21.4%, 3/15 = 20.0%, pooled 6/77 = 7.8% and 9/91 = 9.9%; subtraction across UTC timestamps (32 s span).

In-threshold tally: dated sources below, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows; method rows within 2 years).

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214225400c95752, SL-GOAL fill15 cycle458; row-id decode filed 2026-12-14T22:54:00Z): probe 22:47:40-48:12Z (claimed13/todo22/blocked15); doubles; zero-open; blocked15/14 seats; batch seats; scoped landed >=1863 (15 new since 22:41:48Z) | 2026-12-14 | Tier-B probe + batch + blocked sets (E2) |
| S2 | `studies/git10-help-escape-resolution-rate-wave43-1214.md:24,32,41-46,62,110` (0/15 rows resolved; intersection {git1,10,21}; bands F/A/S/E/W; 3/3 vs 0/11 split) | 2026-12-14 | Row gauge (cited); band origins E5 |
| S3 | `studies/git16-blocked-seat-recovery-wave36-1214.md:140,166-174,197-208` (censoring; cross-wave seat table waves 6/12/16/24/30/36; recipe weights, winner 4.60) | 2026-12-14 | Cross-wave series; weights reused |
| S4 | `studies/git21-blocked-seat-recovery-wave6-1214.md:24,81,102-115` (endpoints land/unblock/route; censoring; 3/12 escaped, median bound >=151 min n=3) | 2026-12-14 | Endpoint definitions; template; wave-6 row |
| S5 | `studies/git27-help-landed-recovery-1214.md` (3 fresh seats landed 09:34:04Z-09:34:17Z, 5/5 still in blocked11 at 09:35:45Z) | 2026-12-14 | Landed-while-blocked precedent |
| S6 | `studies/git16-blocked-seat-recovery-wave33-1214.md:44` (11-seat stock swept 2026-12-14T08:52:39Z; git1/git9 post-sweep entries) | 2026-12-14 | S/E band origins |
| S7 | `tests/test_git16_blocked_seat_workload_1214.py:142-146` (A HELP 08:14Z-08:15Z; F HELP 08:31:07Z-08:32:53Z) | 2026-12-14 | A/F band stamps (tier M carrier) |
| S8 | `studies/blocked-to-todo-migration-1210.md:59-73` (status gauge vs decisive-note gauge) | 2026-12-11 | Two-gauge split |
| S9 | `tests/test_help_blocked_release_1210.py:139,147` ("seat-free ≠ row-released") | 2026-12-11 | Mechanism proof; F1 |
| S10 | `studies/git16-help-escalation-threshold-1210.md:16-24` (HELP-blocked = open ask) | 2026-12-10 | Terms |
| S11 | `studies/git22-zero-open-seat-detector-1210.md:25` (open = todo+claimed+running) | 2026-12-10 | Zero-open definition |
| S12 | `burst/supervisor.py:102-106` (read 2026-12-14: `notes_of` drops event `at`) | 2026-12-14 (read) | Why hub instants are unscanned (E1) |
| S13 | `burst/KIT_PREAMBLE.txt:19` (read 2026-12-14: H01 "a READY or blocked row frees its seat") | 2026-12-14 (read) | Rule under test |
| S14 | `tools/study_freshness_check.py` (read 2026-12-14: 60-day tool window, 2-year method window) | 2026-12-10 | Dating rules; missing `tools/test_study_door.py` noted in STUDY note |
| S15 | In-clone commits measured 2026-12-14: HEAD `6a29207`; off-HEAD `2003615` (git20 wave-43) and `d1461fa` (git19 wave-47) not ancestors of HEAD (merge-base check) | 2026-12-14 (read) | E4; off-HEAD siblings unscanned |

## CHECK

`test -f studies/git21-blocked-seat-recovery-wave43-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-blocked-seat-recovery-wave43-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git21-blocked-seat-recovery-wave43-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row (the pre-existing harness `opencode.json` edit is restored before commit and never committed, per in-tree precedent `studies/git21-blocked-seat-recovery-wave6-1214.md:16`, 2026-12-14).

## FILES

studies/git21-blocked-seat-recovery-wave43-1214.md (new, this file only)
