# git32 fix-landed-recovery-wave48 1214: FIX->LANDED recovery on wave-48 is censored in this clone — 0/6 seats computable, 0 wave-48 commits in 3,068, the brief quotes no hub window; priced from predecessor legs, never as 0 FIX

Study date: 2026-12-15

Slug: `git32-fix-landed-recovery-wave48-1214` · Seat: git32 · This row: `t_261215002725fdb247`
(SL-GOAL fill6 cycle466; filed 2026-12-15T00:27:25Z by row-id decode, tier D) · Scope: of the
wave-48 refill named by this fill's brief — 6 seats emptied by routing-out/lease-expiry with no
git landing since BASE (git5, git7, git28, git32, git34, git44; brief: limit100-verified) —
which landings came back from a FIX, what the recovery path cost, and which single rule a lead
applies at the next wave so a censored wave is never read as a clean one. Probe at filing
(tier B): claimed26 / todo20 / blocked15, scoped landed >=1901; the brief quotes no hub
LANDED window and no "new since" anchor for wave-48.

Gap-only vs the wave-48 siblings (cite landed rows, do not duplicate): this file owns only the
FIX->LANDED recovery classification for wave-48. Siblings by allocation: git5 owns
claimed->land cycle time wave-48, git7 the second claimed->land cohort, git28 seat claim-age
distribution, git34 HELP escape rate (blocked seat; study only), git44 seat wave-48 pace —
cited as owners, none duplicated or pooled here. Prior fills in this series: this seat's
wave-46 (`studies/git32-fix-landed-recovery-wave46-1214.md`, 2026-12-14) and wave-41/wave-32
predecessors, the censored wave-43 form (`studies/git4-fix-to-landed-wave43-1214.md`,
2026-12-14), and the wave-47 claimed->land study (`studies/git11-claimed-to-land-cycle-time-wave47-1214.md`,
2026-12-15) whose scoped floor >=1897 is the comparator below.

