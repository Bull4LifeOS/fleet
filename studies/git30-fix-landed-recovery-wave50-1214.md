# git30 fix-landed-recovery-wave50 1214: FIX->LANDED recovery on wave-50 — no landed cohort named or priced in-clone (0 rows priced, unscanned not zero), recovery priced from the measured predecessor series through wave-49

Study date: 2026-12-15

Slug: `git30-fix-landed-recovery-wave50-1214` · Seat: git30 · This row: `t_2612150102243aa2ad`
(SL-GOAL fill10 cycle469; filed 2026-12-15T01:02:24Z by row-id decode, tier D) · Scope: of the
wave-50 cohort at the cycle469 probe (tier B, this brief, 2026-12-15: probe claimed34/todo8/
blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open exactly git4,6,21,22,23,24,
25,26,29,30; blocked15 rows / 14 seats HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42,
cite do not edit; scoped landed >=1914), which landings came back from a FIX, what the recovery
path cost, how much of the FIX->LANDED leg is measurable in-clone, and which single rule a lead
should apply at the next wave so a censored refill wave is not misread as a clean landing wave.
The brief empties the 10 seats above by routing-out/lease-expiry "with no git landing since BASE"
(tier B) and names **zero landed rows, zero hub window and no proofs** for wave-50 — unlike the
wave-43/wave-47 briefs — so the wave-50 landed set is NIC in full at this freeze.

Gap-only vs siblings (cite landed rows, do not duplicate): no wave-50 sibling study file exists
in this clone at this freeze (`studies/*wave50*` = 0 files, re-measured 2026-12-15), so there is
no wave-50 sibling allocation to cite; the landed predecessors that own the shared legs are git33
wave46b (`studies/git33-fix-landed-recovery-wave46b-1214.md`, landed `a2009ec` 2026-12-15T01:00:15Z,
this clone's HEAD) for the commit->hub bracket, git4 wave47
(`studies/git4-fix-to-landed-wave47-1214.md`, landed `cda363d` 2026-12-15T00:44:14Z) for the
scannable-clean shell, git13/git11 wave49 (`studies/git13-blocked-seat-recovery-wave49-1214.md`,
`studies/git11-claimed-to-land-cycle-time-wave49-1214.md`, both 2026-12-15) for the last landed
cohort and the >=1914 scoped floor. This file owns only the wave-50 recovery classification:
what can and cannot be priced, and what the measured predecessor series says instead.

FILES: studies/git30-fix-landed-recovery-wave50-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first action, measured 2026-12-15); it is left untouched by the
analysis and restored before commit, never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave50-1214.md` answering the
  fill10 cycle469 git30 allocation: FIX->LANDED recovery wave-50. Done-when: question; method
  (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact slug is fixed by this seat's
  predecessors (`studies/git30-fix-landed-recovery-wave43-1214.md`, 2026-12-14 — the NIC/censored
  form; `studies/git30-fix-landed-recovery-wave31-1214.md`, `studies/git30-fix-landed-recovery-
  wave20-1214.md`, `studies/git30-fix-landed-recovery-wave7-1214.md`, all 2026-12-14) and the
  recent priced siblings (git33 wave46b, git4 wave47, both 2026-12-15): count a landing as a FIX
  recovery only on its own row's round-N marker (`## FIX answer` or `[burst_lander round N]`),
  never on the word "fix" or on filed age; quote commit->hub LANDED only as a bracket; require
  main-side ancestry before any FIX->LANDED point. Gap this file fills: wave-50 is the first
  allocated recovery wave whose brief names no landed rows at all (a refill/probe wave, like
  wave-48), so the classification itself is censored and the file must say so with the fresh
  in-clone falsifiers re-run at this HEAD, then price recovery from the dated series.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `a2009ec` (committer
  2026-12-14T20:00:15-05:00 = 2026-12-15T01:00:15Z, tier M) with stdlib `datetime` and git reads
  (`%cI` normalised to UTC, `log --all`): 3,101 commits and 183 `branch -a` refs; **0 hits** for
  `wave50`, `wave-50`, `cycle469`, `cycle470` and `t_26121501` in any commit subject, and 0 files
  matching `studies/*wave50*`. All 42 commits after the wave-49 hub window end
  (2026-12-15T00:31:43Z, tier B) are prior-cycle study commits dated 2026-12-15T00:33:39Z-01:00:15Z
  (newest `a2009ec` git33 wave46b; no cycle469 subject). My own row `t_2612150102243aa2ad` decodes
  filed 2026-12-15T01:02:24Z (tier D) — 129 s after the HEAD committer clock and 1,841 s after the
  wave-49 hub window end — i.e. this row is a post-wave-49 refill, not a wave-50 landing. Per-row
  hub READY/FIX/LANDED seconds remain NIC (`burst/supervisor.py:102-106` `notes_of` drops the
  event `at`, re-read 2026-12-15).
