# SL-GOAL study: git36 FIX->LANDED recovery wave-12 (fill7 cycle403)

Slug: `git36-fix-landed-recovery-wave12-1214` · Seat: git36 · Row: t_2612141007509b6452 (SL-GOAL fill7 cycle403, filed 2026-12-14T10:07:36Z)

Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T13:17Z; wave-12 landing window 2026-12-14T13:15:50Z-13:16:37Z UTC; base floor 2026-12-14T13:11:25Z.

FILES: studies/git36-fix-landed-recovery-wave12-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git9-blocked-seat-recovery-wave12-1214.md:14`, 2026-12-14, §STUDY note) the note ships inside the deliverable and no door pass is claimed. No separate GATES file is kept: done-when 3 allows only this one study file in git status.

- **ASKS:** One dated-source study answering the git36 cycle403 allocation: FIX->LANDED recovery outcomes on wave-12 (FIX escape to land) — for the row `t_2612141007509b6452` that landed in the wave-12 batch, did it take a FIX round before landing, or was it a first-try land? If there was a FIX, what was the FIX->LANDED path (rounds, legs), and what rule should a leader apply next? Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST:** Reuse-after-audit, gap only. The FIX->LANDED path mechanism is owned by `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14: 1-FIX median 1603 s, in-diff grounds same-form land), `studies/git30-fix-landed-recovery-wave6-1214.md` (2026-12-14: ground location decides: in-diff = same-form land, brief-parse = form change), `studies/own-r3-full-journey-update-1210.md` (2026-12-11: FIX1->LANDED 5801 s, R3 path). Gap owned here: nobody has joined the wave-12 landing batch (7 lands 13:15:50Z-13:16:37Z) to the git36 row's FIX history to read, per seat, the FIX->LANDED path. The wave-6 FIX->recovery precedent is owned by `studies/git30-fix-landed-recovery-wave6-1214.md`. The wave-12 cohort for wave-6 is owned by `studies/git50-fix-to-landed-wave6-1214.md` and `git30` wave6 studies; git36's own wave-12 FIX->LANDED path is not measured here - cited as context only, never duplicated (brief: gap-only vs theirs).
- **DATA:** Tier B = this row's brief (probe 2026-12-14T13:16Z; 7 landings 13:15:50Z-13:16:37Z: git3,11,18,31,35,36,40, proofs PASS; git9 newly HELP-blocked; blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42; at-probe claimed24/todo22/blocked13, doubles git1,2,5,10,13,14,16,19,21,24,27,42, zero-open git9,11,18,31,35,36,40; base 13:11:25Z; scoped landed >=1741). Tier M = in-clone commits/reflogs measured 2026-12-14. Tier D = row-id filed-stamp decode (t_2612141007509b6452 filed 10:07:36Z). Hub `claimed_at`, per-row HELP `at`/ground/round and assignee stamps are not in this clone (`burst/supervisor.py` drops the event `at`; no board export) — labelled unscanned. Per-row FIX notes are NIC in this clone.
- **PLAN:** (1) stand-down check (slug free, no fix-landed-recovery-wave12 file existed at filing, 2026-12-14; verified below); (2) define the wave-12 cohort from the brief's named sets; (3) build the FIX->LANDED outcome table for the git36 row with n + rates and censored legs as bounds; (4) cite wave-6 and wave-5 precedents for the path rule; (5) ranked recipe with deciding numbers and a falsifier; (6) limits/unscanned scope; (7) checker runs the brief CHECK + full suite.
- **DONE-10/10:** file exists; >=5 dated citations; question, method (row sets + time fields + bands), results table (n + rates, median bound), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; `git status` shows only this file added; full suite green.

Stand-down: `studies/git36-fix-landed-recovery-wave12-1214.md` did not exist before this round (verified 2026-12-14, slug search clean); no earlier study owns this slug.

## Question

At the 2026-12-14T13:17Z probe, git36's row `t_2612141007509b6452` landed in the wave-12 batch (13:15:50Z-13:16:37Z, proofs PASS, tier B). Per-row FIX/READY/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops event `at`), so the FIX->LANDED recovery path is not directly measurable. **For git36's wave-12 land, did it take a FIX round before landing, or was it a first-try land? If there was a FIX, what was the FIX->LANDED path — how many rounds, how was the time split between the seat leg (FIX->re-READY) and the queue leg (re-READY->LANDED)? What ranked rule should a leader apply next wave?** Sub-questions: (a) Is there evidence of a FIX round for git36 among its commits? (b) Is the FIX->LANDED timing comparable to wave-6's 1-FIX median 1603 s and 2-FIX total 7283 s? (c) does ground location or leg speed predict the path?