FILES: studies/git32-fix-landed-recovery-wave48-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file `studies/git32-fix-landed-recovery-wave48-1214.md` answering the
  fill6 cycle466 git32 allocation: FIX->LANDED recovery wave-48. Done-when: question; method
  (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this question and this seat is fixed
  by `studies/git32-fix-landed-recovery-wave46-1214.md` (2026-12-14, n=9, 0/9 markers, fp = 1
  each) and the censored variant `studies/git4-fix-to-landed-wave43-1214.md` (2026-12-14:
  "0/15 priced, never 0 FIX"). Wave-48 matches the censored form, not the measured form:
  this run measures 0 wave-48 commits among 3,068 in `git log --all`, 0 wave-48 grep hits at
  HEAD, and per-row hub FIX/READY/LANDED seconds NIC (`burst/supervisor.py:102-106`), so the
  file prices wave-48 as censored and prices the recovery leg itself only from the dated
  predecessor legs (git47, git39, wave-7/32/41/46), never pooled.
- **DATA:** Measured 2026-12-15 in this worktree, stdlib `datetime`/`statistics` only, no
  network. Brief (tier B): 6 zero-open seats (git5, git7, git28, git32, git34, git44),
  probe claimed26/todo20/blocked15 (total 61), doubles on 14 seats, blocked15 rows / 14
  seats, scoped landed >=1901, no hub window quoted. Git (tier M): 3,068 commits in
  `git log --all`, 0 subjects matching wave48/wave-48/cycle466, 0 unreachable objects
  (`git fsck`), HEAD `9f8ddf0` at 2026-12-15T00:29:08Z (git11 wave-47 study), 2,551 commits
  on origin/main. This row decodes (tier D) to filed 2026-12-15T00:27:25Z. Seat context
  (tier C): each cohort seat's last origin/main commit sits 817-826 s before that filing
  (median 822 s, n=6, all wave-46 study commits at 00:13:39-48Z) — context only, never a
  wave-48 subject row.
- **PLAN:** (1) freeze the wave-48 cohort from the brief alone (6 seats, probe, scoped floor,
  no hub window); (2) verify absence in-clone (`git log --all --grep`, HEAD grep, fsck);
  (3) decode this row's filing stamp and build the seat-context table; (4) recompute probe
  rates and predecessor medians from quoted instants, never pooled into wave-48; (5) state
  the FIX->LANDED leg as NIC 0/6 computable with the bands defined but unassignable;
  (6) score a ranked recipe; (7) checker sub-agent runs the brief CHECK, freshness and the
  full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results tables with n + medians/rates (wave-48 median
  explicitly NIC with the reason); ranked recipe with deciding numbers and a named winner;
  limits/unscanned scope stated; freshness exit 0; only this file in the committed diff;
  full suite green.

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check for this note;
re-measured 2026-12-15 this run, `tools/` holds only `study_freshness_check.py`, so per
in-tree precedent (`studies/git32-fix-landed-recovery-wave46-1214.md`:43-47 and
`studies/git11-claimed-to-land-cycle-time-wave47-1214.md`:56-59, both landed) the note ships
inside the deliverable; no door pass is claimed.

## Question

For the wave-48 refill of 2026-12-15 (6 seats emptied by routing-out/lease-expiry with no git
landing since BASE: git5, git7, git28, git32, git34, git44; probe claimed26 / todo20 /
blocked15; scoped landed >=1901, tier B), which landings came back from a FIX, what did the
recovery path cost, how much of the FIX->LANDED leg is measurable in this clone when the
brief quotes no hub window and per-row hub FIX/READY/LANDED seconds are not in the clone —
and which single rule should a lead apply at the next wave so a censored wave is priced by
the right clock and never misread as a clean wave or a fleet FIX rate?

One-line answer: **wave-48 is not measurable in-clone — no wave-48 commit, row id, landing
diff or hub window exists in this clone at this freeze (0/3,068 commits name wave-48,
measured 2026-12-15), so 0 of 6 seats can be priced and "0/6 FIX recoveries" is not claimed
(it is unscanned, not zero). DECIDED: price wave-48 as censored (0/6 computable, median NIC),
price the FIX->LANDED leg only from evidenced predecessor legs cited per seat and never
pooled (git47 FIX->LANDED median 1603 s, n=4; git39 FIX->READY median 1274 s, n=13), and
classify a future wave's recoveries from own-row markers plus first-parent naming counts —
never from filed->commit age and never by subtracting scoped-landed floors (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run,
Mq = quoted inside a landed diff/carrier, B = brief/hub-relayed, D = derived from the row
id, C = seat-context commit match, NIC = not in clone):

- **Set W48 — wave-48 cohort (tier B, n=6 seats / subject rows NIC, 2026-12-15).** The 6
  zero-open seats named in the brief's Intent and probe line: git5, git7, git28, git32,
  git34, git44, emptied by routing-out/lease-expiry with no git landing since BASE. Unlike
  the wave-47 brief (hub window 2026-12-15T00:01:17-26Z, scoped >=1897, "5 new since
  2026-12-14T23:48:41Z") and the wave-46 brief (hub window 2026-12-14T23:31:55-23:32:20Z,
  scoped >=1892), this brief quotes no hub window and no "new since" anchor, so no landing
  batch span, order or per-row time exists to freeze. Subject row ids are not in the brief
  or clone. Probe (tier B): claimed26 / todo20 / blocked15 = 61 rows; doubles on git1,2,3,
  9,10,13,14,16,19,21,24,27,40,42 (14 seats); blocked15 rows / 14 seats (git1,2,9,10,13,
  14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit). Note git34 appears both
  as a zero-open cohort seat and in the blocked-seat list; the clone cannot resolve the
  overlap (same class as git19 in the wave-47 brief), so both are quoted as briefed and no
  per-seat state is inferred. Bands fixed before results: FIX evidence (own-row marker /
  none / unscanned), rounds evidenced, delivery form, filing cohort, probe state
  (claimed/todo/blocked). Every rate states its denominator; n=6 seats is a count/point.
- **Set F — evidenced FIX recoveries (tier NIC, n=0 computable).** A landing counts as a
  FIX recovery only if its own delivered content carries its own row's round-N FIX marker
  (`## FIX answer` or `[burst_lander round N]`), the house criterion of the wave-6/7/20 and
  wave-46 studies. For wave-48 there are no landed diffs in this clone to scan (0 wave-48
  commits), so Set F is unscanned — empty here means "no evidence reachable", never
  "no FIX occurred".
- **Set C — context, never pooled (tier C/Mq).** (a) Seat context: each cohort seat's last
  origin/main commit by subject match, gaps to this row's filing decode. (b) Predecessor
  priced legs, cited per seat: wave-46 (`studies/git32-fix-landed-recovery-wave46-1214.md`,
  2026-12-14) 0/9 markers, fp = 1 each; wave-41 0/3; wave-32 0/25; wave-7
  (`studies/git30-fix-landed-recovery-wave7-1214.md`, 2026-12-14) 4/15 = 26.7% recoveries,
  filed->squash median 10616.5 s for the 4; git47 carrier
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14) FIX->LANDED median 1603 s
  (n=4), FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), form-change 7/7 PASS vs
  identical-repeat 0/8 PASS; git39 carrier
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14) FIX->READY median
  1274 s (n=13). None of these is pooled into wave-48.