- **PLAN:** (1) re-confirm wave-50 absence at this HEAD (subject/prefix scan over all 3,101
  commits + sibling glob, tier M); (2) fix the wave-50 row set from the brief only (tier B:
  10 zero-open refill seats, 0 named landings, probe mix, scoped >=1914) with every per-row
  field marked NIC; (3) place wave-50 on the scoped-floor ladder (>=1901 wave-48, >=1914 wave-49,
  >=1914 wave-50) and the probe ladder (wave-49 claimed15/todo24/blocked15 -> wave-50
  claimed34/todo8/blocked15); (4) price the measured predecessor recovery cohorts (wave-7, w20,
  w31, w38, w39, w41, w46b, w47) and the dated leg scales (git39/git46/git47) without pooling
  tiers or cohorts into a fleet rate; (5) score the ranked recipe; (6) state limits/unscanned
  scope; (7) checker sub-agent runs the brief CHECK, freshness and the full suite; (8) restore
  `opencode.json` and commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope stated (wave-50 NIC, no invented
  leg); freshness exit 0 at reference 2026-12-15; only this file in the committed diff; full
  suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`, re-verified
2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For wave-50 at the cycle469 probe on 2026-12-15 (tier B: claimed34/todo8/blocked15; zero-open
seats git4, git6, git21, git22, git23, git24, git25, git26, git29, git30 emptied by
routing-out/lease-expiry with no git landing since BASE; doubles git1,2,3,9,10,13,14,16,19,27,
34,40,42; scoped landed >=1914), which landings came back from a FIX, what did the recovery path
look like (rounds evidenced, recovery form, censor), how much of the FIX->LANDED leg is
measurable in-clone, and which single rule should a lead apply at the next wave so a recovery is
priced by the right clock and a censored refill wave is not misread as a clean landing wave?

One-line answer: **wave-50 cannot be classified in-clone — the brief names no landed row, no hub
window and no proofs, and at HEAD `a2009ec` (2026-12-15T01:00:15Z, tier M) `git log --all`
(3,101 commits) contains 0 subjects matching `wave50`/`cycle469`/`t_26121501` and `studies/`
contains 0 wave50 files, so 0 rows are priced and "0 FIX" would be unscanned, not zero. The only
wave-50 numbers computable here are probe arithmetic (tier B vs D): scoped floor unchanged at
>=1914 from wave-49 (2026-12-15) to wave-50, i.e. no new scoped lands recorded in the brief;
this row filed 2026-12-15T01:02:24Z, 1,841 s after the wave-49 hub window end. Recovery is
therefore priced from the measured predecessor series: the most recent priced non-zero wave is
wave-38 (1/5, kit 1/2 + study 0/3, 2026-12-14), every priced wave after it ran clean on the
marker scan (wave-39 0/4, wave-41 0/3, wave46b 0/9 slice of 0/11, wave47 0/5), and every
evidenced recovery in the series changed delivery form (wave-7 4/4, wave-31 2/2 in-window;
git47 form changes 7/7 PASS vs identical repeats 0/8 PASS, 2026-12-14). DECIDED: price wave-50
as censored — quote 0 rows priced / 10 refill seats unscanned as landings, never a FIX rate —
and classify future recoveries by own-row markers plus main first-parent naming counts, never
by filed age (ranked rules 1-2).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, Mq = quoted inside landed content, NIC = not in clone):

- **Set W50 — wave-50 probe/refill set (tier B only, n=10 seats, 0 named landed rows,
  2026-12-15).** The brief names the 10 zero-open seats (git4,6,21,22,23,24,25,26,29,30) emptied
  by routing-out/lease-expiry with no git landing since BASE; probe claimed34/todo8/blocked15;
  doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; blocked15 rows / 14 seats (git1,2,9,10,13,14,
  16,19,21,24,27,34,40,42) HELP originals cited, never edited, never counted as wave-50
  landings; scoped landed >=1914. No hub LANDED window, row-id list or proofs line is given.
  In-clone falsifiers at HEAD `a2009ec` (recomputed 2026-12-15): 0/3,101 commit subjects match
  `wave50`, `wave-50`, `cycle469`, `cycle470` or `t_26121501`; 0 `studies/*wave50*` files; the
  42 commits after 2026-12-15T00:31:43Z (wave-49 window end, tier B) run 00:33:39Z (`8dcb501`,
  "kit for 0 slug(s)") to 01:00:15Z (`a2009ec`, git33 wave46b) and are all prior-cycle study
  commits (cycles 454-467). Time fields `t(filed)`, `t(claimed)`, `t(FIX)`, `t(re-READY)`,
  `t(squash)`, `t(hub LANDED)` are unavailable for every wave-50 row; per-row hub seconds are
  NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15). This
  row itself, `t_2612150102243aa2ad` filed 2026-12-15T01:02:24Z (tier D), is a cycle469 refill of
  the emptied git30 seat and is not a wave-50 landing.
- **Set F — evidenced FIX recoveries (tier Mq, n=0 priced for W50).** A landing counts as a FIX
  recovery only if its own delivered content carries its own row's round-N marker
  (`## FIX answer` or `[burst_lander round N]`), the house criterion fixed by the wave-6/wave-7/
  wave-20/wave-31/wave43 git30 studies and the wave46b/wave47 siblings. For W50 the scan cannot
  run: no wave-50 landed content is in this clone, so Set F is empty by censoring, not by
  measurement. The naive word "fix" is never counted (wave46b: 182 word-lines vs 0 strict
  markers, 2026-12-15).
- **Set C — measured predecessor recovery cohorts (cited, tier M/Mq, never pooled into a fleet
  rate):** wave-7 (`studies/git30-fix-landed-recovery-wave7-1214.md`, 2026-12-14): 4/15 evidenced
  recoveries, all round 1->2 by form change, filed->squash median 10616.5 s (9518-12872 s, n=4).
  Wave-20 (`studies/git30-fix-landed-recovery-wave20-1214.md`, 2026-12-14): 0/5 evidenced, median
  filed->squash 11659 s (2227-11674 s), 4/5 ages inside wave-7's FIX band. Wave-31
  (`studies/git30-fix-landed-recovery-wave31-1214.md`, 2026-12-14): 3/17 evidenced, 2/16 landed
  in-window on round 2 by form change (git38 `ac3291c`, git14 `42c5ffd`), 1 censored rescue
  (git34 rounds 1-3, branch-side READY not on main at its freeze); batch median filed->land
  11605.5 s; age screen precision 2/6 = 33.3%. Wave-38 (`studies/git4-fix-to-landed-wave38-
  1214.md`, 2026-12-14): 1/5 evidenced (kit 1/2, study 0/3), ceiling median 7524 s (5534-9251 s),
  bracket [141,163] s. Wave-39 (`studies/git36-fix-to-landed-wave39-1214.md`, 2026-12-14): 0/4, a
  zero-recovery wave. Wave-41 (`studies/git32-fix-landed-recovery-wave41-1214.md`, 2026-12-14):
  0/3, median filed->commit 10904 s (5429-14532 s). Wave46b
  (`studies/git33-fix-landed-recovery-wave46b-1214.md`, 2026-12-15): 0/9 slice of 0/11 full,
  commit->LANDED bracket [152,208] s full / [152,205] s slice, filed->land median 11170 s slice
  (4048-16365 s, n=9) and 5837 s full (2125-16365 s, n=11). Wave47
  (`studies/git4-fix-to-landed-wave47-1214.md`, 2026-12-15): 0/5 evidenced (lower bound), median
  filed->commit 3887 s (1316-15427 s, n=5), commit->hub bracket [143,999] s. Wave-42 and wave-43
  are NIC/unscanned at their freezes (`studies/git46-fix-to-landed-wave42-1214.md`, 2026-12-14;
  `studies/git30-fix-landed-recovery-wave43-1214.md`, 2026-12-14) and contribute no cell.
  Wave-48 is probe-only with no landing set named (`studies/git34-help-escape-resolution-rate-
  wave48-1214.md`, 2026-12-15: 0 commits matching wave48/cycle466 measured 2026-12-15T00:41Z,
  scoped >=1901) — the direct posture precedent for wave-50. Wave-49 is the last landed cohort
  (2026-12-15T00:31:16-43Z, 27 s, 13 rows, tier B; scoped >=1914, 13 new since
  2026-12-15T00:27:29Z) but no wave-49 study runs the own-row FIX scan, so wave-49 contributes
  the floor/window only, never a FIX count.
- **Set L — dated leg scales (method, cited, never interpolated onto W50):** git47
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14): FIX->re-READY legs
  308/581/1241/1303 s (median 911 s, n=4), re-READY->LANDED 553/695/769/900 s (median 732 s, n=4),
  FIX->LANDED median 1603 s (n=4; 1134-2010 s), form changes 7/7 PASS vs identical-form repeats
  0/8 PASS at median interval 1622 s (n=5). git39 (`tests/test_git39_fix_to_ready_cycle_time_
  1214.py`, 2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s
  (n=6). git46 (`studies/git46-fix-to-landed-wave7-1214.md`, 2026-12-14): the same 911 s / 732 s
  split on its carrier.
- **Bands:** cohort status (landed-priced vs NIC/censored vs probe-only); delivery form (study
  `.md` only vs study+test/kit carrier); own-row FIX evidence (marker vs none-evidenced vs
  unscannable); rounds evidenced (1 / 2 / >=3 / NIC); age band relative to wave-7's FIX band
  (9518-12872 s in vs out); landing status (on main vs branch-side censored vs NIC); scoped-floor
  step (wave-48 >=1901 -> wave-49 >=1914 -> wave-50 >=1914). Every rate states its denominator;
  a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Table 1 — Wave-50 (this file) against the measured predecessor recovery cohorts

| Measure | Wave-50 (this file) | Wave47 (priced) | Wave46b slice (priced) | Wave-41 (priced) | Wave-39 (priced) | Wave-38 (priced) | Wave-31 (priced) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rows in cohort | **0 named landings** (10 refill seats) | 5 | 9 (of 11 full) | 3 | 4 | 5 | 17 (16 + 1 rescue) |
| Rows priced in-clone | **0** (all NIC) | 5 | 9 | 3 | 4 | 5 | 17 |
| Evidenced FIX recoveries | unscanned — not zero | **0/5** (lower bound) | **0/9** (0/11 full) | **0/3** | **0/4** | **1/5** (kit 1/2, study 0/3) | **3/17** (2/16 in-window) |
| Recovery form | NIC | 5/5 round-1 study `.md` | 9/9 study, none evidenced | 3/3 round-1 study `.md` | 4/4 study, none evidenced | 1 kit round-2 marker; 3/3 study clean | 2/2 in-window round-2 form change; 1 censored carrier-first |
| Median filed->land age | not available | 3887 s filed->commit (n=5) | 11170 s slice; 5837 s full | 10904 s (n=3) | n=4 counts only | ceiling 7524 s (n=5) | 11605.5 s (batch n=16) |
| Age range | not available | 1316-15427 s | 4048-16365 s slice | 5429-14532 s | — | 5534-9251 s ceiling | 1370-22689 s (batch) |
| commit->hub LANDED | NIC (no window) | bracket [143,999] s | bracket [152,205] s slice | — | — | bracket [141,163] s | NIC (censored rescue leg) |
| Scoped floor at cohort | **>=1914** (unchanged from wave-49) | >=1897 | >=1892 | — | — | — | — |

### Summary bands (cited medians; W50 contributes no measured cell)

| Band | n | Median filed->land | Range | Evidenced recoveries | Rounds evidenced | Landing status |
|---|---:|---:|---|---:|---|---|
| Wave-50 probe/refill (tier B/NIC) | 10 seats / 0 landings | not available | not available | unscanned | NIC (no rows) | 0 squashes in `log --all`, 0/3,101 subjects |
| Wave47 cohort (priced, 2026-12-15) | 5 | 3887 s filed->commit (64.8 min) | 1316-15427 s | 0/5 = 0% (lower bound) | 5/5 round 1 | 5/5 on main, closure 2/2/2/2/1 |
| Wave46b slice (priced, 2026-12-15) | 9 | 11170 s (186.2 min) | 4048-16365 s | 0/9 = 0% (lower bound) | 9/9 round 1 | 9/9 on main; full n=11 median 5837 s |
| Wave-39 cohort (priced, 2026-12-14) | 4 | counts only | — | 0/4 = 0% | 4/4 round 1 | 4/4 landed (tier B window 21:46:36-44Z) |
| Wave-41 cohort (priced, 2026-12-14) | 3 | 10904 s (181.7 min) | 5429-14532 s | 0/3 = 0% (lower bound) | 3/3 round 1 | 3/3 on main |
| Wave-38 cohort (priced, 2026-12-14) | 5 | ceiling 7524 s (125.4 min) | 5534-9251 s | 1/5 = 20% (kit 1/2, study 0/3) | 4 round 1; 1 round-2 kit marker | 5/5 single naming commits |
| Wave-48 probe-only precedent (2026-12-15) | 6 seats / 0 landings named | not available | not available | unscanned | NIC | 0 wave48/cycle466 subjects at 2026-12-15T00:41Z |
| Wave-50 git30 refill (tier D-B) | 1 | lag 1,841 s after wave-49 window end | point (tier D vs B) | — | refill filed 2026-12-15T01:02:24Z | this row, post-freeze commit |

Deciding numbers:

- **Zero computable wave-50 recoveries.** 0 subjects match `wave50`/`cycle469`/`t_26121501` in
  3,101 commits at HEAD `a2009ec` (2026-12-15T01:00:15Z, recomputed this run) and 0 wave50 study
  files exist; the brief names no landed row, hub window or proofs. Each wave-50 seat's
  filed/claimed/FIX/re-READY/LANDED/rounds/form fields are therefore unavailable — the cohort
  contributes no cell to any median, and per-row hub seconds stay NIC
  (`burst/supervisor.py:102-106`, re-read 2026-12-15).
- **"0 FIX", "0/10 FIX" and "10/10 clean" are all unclaimable for wave-50.** The 10 names are
  refill seats emptied without a git landing (tier B brief), not landed rows; the own-row marker
  scan has nothing to scan and the naming-count falsifier has no first naming commit to count.
  The honest quote is the censoring itself: 0 priced / 0 named landings / 10 seats unscanned as
  landings.
- **The scoped floor did not move.** Wave-48 >=1901 (2026-12-15, probe filed 00:27:27Z) + wave-49
  "13 new since 2026-12-15T00:27:29Z" = >=1914; wave-50's brief (2026-12-15) still states
  >=1914. Stated floors are lower bounds (the hub floor can lag), so this proves only that the
  brief records no new scoped lands beyond the wave-49 batch — it does not prove the hub landed
  nothing. As a recorded-claims reading, though, wave-50 adds 0 to the floor that wave-49 set.
- **Every priced wave after the last non-zero one ran clean on the strict scan.** Wave-38 1/5
  (2026-12-14, kit 1/2 + study 0/3) is the most recent priced non-zero; then wave-39 0/4 and
  wave-41 0/3 (2026-12-14), wave46b 0/9 slice / 0/11 full and wave47 0/5 (2026-12-15) — all
  study-form cohorts, all lower bounds. Wave-42/wave-43/wave-48/wave-50 are NIC/probe-only and
  must not be folded into that clean run as zeros.
- **Every priced recovery in the series changed form; no identical-form repeat passed.**
  Wave-7: 4/4 recoveries landed round 2 by carrier form change. Wave-31: 2/2 in-window
  recoveries (git38, git14) landed round 2 as study+test after a brief-parse outside-FILES FIX.
  Wave-38: the sole evidenced recovery is the kit row (1/2), studies 0/3. git47's carrier:
  form changes 7/7 PASS vs identical repeats 0/8 PASS (2026-12-14). The recovery decision is
  therefore a form change on the FIX ground, never a resubmit.
- **Age screens recoveries badly in both directions.** Wave-31: 6/16 batch ages inside wave-7's
  FIX band (9518-12872 s) with only 2/6 real recoveries (33.3% precision); wave-20: 4/5 ages in
  band with 0/5 recoveries; wave46b: slice median 11170 s sits inside that band with 0/9
  evidenced; wave47: git31 filed 2026-12-14T23:36:58Z and git19 2026-12-14T19:41:32Z both landed
  clean. Age is the filing-cohort queue clock, not a FIX price.
- **The wave-49 window is 27 s; wave-50 has no window.** 2026-12-15T00:31:16Z-00:31:43Z recomputes
  to 27 s (stdlib `datetime`, this run) and is the last hub window in the record; this row filed
  1,841 s after its end and 129 s after HEAD `a2009ec`'s committer clock, so no wave-50 landing
  window can be bracketed from the git clock at this freeze. Brackets from priced waves
  ([141,163] s wave-38, [152,208] s wave46b full, [143,999] s wave47) are cited per cohort,
  never transferred to wave-50.

## Findings

F1. **Wave-50 is NIC for recovery: 0 rows priced, no leg invented.** No wave-50 row id, landing
squash, hub window or proofs line exists in the brief or this clone at HEAD `a2009ec`
(recomputed 2026-12-15); the 10 seats are tier-B refill seats emptied without a git landing.
Every recovery field (rounds, form, FIX->LANDED) is stated as unscanned, never as zero.
F2. **The recovery share is unscanned, not zero — and the denominator is not 10.** "0/10 FIX"
would count refill seats as landings. The honest quote is 0 priced / 0 named landings, with
recovery priced from the predecessor series (wave-38 1/5 the most recent priced non-zero;
wave-39 0/4, wave-41 0/3, wave46b 0/9, wave47 0/5 clean lower bounds; wave-42/43/48 NIC).
F3. **When a recovery is evidenced, it changes form.** Wave-7 4/4, wave-31 2/2 in-window and
wave-38's sole kit recovery all changed vehicle; git47 counts form changes 7/7 PASS against
identical repeats 0/8 PASS. A FIXed row that resubmits unchanged is priced as a repeat, not a
recovery.
F4. **A probe/floor reading is not a landing reading.** Wave-50's scoped floor (>=1914, tier B)
equals wave-49's, and its probe (claimed34/todo8/blocked15) moves claimed/todo sharply against
wave-49 (claimed15/todo24/blocked15, 2026-12-15) with the probe instant unscanned — so probe
mix and floor equality bound what the brief recorded, never what any row did. The blocked-15
HELP set is byte-identical seats across wave47/48/49/50 briefs (2026-12-15) and is cited, never
counted as landings.
F5. **Age is ruled out as the recovery clock on four measured cohorts.** Wave-31 precision 2/6
in band, wave-20 0/4 in band, wave46b slice median 11170 s in band at 0/9, wave47 clean at both
age extremes: an age screen would spend phantom triage rounds on clean rows and miss real
recoveries.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Price wave-50 as censored, never as clean: quote 0 rows priced / 0 named landings / 10 refill seats unscanned as landings, never a FIX rate, a "0/10", or a FIX->LANDED point; price recovery from the measured series instead (own-row markers + main first-parent naming counts where a row is measurable).** Deciding numbers: W50 0/3,101 subjects for `wave50`/`cycle469`/`t_26121501` at HEAD `a2009ec` 2026-12-15T01:00:15Z; hub seconds NIC (`burst/supervisor.py:102-106`); scoped floor >=1914 unchanged from wave-49; predecessor recoveries wave-38 1/5, wave-39 0/4, wave-41 0/3, wave46b 0/9, wave47 0/5 — none may be pooled onto W50. Falsifiable next wave: any W50 row priced with a FIX->LANDED point and no own-row marker or main ancestry quoted for that row refutes it. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Classify recoveries by own-row round markers plus the main first-parent naming-commit count — never by filed age, never by counting the word "fix".** Deciding numbers: wave-38 1/5 markers (kit 1/2, study 0/3) and wave46b 0/9 strict markers vs 182 naive "fix" lines; wave-31 age precision 2/6, wave46b slice median 11170 s in wave-7's band at 0/9 evidenced. | 5 | 5 | 5 | 4 | 5 | **24** |
| 3 | **Require main-side ancestry before any FIX->LANDED point: `merge-base --is-ancestor <landed> origin/main` must pass, and a branch-side READY is quoted as a censored landing with its freeze bound.** Deciding numbers: wave-31's git34 rescue (rounds 1-3) fails ancestry at its freeze while labelled a landing; wave47 5/5 and wave46b 9/9 landed on main with fp = 1 each, so no censor applied there; at this freeze all 42 post-wave-49 commits are branch/study commits, none cycle469. | 5 | 5 | 5 | 4 | 4 | **23** |
| 4 | **On a FIX ground, spend the round-2 form change immediately; an identical-form resubmit is priced as a repeat, not a recovery.** Deciding numbers: wave-7 4/4, wave-31 2/2 in-window and wave-38's sole kit recovery changed form; git47 form changes 7/7 PASS vs identical repeats 0/8 PASS at median interval 1622 s (n=5); dated leg scales FIX->LANDED 1603 s (n=4, git47), FIX->re-READY 911 s (n=4), FIX->READY 1274 s (n=13, git39) stay cited per cohort, never pooled onto a censored wave. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 (REJECTED) | **Read wave-50 as "0/10 FIX, all clean" from the 10 zero-open seats, or screen its recoveries by age/probe mix.** Deciding numbers against: the 10 seats are refill seats with no git landing since BASE (tier B brief), not landed rows; 0 wave-50 subjects in 3,101 commits means the scan never ran; on priced cohorts age precision is 2/6 (wave-31) and 0/9 in band (wave46b slice); the probe instant is unscanned, so claimed34/todo8 cannot price any row. | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1.** It is the only rule decidable today from wave-50's own records: W50
contributes 0 priced rows and no leg, so anything more specific (a recovery share, a
FIX->LANDED point, an age screen, a "0/10") invents evidence the clone does not hold. Rule 2
supplies the classification clock for the next priced wave; rule 3 stops a branch READY being
booked as a landing; rule 4 chooses the recovery form once a FIX is evidenced; rule 5 is
rejected on the numbers above.

## Limits and unscanned scope

- **Wave-50 is NIC in full.** No `t_26121501*` row id, no landing commit, no hub window and no
  proofs line exists in this clone at HEAD `a2009ec` (0/3,101 subjects, recomputed 2026-12-15),
  and the brief names no landed row. All W50 per-row fields (filed, claimed, squash, FIX rounds,
  recovery form, hub LANDED, naming commits, closure) are unscanned; none is estimated, and
  "0 FIX" is explicitly not claimed.
- **The 10 wave-50 refill filings are NIC except this row.** Identifiable in-clone: git30
  `t_2612150102243aa2ad` filed 2026-12-15T01:02:24Z (tier D). The cycle469 refill filings for
  git4, git6, git21, git22, git23, git24, git25, git26, git29 are not in this clone (0
  `t_26121501` subjects) and are unscanned; their own recovery paths are not measured here.
- **This row itself is a post-wave-49 refill.** Filed 2026-12-15T01:02:24Z (tier D), 129 s after
  HEAD `a2009ec` (2026-12-15T01:00:15Z, tier M) and 1,841 s after the wave-49 hub window end
  (tier B); it is not a wave-50 landing and its own path is not measured here.
- **Hub FIX/READY/LANDED seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of`
  drops the event `at` (re-read 2026-12-15) and no board row log is committed. Dated predecessor
  leg scales and brackets are cited per cohort, never interpolated onto W50.
- **Scoped floors are lower bounds.** >=1914 equality (wave-49 to wave-50) shows the brief
  recorded no new scoped lands; the hub floor can lag the true count, so zero hub lands is not
  claimed. The probe instant is unscanned in both briefs.
- **Small n on priced comparators.** n=3 wave-41, n=4 wave-39, n=5 wave-38/wave47, n=9 wave46b
  slice, n=17 wave-31; 0/3, 0/4, 0/5, 0/9 and 1/5 are counts on one batch/day each, not fleet
  rates; no pooled recovery rate is quoted. Wave-49 contributes window/floor only (no FIX scan
  in its studies), so the clean priced run ends at wave47.
- **Sibling overlap, bounded.** No wave-50 sibling file exists in-clone at this freeze; git33
  wave46b owns the [152,208] s bracket method, git4 wave47 owns the scannable-clean shell,
  git13/git11 wave49 own blocked/claimed legs, git34 wave48 owns the probe-only posture — cited
  where they touch this question, not duplicated. The blocked-15/14-seat HELP originals (tier B)
  are cited, never edited, never counted as wave-50 landings.
- Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill10 cycle469, allocation git30 fix-landed-recovery-wave50): 10 seats emptied by routing-out/lease-expiry with no git landing since BASE (git4,6,21,22,23,24,25,26,29,30); probe claimed34/todo8/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open the 10 seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1914; no landed rows/window/proofs named | 2026-12-15 | tool (row brief) | Row set, probe mix, blocked set, scoped count, NIC determination |
| S2 | `git log --all` recomputed this run at HEAD `a2009ec` (committer 2026-12-15T01:00:15Z): 3,101 commits, 183 branch refs; 0 subjects matching `wave50`/`wave-50`/`cycle469`/`cycle470`/`t_26121501`; 42 commits after 2026-12-15T00:31:43Z, all prior-cycle studies 00:33:39Z-01:00:15Z; 0 `studies/*wave50*` files; own row `t_2612150102243aa2ad` decodes filed 2026-12-15T01:02:24Z, lag 1,841 s after wave-49 window end (stdlib `datetime`) | 2026-12-15 | tool (git measurement) | Wave-50 NIC determination, tier-D filed instant, refill bracket |
| S3 | `studies/git33-fix-landed-recovery-wave46b-1214.md` (2026-12-15): 0/9 slice / 0/11 full own-row FIX, commit->LANDED bracket [152,208] s full / [152,205] s slice, filed->land medians 11170 s slice (n=9) / 5837 s full (n=11), naive "fix" 182 lines vs 0 strict | 2026-12-15 | method | Most recent priced recovery cohort, bracket method, word-count falsifier |
| S4 | `studies/git4-fix-to-landed-wave47-1214.md` (2026-12-15): 0/5 own-row FIX evidenced (lower bound), median filed->commit 3887 s (1316-15427 s, n=5), commit->hub bracket [143,999] s, closure 2/2/2/2/1 | 2026-12-15 | method | Scannable-clean shell precedent, bracket range |
| S5 | `studies/git13-blocked-seat-recovery-wave49-1214.md` + `studies/git11-claimed-to-land-cycle-time-wave49-1214.md` (2026-12-15): wave-49 hub 2026-12-15T00:31:16-43Z (27 s, 13 rows, proofs PASS), scoped >=1914 (13 new since 2026-12-15T00:27:29Z), probe claimed15/todo24/blocked15, identical blocked-14 list | 2026-12-15 | tool (peer studies) | Last landed cohort, floor ladder input, probe comparison |
| S6 | `studies/git34-help-escape-resolution-rate-wave48-1214.md` (2026-12-15): wave-48 probe-only (claimed26/todo20/blocked15, scoped >=1901, zero-open git5,7,28,32,34,44), no landing set named, 0 wave48/cycle466 commits measured 2026-12-15T00:41Z | 2026-12-15 | method | Probe-only posture precedent, floor ladder base |
| S7 | `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14): 1/5 evidenced (kit 1/2, study 0/3), ceiling median 7524 s (5534-9251 s, n=5), bracket [141,163] s | 2026-12-14 | method | Most recent priced non-zero wave, form split |
| S8 | `studies/git36-fix-to-landed-wave39-1214.md` (2026-12-14): 0/4, zero-recovery wave, hub 21:46:36-44Z (2026-12-14) | 2026-12-14 | method | Clean priced wave after wave-38 |
| S9 | `studies/git32-fix-landed-recovery-wave41-1214.md` (2026-12-14): 0/3 evidenced, median filed->commit 10904 s (5429-14532 s), 3/3 round-1 clean | 2026-12-14 | method | Clean-wave precedent, age range |
| S10 | `studies/git30-fix-landed-recovery-wave31-1214.md` (2026-12-14): 3/17 evidenced (2/16 in-window round 2 by form change; 1 censored rescue git34 rounds 1-3); batch median 11605.5 s; age precision 2/6 in wave-7 band | 2026-12-14 | method | Censor/ancestry rule, age falsifier |
| S11 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY median 911 s (308/581/1241/1303, n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4); form changes 7/7 PASS vs identical repeats 0/8 PASS (median interval 1622 s, n=5) | 2026-12-14 | method | Form-change split, dated leg scales (cited, not pooled) |
| S12 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated leg scale (cited, not pooled) |
| S13 | `studies/git46-fix-to-landed-wave42-1214.md` (2026-12-14) + `studies/git30-fix-landed-recovery-wave43-1214.md` (2026-12-14): wave-42 NIC at its freeze, wave-43 0/15 priced unscanned (hub 2026-12-14T22:47:40-48:12Z, 32 s recomputed) | 2026-12-14 | method | NIC precedents on this slug |
| S14 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read this run 2026-12-15); no board export in `git log --all` | 2026-12-15 | tool | NIC boundary for every per-row hub second; "0 FIX" is unscanned for W50 |

Dated tally: S1-S14 = 14 dated sources, 2026-12-14 to 2026-12-15, inside the 60-day tool
threshold at reference date 2026-12-15. Medians, the 27 s window span, 129 s / 1,841 s lags and
the >=1901 + 13 = >=1914 floor step are ordinary stdlib `datetime`/integer computations on the
stated rows (proven math, flagged, not counted).

## FILES

studies/git30-fix-landed-recovery-wave50-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git30-fix-landed-recovery-wave50-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave50-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave50-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing
harness `opencode.json` edit (present before this row's first edit) is restored before commit
and never staged.
