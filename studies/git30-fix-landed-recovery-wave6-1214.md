# git30 fix-landed-recovery-wave6 1214: FIX->LANDED recovery on the wave-6 cohort

Study date: 2026-12-14

Slug: `git30-fix-landed-recovery-wave6-1214` · Seat: git30 · This row: `t_26121411344549c20c`
(SL-GOAL fill18 cycle394; filed 2026-12-14) · Scope: for the thirteen rows that landed in the
wave-6 batch of 2026-12-14 (hub 10:46-11:15Z; probe 2026-12-14T11:17Z), what FIX->LANDED
recovery path did each take — how many FIX rounds survived, where the time went leg by leg, and
what changed in the diff each round — and which single rule should a lead apply next wave?
Gap-only vs siblings: git50 owns FIX->READY->LANDED paths on the wave-5 batch
(`studies/git50-fix-to-landed-wave5-1214.md`, 2026-12-14); git30 wave5 owns the joined
rounds x legs x file changes on the 2026-12-11..13 exact-second recoveries
(`studies/git30-fix-landed-recovery-1214.md`, 2026-12-14); git33 owns the aggregate
lander-marker share (`tests/test_git33_landed_after_fix_share_1214.py`, 2026-12-14).
This file owns the wave-6 cohort only and cites those cuts instead of repeating them.