- **Time fields.** `t(FIX)`, `t(READY)`, `t(LANDED)` = hub note instants per row — NIC
  (`burst/supervisor.py:102-106` `notes_of` keeps only `{by, note}` and drops the event
  `at`, read 2026-12-15). Filed = row-id chars 3-14 (tier D), decodable only for this row
  (`t_261215002725fdb247` -> 2026-12-15T00:27:25Z, a post-wave-48 refill, excluded from the
  cohort). Commit = committer time, tier M. Derived fields computed only where inputs
  exist: probe rates, seat-context gaps, predecessor medians (recomputed 2026-12-15 from
  the carrier-quoted instants/values). Median/p25/p75/min/max of wave-48 FIX->LANDED is
  NIC (0 of 6 seats computable) and is reported as such, never imputed.

## Results table (n + medians/rates)

### Wave-48 at probe (tier B, brief of row `t_261215002725fdb247`, 2026-12-15)

| Quantity | Value | Basis |
|---|---|---|
| Zero-open cohort seats | 6 (git5, git7, git28, git32, git34, git44) | brief Intent + probe line |
| Claimed / todo / blocked | 26 / 20 / 15 (total 61) | brief probe; rates recomputed 2026-12-15: 42.6% / 32.8% / 24.6% |
| Doubles | 14 seats (git1,2,3,9,10,13,14,16,19,21,24,27,40,42) | brief probe, cited as briefed |
| Blocked | 15 rows / 14 seats (incl. git34) | brief probe, cited as briefed |
| Scoped landed | >=1901 | brief (floor, not a count; no "new since" anchor quoted) |
| Hub LANDED window | none quoted | brief; wave-47 quoted 9.0 s, wave-46 quoted 25-30 s — wave-48 quotes neither |
| Subject row ids / per-row times | NIC | not in brief or clone |

### FIX->LANDED leg for wave-48: not measurable in this clone (0/6 computable)

| Clock | Available for W48? | Consequence |
|---|---|---|
| Claim / FIX / READY / LANDED instants | NIC (`burst/supervisor.py:102-106`, read 2026-12-15) | no leg endpoint exists per row |
| Filed stamp (subject rows) | NIC | subject row ids absent; only this refill row decodes (00:27:25Z) |
| Landed commit / diff | NIC (0 wave-48 commits in 3,068, measured 2026-12-15) | no diff to scan for `[burst_lander round N]` / `## FIX answer` |
| Hub window | none quoted in brief | no batch span, order or window rate computable |

| Band | n | Median FIX->LANDED | FIX recoveries | Rounds evidenced |
|---|---:|---|---|---|
| Wave-48 cohort (6 seats) | 6 | NIC (0 computable) | unscanned — not 0/6 | unscanned |
| Computable-row rate | 0/6 = 0% | — | — | — |

