# git30 fix-landed-recovery-wave43 1214: FIX->LANDED recovery on the wave-43 cohort — 0/15 rows priced in-clone (unscanned, not zero), recovery priced from the measured predecessor series

Study date: 2026-12-14

Slug: `git30-fix-landed-recovery-wave43-1214` · Seat: git30 · This row: `t_261214225403800c33`
(SL-GOAL fill15 cycle458; filed 2026-12-14T22:54:03Z by row-id decode, tier D) · Scope: of the
15 rows landed git in the wave-43 batch at hub 2026-12-14T22:47:40-48:12Z (tier B, proofs PASS;
seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; probe claimed13/todo22/blocked15; blocked15/
14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1863, 15 new
since 22:41:48Z), which landings came back from a FIX, what the recovery path cost, how much of
the FIX->LANDED leg is measurable in-clone when the hub FIX/READY seconds and the landing
squashes themselves are not, and which single rule a lead should apply at the next wave so a
real recovery is priced by the right clock and a censored wave is not misread as a clean one.

Gap-only vs the wave-43 siblings (cite landed rows, do not duplicate): git4
(`studies/git4-fix-to-landed-wave43-1214.md`, landed `965de41` 2026-12-14T23:58:51Z) owns the
FIX->READY->LANDED leg decomposition and the stray-file-vs-parse ground check for this cohort;
git1 (`1d07ae7` 2026-12-14T23:44:42Z) and git8 (`8a01380` 2026-12-14T23:44:47Z) own double-landing
rework; git10 (`6776fc5` 2026-12-14T23:44:39Z) owns HELP escape resolution; git11 (`4da38c0`
2026-12-14T23:58:42Z) owns claimed->land cycle time. This file owns only the recovery
classification of the same 15 rows — evidenced recoveries, rounds, recovery form, censor — and
cites those allocations instead of re-deriving their legs. git18 (`697d382` 2026-12-15T00:16:22Z)
and git20 (`2003615` 2026-12-15T00:19:25Z) are branch-only at this freeze (not ancestors of HEAD),
cited as context, never pooled.