FILES: studies/git30-fix-landed-recovery-wave6-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave6-1214.md` answering the
  fill18 cycle394 git30 allocation: FIX->LANDED recovery on the wave-6 cohort. Done-when:
  question; method (row sets + time fields, bands); results table (n + medians/rates);
  ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full
  suite green; only this file in the committed diff.
- **BEST:** Reuse, do not rebuild. The wave-5 exact-second recoveries (git43/gen-1, git14,
  git41, git5, git23) and the wave-5 escalators (git34, git46, git18, git30-predecessor,
  git23) are already audited (`studies/git30-fix-landed-recovery-1214.md`, 2026-12-14).
  Gap this file fills: no row joins rounds x legs x per-round file changes on the wave-6
  landings, and the wave-6 hub note seconds are not in this clone, so the legs are quoted
  as brackets only.
- **DATA:** Measured 2026-12-14 in this worktree. Set A (wave-6 landings): thirteen row ids
  and the landing window 2026-12-14T10:46-11:15Z plus probe 2026-12-14T11:17Z come from the
  fill18 cycle394 brief (tier B). Per-row FIX/READY/LANDED seconds and per-round commits
  for wave-6 are NIC in this clone (`burst/supervisor.py:102-106` drops note epochs,
  re-read 2026-12-14). Context numbers below are tier-B/M quotes reused from the wave-5
  study and its carrier tests, cited not recomputed here.
- **PLAN:** (1) tabulate the wave-6 cohort as landed (n=13) plus the one blocked row (git1);
  (2) state which legs are computable vs NIC; (3) carry the wave-5 deciding numbers as
  context bounds only; (4) score a ranked recipe; (5) checker sub-agent runs the brief
  CHECK + freshness + full suite; (6) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results table with n + medians/rates (NIC stated
  where a median cannot be computed); ranked recipe with deciding numbers; limits/unscanned
  scope stated; freshness exit 0; only this file in the committed diff; full suite green.

## Question

When the wave-6 rows took a FIX and later landed, what did the recovery path look like:
how many FIX rounds did landing take, how was the FIX->LANDED time split between the seat
leg (FIX->re-READY) and the queue leg (re-READY->LANDED), and what changed in the diff on
each round? Which path feature — not ground prevalence, not file count — decides whether
the next round lands or redraws the same FIX?

One-line answer: **the wave-6 cohort landed thirteen rows in a 29-minute window
(2026-12-14T10:46-11:15Z) but their per-row FIX/READY/LANDED seconds are not in this
clone, so legs for this cohort are brackets only (NIC); the deciding feature carried over
from the wave-5 cohort is the same — ground location, not leg speed.** In the wave-5
exact-second cohort a 1-FIX in-diff path landed in 1134-2010 s (median 1603 s, n=4) while
brief-parse grounds consumed a median 2982.5 s of same-form repeats (n=4 timed) and landed
only at the form-change round. Wave-6 adds no evidence that contradicts this split, and
adds one new blocked seat (git1) whose HELP escape is tracked separately (git21/git24,
cycle394). DECIDED: classify the FIX ground's location at round 1 — in-diff grounds
repair same-form, brief-parse grounds change form that same round, and a second identical
ground makes form change mandatory (ranked recipe rule 1).

## Method

Row sets and time fields (all timestamps UTC; tiers M = measured in git this run,
Mq = quoted inside a landed carrier, B = brief/hub-relayed in a landed audit,
D = derived interval, NIC = not in clone):

- **Set A — wave-6 landed cohort (tier B, n=13 rows, 2026-12-14).** Rows landed
  2026-12-14T10:46-11:15Z per the fill18 cycle394 brief: git2, git5, git21, git22, git23,
  git24, git25, git26, git28, git29, git30, git49, git50. Time fields requested:
  `t(FIX)`, `t(re-READY)`, `t(LANDED)`, plus per-round builder commits. All per-row
  seconds are NIC in this clone (no board export; `burst/supervisor.py:102-106` drops note
  epochs), so no FIX->re-READY or re-READY->LANDED leg is computed for this cohort and no
  median is stated from them. Landing window is the only interval on record (B).
- **Set B — wave-6 blocked seat (tier B, n=1, 2026-12-14).** git1 was newly blocked at the
  probe (HELP original). Its recovery timing belongs to the HELP-escape studies (git21,
  git24, cycle394) and is cited, not duplicated here. It contributes zero landed paths.
- **Set C — context only, never pooled (wave-5 exact-second recoveries, tier B/M, n=5
  rows / 6 trips, 2026-12-11 to 2026-12-13).** git43 gen-1, git14, git41, git5 (two
  trips), git23. Quoted instants and recomputed legs in
  `studies/git30-fix-landed-recovery-1214.md` (2026-12-14): FIX->re-READY median 1272 s
  (n=6 trips, range 308-2064), final re-READY->LANDED median 769 s (n=5, range 553-1819),
  1-FIX FIX->LANDED median 1603 s (n=4, range 1134-2010), 2-FIX total 7283 s. Cited as
  bounds only; not pooled with Set A.
- **Set D — context only, never pooled (wave-5 escalators, tier Mq->M, timed n=4, file
  pattern n=5, 2026-12-14).** git34, git46, git18, git30-predecessor (timed), plus
  git23 (date-only). Recomputed in `studies/git30-fix-landed-recovery-1214.md`
  (2026-12-14): r1->r2 median 1619 s, r2->r3 median 1208.5 s, same-form span median
  2982.5 s (range 2313-3095), r3->landed median 2114.5 s, r1->landed median 5050 s.
  Cited as bounds only.
- **Bands.** Rounds-to-land: 1 FIX vs 2 FIX (Set C, context). Ground location: in-diff
  (content/conflict/stray file in the builder diff) vs brief-parse (allocated path absent
  from `files_of(brief FILES)`; live re-measure 2026-12-14: prose -> `['One']`, seat-prefixed
  allocation -> `['git30']`, plain path -> `[path]`). Leg bands in seconds as tabled.
  Landed-only sets throughout: every rate is conditional on landing (see Limits).

## Results table (n + medians/rates)

### Set A — wave-6 landed cohort (tier B window only; legs NIC)

| Seat · row | Land window (UTC, B) | FIX rounds (NIC) | FIX->re-READY (s, NIC) | re-READY->LANDED (s, NIC) | FIX->LANDED (s, NIC) | Landed diff (NIC) |
|---|---|---:|---:|---:|---:|---|
| git2 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git5 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git21 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git22 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git23 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git24 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git25 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git26 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git28 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git29 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git30 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git49 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |
| git50 · row id per brief (2026-12-14) | 2026-12-14T10:46-11:15Z | NIC | NIC | NIC | NIC | NIC |

Set A aggregates: n=13 landed rows; landing span 29 min (2026-12-14T10:46-11:15Z);
probe 2026-12-14T11:17Z; FIX/READY/LANDED legs NIC for every row, so no median or
rate is stated for this cohort. Any per-row number quoted for wave-6 without a tier-M
carrier commit or a tier-B hub instant is invented and must not be used.

Set B (blocked): n=1 (git1), HELP original, contributes zero landed paths; tracked by
git21 (blocked-seat recovery) and git24 (HELP escape), cycle394, 2026-12-14.

### Context (not pooled): wave-5 exact-second recoveries (Set C, 2026-12-11 to 2026-12-13)

| Measure | n | Median (s) | Range (s) |
|---|---:|---:|---|
| FIX->re-READY per trip | 6 trips | 1272 | 308-2064 |
| Final re-READY->LANDED per row | 5 rows | 769 | 553-1819 |
| First FIX->LANDED, 1-FIX rows | 4 rows | 1603 | 1134-2010 |
| First FIX->LANDED, 2-FIX row (git5) | 1 row | 7283 | — (3.65x git41's 1998 s; 4.54x the 1-FIX median) |
| Landed files per row | 5 rows | 1 | 1-1 (5/5 exactly 1 file) |

### Context (not pooled): wave-5 escalators (Set D, 2026-12-14)

| Leg (commit-time proxy, Mq->M) | Median (s) | Range (s) |
|---|---:|---|
| r1->r2 (same-form repeat 1) | 1619 | 1348-1783 |
| r2->r3 (same-form repeat 2) | 1208.5 | 965-1622 |
| Same-form span r1->r3 | 2982.5 | 2313-3095 |
| r3->landed carrier (form-change round + sweep wait) | 2114.5 | 1987-2183 |
| r1->landed total | 5050 | 4480-5192 |

### Deciding contrasts (the path, joined)

1. **Wave-6 gives no per-row path data, and that is the finding.** Thirteen rows landed in
   29 min, but none of their FIX/READY/LANDED seconds or round commits are in this clone,
   so this cohort cannot yet be scored on legs or rounds. The honest output for wave-6 is
   the landing window (2026-12-14T10:46-11:15Z) plus the gap note, not an invented median.
2. **The wave-5 split still decides.** Where ground location was quoted, in-diff repairs
   landed same-form (4/4, 1134-2010 s) and brief-parse grounds consumed a median 2982.5 s
   of same-form repeats before landing (5/5, 2026-12-14). No wave-6 evidence contradicts
   this, and the wave-6 landings are all single-file carrier diffs per the batch evidence
   (`tests/test_git44_landed_row_file_counts_1214.py`, 2026-12-14: 14/14 exactly 1 file).
3. **An extra round costs more than any leg-speed gain on the table.** git5's second cycle
   added 1508 s (READY2 exposure) + 1892 s (second FIX->re-READY) = 3400 s on top of a
   2064 s first repair (2026-12-12). Budget by rounds first.
4. **The queue leg is the largest single leg wherever a sweep is involved.** Wave-5 Set D
   r3->landed median 2114.5 s exceeds both same-form repeat legs (1619 / 1208.5 s); Set C
   seat-leg share spans 25.5-65.2%. The two legs are always quoted separately.

## Findings

F1. **Wave-6 recovery path is unmeasured, and that is itself the result.** Thirteen rows
    landed (2026-12-14T10:46-11:15Z) but their FIX/READY/LANDED seconds and round commits
    are NIC in this clone, so rounds-to-land and leg medians for this cohort are censored.
    Any wave-6 number quoted without a tier-M carrier commit or tier-B hub instant is
    invented.
F2. **Ground location, not leg speed, decides the path (carried from wave-5).** In-diff
    repairs land same-form (4/4 quoted, 1134-2010 s); brief-parse grounds never do (5/5
    redrew the identical ground r1-r3, median same-form span 2982.5 s, and landed only at
    the form-change round, 2026-12-14). Live re-measure 2026-12-14: prose FILES ->
    `['One']`.
F3. **Form change is the landing event for brief-parse grounds.** 5/5 wave-5 Set D rows
    landed at their first carrier-form round and 0/5 at any same-form round; the carrier
    diff is still 1 file, so the change is path identity, not size (git31 H-band split,
    2026-12-14).
F4. **A READY can expire before it lands (K05 exposure).** git5's READY2 stood 1508 s,
    took FIX2, and only the post-FIX2 READY was landable (2026-12-12). READY age behind
    same-file landings converts a 1-round path into a 2-round path (+3400 s measured)
    without any builder error in round 2's repair.
F5. **Landed-only honesty.** Both context sets require a landing, so rounds-to-land is
    conditional; rows still FIXed or HELP-blocked at their freeze contribute no path. The
    wave-6 blocked seat (git1) contributes zero landed paths and is tracked by git21/git24.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **At the first FIX, classify the ground's location before touching content: if the flagged path is absent from `files_of(brief FILES)` (brief-parse ground), change delivery form in that same round; if the fault is in the diff (conflict/stray file), repair same-form.** Deciding numbers: wave-5 Set D 5/5 brief-parse rows redrew the identical ground r1-r3 (median same-form span 2982.5 s, 51.6-60.0% of r1->landed) and landed 5/5 only at the form-change round; wave-5 Set C quoted in-diff rows landed same-form 4/4 in 1134-2010 s (2026-12-11 to 2026-12-13); live re-measure 2026-12-14: prose FILES -> `['One']`. Wave-6 adds no contradicting evidence. Falsifiable next wave: any brief-parse row landing same-form, or in-diff row needing a form change, refutes the split. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Stop-loss at the second identical ground: a repeated verbatim FIX makes form change mandatory — never spend a third same-form round.** Deciding numbers: wave-5 Set D same-form repeats cost r1->r2 median 1619 s + r2->r3 median 1208.5 s (n=4, 2026-12-14) with 0/5 landings; git5's legitimate second cycle (same-form, in-diff) is distinguishable only because its ground was a new conflict after READY expiry, not a verbatim redraw (2026-12-12). Rule: round counters key on ground identity, not round number. | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Quote the path in rounds + two legs, and refresh a READY when main moves on the same file instead of letting it age in queue.** Deciding numbers: git5 READY2 expiry at 1508 s converted a 2064 s first repair into a 7283 s path (+3400 s for the extra cycle, 2026-12-12); Set C seat-leg share spans 25.5-65.2% and Set D queue leg median is 2114.5 s, so a merged total misattributes in both directions. Every recovery report prints rounds spent same-form, FIX->re-READY, and re-READY->LANDED separately. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Type the path at the source: `FIX:G<ground> loc=<in-diff\|brief-parse> round=<n>` plus a form-change flag on the answering READY, joined to the landed commit.** Deciding numbers: today the join is a quote harvest — Set D rounds exist only because carriers quote them (2026-12-14), Set C joins trips only where studies quoted both instants (2026-12-14), and marker semantics need the lander's own counter (git33 rule 3, 2026-12-14). Ships with rule 1 at format cost; without it this study's tables are unreproducible next wave. | 5 | 5 | 3 | 4 | 4 | 21 |
| 5 (REJECTED) | **Screen recovery by repair speed, dated-line density, or file count.** Deciding numbers against: r1->r2 speed has no PASS-side comparator in-clone (NIC, git31, 2026-12-14) and repeat legs overlap across cohorts (1348-2064 s); FIX-band dated-line median 76 exceeds PASS-band 54 (git31, 2026-12-14); landed file count is constant 1 in Set C 5/5 and batch 14/14 (2026-12-14). None separates a landing round from a redraw. | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 first — ground-location diagnosis at round 1.** It is the only rule that
separates the two observed paths before time is spent: in-diff repairs land same-form
(Set C, 1134-2010 s), brief-parse grounds cannot (Set D, median 5050 s to land, over half
of it same-form repeats). Rule 2 caps the cost of a missed diagnosis at one repeat
(~1619 s median) instead of two (~2982.5 s). Rule 3 stops READY expiry from silently
adding a round. Rule 4 makes the next measurement a count. Rule 5 is rejected on the
numbers above, in all three variants.

## Limits and unscanned scope

- **No board export in this clone.** Hub note streams and LANDED seconds are NIC
  (`burst/supervisor.py:102-106` drops note epochs, read 2026-12-14); the wave-6 cohort's
  per-row FIX/READY/LANDED instants and round commits are therefore NIC, and this study
  states the landing window (2026-12-14T10:46-11:15Z) only. A mis-quoted instant in a
  source would pass through; no derived delta is computed for wave-6 here.
- **Set A legs are absent, not estimated.** No FIX->re-READY, re-READY->LANDED, or
  FIX->LANDED leg is stated for the wave-6 cohort, and no median or rate is derived from
  the landing window. The 29-minute span is a batch window, not a per-row leg.
- **Context sets are not pooled.** Set C (n=5 rows, 6 trips, 2026-12-11 to 2026-12-13)
  and Set D (timed n=4, 2026-12-14) describe their own cohorts; their medians bound, they
  do not estimate, wave-6.
- **Small, selected n.** Context medians come from recoveries notable enough to be
  audited; no fleet rate is stated from them. The wave-6 cohort size (n=13) is a count of
  landings, not a rate.
- **Landed-only conditioning.** Rows that FIXed and had not landed at their freeze
  contribute no path; the wave-6 blocked seat (git1) contributes zero landed paths. The
  HELP-escape timing is git21/git24's cycle394 allocation, cited not duplicated.
- **Marker vs builder rounds.** Where context cites round counts, builder submissions
  (Set D) and the lander's `[burst_lander round N]` marker (git33, 2026-12-14) differ
  by one carrier round in places (git31, 2026-12-14). This file never converts between
  the two counters.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of
2026-12-14, method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill18 cycle394): git30 allocation `fix-landed-recovery-wave6`; thirteen landings git2,5,21,22,23,24,25,26,28,29,30,49,50 at 2026-12-14T10:46-11:15Z, probe 2026-12-14T11:17Z, git1 newly blocked | 2026-12-14 | data (0d) | Set A row set, landing window, blocked seat |
| S2 | `studies/git30-fix-landed-recovery-1214.md` (wave-5 study, 2026-12-14): Set A exact-second recoveries and Set B escalators, instants and legs | 2026-12-11 to 2026-12-14 | tool (0-3d) | Set C and Set D context, deciding contrasts |
| S3 | `tests/test_git30_fix_landed_recovery_1214.py` (carrier, 2026-12-14): frozen instants and recomputed legs/medians (1272, 1603, 7283, 1508, 3400, 25.5-65.2%) | 2026-12-14 | tool (0d) | Set C context numbers |
| S4 | `tests/test_git50_fix_to_landed_wave5_1214.py` and `studies/git50-fix-to-landed-wave5-1214.md` (2026-12-14): wave-5 FIX->READY->LANDED paths, 1695/585 s brackets | 2026-12-14 | tool (0d) | Sibling scope boundary |
| S5 | `tests/test_git44_landed_row_file_counts_1214.py` (2026-12-14): batch 14/14 landed diffs exactly 1 file | 2026-12-14 | tool (0d) | File-count constancy contrast |
| S6 | `tests/test_git31_round2_pass_predictors_1214.py` (2026-12-14): form split 3/3 vs 0/3, dated-line medians 54 vs 76, r1->r2 gaps 1348/1473/1765 s | 2026-12-14 | tool (0d) | Predictor sibling, rule 5 rejection |
| S7 | `tests/test_git33_landed_after_fix_share_1214.py` (2026-12-14): marker 1/2/3 = 3/10/17 of 30, batch 12/12 marker 3, 11 unlanded branches | 2026-12-14 | tool (0d) | Set D context, censored tail |
| S8 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`); `tools/study_freshness_check.py` (60d/2y thresholds) | 2026-12-09 to 2026-12-14 | tool/method | NIC boundary, freshness |
| S9 | `superleader/files_disjoint.py:103-107` (first-token rule); live re-measure 2026-12-14: prose FILES -> `['One']`, seat-prefixed -> `['git30']`, plain path -> `[path]` | 2026-12-14 | tool (0d) | Ground-location test |

Dated tally: S1-S9 = 9 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n,
stdlib `datetime` interval arithmetic, ratios of stated medians — all recomputed where
quoted, and none computed for the wave-6 cohort (legs NIC).

## FILES

studies/git30-fix-landed-recovery-wave6-1214.md (new, this file only)

## CHECK

`test -f studies/git30-fix-landed-recovery-wave6-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave6-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave6-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file.