Deciding numbers:

- **0/3,068 commits in `git log --all` name wave-48, wave-48 or cycle466** (subjects), and
  `git grep` at HEAD returns 0 hits for `wave48` / `wave-48`; `git fsck --unreachable`
  returns 0 objects (measured 2026-12-15). There is no wave-48 landing diff in this clone,
  so no own-row FIX marker can be quoted or denied: the recovery share is unscanned, and
  printing "0/6 = 0%" as a recovery rate would fabricate a clean wave.
- **The brief quotes no hub window for wave-48**, unlike wave-47 (00:01:17-26Z, 9.0 s, n=5)
  and wave-46 (23:31:55-23:32:20Z, n=9). "6 seats emptied" is a seat count, not a landing
  batch: no span, order, gap or seconds-per-row exists to compute.
- **Scoped floors do not yield a cohort size.** 1901 (wave-48 floor) - 1897 (wave-47 floor)
  = 4, but the zero-open cohort is 6 seats and both numbers are `>=` floors with different
  anchors (wave-48 quotes no "new since" time at all). The subtraction is arithmetic on
  floors, not a landing count — rejected as an inference in ranked rule 5.
- **Every wave-48 FIX band is unassignable (0/6), and that emptiness is the result.** The
  bands (marker / none / unscanned; rounds; form) are defined above; wave-48 rows land in
  "unscanned" only. A band with no evidence is reported empty, never filled by borrowing
  wave-46's 0/9 or wave-7's 4/15.

### Seat context (tier C, context only; each seat's last origin/main commit)

| Seat | Last main commit | Committer time (UTC) | Gap to this row's filing 2026-12-15T00:27:25Z |
|---|---|---|---:|
| git5 | `474225f` claimed-to-land-wave46 | 2026-12-15T00:13:39Z | 826 s |
| git7 | `fa459ea` claimed-to-land-wave46b | 2026-12-15T00:13:40Z | 825 s |
| git28 | `83635f8` seat-claim-age-wave46 | 2026-12-15T00:13:42Z | 823 s |
| git32 | `c624a33` fix-landed-recovery-wave46 | 2026-12-15T00:13:44Z | 821 s |
| git44 | `15098ca` seat-wave46-pace | 2026-12-15T00:13:47Z | 818 s |
| git34 | `6a29207` help-escape-wave46 | 2026-12-15T00:13:48Z | 817 s |

Median gap 822 s, range 817-826 s (n=6, recomputed 2026-12-15). Context only: these are the
seats' previous landed wave-46 studies, not wave-48 subject rows — they say when each seat
last landed in-clone, nothing about wave-48 claim, FIX or landing times. Freeze point:
HEAD `9f8ddf0` at 2026-12-15T00:29:08Z on origin/main (2,551 commits); newest `--all`
committer time 2026-12-15T00:33:39Z is an unrelated kit commit on another ref.

### Predecessor legs priced elsewhere (never pooled into wave-48; recomputed 2026-12-15)

| Cohort / carrier | n | FIX recovery / leg | Median |
|---|---:|---|---:|
| Wave-7 (`studies/git30-fix-landed-recovery-wave7-1214.md`, 2026-12-14) | 15 | 4/15 = 26.7% evidenced recoveries | filed->squash 10616.5 s (the 4; range 9518-12872 s) |
| Wave-32 (this seat, 2026-12-14) | 25 | 0/25 markers | — (round-1 clean) |
| Wave-41 (this seat, 2026-12-14) | 3 | 0/3 markers | — (round-1 clean) |
| Wave-46 (this seat, 2026-12-14) | 9 | 0/9 markers, fp = 1 each | — (round-1 clean) |
| git47 carrier Set P (2026-12-14) | 4 | form-change 7/7 PASS vs identical 0/8 PASS (Set C) | FIX->LANDED 1603 s; FIX->re-READY 911 s; re-READY->LANDED 732 s |
| git39 carrier P13 (2026-12-14) | 13 | FIX->READY by ground: G1-quoted median 548 s (n=6), G7 1597.5 s (n=4) | overall 1274 s (range 308-10262 s) |