FILES: studies/git30-fix-landed-recovery-wave43-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave43-1214.md` answering the
  fill15 cycle458 git30 allocation: FIX->LANDED recovery wave-43. Done-when: question; method
  (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact slug is fixed by this seat's
  predecessor studies (`studies/git30-fix-landed-recovery-wave31-1214.md`,
  `studies/git30-fix-landed-recovery-wave20-1214.md`, `studies/git30-fix-landed-recovery-wave7-1214.md`,
  all 2026-12-14) and by git32's wave-41 sibling (`studies/git32-fix-landed-recovery-wave41-1214.md`,
  2026-12-14): fix the cohort by the squash commits, decode row ids for filed times, count a
  landing as a FIX recovery only on its own round-N marker (`## FIX answer` or
  `[burst_lander round N]`), never impute a stamp, require main-side ancestry before any
  FIX->LANDED point, score a ranked recipe. Gap this file fills: wave-43 is the first allocated
  recovery wave whose landing squashes are absent from the clone in full — the classification
  itself is censored (0/15 priced), so the file states the censoring and prices recovery from
  the dated predecessor series instead of printing "0/15 FIX".
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `6a29207` (committer
  2026-12-14T19:13:48-05:00 = 2026-12-15T00:13:48Z, tier M) with stdlib `datetime` and git reads
  (`%cI` normalised to UTC, `log --all`, `merge-base --is-ancestor`): no `t_261214224*` row id
  exists in `git log --all` (0 hits, recomputed this run), so no wave-43 landing squash, filed
  instant, or per-row hub second is in this clone (tier B hub window only, 32 s span recomputed:
  22:47:40Z to 22:48:12Z). My own row `t_261214225403800c33` decodes filed 2026-12-14T22:54:03Z
  (tier D), giving git30's refill-filed lag a bracket [351, 383] s against the hub window.
  Seven sibling cycle458 refill rows are identifiable in `--all` (git1 `1d07ae7`, git4 `965de41`,
  git8 `8a01380`, git10 `6776fc5`, git11 `4da38c0` ancestors of HEAD; git18 `697d382`, git20
  `2003615` branch-only); the other seven seats' refill filings are NIC. Per-row hub READY/FIX/
  LANDED seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`,
  re-read this run).
- **PLAN:** (1) re-confirm wave-43 absence at this HEAD (row-id prefix + ancestry, tier M);
  (2) tabulate the wave-43 cohort from the brief (tier B: 15 rows, 15 seats, 22:47:40-48:12Z,
  proofs PASS) with every per-row field marked NIC; (3) decode this row's filing instant and
  bracket git30's refill lag; (4) price the measured predecessor recovery cohorts (wave-7,
  wave-20, wave-31, wave-32, wave-41) and the dated leg scales (git39/git46/git47) without
  pooling tiers or cohorts into a fleet rate; (5) score the ranked recipe; (6) state limits/
  unscanned scope; (7) checker sub-agent runs the brief CHECK, freshness and the full suite;
  (8) commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope stated (wave-43 NIC, no invented
  leg); freshness exit 0 at reference 2026-12-14; only this file in the committed diff; full
  suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, re-verified
2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the 15 rows of the wave-43 cohort on 2026-12-14 (hub LANDED window 22:47:40-48:12Z, tier B,
proofs PASS; seats git1, git3, git4, git8, git10, git11, git18, git20, git21, git26, git30,
git35, git39, git45, git48), which landings came back from a FIX, what did the recovery path
look like (rounds evidenced, recovery form, censor), how much of the FIX->LANDED leg is
measurable in-clone, and which single rule should a lead apply at the next wave so a recovery
is priced by the right clock and a censored wave is not misread as a clean wave?

One-line answer: **wave-43 cannot be classified in-clone — no `t_261214224*` row id and no
wave-43 landing squash exists in `git log --all` at HEAD `6a29207` (recomputed 2026-12-14), so
0 of 15 rows are priced, the own-row FIX-marker scan has nothing to scan, and "0/15 FIX" is
unscanned, not zero. The only wave-43 leg computable here is the refill bracket (git30's own
row filed 2026-12-14T22:54:03Z, lag [351, 383] s against the hub window, tier D-B). Recovery is
therefore priced from the measured predecessor series: wave-31 is the last non-zero recovery
wave (3/17 evidenced, 2/16 landed in-window on round 2 by form change, 1 censored rescue),
wave-41 is round-1 clean (0/3), and every evidenced recovery in the series changed delivery
form (wave-7 4/4, wave-31 2/2 in-window; git47 form changes 7/7 PASS vs identical repeats 0/8).
DECIDED: price wave-43 as censored — quote 0 rows priced / 15 unscanned, never a FIX rate —
and classify future recoveries by own-row markers plus main first-parent naming counts, never
by filed age (ranked rules 1-2).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, Mq = quoted inside landed content, NIC = not in clone):

- **Set W43 — wave-43 cohort (tier B only, n=15 rows / 15 seats, 2026-12-14).** The 15
  brief-named rows landed at hub 22:47:40-48:12Z (32 s span, recomputed this run), one per
  emptied seat, proofs PASS; probe context (tier B): claimed13/todo22/blocked15, doubles
  git2,9,10,13,14,16,19,24,27,34,40,42, zero-open exactly the 15 landing seats, scoped landed
  >=1863 (15 new since 22:41:48Z). No `t_261214224*` row id exists in `git log --all` at HEAD
  `6a29207` (0 hits, recomputed this run), so the carrier commits are not git objects in this
  clone. Time fields — `t(filed)`, `t(squash)`, `t(FIX)`, `t(re-READY)`, `t(hub LANDED)` — are
  unavailable for all 15 rows (tier B window only); per-row hub seconds are NIC
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-14). This row
  itself, `t_261214225403800c33` filed 22:54:03Z (tier D), is a post-batch refill filed after
  the window end and is not part of W43.
- **Set F — evidenced FIX recoveries (tier Mq, n=0 priced for W43).** A landing counts as a FIX
  recovery only if its own delivered content carries its own row's round-N marker
  (`## FIX answer` or a `[burst_lander round N]` quote), the house criterion fixed by the
  wave-6/wave-7/wave-20/wave-31 git30 studies. For W43 the scan cannot run: no landed content
  is in this clone, so Set F is empty by censoring, not by measurement.