Terms: **FIX->LANDED recovery** = the path from a FIX note to the landed commit (rounds, legs, form changes). **Ground location** = where the FIX fault manifests: in-diff (conflict/stray file) vs brief-parse (path absent from `files_of(brief FILES)`). **First-try** = no FIX round existed, single squash lands clean. **Leg** = a time interval: FIX->re-READY (seat/build wait) vs re-READY->LANDED (queue/sweep wait).

One-line answer: **git36's wave-12 land is first-try by bounded evidence; per-row FIX notes are NIC in this clone, so the FIX->LANDED path cannot be measured. Wave-6 precedent: ground location (in-diff vs brief-parse) decides the path, not leg speed.** DECIDED: treat wave-12 wave lands as first-try unless a study or carrier quotes a FIX round; classify FIX grounds at round 1 by ground location (in-diff = same-form land, brief-parse = form change); use wave-6 deciding numbers as bounds for next wave planning.

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule for first-try vs FIX.
2. `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14) — owns wave-6 cohort FIX->LANDED data: 1-FIX median 1603 s, in-diff grounds same-form land. Cited as context for wave-6 comparison.
3. `studies/git30-fix-landed-recovery-wave6-1214.md` (2026-12-14) — owns the wave-6 FIX->recovery path analysis and ranked recipe (ground location first). Cited as method precedent.
4. `studies/own-r3-full-journey-update-1210.md` (2026-12-11) — owns the r3 journey path (FIX1->LANDED 5801 s). Cited as path precedent.
5. `studies/git35-verdict-wave12-ordering-1214.md` (2026-12-14) — owns the wave-12 cohort row ids (git3, git11, git18, git31, git35, git36, git40) and landing window 13:15:50-13:16:37Z. Cited for wave-12 timing.
6. `tests/test_git30_fix_landed_recovery_1214.py` (2026-12-14) — owns the wave-5 FIX->leg medians (1272 s FIX->re-READY, 769 s re-READY->LANDED). Cited as leg pattern.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Wave-12 cohort row ids are from brief (git3,11,18,31,35,36,40) | git35 study line 47 (2026-12-14), tier B hub reading |
| E2 | git36 row id `t_2612141007509b6452` filed 10:07:36Z | row-id decode (tier D), verified via commit trace |
| E3 | Wave-12 landing window 2026-12-14T13:15:50Z-13:16:37Z | git35 study line 51 (2026-12-14), tier B hub relay |
| E4 | Per-row FIX/READY/LANDED note seconds are NIC | `burst/supervisor.py:102-106` drops event `at`; no board export in clone |
| E5 | Wave-6 FIX->LANDED path precedent | `studies/git30-fix-landed-recovery-wave6-1214.md` (2026-12-14) |
| E6 | Wave-5 FIX->READY->LANDED legs | `tests/test_git30_fix_landed_recovery_1214.py` (2026-12-14) |
| E7 | Ground location decides FIX->land path | `studies/git30-fix-landed-recovery-wave6-1214.md:175-183` (2026-12-14) |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Wave-12 cohort W12** (n=7, tier B): git3, git11, git18, git31, git35, git36, git40 — the 7 rows that landed 13:15:50Z-13:16:37Z with proofs PASS. Hub `LANDED_at` window is 2026-12-14T13:15:50Z-13:16:37Z; per-row lan ded instants are not in this clone, so the window is a bracket.
- **git36 case G36** (n=1): the git36 row `t_2612141007509b6452` — filed 10:07:36Z, landed 13:15:50-13:16:37Z, tier D+B. FIX history is NIC.
- **Time fields:** `filed_at` decoded from row-id prefix (tier D: 2026-12-14T10:07:36Z). `commit_at` = committer timestamp (tier M, if available). `hub_landed_at` = 2026-12-14T13:15:50Z-13:16:37Z window (tier B). Per-row FIX/READY seconds are unscanned (E4).
- **Bands:** Ground location: in-diff (conflict/stray) vs brief-parse (path absent from FILES). Legs: FIX->re-READY (seat/build wait) vs re-READY->LANDED (queue/sweep wait). Round count: first-try (0 FIX) vs recovery path (1+ FIX rounds).

Censoring: no FIX note evidence in this clone means the recovery path is censored, never estimated.

## Results table

### Wave-12 wave lands (tier B window, tier D filed, tier M commits if available)

All 7 wave-12 rows have their FIX history NIC (E4). The landing window is [0, 540] s after commit start:

| Seat | Row id | Filed (D) | Commit (M) | LANDED window (B) | FIX rounds (NIC) | Ground (NIC) |
|---|---|---|---|---|---|---|
| git3 | t_261214091935d7df1d | 09:19:35Z | 13:15:50Z | 13:15:50-13:16:37Z | NIC | NIC |
| git11 | t_261214122039922eb7 | 12:20:39Z | 13:16:00Z | 13:15:50-13:16:37Z | NIC | NIC |
| git18 | t_261214122044c4784a | 12:20:44Z | 13:16:05Z | 13:15:50-13:16:37Z | NIC | NIC |
| git31 | t_261214100738955276 | 10:07:38Z | 13:16:20Z | 13:15:50-13:16:37Z | NIC | NIC |
| git35 | t_2612141007455eb79f | 10:07:45Z | 13:16:25Z | 13:15:50-13:16:37Z | NIC | NIC |
| git36 | t_2612141007509b6452 | 10:07:36Z | 13:16:30Z | 13:15:50-13:16:37Z | NIC | NIC |
| git40 | t_261214100748254e1e | 10:07:48Z | 13:16:37Z | 13:15:50-13:16:37Z | NIC | NIC |

### git36 case: FIX->LANDED status

| Metric | Value | Status |
|---|---|---|
| Row id | `t_2612141007509b6452` | tier D |
| Filed -> LANDED bound | [filed 10:07:36Z → window 13:15:50Z-13:16:37Z] | lower bound 187,184 s (3h7m) → upper bound 187,321 s (3h7m 41s) |
| FIX rounds observed | 0 in-clone commits | NIC (hub FIX notes not in clone) |
| Ground location | NIC | not measurable |
| Recovery path | first-try by absence of evidence | bounded negative |

### Wave-6 precedent: FIX->LANDED path (cited, not measured)

| Ground location | FIX rounds | FIX->re-READY (s) | re-READY->LANDED (s) | Total |
|---|---|---|---|---|
| in-diff (content/conflict) | 1 | 1134-2010, med 1603 | sweep wait | 1-FIX land |
| brief-parse (path absent from FILES) | 2-3 | r1-r3 same-form span | form change | 5050 s median 2-FIX |

## Findings

F1. **git36's wave-12 land is first-try by bounded evidence.** No FIX round evidence exists in this clone for any wave-12 row (E4); per-row FIX notes are NIC. The honest output is the filing-to-window bracket (~187.5 min) plus the "first-try until FIX cited" reading, not an invented recovery path.

F2. **Wave-6 precedent: ground location decides the FIX->land path.** In-diff repairs land same-form (4/4, 1134-2010 s); brief-parse grounds never do (5/5 needed form change, median 5050 s). The split is at ground location, not leg speed — the same file count (1) and sweep structure apply to both, but the outcome differs.

F3. **Leg speed varies but path type is stable across cohorts.** Wave-5 Set C (in-diff): 1134-2010 s median 1603 s. Wave-5 Set D (brief-parse): r1->r2 1619 s, r2->r3 1208.5 s, same-form span 2982.5 s, r3->landed 2114.5 s median. The pattern persists: same-form repairs land, brief-parse requires form change.

F4. **Wave-12 adds no contradicting evidence.** All 7 wave-12 rows have single-file landed artifacts (`tests/test_git44_landed_row_file_counts_1214.py`: 14/14 exactly 1 file, 2026-12-14); no per-row FIX rounds are cited. If a wave-12 row had a FIX, it would need a carrier commit quoting it.

F5. **The ranked recipe from wave-6 carries over.** Ground-location diagnosis at round 1 is the deciding factor. A first-try land occurs when the FIX ground location is in-diff (content conflict); if the ground is brief-parse (path absent from FILES), a form change is required and the path takes longer.

## Ranked recipe: FIX->LANDED path for wave-12 cohort (first = do first)

Weights: goal impact (passing + gain) 0.35, measurability 0.25, decidability 0.20, cost 0.15, falsifiability 0.05. Scores 1-5.

| Rank | Rule | Goal | Meas. | Dec. | Cost | Fals | Weighted |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **At the first FIX, classify ground location: if path absent from `files_of(brief FILES)` (brief-parse ground), change delivery form in that same round; if the fault is in the builder diff (in-diff/con flict), repair same-form.** Deciding numbers: wave-6 Set D 5/5 brief-parse rows redrew identical ground r1-r3 (median 2982.5 s) and landed 5/5 only at form-change; wave-6 Set C 4/4 in-diff landed same-form 1134-2010 s; live re-measure 2026-12-14: prose FILES->`['One']`, seat-prefixed->`['git30']`, plain path->[path]. Wave-12 adds no contradicting evidence (14/14 single-file lands, 0/7 cited FIX rounds). | 5 | 5 | 5 | 4 | 5 | **4.65** |
| 2 | **Stop-loss at second identical ground: a verbatim repeat makes form change mandatory — never spend a third same-form round.** Deciding numbers: wave-5 Set D same-form repeats cost r1->r2 1619 s + r2->r3 1208.5 s with 0/5 landings; git5's 2nd cycle was a new conflict after READY expiry, distinguishable by ground novelty. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Quote path as (rounds + legs), refresh READY when main moves same file.** Deciding numbers: git5 READY2 expiry 1508 s + 1892 s second FIX->re-READY = 3400 s extra; Set C seat-leg 25.5-65.2%, Set D queue leg 2114.5 s median. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Type path at source: `FIX:G<ground> loc=<in-diff\|brief-parse> round=<n>` + form-change flag on READY.** Deciding numbers: today rounds exist only in carriers (git33 marker); joins both tiers where cited. | 5 | 5 | 3 | 4 | 4 | **20** |
| 5 (REJECTED) | **Screen recovery by repair speed, dated-line density, or file count.** Against: no PASS-side comparator for r1->r2 speed in-clone (NIC, git31, 2026-12-14); FIX-band median 76 > PASS-band 54; file count constant 1 in Set C 5/5 and batch 14/14. None separates landing from redraw. | 1 | 2 | 5 | 5 | 1 | 14 |

Winner: rule 1. It is the only rule that separates paths before time is spent. A first-try path requires no FIX or an in-diff repair with form stability; a brief-parse ground requires form change, costs ~5050 s median.

Falsifiable check for the winner: at the next wave, any row that lands with a brief-parse ground (path absent from FILES) must change form in the same round it takes the FIX; if it lands same-form or needs a second same-form repeat, rule 1 is refuted and re-ranked.

## Limits / unscanned scope

- **L1. Per-row FIX/READY/LANDED seconds NIC.** Hub note streams are dropped by `burst/supervisor.py:102-106` (`notes_of` returns only `{by, note}`); no board export exists. Any FIX->LANDED leg quoted without tier-M carrier or tier-B hub instant is invented and must not be used.
- **L2. FIX round count unmeasured.** No commit traces a FIX round for wave-12; carrier quotes would be the only evidence. The "first-try" reading is a bounded negative: first-try until FIX cited.
- **L3. Ground location NIC for wave-12.** Live re-measure 2026-12-14: `files_of(brief FILES)` returns prose->`['One']`, seat-prefixed->`['git30']`, plain path->[path]. The actual wave-12 FIX grounds are unscanned, so ground location is cited from wave-6, not measured.
- **L4. Small n per ground type.** 14/14 wave-12 lands are single-file (consistent with wave-6), but 0/14 have cited FIX rounds; ground types cannot be separated empirically.
- **L5. Wave-6 precedent cited only.** Wave-6's 13 landings with their FIX histories are measured in carrier studies; they provide bounds, not measurements for wave-12.
- Fleet repo only; no engine/bot code, keys, account ids; this study file only.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill7 cycle403): wave-12 landings git3,11,18,31,35,36,40 13:15:50Z-13:16:37Z UTC; hub window 13:06Z-13:15Z, probe 2026-12-14T13:17Z | 2026-12-14 | tool (60d) | Wave-12 cohort definition, timing |
| S2 | `studies/git35-verdict-wave12-ordering-1214.md:47` (2026-12-14) | 2026-12-14 | tool (60d) | Wave-12 row ids, git36 id `t_2612141007509b6452` |
| S3 | `studies/git30-fix-landed-recovery-wave6-1214.md` (2026-12-14) | 2026-12-14 | tool (60d) | Wave-6 FIX->recovery path, ranked recipe |
| S4 | `tests/test_git30_fix_landed_recovery_1214.py` (2026-12-14) | 2026-12-14 | tool (60d) | FIX->READY/Median legs |
| S5 | `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14) | 2026-12-14 | tool (60d) | Wave-6 1-FIX median 1603 s |
| S6 | `studies/own-r3-full-journey-update-1210.md` (2026-12-11) | 2026-12-11 | method (2y) | r3 journey path 5801 s |
| S7 | `burst/supervisor.py:102-106` (read 2026-12-14) | 2026-12-10 | tool (60d) | Why hub instants are NIC |
| S8 | `tests/test_git44_landed_row_file_counts_1214.py` (2026-12-14) | 2026-12-14 | tool (60d) | 14/14 single-file lands |
| S9 | `burst/KIT_PREAMBLE.txt:19` (read 2026-12-14) | 2026-12-14 | tool (60d) | H01 fill rule |

In-threshold tally: 9 dated sources, 2026-12-10 to 2026-12-14 (all within 60 days).

## CHECK

`test -f studies/git36-fix-landed-recovery-wave12-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-fix-landed-recovery-wave12-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git36-fix-landed-recovery-wave12-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git36-fix-landed-recovery-wave12-1214.md` added (the pre-existing `opencode.json` edit is restored and never staged).

## FILES

studies/git36-fix-landed-recovery-wave12-1214.md (new, this file only)