Medians above re-derived 2026-12-15 with stdlib `statistics` from the values/instants the
carriers quote (git47: [308,581,1241,1303] -> 911, [553,695,769,900] -> 732,
[1134,1208,1998,2010] -> 1603; git39: the 13 paired deltas -> 1274). They price the leg
shape for a future wave; they are not wave-48 measurements.

## Findings

F1. **Wave-48 has zero computable FIX->LANDED legs in this clone.** 0/6 seats have any
   per-row clock (claim/FIX/READY/LANDED NIC, subject filed NIC, landed commit NIC, hub
   window unquoted). The wave-48 median is NIC — not 0 s, not a predecessor constant.

F2. **"0 FIX recoveries" is not claimable for wave-48.** With no landed diffs reachable,
   own-row markers are unscanned, not absent. Wave-46 could quote 0/9 because its 9 diffs
   were in-clone and scannable; wave-48 has no diffs (0/3,068 commits). Reading wave-48 as
   clean would repeat exactly the error the wave-43 censored study priced against
   (`studies/git4-fix-to-landed-wave43-1214.md`, 2026-12-14).

F3. **Wave-48 is a refill label, not a landing batch.** Its 6 seats were emptied by
   routing-out/lease-expiry with no git landing since BASE (brief Intent, 2026-12-15), and
   the brief quotes no hub window — so there is no batch span or landing order to analyse,
   and the seats' last in-clone landings remain their wave-46 studies at 00:13:39-48Z
   (817-826 s before this row filed, tier C context).

F4. **Scoped-landed floors cannot manufacture the missing cohort.** >=1901 minus >=1897
   reads "4", contradicting the briefed 6-seat cohort; floors with unlike anchors are not
   counts. Any n derived that way is rejected on its own arithmetic.

F5. **The priced predecessor series still decides the recovery rule.** Study-form cohorts
   measured in-clone show 0 evidenced recoveries (wave-32 0/25, wave-41 0/3, wave-46 0/9)
   while carrier rows carry every evidenced FIX (wave-7 4/15, all carriers; git47
   identical-form repeats 0/8 PASS vs form-change 7/7 PASS) — so when wave-48 landings do
   materialize, own-row markers plus first-parent naming counts classify them, and age
   never does (wave-7 clean refills sat inside the FIX age band).

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Price wave-48 as censored, never as zero: quote 0/6 computable and median NIC, and price the leg from predecessor series until wave-48 diffs materialize.** Deciding numbers: 0 wave-48 commits in 3,068 and 0 HEAD grep hits (2026-12-15), no hub window in the brief, per-row hub seconds NIC (`burst/supervisor.py:102-106`); wave-43 precedent priced 0/15 NIC the same way (2026-12-14). Falsifiable next wave: any wave-48 landing diff in-clone with an own-row marker reopens the leg for that row only. | 5 | 5 | 5 | 5 | 4 | 24 |
| 2 | **When landings materialize, classify recoveries from own-row markers (`[burst_lander round N]` / `## FIX answer`) plus the main first-parent naming-commit count and ancestry — never from filed->commit age.** Deciding numbers: wave-46 0/9 markers with fp = 1 each; wave-7 4/15 markers against age misreads both ways (clean refills 1396-1451 s inside the FIX band); git47 form-change 7/7 PASS vs identical-repeat 0/8 PASS (2026-12-14). | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Price FIX->LANDED only from evidenced paired instants, cited per seat, never pooled into a censored wave.** Deciding numbers: git47 FIX->LANDED 1603 s (n=4; legs 911 s + 732 s), git39 FIX->READY 1274 s (n=13; G1 548 s n=6, G7 1597.5 s n=4) — recomputed 2026-12-15; pooling any of them into wave-48 would invent a leg for 6 unscanned seats. | 4 | 5 | 5 | 3 | 4 | 21 |
| 4 | **Export the hub clocks (`notes_of` preserving the event `at`, per-row LANDED seconds, subject row ids in briefs) so the next wave prices FIX->LANDED directly.** Deciding numbers: this wave is 0/6 computable solely on missing stamps (`burst/supervisor.py:102-106` drops `at`; no board export in clone); wave-46/47 got the same NIC verdict with windows quoted, wave-48 without even a window. | 3 | 4 | 5 | 4 | 4 | 20 |
| 5 (REJECTED) | **Publish a wave-48 recovery rate/median, or derive cohort n by subtracting scoped floors (1901 - 1897 = 4).** Refuted: 0/6 rows have any clock, n=6 seats is not 4, and both floors are `>=` with unlike anchors (wave-48 quotes no "new since" time); any such rate is invented. | 1 | 1 | 2 | 5 | 1 | 10 |