- **Set C — measured predecessor recovery cohorts (cited, tier M/Mq, never pooled into a fleet
  rate):** wave-7 (`studies/git30-fix-landed-recovery-wave7-1214.md`, 2026-12-14): 4/15
  evidenced recoveries, all round 1->2 by form change, filed->squash 9518-12872 s (median
  10616.5 s, n=4). Wave-20 (`studies/git30-fix-landed-recovery-wave20-1214.md`, 2026-12-14):
  0/5 evidenced, median filed->squash 11659 s (2227-11674 s), 4/5 ages inside wave-7's FIX band.
  Wave-31 (`studies/git30-fix-landed-recovery-wave31-1214.md`, 2026-12-14): 3/17 evidenced
  (17.6%), 2/16 landed in-window on round 2 by form change (git38 `ac3291c`, git14 `42c5ffd`),
  1 censored rescue (git34 rounds 1-3, branch-side READY not on main at its freeze); batch
  median filed->land 11605.5 s; age screen inside wave-7's band 2/6 = 33.3% precision.
  Wave-32 (`studies/git32-fix-landed-recovery-wave32-1214.md`, 2026-12-14): 0/25 evidenced,
  25/25 exactly one naming commit. Wave-41 (`studies/git32-fix-landed-recovery-wave41-1214.md`,
  2026-12-14): 0/3 evidenced, median filed->commit 10904 s (5429-14532 s), 3/3 round-1 clean.
- **Set L — dated leg scales (method, cited, never interpolated onto W43):** git47
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14): FIX->LANDED median 1603 s
  (n=4), form changes 7/7 PASS vs identical-form repeats 0/8 PASS; git46
  (`studies/git46-fix-to-landed-wave7-1214.md`, 2026-12-14): FIX->re-READY 911 s (n=4),
  re-READY->LANDED 732 s (n=4); git39 (`tests/test_git39_fix_to_ready_cycle_time_1214.py`,
  2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6).
- **Bands:** delivery form (study `.md` only vs study+test carrier); own-row FIX evidence
  (marker vs none vs unscannable); rounds evidenced (1 / 2 / >=3 / NIC); age band relative to
  wave-7's FIX band (9518-12872 s in vs out); landing status (on main vs branch-side censored
  vs NIC); refill lag (tier D-B bracket). Every rate states its denominator; a band with n < 5
  is a count or a point, never a headline.

## Results table (n + medians/rates)

### Table 1 — Wave-43 (this file) against the measured predecessor recovery cohorts

| Measure | Wave-43 (this file) | Wave-31 (measured) | Wave-41 (measured) | Wave-20 (measured) | Wave-7 (measured) |
|---|---:|---:|---:|---:|---:|
| Rows in cohort | **15** | 17 (16 batch + 1 rescue) | 3 | 5 | 15 |
| Rows priced in-clone | **0** (all NIC) | 17 | 3 | 5 | 15 |
| Evidenced FIX recoveries | unscanned — not zero | **3/17** (2/16 in-window) | **0/3** | **0/5** | **4/15** |
| Recovery form | NIC | 2/2 in-window round-2 form change; 1 censored carrier-first | 3/3 round-1 study `.md` | 5/5 round-1 study `.md` | 4/4 round-2 carrier form change |
| Median filed->land age | not available | 11605.5 s (batch n=16) | 10904 s (n=3) | 11659 s (n=5) | 10616.5 s (recoveries, n=4) |
| Age range | not available | 1370-22689 s (batch) | 5429-14532 s | 2227-11674 s | 9518-12872 s (recoveries) |
| Ages inside wave-7 FIX band | not available | 6/16, precision **2/6 = 33.3%** | 0 recoveries at either age end | 4/5 in band, 0 recoveries | — (band source) |
| Naming commits in clone | **0 reachable** | fp = 1, 17/17 rows | fp = 1, `--all` = 2, 3/3 | fp = 1, 5/5 | 1 each, 15/15 |
| FIX->LANDED point | NIC 15/15 | NIC (censored rescue leg) | none exists | none exists | cited scales only |

