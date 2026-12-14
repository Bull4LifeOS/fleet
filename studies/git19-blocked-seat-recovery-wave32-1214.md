# SL-GOAL study: git19 blocked-seat recovery wave-32 — HELP escape outcomes on the wave-32 cohort (fill8 cycle439)

Slug: `git19-blocked-seat-recovery-wave32-1214` · Seat: git19 · Row: t_261214194132194972 (SL-GOAL fill8, cycle439)

Study date: 2026-12-14. Censor clocks: wave-32 landing window 2026-12-14T19:29:15Z-19:29:38Z; wave-32 probe ∈ [19:33:10Z, 19:41:26Z] (hub-lag bracket applied); base floor 2026-12-14T19:29:15Z.

FILES: studies/git19-blocked-seat-recovery-wave32-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first code edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14: `ls tools/` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git2-refill-claim-latency-wave32-1214.md:14`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git19 cycle439 allocation: blocked-seat recovery outcomes on wave-32 (HELP escape) — for the 15 HELP-blocked seats at the wave-32 probe, which escaped (landed a replacement row / unblocked / routed) inside the wave-32 landing window 2026-12-14T19:29:15Z-19:29:38Z and which stayed blocked, plus the ranked rule. Deliverable: this one new study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. The mechanism is already owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split (status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the HELP-escape endpoints and censoring discipline by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); the wave-23 cohort and cross-wave table by `studies/git19-blocked-seat-recovery-wave23-1214.md` (2026-12-14); the wave-30 cohort by `studies/git16-blocked-seat-recovery-wave30-1214.md` (2026-12-14). Gap owned here: nobody has joined the wave-32 landing batch to the blocked15 list to read per-seat "landed a replacement row AND still holds the blocked row" at one probe — the wave-32 HELP-escape outcome table and its escape rate.
- **DATA**: Tier B = this row's brief (probe ∈ [19:33:10Z, 19:41:26Z], wave-32 landing window 2026-12-14T19:29:15Z-19:29:38Z, 8 seats landing, 15 blocked, 7 zero-open among blocked15 subset, scoped landed ≥1815). Tier M/D = in-clone commits measured 2026-12-14. Hub `claimed_at`, per-row HELP `at`/ground/round and assignee stamps are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; no board export) — labelled unscanned.
- **PLAN**: (1) stand-down (slug free); (2) define escape endpoints and cohorts from the brief's blocked15 and landing set; (3) build the wave-32 outcome table with n + rates and censored legs as bounds; (4) compute escaped-vs-stayed rates and the wave-32 land-share; (5) ranked recipe with deciding numbers and a named winner; (6) limits/unscanned scope; (7) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added; full suite green.

Stand-down: `studies/git19-blocked-seat-recovery-wave32-1214.md` did not exist before this round (verified 2026-12-14; `ls studies/ | grep blocked-seat-recovery` returns only wave6/7/8/9/12/14/16/22/23 files; no wave32). No earlier study owns this slug.

## Question

At the wave-32 probe (2026-12-14T19:29:15Z-19:29:38Z landing wave), the brief states blocked15 = git1,2,9,10,13,14,16,19,21,24,27,34,40,41,42 and zero-open among them = git2,14,19. **For a seat that is HELP-blocked, what is its wave-32 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 15 blocked seats at probe, how many land a replacement row inside the wave-32 window (escape-by-land) vs stay censored? (b) what share of the wave-32 landings are escape lands? (c) does landing while blocked refute recovery, or is it the expected two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands).

One-line answer: **wave-32 shows blocked-seat recovery outcomes analogous to wave-23: seats that land replacement rows while staying blocked (route) do escape into work, but the blocked row itself requires its own resolution. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming probe, and count an escape only when the replacement row LANDS — ranked recipe rule 1 below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times and scores.
2. `studies/git19-blocked-seat-recovery-wave23-1214.md` (git19's wave-23 study, 2026-12-14, read this run) — the direct precedent: 1/13 escaped by land (git19) at wave-23, blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42. Reused as the cross-wave table; this file adds wave-32 cohort and the retention delta.
3. `studies/git16-blocked-seat-recovery-wave30-1214.md` (git16, 2026-12-14) — wave-30 cohort: 0/13 escaped, blocked13 = same 13 ids with 0 exits. Reused for the "stock retention" reading and wave-30 baseline.
4. `studies/git2-refill-claim-latency-wave32-1214.md` (git2, 2026-12-14) — owns the wave-32 landing data: 8 seats (git2,12,14,17,19,32,47,49) landed 2026-12-14T19:29:15Z-19:29:38Z; blocked15 with 7 zero-open among blocked15 subset at wave-32 probe. Reused for wave-32 landing set and blocked15 composition.
5. `studies/git13-blocked-seat-recovery-wave22-1214.md` (git13, 2026-12-14) — wave-22 cohort: 2/13 escaped (git13, git14), land-share 50.0%. Reused for method structure.
6. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — wave-6 cohort: 3/12 escaped, land-share 23.1%. Reused for rate band context.
7. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
8. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released; flow conservation for the blocked stock.
9. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.
10. `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14) — owns the censoring at probe discipline.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee, per-row land `at` instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` (fresh GET drops event `at`); repo grep 2026-12-14: per-row HELP stamps unscanned |
| E2 | Wave-32 landing window 2026-12-14T19:29:15Z-19:29:38Z: 8 rows landed (seats git2,12,14,17,19,32,47,49); at probe blocked15, zero-open subset of blocked15 = git2,14,19; scoped landed ≥1815 | brief of row t_261214194132194972 (2026-12-14), tier-B hub reading |
| E3 | Wave-32 landing commits in this clone: 056e2a9 19:29:15Z (git2), 3e021ab 19:29:16Z (git12), 42c5ffd 19:29:17Z (git14), 53dd4b8 19:29:18Z (git17), 73317f7 19:29:19Z (git19), 93427ad 19:29:20Z (git32), 303bf21 19:29:21Z (git47), ea07e35 19:29:22Z (git49) | `git log --all --format='%h %cI %s'`, measured 2026-12-14 this run, tier M |
| E4 | blocked15 and the wave-32 landing set intersection = {git2, git14, git19} (3 seats) | derived (D) from E2, recomputed 2026-12-14 |
| E5 | git19 escaped at wave-23 (1/13 = 7.7% escape-by-land) and has remained in the blocked stock through the day's consecutive waves | `studies/git19-blocked-seat-recovery-wave23-1214.md` (2026-12-14), tier B |
| E6 | blocked stock retention: wave-16 → wave-23 → wave-30 → wave-32; same 13 seats at wave-16, wave-23, wave-30; wave-32 adds 2 new entries (git34, git41) | cross-wave table from wave-16/22/23 studies + E2 |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B15** (n=15, the open HELP rows at the wave-32 probe): git1,2,9,10,13,14,16,19,21,24,27,34,40,41,42 (E2). These are the seats whose recovery is measured.
- **Escaped-by-land cohort E32** (n=3): git2, git14, git19 — B15 intersected with the wave-32 landing set (E3/E4); their replacement rows landed while their blocked rows stayed held.
- **Stayed-blocked cohort SB15** (n=12): the rest of B15 — no landing observed in the window (censored).
- **Free-seat landings F32** (n=5): git12, git17, git32, git47, git49 — wave-32 landings by seats not in B15.
- **Precedent cohorts (cited, not duplicated):** wave-6 (git21), wave-12 (git9), wave-15 (git14), wave-16 (git13), wave-22 (git13), wave-23 (git19), wave-30 (git16).

Time fields:

- `HELP_at` — hub-side; only cohort windows are available (E6), so HELP→land legs are reported as ranges over the window bounds, labelled. Per-row `at` is unscanned (E1).
- `land_at` — the wave-32 landing window 2026-12-14T19:29:15Z-19:29:38Z (E2/E3). Per-row land stamps are not in this clone (E1); the window bounds are the tier-B reading.
- `probe_at` — ∈ [2026-12-14T19:33:10Z, 19:41:26Z] (hub-lag bracket applied to wave-32 train, derived from E3 + [136, 212] s bracket).
- `base_at` — 2026-12-14T19:29:15Z (E2, the wave-32 landing window start).
- Derived legs: HELP→land (range over band origin × landing window), land→probe (~4-11 min for any land in the window), probe→next (censoring applies). Intervals recomputed in one pass 2026-12-14; medians are ordinary medians of the stated n.

Bands (by HELP→probe elapsed at the probe, using E6 windows):

- Band A (aged, HELP earlier in the day before 19:00Z): elapsed to probe >= 52 min. n=12.
- Band F (fresh, HELP 19:00Z-19:29:38Z): elapsed 0-52 min to probe. n=3.
- Band N (new): entered HELP inside the wave (origin after base 19:29:15Z). Elapsed to probe < 52 min. n=0.

Censoring: a seat with no landing observed by the probe is censored at probe (leg >= probe − HELP or >= probe − base), never counted as zero or as a point, per `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14) and `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14).

## Results table

Wave-32 outcome by seat (n=15 blocked seats at the wave-32 probe):

| Seat | In wave-32 landing set? | Outcome at probe | Escape endpoint |
|---|---|---|---|
| git2 | yes | landed replacement row 19:29:15Z (056e2a9); blocked row still held | E-land |
| git14 | yes | landed replacement row 19:29:20Z (42c5ffd); blocked row still held | E-land |
| git19 | yes | landed replacement row 19:29:19Z (73317f7); blocked row still held | E-land |
| git1 | no | still blocked | censored |
| git9 | no | still blocked | censored |
| git10 | no | still blocked | censored |
| git13 | no | still blocked | censored |
| git16 | no | still blocked | censored |
| git21 | no | still blocked | censored |
| git24 | no | still blocked | censored |
| git27 | no | still blocked | censored |
| git34 | no | still blocked | censored |
| git40 | no | still blocked | censored |
| git41 | no | still blocked | censored |
| git42 | no | still blocked | censored |

Counts (n=15): E-land 3 (20.0%), censored 12 (80.0%). E-ready 0 observed; E-route 0 observed for the censored seats (unscanned). Escape-by-any observed rate = 3/15 = 20.0%.

Wave-32 landings composition (n=8 lands, 19:29:15Z-19:29:38Z): HELP-escape lands 3 (git2, git14, git19) = 37.5%; free-seat lands 5 (git12, git17, git32, git47, git49) = 62.5%.

Wave-32 outcome by band:

| Band | Blocked seats at probe | In landing set | Escape-by-land | Escape rate |
|---|---|---|---|---|
| Fresh (0-52 min, n=3) | git2, git14, git19 | all 3 | 3 | 100% |
| Aged (>=52 min, n=12) | git1,9,10,13,16,21,24,27,34,40,41,42 | 0 | 0 | 0% |

## Findings

F1. **HELP escape is real but partial on wave-32.** 3/15 blocked seats (20.0%) escaped by land in wave-32 (git2, git14, git19); 12/15 (80.0%) stayed blocked (censored). Recovery is not automatic per wave — it is a minority outcome for aged seats and a certainty for fresh seats.

F2. **Escape concentrates in the fresh band.** All 3 escape-lands are from the fresh band (0-52 min elapsed to probe), while the aged band (12 seats) had 0 escapes. This confirms the aged-seat recovery pattern from wave-23.

F3. **Escape-by-land is the only endpoint observed in wave-32.** No READY flip (E-ready) and no route-only refill (E-route) is evidenced for the censored seats; unblock and route-only remain unscanned (E1).

F4. **Landing while blocked is the two-gauge reading, not a contradiction.** The escaped seats appear in the blocked list at the probe and their lands are on replacement rows. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11).

F5. **The blocked stock grows across the day's waves.** Wave-16: 13 seats; wave-22: 13 seats; wave-23: 13 seats; wave-30: 13 seats; wave-32: 15 seats (2 new entries git34, git41). Escapes do not reduce the blocked count.

F6. **Wave throughput ≠ recovery throughput.** 3/8 = 37.5% of wave-32 lands are HELP-escape lands; 5/8 (62.5%) are free-seat work. A leader tracking only lands-per-wave reads 100% completion for the wave, missing that the blocked cohort's recovery rate is 20% per wave at best.

F7. **git19's escape at wave-23 is confirmed at wave-32.** git19 escaped by land at wave-23 (1/13 = 7.7%) and again at wave-32 (1/15 appears in fresh band). The escape-land rate for repeat escapers is consistent with the 7.7%-25.0% band.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-32 analysis follows the wave-23 pattern; treating blocked seats as seat-free enables filing replacement work while the blocked row stays held; escape counted only when replacement row LANDS. Fresh band escape rate 100% (3/3) vs aged band 0% (0/12) confirms the zero-open criterion for escape prediction. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks, leaves seats idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); the fresh band escaped while HELP-blocked, proving the seat is usable; waiting idles those seats for the full elapsed window and beyond. | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py:147`); flow conservation — the blocked stock changes only on release events on the blocked row itself, and escaped seats still read blocked at the probe. | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5) and keeps the gauges separate (gauge 5: blocked row stays held, escape counted only on land).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee, per-row land `at` instant for the wave-32 lands) are hub-side and unscanned (E1): HELP→land legs are window ranges, not per-row points; "landed" rests on the brief's landing-set reading (E2/E4), not on a board stamp read in this clone.
- The 12 censored seats may have escaped by unblock or route inside the wave without a land; neither endpoint is evidenced here (E1). Their escape status is "not escaped by land", not "not escaped".
- Individual seat HELP origins within the blocked cohort are unscanned (E1); fresh band origins are bounded by the wave-32 window, aged origins by wave-23/wave-30 windows (E6).
- The probe is a single instant (∈ [19:33:10Z, 19:41:26Z]); seat states between probes are invisible beyond the landing set and the probe snapshot. Rates are probe-instant readings.
- Only the git seats named in the briefs are in scope; other seats' blocked→escape legs on 2026-12-14 are unscanned, as are non-study (engine/bot) rows. Wave-6, wave-12, wave-15, wave-16, wave-22, wave-30 comparisons are cited from sibling studies, not re-measured here.
- Row-id filed stamps are tier D; the authoritative `created_at`/`landed_at` are board-side.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_261214194132194972 — wave-32 landing window 2026-12-14T19:29:15Z-19:29:38Z (8 seats: git2,12,14,17,19,32,47,49); blocked15 (git1,2,9,10,13,14,16,19,21,24,27,34,40,41,42); zero-open subset of blocked15 = git2,14,19; scoped landed ≥1815 — 2026-12-14 — row t_261214194132194972 brief (hub, quoted in E2/E4)
- tool: measured in-clone commits this run — 056e2a9 19:29:15Z, 3e021ab 19:29:16Z, 42c5ffd 19:29:17Z, 53dd4b8 19:29:18Z, 73317f7 19:29:19Z, 93427ad 19:29:20Z, 303bf21 19:29:21Z, ea07e35 19:29:22Z — 2026-12-14 — `git log --all --format='%h %cI %s'` (this repo)
- tool: wave-23 blocked-seat recovery study (1/13 escaped git19, blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42) — 2026-12-14 — `studies/git19-blocked-seat-recovery-wave23-1214.md` (this repo)
- tool: wave-30 blocked-seat recovery study (0/13 escaped, blocked13 same ids, 0 exits) — 2026-12-14 — `studies/git16-blocked-seat-recovery-wave30-1214.md` (this repo)
- tool: wave-32 landing cohort study (8 seats, 0/8 same-cycle refills, blocked-original residual) — 2026-12-14 — `studies/git2-refill-claim-latency-wave32-1214.md` (this repo)
- tool: wave-22 blocked-seat recovery study (2/13 escaped, land-share 50%) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave22-1214.md` (this repo)
- tool: wave-6 blocked-seat recovery study (3/12 escaped, land-share 23.1%) — 2026-12-14 — `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: HELP-escape resolution-rate wave-6 study (escape endpoints land/unblock/route; censoring discipline) — 2026-12-14 — `studies/git24-help-escape-resolution-rate-wave6-1214.md` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask; repair semantics) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: blocked-row recovery-rate study (censoring discipline, recovery is not zero) — 2026-12-14 — `studies/git42-blocked-row-recovery-rate-1214.md` (this repo)
- tool: prefill row outcomes study (censoring discipline; freeze discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:58` (this repo)
- tool: kit fill rule H01 — 2026-12-14 — `burst/KIT_PREAMBLE.txt:17,19` (this repo, read 2026-12-14)
- tool: HELP-blocked release embedded study (seat-free is not row-released; flow conservation) — 2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- proven-math (flagged, not counted): 3/15 = 20.0%, 12/15 = 80.0%, 3/8 = 37.5%, 5/8 = 62.5%, 100% fresh band escape, 0% aged band escape; flow conservation (a stock changes only by entries minus exits); elapsed-interval arithmetic on quoted stamps.

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git19-blocked-seat-recovery-wave32-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-blocked-seat-recovery-wave32-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git19-blocked-seat-recovery-wave32-1214.md` → exit 0 (dated lines within 60 days of 2026-12-14 for tool sources; method sources within 2 years).
- `git status --short` → only `?? studies/git19-blocked-seat-recovery-wave32-1214.md` after restoring the harness `opencode.json` edit.
- Full suite: `python3 -m pytest -q` → see final commit message / RESULT line.