**Winner: rule 1 first — price wave-48 as censored, never as zero.** It is the only rule
matching wave-48's evidence (0 in-clone commits, no hub window, 0/6 computable). Rule 2 is
the classification to apply the moment diffs materialize; rule 3 keeps the priced legs
honest per-seat; rule 4 removes the NIC boundary at its source. Rule 5 is rejected on the
numbers above.

## Limits and unscanned scope

- **Hub FIX/READY/LANDED seconds are NIC per row.** No board export in this clone;
  `notes_of` returns only `{by, note}` and drops the event `at`
  (`burst/supervisor.py:102-106`, read 2026-12-15); the board DB is gitignored
  (`.gitignore:8` `.superleader/`, read 2026-12-15). No FIX leg is interpolated for any
  wave-48 seat.
- **No wave-48 landing is reachable in this clone.** 0 of 3,068 `--all` commits match
  wave48/wave-48/cycle466 in the subject, 0 HEAD grep hits, 0 unreachable objects
  (measured 2026-12-15). Newest `--all` commits (to 2026-12-15T00:33:39Z) belong to other
  waves/refs and name no wave-48 row; subject row count per seat is NIC (n=6 is seats,
  briefed, not rows).
- **The brief quotes no wave-48 hub window or "new since" anchor**, so batch span, landing
  order, window rate and scoped-landed delta are unscanned — distinct from wave-46/47,
  whose briefs quoted windows. Scoped >=1901 is a floor quoted as briefed, never recomputed.
- **Set F is unscanned, not empty-of-FIX.** No wave-48 diff exists to scan for own-row
  markers; a hub FIX that left no in-clone trace is invisible here. "No FIX evidenced" must
  never be printed for wave-48 (contrast wave-46, where 9 scannable diffs evidenced none).
- **Seat-context table is tier C context only.** Last-main commits matched by seat name in
  the subject are each seat's prior wave-46 study landing, not wave-48 subjects; their
  817-826 s gaps to this row's filing price nothing about recovery.
- **Brief-state overlap unresolved in-clone.** git34 is both a zero-open cohort seat and a
  blocked-seat list member as briefed (2026-12-15, same class as git19 at wave-47); quoted
  as stated, no per-seat state inferred. Doubles/blocked lists are cited, never edited.
- **One wave, one freeze (2026-12-15), n=6 seats.** Predecessor medians (wave-7, git39,
  git47) are dated points from 2026-12-14 cohorts, cited per seat and never pooled; small-n
  predecessor bands (git47 n=4) are points, not fleet rates.
- **External lander/hub unscanned.** The burst lander and board behind the brief's probe
  are not in this repo; citations describe the in-repo clocks only. Sibling wave-48 facets
  (git5, git7, git28, git34, git44 allocations) are their owners' reads, cited not duplicated.
- **Delivery form:** one new study file only; the pre-existing harness `opencode.json` edit
  was restored (`git checkout`) before the first edit, leaving a clean tree, and is never
  staged or committed.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill6 cycle466, row `t_261215002725fdb247`, allocation git32 fix-landed-recovery-wave48): 6 seats emptied by routing-out/lease-expiry with no git landing since BASE (git5,7,28,32,34,44); probe claimed26/todo20/blocked15, doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42, blocked15/14 seats incl. git34; scoped landed >=1901; no hub window quoted | 2026-12-15 | data (0d) | Wave-48 cohort definition, probe, scoped floor |