### Summary bands (recomputed 2026-12-14 with stdlib `datetime`; W43 contributes no measured cell)

| Band | n | Median age filed->land | Range | Evidenced recoveries | Rounds evidenced | Landing status |
|---|---:|---:|---|---:|---|---|
| Wave-43 cohort (tier B/NIC) | 15 | not available | not available | unscanned | NIC 15/15 | tier B only, 0 squashes reachable |
| Wave-31 batch (measured) | 16 | 11605.5 s (193.4 min) | 1370-22689 s | 2/16 = 12.5% | 14/16 round 1, 2/16 round 2 | 16/16 on main |
| Wave-31 block incl. rescue | 17 | — | — | 3/17 = 17.6% | 14 round 1; 2 round 2; 1 rounds 1-3 censored | 16/17 on main |
| Wave-41 cohort (measured) | 3 | 10904 s (181.7 min) | 5429-14532 s | 0/3 = 0% (lower bound) | 3/3 round 1 | 3/3 on main |
| Wave-20 cohort (measured) | 5 | 11659 s (194.3 min) | 2227-11674 s | 0/5 = 0% (lower bound) | 5/5 round 1 | 5/5 on main |
| Wave-43 git30 refill (tier D-B) | 1 | lag bracket [351, 383] s | point bracket | — | refill filed 22:54:03Z | this row, post-batch |

Deciding numbers:

- **Zero computable wave-43 recoveries.** 0 hits for `t_261214224*` in `git log --all` at HEAD
  `6a29207` (committer 2026-12-14T19:13:48-05:00, recomputed 2026-12-14); no wave-43 landing
  squash is reachable and per-row hub READY/FIX/LANDED seconds are NIC
  (`burst/supervisor.py:102-106`). Each wave-43 row's filed->squash age, rounds, recovery form
  and FIX->LANDED point are therefore unavailable — the cohort contributes no cell to any median.
- **"0/15 FIX" is not claimed for wave-43.** The own-row marker scan cannot run (no landed
  content in this clone) and a hub FIX that changed no visible form would leave no marker
  anyway; the count is unscanned, not zero. The in-clone falsifier — a second naming commit
  for a row id — cannot be applied because the first naming commit does not exist here.
- **Every priced recovery in the series changed form; no identical-form repeat passed.**
  Wave-7: 4/4 recoveries landed round 2 by carrier form change. Wave-31: 2/2 in-window
  recoveries (git38, git14) landed round 2 as study+test after a brief-parse outside-FILES FIX.
  git47's carrier: form changes 7/7 PASS vs identical repeats 0/8 PASS (2026-12-14). The
  recovery decision is therefore a form change on the FIX ground, never a resubmit.
- **Age screens recoveries badly in both directions.** Wave-31: 6/16 batch ages inside wave-7's
  FIX band (9518-12872 s) with only 2/6 real recoveries (33.3% precision); the deepest recovery
  (git34, 3+ rounds) has both its ages outside the band (4474 s, 38290 s). Wave-20: 4/5 ages in
  band with 0/5 recoveries. Wave-41: ages 5429-14532 s with 0/3 recoveries at either end. Age
  is the filing-cohort queue clock, not a FIX price.
