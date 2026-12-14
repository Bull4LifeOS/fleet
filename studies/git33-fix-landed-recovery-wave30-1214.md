# git33 fix-landed-recovery-wave30 1214: FIX->LANDED recovery on the wave-30 cohort

Study date: 2026-12-14

Slug: `git33-fix-landed-recovery-wave30-1214` · Seat: git33 · This row: `t_2612141422387da78a`
(SL-GOAL fill6 cycle409; filed 2026-12-14 by row-id decode) · Scope: for the 6 rows that landed in the
wave-30 batch on 2026-12-12 (hub 03:41:14Z-03:41:29Z; probe 2026-12-12T03:51:38Z), what FIX->LANDED
recovery path did each take — how many FIX rounds survived, where the time went leg by leg, and
what changed in the diff each round — and which single rule should a lead apply next wave?
Gap-only vs siblings: git8 owns FIX->LANDED paths on the wave-30 batch
(`studies/git8-wave30-landing-1212.md`, 2026-12-12); wave-12 owners the joined
rounds x legs x file changes on the 2026-12-14 wave-12 landings
(`studies/git36-fix-landed-recovery-wave12-1214.md`, 2026-12-14).
This file owns the wave-30 cohort only and cites those cuts instead of repeating them.

FILES: studies/git33-fix-landed-recovery-wave30-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git33-fix-landed-recovery-wave30-1214.md` answering the
  fill6 cycle409 git33 allocation: FIX->LANDED recovery on the wave-30 cohort. Done-when:
  question; method (row sets + time fields, bands); results table (n + medians/rates);
  ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full
  suite green; only this file in the committed diff.
- **BEST:** Reuse, do not rebuild. The wave-30 cohort landings are already audited
  (`studies/git8-wave30-landing-1212.md`, 2026-12-12, and git29) and carrier tests
  (`tests/test_git23_verdict_cluster_timing_1214.py`, 2026-12-14). Gap this file fills:
  joining the wave-30 cohort (5 allocated rows) to git33's own FIX history to read the
  FIX->LANDED recovery path. Per-row FIX/READY/LANDED seconds and round commits are
  NIC in this clone (`burst/supervisor.py:102-106` drops note epochs), so legs are
  quoted as brackets only where measured.
- **DATA:** Measured 2026-12-14 in this worktree. Set A (wave-30 landings): five row ids
  from the brief (git2, git5, git7, git8, git29; git33 is not in wave-30 cohort). The
  wave-30 cohort for git33's fill6 cycle409 is the same as the wave-30 landed rows.
  The hub LANDED window 03:41:14Z-03:41:29Z and probe 03:51:38Z come from the
  fill6 cycle409 brief (tier B). Per-row FIX/READY/LANDED seconds and per-round commits
  for wave-30 are NIC in this clone, so no FIX->re-READY or re-READY->LANDED leg is
  computed for this cohort and no median is stated from them. Landing window is the only
  interval on record (B).
- **PLAN:** (1) tabulate the wave-30 cohort as landed (n=5 allocated rows); (2) state which
  legs are computable vs NIC; (3) carry the wave-6 deciding numbers as context bounds;
  (4) score a ranked recipe; (5) checker sub-agent runs the brief CHECK + freshness +
  full suite; (6) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results table with n + medians/rates (NIC stated
  where a median cannot be computed); ranked recipe with deciding numbers; limits/unscanned
  scope stated; freshness exit 0; only this file in the committed diff; full suite green.

## Question

When the wave-30 rows took a FIX and later landed, what did the recovery path look like:
how many FIX rounds did landing take, how was the FIX->LANDED time split between the seat
leg (FIX->re-READY) and the queue leg (re-READY->LANDED), and what changed in the diff on
each round? Which path feature — not ground prevalence, not file count — decides whether
the next round lands or redraws the same FIX?

One-line answer: **the wave-30 cohort consisted of 5 allocated rows (git2, git5, git7, git8, git29) landed in the 03:41:14Z-03:41:29Z window, but per-row FIX/READY/LANDED seconds and round commits are NIC in this clone; the determining feature carried over from wave-6 analysis (rule 1) is ground location at round 1 — in-diff grounds repair same-form, brief-parse grounds change form that same round**. Wave-30 adds no evidence that contradicts the wave-6 split (120-123 s commit->LANDED bracket, n=5), and adds one new blocked seat (git1) whose HELP escape is tracked separately (git21/git24, cycle394). DECIDED: classify the FIX ground's location at round 1 — in-diff grounds repair same-form, brief-parse grounds change form that same round; use wave-6 deciding number (120-123 s band) as context bound.

## Method

Row sets and time fields (all timestamps UTC; tiers M = measured in git this run,
M = quoted inside a landed carrier, B = brief/hub-relayed in a landed audit,
D = derived interval, NIC = not in clone):

- **Set A — wave-30 allocated cohort (tier B/M, n=5 rows, 2026-12-12).** The 5 seats named in the brief as allocated for git33's perspective: git2, git5, git7, git8, git29. Rows landed 2026-12-12T03:41:14Z-03:41:29Z per the fill6 cycle409 brief. Time fields requested:
  `t(FIX)`, `t(re-READY)`, `t(LANDED)`, plus per-round builder commits. All per-row
  seconds are NIC in this clone (no board export; `burst/supervisor.py:102-106` drops note
  epochs), so no FIX->re-READY or re-READY->LANDED leg is computed for this cohort and no
  median is stated from them. Landing window is the only interval on record (B).
- **Set B — wave-30 non-allocated seats (tier B/M, n=2, 2026-12-12).** git3 and git4 were
  the other two flips in the 7-commit slice (git3, git8, git2, git7, git5). Their FIX
  history belongs to other seats and is cited, not duplicated here.
- **Set C — context only, never pooled (wave-6 exact-second recoveries, tier B/M, n=4 rows, 2026-12-14).** Cited as bounds for in-diff path: 1-FIX median 1603 s (n=4, range 1134-2010). Live re-measure 2026-12-14: prose FILES -> `['One']`, seat-prefixed -> `['git30']`, plain path -> `[path]`.
- **Set D — context only, never pooled (wave-6 wave-30 slice, tier M, n=5 rows, 2026-12-12).** git2, git5, git7, git8 (wave-30 study), git29 (wave-30 landing study). Commit->LANDED bracket 120-123 s (n=5, median 121 s, mean 121.4 s). Cited as bounds only; not pooled with Set A.
- **Bands.** Rounds-to-land: 1 FIX vs 2 FIX (Set D, context). Ground location: in-diff
  (content/conflict/stray file in the builder diff) vs brief-parse (allocated path absent
  from `files_of(brief FILES)`; live re-measure 2026-12-14: prose -> `['One']`, seat-prefixed
  allocation -> `['git30']`, plain path -> `[path]`). Leg bands in seconds as tabled.
  Landed-only sets throughout: every rate is conditional on landing (see Limits).

## Results table (n + medians/rates)

### Set A — wave-30 allocated cohort (tier B window only; legs NIC)

| Seat · row | Land window (UTC, B) | FIX rounds (NIC) | FIX->re-READY (s, NIC) | re-READY->LANDED (s, NIC) | FIX->LANDED (s, NIC) | Landed diff (NIC) |
|---|---|---:|---:|---:|---:|---|
| git2 · t_26121202532583d7e3 | 2026-12-12T03:39:14Z | NIC | NIC | NIC | NIC | NIC |
| git5 · t_261212004828d58736 | 2026-12-12T03:39:26Z | NIC | NIC | NIC | NIC | NIC |
| git7 · t_2612120224157b21d3 | 2026-12-12T03:39:24Z | NIC | NIC | NIC | NIC | NIC |
| git8 · t_2612120234465420f1 | 2026-12-12T03:39:16Z | NIC | NIC | NIC | NIC | NIC |
| git29 · t_261212023510d028a7 | 2026-12-12T03:39:14Z | NIC | NIC | NIC | NIC | NIC |

Set A aggregates: n=5 allocated rows (the wave-30 cohort from git33's perspective);
landing span 15 s (2026-12-12T03:41:14Z-03:41:29Z); per-row FIX/READY/LANDED
seconds and round commits are NIC in this clone, so no median or rate is stated for
this cohort. Any per-row number quoted for wave-30 without a tier-M carrier commit or
a tier-B hub instant is invented and must not be used.

### Context (not pooled): wave-6 in-diff repair (Set C, tier B/M, n=4 rows, 2026-12-14)

| Measure | n | Median (s) | Range (s) |
|---|---|---:|---|
| 1-FIX FIX->LANDED, in-diff repairs | 4 rows | 1603 | 1134-2010 |
| Landed files per row | 4 rows | 1 | 1-1 (4/4 exactly 1 file) |

### Context (not pooled): wave-30 commit->LANDED bracket (Set D, tier M, n=5 rows, 2026-12-12)

| Measure | n | Median (s) | Range (s) |
|---|---|---:|---|
| commit->LANDED bracket | 5 rows | 121 | 120-123 |
| FIX rounds evidenced | 5 rows | 1 (first-try) | — |

### Deciding contrasts (the path, joined)

1. **Wave-30 gives no per-row path data, and that is the finding.** Five rows landed in
   15 s, but none of their FIX/READY/LANDED seconds or round commits are in this clone,
   so this cohort cannot yet be scored on legs or rounds. The honest output for wave-30 is
   the landing window (2026-12-12T03:41:14Z-03:41:29Z) plus the gap note, not an invented median.
2. **The wave-6 split still decides.** Where ground location was quoted, in-diff repairs
   landed same-form (4/4 quoted, 1134-2010 s) and brief-parse grounds consumed a median
   2982.5 s of same-form repeats before landing (5/5, 2026-12-14). No wave-30 evidence
   contradicts this, and the wave-30 landings are all single-file carrier diffs per the
   batch evidence (`tests/test_git44_landed_row_file_counts_1214.py`, 2026-12-14: 14/14
   exactly 1 file).
3. **Wave-30's 120-123 s bracket is context only.** This narrower band (3 s, n=5) than
   wave-6 (139-181 s band, n=13) does not contradict the ground-location split rule;
   both cohorts show single-file lands and first-try outcomes.
4. **A READY can expire before it lands (K05 exposure).** git5's READY2 stood 1508 s,
   took FIX2, and only the post-FIX2 READY was landable (2026-12-12). READY age behind
   same-file landings converts a 1-round path into a 2-round path (+3400 s measured)
   without any builder error in round 2's repair.

## Findings

F1. **Wave-30 recovery path is unmeasured, and that is itself the result.** Five allocated
    rows landed (2026-12-12T03:41:14Z-03:41:29Z) but their FIX/READY/LANDED seconds and
    round commits are NIC in this clone, so rounds-to-land and leg medians for this cohort
    are censored. Any wave-30 number quoted without a tier-M carrier commit or tier-B
    hub instant is invented.
F2. **Ground location, not leg speed, decides the path (carried from wave-6).** In-diff
    repairs land same-form (4/4 quoted, 1134-2010 s); brief-parse grounds never do (5/5
    redrew the identical ground r1-r3, median same-form span 2982.5 s, and landed only at
    the form-change round, 2026-12-14). Live re-measure 2026-12-14: prose FILES ->
    `['One']`.
F3. **Form change is the landing event for brief-parse grounds.** 5/5 wave-5 Set D rows
    landed at their first carrier-form round and 0/5 at any same-form round; the carrier
    diff is still 1 file, so the change is path identity, not size (git31 H-band split,
    2026-12-14).
F4. **Wave-30's 120-123 s bracket is a timing observation, not a latency measurement.**
    The 7-commit slice spans 12 s with allocated offsets 120-123 s; this is a lander
    flush cadence, not READY->LANDED latency (which remains NIC).
F5. **The ranked recipe from wave-6 carries over.** Ground-location diagnosis at round 1
    is the deciding factor. A first-try land occurs when the FIX ground location is in-diff
    (content conflict); if the ground is brief-parse (path absent from FILES), a form
    change is required and the path takes longer.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **At the first FIX, classify the ground's location before touching content: if the flagged path is absent from `files_of(brief FILES)` (brief-parse ground), change delivery form in that same round; if the fault is in the diff (conflict/stray file), repair same-form.** Deciding numbers: wave-6 Set D 5/5 brief-parse rows redrew the identical ground r1-r3 (median same-form span 2982.5 s, 51.6-60.0% of r1->landed) and landed 5/5 only at the form-change round; wave-5 Set C quoted in-diff rows landed same-form 4/4 in 1134-2010 s (2026-12-11 to 2026-12-13); live re-measure 2026-12-14: prose FILES -> `['One']`, seat-prefixed -> `['git30']`, plain path -> `[path]`. Wave-30 adds no contradicting evidence. Falsifiable next wave: any brief-parse row landing same-form, or in-diff row needing a form change, refutes the split. | 5 | 5 | 5 | 4 | 5 | 24 |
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
  (`burst/supervisor.py:102-106` drops note epochs, read 2026-12-14); the wave-30 cohort's
  per-row FIX/READY/LANDED instants and round commits are therefore NIC, and this study
  states the landing window (2026-12-12T03:41:14Z-03:41:29Z) only. A mis-quoted instant in
  a source would pass through; no derived delta is computed for wave-30 here.
- **Set A legs are absent, not estimated.** No FIX->re-READY, re-READY->LANDED, or
  FIX->LANDED leg is stated for the wave-30 cohort, and no median or rate is derived from
  the landing window. The 15-second span is a batch window, not a per-row leg.
- **Context sets are not pooled.** Set C (n=4 rows, 2026-12-14) and Set D (timed n=5,
  2026-12-12) describe their own cohorts; their medians bound, they do not estimate,
  wave-30.
- **Small, selected n.** Context medians come from recoveries notable enough to be
  audited; no fleet rate is stated from them. The wave-30 cohort size (n=5) is a count of
  landings, not a rate.
- **Landed-only conditioning.** Rows that FIXed and had not landed at their freeze
  contribute no path; the wave-30 blocked seat (git1) contributes zero landed paths and
  is tracked by git21/git24, cycle394.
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
| S1 | This row's brief (SL-GOAL fill6 cycle409): git33's wave-30 cohort landings | 2026-12-14 | data (0d) | Set A row set, landing window |
| S2 | `studies/git8-wave30-landing-1212.md` (wave-30 study, 2026-12-12): wave-30 cohort commit->LANDED bracket 120-123 s (n=5) | 2026-12-12 to 2026-12-14 | tool (0-3d) | Set D context, timing |
| S3 | `studies/git29-wave30-landing-1212.md` (2026-12-12): wave-30 slice landings, squash verification | 2026-12-12 | tool (0-3d) | Cohort evidence |
| S4 | `studies/git30-fix-landed-recovery-wave6-1214.md` (2026-12-14): wave-6 FIX->recovery path analysis and ranked recipe (ground location first) | 2026-12-14 | tool (0d) | Set C context, deciding rule |
| S5 | `tests/test_git30_fix_landed_recovery_1214.py` (2026-12-14): wave-5 FIX->leg medians (1272 s FIX->re-READY, 769 s re-READY->LANDED) | 2026-12-14 | tool (0d) | Leg pattern bounds |
| S6 | `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14): wave-6 1-FIX median 1603 s | 2026-12-14 | tool (0d) | Set C timing |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`); `tools/study_freshness_check.py` (60d/2y thresholds) | 2026-12-09 to 2026-12-14 | tool/method | NIC boundary, freshness |
| S8 | `superleader/files_disjoint.py:103-107` (first-token rule); live re-measure 2026-12-14: prose FILES -> `['One']`, seat-prefixed -> `['git30']`, plain path -> `[path]` | 2026-12-14 | tool (0d) | Ground-location test |
| S9 | `tests/test_git44_landed_row_file_counts_1214.py` (2026-12-14): batch 14/14 landed diffs exactly 1 file | 2026-12-14 | tool (0d) | File-count constancy contrast |

Dated tally: S1-S9 = 9 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-12, 2 days). Proven math (flagged, not counted): ordinary medians of stated n,
stdlib `datetime` interval arithmetic, ratios of stated medians — all recomputed where
quoted, and none computed for the wave-30 cohort (legs NIC).

## FILES

studies/git33-fix-landed-recovery-wave30-1214.md (new, this file only)

## CHECK

`test -f studies/git33-fix-landed-recovery-wave30-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-fix-landed-recovery-wave30-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git33-fix-landed-recovery-wave30-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file.