| S2 | Git measurements this run 2026-12-15: `git log --all` 3,068 commits with 0 wave48/wave-48/cycle466 subject hits; `git grep -i wave48|wave-48 HEAD` 0 hits; `git fsck --unreachable` 0 objects; origin/main 2,551 commits, HEAD `9f8ddf0` 2026-12-15T00:29:08Z; newest `--all` committer 2026-12-15T00:33:39Z | 2026-12-15 | tool (git) | Wave-48 absence in-clone; freeze point |
| S3 | Seat-context measurement this run 2026-12-15: last origin/main commit per cohort seat (git5 `474225f` 00:13:39Z, git7 `fa459ea`, git28 `83635f8`, git32 `c624a33`, git44 `15098ca`, git34 `6a29207` 00:13:48Z), gaps to filing 817-826 s, median 822 s (n=6) | 2026-12-15 | tool (git, tier C) | Seat-context table |
| S4 | Row-id decode (stdlib `datetime`): `t_261215002725fdb247` -> filed 2026-12-15T00:27:25Z (tier D), measured 2026-12-15 | 2026-12-15 | tool (D) | Filing stamp; refill exclusion |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `.gitignore:8` (`.superleader/`), and `tools/` holds only `study_freshness_check.py` — all read 2026-12-15 | 2026-12-15 | code | NIC boundary for hub seconds; FIRST-GO substitute |
| S6 | `studies/git32-fix-landed-recovery-wave46-1214.md` (2026-12-14): wave-46 0/9 markers, fp = 1 each, hub window 2026-12-14T23:31:55-23:32:20Z, scoped >=1892; series summary wave-41 0/3, wave-32 0/25, wave-7 4/15 | 2026-12-14 | method | Same-seat predecessor; marker criterion |
| S7 | `studies/git4-fix-to-landed-wave43-1214.md` (2026-12-14): wave-43 NIC at freeze, 0/15 priced censored never zero; study-form 0/11 + 0/8 + 0/5 + 0/3 + 0/16 series | 2026-12-14 | method | Censored-wave form; rule 1 precedent |
| S8 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4); form-change 7/7 PASS vs identical-repeat 0/8 PASS | 2026-12-14 | data (1d) | Predecessor leg scale; form-change rule |
| S9 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13; G1-quoted 548 s n=6, G7 1597.5 s n=4), recomputed from quoted instants | 2026-12-14 | data (1d) | Predecessor leg scale by ground |
| S10 | `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` (2026-12-15): wave-47 hub window 2026-12-15T00:01:17-26Z (9.0 s, n=5), scoped >=1897 (5 new since 2026-12-14T23:48:41Z), git19 cohort/blocked overlap precedent | 2026-12-15 | data (0d) | Scoped-floor comparator; overlap class |
| S11 | `studies/git30-fix-landed-recovery-wave7-1214.md` lines 68,142-152 (2026-12-14): 4/15 = 26.7% evidenced recoveries, all carriers; filed->squash median 10616.5 s (n=4, 9518-12872 s) | 2026-12-14 | data (1d) | Recovery-bearing predecessor; age-band misread |

Dated tally: S1-S11 = 11 dated sources inside thresholds at 2026-12-15 (newest 2026-12-15,
oldest 2026-12-14, 0-1d). Proven math (flagged, not counted): ordinary medians of the
carrier-quoted value sets (911/732/1603/1274/822 s), probe rates 26/61 = 42.6%,
20/61 = 32.8%, 15/61 = 24.6%, and the rejected floor subtraction 1901 - 1897 = 4; every
median/ratio above was recomputed 2026-12-15 with stdlib `statistics`/`datetime`.

## CHECK

`test -f studies/git32-fix-landed-recovery-wave48-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave48-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave48-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness
`opencode.json` edit was restored before the first edit and is never staged.

## FILES

studies/git32-fix-landed-recovery-wave48-1214.md (new, this file only)