- **The hub window is 32 s, not 40 s.** 22:47:40Z to 22:48:12Z recomputes to 32 s (stdlib
  `datetime`, this run); the per-row offset bracket still cannot be assigned from a batch
  window (committer order is never hub order), and git30's refill lag is quoted as the bracket
  [351, 383] s, never a point.

## Findings

F1. **Wave-43 is NIC for recovery: 0 of 15 rows priced, no leg invented.** No wave-43 row id,
landing squash, or per-row hub second exists in this clone at HEAD `6a29207` (recomputed
2026-12-14); the 15 landings are tier B only (this row's brief). Every recovery field (rounds,
form, FIX->LANDED) is stated as unscanned 15/15, never as zero.
F2. **The recovery share is unscanned, not zero.** "0/15 FIX-evidenced" cannot be printed for
wave-43: the marker scan has nothing to scan, and hub FIX notes are NIC. The honest quote is
the censoring itself — 0 priced / 15 unscanned — with recovery priced from the predecessor
series (wave-31 3/17 the last non-zero wave; wave-41 0/3 and wave-20 0/5 clean lower bounds).
F3. **When a recovery is evidenced, it changes form.** Wave-7 4/4 and wave-31 2/2 in-window
recoveries landed on round 2 in carrier form after the brief-parse outside-FILES ground;
git47 counts form changes 7/7 PASS against identical repeats 0/8 PASS. A FIXed row that
resubmits unchanged is priced as a repeat, not a recovery.
F4. **A branch-side READY is a censored landing, not a recovery point.** Wave-31's git34 rescue
(rounds 1-3, carrier+study pair on a `burst/<row>` branch) was unlanded at its freeze despite
git3's "land 2" label; `merge-base --is-ancestor` against main is the deciding test before any
FIX->LANDED point is quoted.
F5. **Age is ruled out as the recovery clock on three measured cohorts.** Wave-31 precision
2/6 in band, wave-20 0/4 in band, wave-41 0/3 at both age ends: an age screen would have spent
phantom triage rounds on clean rows and missed the deepest recovery entirely.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Price wave-43 as censored, never as clean: quote 0 rows priced / 15 unscanned, never a FIX rate or a FIX->LANDED point, and price recovery from the measured series instead (own-row markers + main first-parent naming counts where a row is measurable).** Deciding numbers: W43 0 `t_261214224*` hits in `git log --all` at HEAD `6a29207` (recomputed 2026-12-14); hub seconds NIC (`burst/supervisor.py:102-106`); predecessor recoveries wave-31 3/17, wave-7 4/15, wave-41 0/3, wave-20 0/5 — none may be pooled onto W43. Falsifiable next wave: any W43 row priced with a FIX->LANDED point and no own-row marker or main ancestry quoted for that row refutes it. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Classify recoveries by own-row round markers plus the main first-parent naming-commit count — never by filed age.** Deciding numbers: wave-31 3/17 markers vs 6/16 ages in band at 2/6 precision; wave-20 0/5 markers with 4/5 ages in band; wave-41 0/3 markers with ages 5429-14532 s and the median 10904 s pricing nothing. | 5 | 5 | 5 | 4 | 5 | **24** |
| 3 | **Require main-side ancestry before any FIX->LANDED point: `merge-base --is-ancestor <landed> origin/main` must pass, and a branch-side READY is quoted as a censored landing with the freeze bound.** Deciding numbers: wave-31's git34 rescue pair (33816 s land1->prep span) fails ancestry at its freeze while labelled "land 2" by git3; wave-41 3/3 and wave-20 5/5 landed on main with fp = 1 each, so no censor applied there. | 5 | 5 | 5 | 4 | 4 | **23** |
| 4 | **On a brief-parse FIX ground, spend the round-2 form change immediately; an identical-form resubmit is priced as a repeat, not a recovery.** Deciding numbers: wave-7 4/4 and wave-31 2/2 in-window recoveries changed form; git47 form changes 7/7 PASS vs identical repeats 0/8 PASS at median interval 1622 s (n=5); dated leg scales FIX->LANDED 1603 s (n=4, git47), FIX->re-READY 911 s (n=4, git46) stay cited per cohort, never pooled onto a clean wave. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 (REJECTED) | **Screen wave-43 recoveries by filed age, or print "0/15 FIX" / a pooled fleet recovery rate.** Deciding numbers against: W43 has no filed instants in-clone at all (0 row-id hits, tier B window only); on priced cohorts age precision is 2/6 (wave-31) and 0/4 in band (wave-20); pooling 3/17 + 0/3 + 0/5 + 4/15 across waves/days would invent a fleet rate no single wave measured. | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1.** It is the only rule decidable today from wave-43's own records: W43
contributes 0 priced rows and no leg, so anything more specific (a recovery share, a
FIX->LANDED point, an age screen) invents evidence the clone does not hold. Rule 2 supplies
the classification clock for the next priced wave; rule 3 stops a branch READY being booked
as a landing; rule 4 chooses the recovery form once a FIX is evidenced; rule 5 is rejected
on the numbers above.

