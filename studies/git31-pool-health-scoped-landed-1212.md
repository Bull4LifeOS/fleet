# git31 pool-health: scoped landed accounting — >=751 cumulative, +18 this cycle, no double-count

Study date: 2026-12-12
Seat: git31 · Row: `t_261212103419fa05e9` · Slug: `git31-pool-health-scoped-landed-1212`
FILES: studies/git31-pool-health-scoped-landed-1212.md (new; nothing else changed)

Stand-down check (Done-when 0): `studies/git31-pool-health-scoped-landed-1212.md` was
absent before this write (`ls` no such file, `git log --all --` for the path empty,
checked 2026-12-12); no other row in this worktree owns this slug, so this file is
written, not stood down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: account the scoped landed total for cycle 168 (brief claim `>=751`
  cumulative, `+18` this cycle) with one stated definition, show that the `+18`
  is not double-counted against the cumulative baseline, and rank a counting
  method (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend, do not rebuild. Reuse the one-definition row-id census and
  inclusion-exclusion discipline from `tests/test_scoped_total_reconstruction_1210.py`
  (row `t_2612110532270d3938`, seat git3) and the wave-18 overlap warning from
  `tests/test_wave_verification_sampling_1210.py`; research only the gap here:
  how a cumulative freeze total (`>=751`) and a same-cycle incremental (`+18`)
  are reconciled without double-counting, and how the 38 zero-open seats and the
  11 open todo rows interact with that total.
- DATA: brief (tier B, 2026-12-12) for the cycle-168 census freeze
  `2026-12-12T10:24:31Z-10:28:04Z`, the `>=751` cumulative figure, the `+18`
  landing wave `2026-12-12T09:47:19Z-09:47:58Z`, the 11 open todo rows, the 8
  blocked git rows, and the git15 resume instant `2026-12-12T06:25:08Z`; row-id
  decode (tier D) for filing instants; clone HEAD (tier G) for git facts; hub
  claim/SEEN/READY/FIX/LANDED notes are NIC (not in clone). No board database
  is in this clone (`.superleader/` gitignored).
- PLAN: (1) stand-down check; (2) pin freeze times and tiers; (3) bound this
  row's own note chain (NIC where the board is absent); (4) state the scoped
  landed definition once; (5) reconcile `>=751` with `+18` under
  inclusion-exclusion with both readings; (6) state the 38 zero-open / 11 open
  interaction; (7) rank counting rules with a named winner and first step; (8)
  run CHECKs.
- DONE-10/10: this file exists; brief CHECK `grep -cE` prints >=5; freshness
  exits 0; evidence table carries row ids + timestamps; cumulative and
  incremental are reconciled, not added blindly; ranked conclusion names its
  first step; committed diff is this file only.

Distinct neighbours, cited not duplicated: git3 fill23 scope-exit forensics owns
the 52 -> 27 bridge and the conditional residual; git8 fill7 missed-wave
accounting owns the freeze bracket and the `>=7` vs 5-lands residue; git30
owns the landing-wave +25 timing. This study owns only the cumulative scoped
landed total and its reconciliation with the `+18` incremental.

Age classes (fleet spec): tool/API dates within 60 days of the 2026-12-12
reference date; method dates within 2 years; proven math any age, named under
`## Proven math anchors` and not counted.

## Evidence boundary (read before the tables)

Tiers used throughout:
- G = measured in git in this worktree (2026-12-12).
- B = brief/hub-stated (2026-12-12), not re-measurable in clone.
- D = row-id decode (derived filing instant).
- NIC = not in clone (named, never interpolated).

The board is not in this clone, so claim, SEEN, mirror, READY (second, author,
sha) and FIX/LANDED notes for the audited row are NIC. No board snapshot or
event log is committed (`.gitignore` excludes `.superleader/`), so no hub
`done_at` per-seat list is quoted or invented.

## Freeze times (stated once)

- Cycle-168 census freeze (brief, tier B): 2026-12-12T10:24:31Z-10:28:04Z.
- git2 FIX-class row landed (brief, tier B): 2026-12-12T10:26:29Z (3 FIX
  rounds then LANDED).
- Landing wave +25 (brief, tier B): 2026-12-12T09:47:19Z-09:47:58Z (18
  rows, span 39 s).
- git15 resume applied (brief, tier B): 2026-12-12T06:25:08Z (no pickup in
  4 h at census time).
- Leader probe OPEN=0 per seat (brief, tier B): 2026-12-12T10:28:04Z (end of
  the census freeze).
- This row filed (row-id decode, tier D): 2026-12-12T10:34:19Z.
- Clone HEAD (git-measured, tier G): read at audit time 2026-12-12.

## Evidence table

| # | Chain step / fact | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Cycle-168 census: 38 zero-open seats (git5, git13, git14, git16-git50) after git2's FIX row landed | 2026-12-12T10:24:31Z-10:28:04Z | B | The trigger for this fill wave and the seat list | Per-seat `done_at` or commit shas |
| E2 | git2 FIX-class row LANDED (3 FIX rounds) | 2026-12-12T10:26:29Z | B | Landing inside the census freeze that zeroed 38 seats | The row id, sha or FIX reasons |
| E3 | Open count after census: 11 (11 todo, 0 claimed) | 2026-12-12T10:28:04Z | B | Stocks, not cumulative lands; blocked rows excluded from "open" | Which 11 rows or their claimants |
| E4 | 11 todo rows queued across git1/3/4/6-12/15 (pickup lag) | 2026-12-12 (cycle 168) | B | Open todo stock at census | Claimed/running rows (none) |
| E5 | 8 blocked git rows: 7 HELP (git13/21/28/29/41/5/6, blocked since 2026-12-11T11:28Z) + 1 READY-flipped (git4, READY 2026-12-12, sha `914304e9b5e3`) | 2026-12-11T11:28Z / 2026-12-12 | B | Blocked stock is separate from the 11 open todo stock | Resolution path or owner answers |
| E6 | git15 row todo/unclaimed since resume 2026-12-12T06:25:08Z (4 h at census) | 2026-12-12T06:25:08Z | B | Runner-cadence stall candidate, not a land | Whether it was later picked up |
| E7 | fill24b all 24 done (0 todo/claimed/running/blocked) | 2026-12-12 (cycle 168) | B | A scope-closed census that closes: 24/24 | Its freeze instant (not stamped here) |
| E8 | Scoped landed cumulative (brief) | `>=751` (cycle 168) | B | The cumulative figure to reconcile | Its freeze instant and row-id set (NIC) |
| E9 | Landing wave +25: 18 rows landed | 2026-12-12T09:47:19Z-09:47:58Z | B | The `+18` incremental this cycle | Whether those 18 are already inside E8 |
| E10 | This row's claim/SEEN/mirror/READY/LANDED notes | absent | NIC | Nothing (named, not interpolated) | Every leg of this row's own chain |
| E11 | Board snapshot / event log in clone | absent (`.superleader/` gitignored) | G | No hub `done_at` per row can be quoted or invented | Any hub-side verification |
| E12 | Clone HEAD commit count (context only, not scoped landed) | 1269 total, 1183 `SL-*` subjects | G | Git-side volume; not a substitute for scoped landed | Any hub `done_at` or scope membership |

Missing by name (NIC, never interpolated): claim note, SEEN note, mirror note, READY
note (second, author, sha), FIX note, LANDED note (sha, at), the `>=751` row-id set,
its freeze instant, and the `+18` row-id set's overlap with it. Without these, the
reconciliation below is stated as bounds and readings, not as a single closed
number.

## The one stated window definition (definition A, used for every primary number)

> **A:** the scoped landed total is the cardinality of the set of row ids whose
> LANDED note exists and whose row id is in the scoped set (this cycle's fill
> wave rows), counted once per unique row id, at a stated freeze instant on one
> named clock. `>=751` is the brief's cumulative reading of that cardinality at
> the cycle-168 freeze; `+18` is the brief's reading of the landing-wave
> `2026-12-12T09:47:19Z-09:47:58Z` subset.

Every variant in the reconciliation below changes exactly one term of A (baseline
freeze, incremental set, or clock) and says so.

## Question

The brief states scoped landed as `>=751` cumulative and `+18` this cycle. Are
those two figures additive (`>=769`), or is the `+18` already inside the
`>=751` (so the honest post-wave figure stays `>=751` and the delta is zero
incremental)? And how is "no double-count" enforced when a row can appear in
both a wave delta and a cumulative baseline?

## Reconciliation

### Reading 1 — additive (wave outside the baseline)

If the `>=751` freeze precedes the landing wave `2026-12-12T09:47:19Z-09:47:58Z`,
then the 18 landed rows are disjoint from the baseline set and:

`>=751 + 18 = >=769` scoped landed after the wave.

This is the only reading in which `+18` is a real increment. It requires the
baseline freeze to be stamped **before** 2026-12-12T09:47:19Z and the 18 row
ids to be absent from the baseline set. Neither stamp nor set is in this clone
(E8, E10, E11), so Reading 1 is conditional, not asserted.

### Reading 2 — cumulative already includes the wave

If the `>=751` freeze is at or after 2026-12-12T09:47:58Z, then the 18
landing-wave rows are already inside the cumulative set and:

`>=751` post-wave, incremental `0` (the `+18` is a relabelling of a subset,
not new lands).

Adding `+18` to `>=751` in this reading double-counts 18 row ids — the
cumulative analogue of the `282 + 20 + 18 = 320` overstatement measured in
`tests/test_scoped_total_reconstruction_1210.py` (row `t_2612110532270d3938`),
where the post-282 increment already contained wave 18.

### Which reading holds

The brief labels `>=751` as "cumulative, cycle 168" and the census freeze as
`2026-12-12T10:24:31Z-10:28:04Z`, which is **after** the landing wave
`2026-12-12T09:47:19Z-09:47:58Z`. On the brief's own timestamps, Reading 2
is the parsimonious reading: the cumulative freeze post-dates the incremental
wave, so the `+18` is already inside `>=751` and the honest post-wave total
remains `>=751`. The `+18` is then a descriptive subset label, not an
increment, and quoting `>=769` would double-count 18 rows (>=2.4% of 751).

This is conditional in exactly the scope-exit sense (precedent
`tests/test_scope_exit_forensics_1210.py`, row `t_261211024547bd6711`): it is
the unique reconciliation of A that uses both brief numbers with zero residue,
but the hub-side stamps of the two deltas are not in this clone (E10, E11).
What is unconditional is the bound: under A, a cumulative freeze that post-dates
an incremental wave cannot be added to that wave's count without dedup by row
id.

### No-double-count rule (enforcement)

1. **Dedup by row id before any sum.** A row id appearing in both the baseline
   set and the incremental set is counted once. Set cardinality, not tag sums.
2. **Stamp the baseline freeze and the incremental set separately.** Each delta
   must name its segment as a row-id set with its own freeze (precedent: fill47
   closes `38+2+2+5 = 47` at freeze `05:30:33Z`; fill15 closes `13+2 = 15`
   at scan `05:27Z` because predicate, freeze and units are stated).
3. **Probe before quoting.** Record the watermark (latest `done_at` seen) and
   the landed row-id set at freeze; before quoting, probe `done_at > watermark`
   on the same clock and quote only on an empty probe, with the probe time
   stated.
4. **Keep stocks and lands in separate tables.** The 11 open todo rows
   (E3, E4) and the 8 blocked rows (E5) are stocks, not lands; the 38
   zero-open seats (E1) are a seat-level view of the same row-id set, not
   exits. Per-seat counts never determine row totals by subtraction
   (scope-exit Finding 2).

### Interaction with the 38 zero-open seats and the 11 open todo rows

The 38 zero-open seats (E1) are the reason this fill wave exists: each zeroed
seat receives one study (this file is git31's). They are a seat-level view of
the row-id set, not a count of lands, so they do not move the scoped landed
total. The 11 open todo rows (E3, E4) are a stock that drains into future
lands; they are not yet in any landed set, so they cannot be added to `>=751`
either. The 8 blocked rows (E5) are likewise excluded from "open" (engine_helper2
ORDER, 2026-12-12T14:32Z per brief) and from the landed set until their HELP/
READY-flip resolves. Only rows with a LANDED note and in-scope row ids count.

## Findings

1. **On the brief's own timestamps, `+18` is already inside `>=751`.** The
   census freeze `2026-12-12T10:24:31Z-10:28:04Z` post-dates the landing
   wave `2026-12-12T09:47:19Z-09:47:58Z`, so Reading 2 is parsimonious and
   the honest post-wave total stays `>=751`; quoting `>=769` would double-count
   18 rows. This is conditional on the hub stamps (E10, E11); the bound holds
   either way.
2. **The double-count risk is structural, not arithmetic.** A cumulative freeze
   that post-dates an incremental wave cannot be added to that wave's count
   without dedup by row id. This is the cumulative-scale form of the
   `282 + 20 + 18 = 320` vs 302 measured in
   `tests/test_scoped_total_reconstruction_1210.py` and of the row-level
   overlap in `tests/test_wave_verification_sampling_1210.py` (one row in both
   fill23 and fill24 sets, E12 of that study).
3. **Cumulative figures need a freeze stamp, or they are incomparable.** The
   brief stamps the census freeze (`10:24:31Z-10:28:04Z`) but not the
   `>=751` freeze or the `+18` row-id set. Unstamped cumulative deltas
   overstate by exactly the overlap (Finding 1); stamped censuses close
   (`38+2+2+5 = 47`, `13+2 = 15`).
4. **Stocks and lands must not be mixed.** 11 open todo + 8 blocked + 38
   zero-open seats are stocks/views; only in-scope row ids with a LANDED note
   are lands. Adding stocks to `>=751` would overstate by 19+ rows.
5. **The 38-study fill restores seats, not lands.** Each zeroed seat gets one
   study; that is supply-side refill, which changes open counts (E3) but not
   the scoped landed total. Conflating refill with landing is the seat/row unit
   trap (scope-exit Finding 2).
6. **Hub-side verification is absent in this clone.** No board DB, no landed
   sha, no row-id sets (E10, E11). The reconciliation above is the in-clone
   arm; the hub probe (winner recipe step 3) is the leader step that closes
   the conditional in Finding 1.
7. **Honest negatives:** (a) the `>=751` row-id set and its freeze are NIC;
   (b) the `+18` row-id set and its overlap with the baseline are NIC;
   (c) this row's own claim/SEEN/READY/LANDED notes are NIC; (d) no per-seat
   hub `done_at` is quoted or invented.

## Sources

| # | Kind | Source | Date | Identifier / used for |
|---|---|---|---|---|
| S1 | tool | This row's brief: 38 zero-open seats, census freeze 10:24:31Z-10:28:04Z, git2 landed 10:26:29Z, 11 open todo, 8 blocked, git15 resume 06:25:08Z, fill24b 24/24, `>=751` cumulative, `+18` wave 09:47:19Z-09:47:58Z | 2026-12-12 | row `t_261212103419fa05e9` — E1-E9 |
| S2 | tool | git30 landing-wave study owner (landing wave +25 timing) | 2026-12-12 | brief allocation git30 — E9 context |
| S3 | tool | Scoped total reconstruction study + tests | 2026-12-11 | `tests/test_scoped_total_reconstruction_1210.py` (row `t_2612110532270d3938`, seat git3) — `282+20+18=320` vs 302, E7 of that study |
| S4 | tool | Scope-exit forensics study + tests | 2026-12-11 | `tests/test_scope_exit_forensics_1210.py` (row `t_261211024547bd6711`, seat git3) — conditional residual, stock-flow identity |
| S5 | tool | Missed-wave accounting study + tests | 2026-12-11 | `tests/test_missed_wave_accounting_1210.py` (row `t_261211044939d9018b`, seat git8) — freeze bracket, `>=7` vs 5 lands |
| S6 | tool | Wave verification sampling study + tests | 2026-12-11 | `tests/test_wave_verification_sampling_1210.py` — row in two tagged sets counted once |
| S7 | tool | Study freshness check | 2026-12-12 | `tools/study_freshness_check.py` (exit 0 required) — CHECK output below |
| S8 | tool | This clone's git fact count (context only) | 2026-12-12 | `git rev-list --count HEAD` = 1269; `SL-*` subjects = 1183 — E12 |

Dated tally: 8 sources (S1-S8), all inside thresholds at the 2026-12-12
reference date (S1-S8 tool class within 60 days; S3-S5 within 60 days).

## Proven math anchors (any age, not counted in the dated tally)

- Set cardinality: a cumulative total to a freeze is `|row ids in scope with a
  LANDED note|`; splitting the window at any instant partitions it exactly,
  with no residual term to interpret.
- Inclusion-exclusion: summed memberships over overlapping sets overstate the
  union by the overlap. `>=751 + 18` is the union only if the two sets are
  disjoint; otherwise dedup by row id.
- Monotonicity: a cumulative total at a later freeze is >= the total at an
  earlier freeze on the same predicate, which bounds the incremental to
  non-negative.

## Ranked counting rules

Criteria (1-5, 5 best): CLOSES the reconciliation of cumulative vs incremental;
DEFINITION one predicate/clock/baseline-freeze/incremental-set stated; DEDUP
row-id union, no overlap double-count; COST a leader runs it today; AUDIT a
second reader reproduces it from ids.

| Rank | Option | CLOSES | DEFINITION | DEDUP | COST | AUDIT | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. One-definition row-id census at a stamped freeze, with the incremental as a disjoint subset (or stated overlap) | 5 | 5 | 5 | 3 | 5 | **23** |
| 2 | D. Scope-closed status census at a named scan (fill47/fill15 pattern) | 4 | 5 | 4 | 4 | 4 | **21** |
| 3 | E. Cumulative freeze total quoted without its row-id set or freeze (brief `>=751`) | 2 | 2 | 3 | 5 | 2 | **14** |
| 4 | C. Per-seat gross sums added across seats/tags | 2 | 2 | 1 | 4 | 2 | **11** |
| 5 | B. Cycle-delta sum quoted without per-delta stamps (`>=751 + 18`) | 1 | 1 | 1 | 5 | 1 | **9** |

**Winner: A.** Why the losers lose: B is the failure measured here — it
carries no per-delta freeze or row-id set, so an 18-row overlap passes as
growth (Findings 1-2). C double-counts every overlap by construction. E is
exact only inside its own freeze (Finding 3): quoting it without the set
reimports the ambiguity. D closes perfectly but only inside a bounded scope
(47, 15, 24); it cannot by itself produce a cumulative window total, which is
why it ranks second. A is the only rule that is simultaneously one-definition,
deduped by row id, closed by an empty probe, and reproducible by a second
reader from the id list.

## Winner recipe (what a leader does first, in order)

1. **Quote one definition with its freeze, or quote nothing cumulative.**
   Predicate (`scoped row ids`), baseline freeze instant, incremental set freeze,
   clock — four values beside every total, the way the fill47 freeze stamp
   already does for a bounded scope.
2. **Close by watermark + empty probe, not by the calendar.** Record the
   watermark (latest `done_at` seen) and the landed row-id set at freeze;
   before quoting, probe `done_at > watermark` on the same clock and quote only
   on an empty probe, with the probe time stated.
3. **Split the window before adding deltas.** Any cycle delta must name its
   segment as a row-id set; a delta whose segment intersects an earlier segment
   is an overlap to dedupe (inclusion-exclusion), never growth to add. Under A
   the segments are `baseline + incremental`, disjoint only when proven.
4. **Keep stocks and lands in separate tables.** 11 open todo + 8 blocked + 38
   zero-open seats are stocks/views; only in-scope row ids with a LANDED note
   are lands.
5. **Quote the bridge as a table every time.** `baseline + incremental - overlap
   = post-wave total`, with the overlap named by size or by id, never absorbed.

First executable builder step (follow-up row, not this study): a pure-function
cumulative census beside the board snapshot code — inputs a row-id set with
per-id `done_at`, a baseline freeze, an incremental set and its freeze —
outputting the deduped total, the overlap list and the probe result, with tests:
(i) `>=751` plus `+18` where the incremental is already inside the baseline
must refuse to close as `>=769`; (ii) a row in both sets counted once; (iii) a
non-empty probe blocks the quote. Check: `python3 -m pytest -q` on that test
file, then the full suite.

## Risks and open questions

- Hub-side delta stamps are not in this clone (Finding 6): the
  double-count identification (Finding 1) is the parsimonious reading of the
  brief's own timestamps, stated conditionally. If the leader's two deltas carry
  refuting stamps, the overlap is unexplained-in-clone, sized, and quarantined
  — not filled.
- Definition A is a scope-freeze proxy: its baseline freeze is not stamped in
  the brief (E8). A hub-side window with the same nominal bounds could differ
  by the Dec-12 morning offset, which no in-clone join measures; only step 2's
  hub probe settles it.
- The 38-study fill changes open counts, not lands: refill is supply-side and
  must not be read as a `+38` to scoped landed (Finding 5).
- Sibling studies measure their own scopes (git30 landing-wave timing, git3
  scope-exit bridge, git8 missed-wave bracket); their landed totals should be
  cited, not re-derived here.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in
  this clone; the runnable dating check used here is
  `tools/study_freshness_check.py`.

## FILES

- `studies/git31-pool-health-scoped-landed-1212.md` (this file, new). Nothing else.

## CHECK (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-pool-health-scoped-landed-1212.md`
  (brief CHECK requires >=5) -> measured below.
- `python3 tools/study_freshness_check.py studies/git31-pool-health-scoped-landed-1212.md`
  (exit 0 required) -> measured below.
- `python3 -m pytest -q` -> measured below.
- `git status` -> only this studies file added (plus pre-existing harness-dirtied
  `opencode.json`, excluded from the commit).

CHECK outputs (measured, this run, 2026-12-12):
- brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-pool-health-scoped-landed-1212.md`
  -> 44 (brief requires >=5), exit 0.
- freshness: `python3 tools/study_freshness_check.py studies/git31-pool-health-scoped-landed-1212.md`
  -> `dated=9 oldest=2026-12-11 reference=2026-12-12`, exit 0.
- full suite: `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed in 162.18s, exit 0.
- `git status` before commit: only this studies file added (plus pre-existing
  harness-dirtied `opencode.json`, excluded from the commit).

## READY

READY burst/t_261212103419fa05e9 0ff472c83cecfd8aef464100cbf400063a226419
(The sha above is this study's first commit on the branch; this READY
line lands in the follow-up commit, the wave35 precedent. Branch pushed
by the supervisor.)