## Limits and unscanned scope

- **Wave-43 is NIC in full.** No `t_261214224*` row id, no landing commit, and no per-row hub
  second exists in this clone at HEAD `6a29207` (recomputed 2026-12-14). All W43 per-row fields
  (filed, squash, FIX rounds, recovery form, hub LANDED, naming commits, closure) are
  unscanned; none is estimated, and "0 FIX" is explicitly not claimed.
- **Seven of fifteen refill filings are NIC.** Identifiable cycle458 refill rows in `git log
  --all`: git1 `t_2612142253470c8729` filed 22:53:47Z, git4 `t_26121422535083905d` 22:53:50Z,
  git8 `t_26121422535231092f` 22:53:52Z, git10 `t_261214225353c7e9f2` 22:53:53Z, git11
  `t_2612142253556454ad` 22:53:55Z, git18 `t_2612142253567dea26` 22:53:56Z, git20
  `t_2612142253582cc638` 22:53:58Z (all tier D), plus this row git30 22:54:03Z; the refill
  filings for git3, git21, git26, git35, git39, git45, git48 are not in this clone and are
  unscanned. git18 `697d382` and git20 `2003615` are branch-only (not ancestors of HEAD),
  cited as context only.
- **This row itself is a post-batch refill.** `t_261214225403800c33` filed 22:54:03Z (tier D),
  351-383 s after the hub window; it is not part of W43 and its own recovery path is not
  measured here.
- **Hub FIX/READY/LANDED seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of`
  drops the event `at` (re-read 2026-12-14) and no board row log is committed (0
  `t_261214224*` hits in `git log --all`, recomputed 2026-12-14). Dated predecessor leg scales
  are cited, never interpolated onto W43.
- **Small n on priced comparators.** n=3 wave-41, n=5 wave-20, n=17 wave-31; 0/3, 0/5 and
  3/17 are counts on one batch/day each, not fleet rates; no pooled recovery rate is quoted.
- **Sibling overlap, bounded.** git4 owns the wave-43 leg decomposition and ground check;
  git1/git8 own double-landing rework; git10 owns HELP escape; git11 owns claimed->land; git18
  owns claim-age distribution; git20 owns pulse releases — cited where they touch this
  question, not duplicated. The blocked-15/14-seat HELP originals (tier B) are cited, never
  edited, never counted as wave-43 landings.
- Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill15 cycle458, allocation git30 fix-landed-recovery-wave43): wave-43 hub land window 2026-12-14T22:47:40-48:12Z, 15 rows (seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48, proofs PASS); probe claimed13/todo22/blocked15; doubles git2,9,10,13,14,16,19,24,27,34,40,42; zero-open the 15 landing seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1863 (15 new since 22:41:48Z) | 2026-12-14 | tool (row brief) | Row set, hub window, probe mix, blocked set |
| S2 | `git log --all` recomputed this run at HEAD `6a29207` (committer 2026-12-14T19:13:48-05:00 = 2026-12-15T00:13:48Z): 0 hits for `t_261214224*`, no wave-43 landing squash reachable; own row `t_261214225403800c33` decodes filed 2026-12-14T22:54:03Z, refill lag bracket [351, 383] s (stdlib `datetime`); sibling refill decodes git1 22:53:47Z, git4 22:53:50Z, git8 22:53:52Z, git10 22:53:53Z, git11 22:53:55Z, git18 22:53:56Z, git20 22:53:58Z (git18 `697d382` / git20 `2003615` branch-only, `merge-base --is-ancestor` fails vs HEAD) | 2026-12-14 | tool (git measurement) | Wave-43 NIC determination, tier-D filed instants, refill brackets |
| S3 | `studies/git30-fix-landed-recovery-wave31-1214.md` (this seat, 2026-12-14): 3/17 evidenced recoveries (2/16 in-window round 2 by form change — git38 `ac3291c`, git14 `42c5ffd`; 1 censored rescue git34 rounds 1-3); batch median filed->land 11605.5 s; age precision 2/6 = 33.3% in wave-7's band; marker + ancestry criterion | 2026-12-14 | method | Last non-zero recovery wave, age-screen falsifier, censor rule |
| S4 | `studies/git32-fix-landed-recovery-wave41-1214.md` (2026-12-14): 0/3 evidenced recoveries, median filed->commit 10904 s (5429-14532 s), 3/3 round-1 clean, fp = 1 / `--all` = 2 baseline | 2026-12-14 | method | Clean-wave precedent, naming-count baseline |
| S5 | `studies/git30-fix-landed-recovery-wave20-1214.md` (2026-12-14): 0/5 evidenced recoveries, median filed->squash 11659 s (2227-11674 s), 4/5 ages inside wave-7's FIX band 9518-12872 s | 2026-12-14 | method | Age-trap precedent, criterion definition |
| S6 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): 4/15 evidenced recoveries, all round 1->2 by form change; filed->squash 9518-12872 s (median 10616.5 s, n=4) | 2026-12-14 | method | FIX age band, recovery census baseline |
| S7 | `studies/git32-fix-landed-recovery-wave32-1214.md` (2026-12-14): 0/25 evidenced recoveries, 25/25 exactly one naming commit | 2026-12-14 | tool (peer study) | Clean-cohort contrast |
| S8 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->LANDED median 1603 s (n=4); form changes 7/7 PASS vs identical repeats 0/8 PASS | 2026-12-14 | method | Form-change split, FIX-leg scale (cited, not pooled) |
| S9 | `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14): FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4) | 2026-12-14 | method | Dated leg scale (cited, not pooled) |
| S10 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated leg scale (cited, not pooled) |
| S11 | `studies/git4-fix-to-landed-wave43-1214.md` (landed `965de41` 2026-12-14T23:58:51Z): wave-43 NIC at its freeze HEAD `681d812` (2026-12-14T23:23:22Z), 0/15 priced, ground-check rule | 2026-12-14 | tool (peer study) | Same-cohort NIC precedent, sibling boundary |
| S12 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read this run); no board export in `git log --all` | 2026-12-14 | tool | NIC boundary for every per-row hub second; "0 FIX" is unscanned for W43 |

Dated tally: S1-S12 = 12 dated sources, 2026-12-14, inside the 60-day tool threshold at
reference date 2026-12-14. Medians, the 32 s window span, and refill brackets are ordinary
stdlib `datetime` computations on the stated rows (proven math, flagged, not counted).

## FILES

studies/git30-fix-landed-recovery-wave43-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git30-fix-landed-recovery-wave43-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave43-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave43-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing
harness `opencode.json` edit (present before this row's first edit) is restored before commit
and never staged.
