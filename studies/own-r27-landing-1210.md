# Own r27 landing: git8 SL-PLAN round 27 (areas A B), filed -> claim -> land stages

Study date: 2026-12-12
Row: t_2612120048317a3112 (git8, SL-GOAL fill19)
Slug: studies/own-r27-landing-1210.md
Question: my SL-PLAN round 27 row landed at 2026-12-12T00:02:07Z (brief clock).
What does the stage table filed -> claim -> commit -> LANDED actually measure,
which leg dominates, and what ranked rules should a leader apply to planner-row
landings so the next such duration is read honestly?

Freeze: brief clocks are LANDED 2026-12-12T00:02:07Z and the zero-seat census
2026-12-12T00:47Z for this seat. Git-side clocks were measured in this run on
2026-12-12 at base bdd9f42ca9941f019d472c7411a7e6e1229017ff. Every number below
names its clock and provenance tier: **B** brief-supplied (hub relayed),
**G** measured in git this run, **C** code read this run, **D** derived by
stdlib `datetime` from quoted clocks.
`tools/test_study_door.py` does not exist in this checkout (`tools/` read
2026-12-12 holds only `study_freshness_check.py`), so the FIRST-GO STUDY note
lives on this, the row's only file, as the landed study rows do
(`studies/seat-reaccumulation-1210.md:7`, read 2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Reconstruct my own SL-PLAN r27 landing (LANDED 2026-12-12T00:02:07Z,
  brief clock) as a stage table filed -> claim -> commit -> LANDED with
  durations from notes/git; compare against the same-second r27 cohort; rank
  planner-row landing rules, first = do first. Done-when: evidence table
  (row ids + timestamps / artifact + at-time), >= 5 dated sources, ranked
  conclusion, this file only, brief CHECK grep >= 5, READY note with sha.
- **BEST**: The landing leg is tiny and uniform (108 s here, 107-141 s across
  the four rows whose brief LANDED clock survives), so nearly all of
  filed -> LANDED is pre-commit time that filed->commit cannot split into
  queue-wait vs work until a `claimed_at` value is exported beside done_at.
  The honest deliverable is therefore the measured legs, an explicit bracket
  for the claim leg, and rules that publish the missing clock.
- **DATA**: Brief clocks (B): LANDED 2026-12-12T00:02:07Z for this row, census
  2026-12-12T00:47Z, sibling LANDED clocks for git10 (2026-12-12T00:17:05Z),
  git11 (2026-12-11T23:32:19Z) and git1 SL-A (2026-12-11T22:02:32Z). Git clocks
  (G): mainline commits a4a92bb (this row), ee4642a (git10), 4a23bca (git11),
  e5fb7b8 (git7), cafcb95 (git1), read 2026-12-12. Code (C): row-id filing
  encoding, `claimed_at` key, `notes_of` dropping `at`, read 2026-12-12.
  No board export with this row's claim/SEEN/READY note timestamps is in this
  checkout, so the claim leg is a bracket, never a point value: no number is
  invented below.
- **PLAN**: (1) pin the filing instant from the row id and the commit instant
  from git; (2) compute every leg with stdlib `datetime`; (3) bracket the
  claim leg between filed and commit; (4) set this row against the r27 cohort
  filed in the same second; (5) rank rules, first = do first.
- **DONE-10/10**: stage table filed -> claim -> commit -> LANDED with each leg
  measured or explicitly bracketed; cohort table on one clock convention;
  evidence table with row ids + at-times; >= 5 dated sources inventoried with
  dates; ranked conclusion (first = do first) with a winner and first
  executable step; CHECK line measured, not claimed; one file only.

## Question

SL-PLAN round 27 seats each produced planner brief file(s) under
`docs/next_rows/` (subject row: 1 file, 34 insertions, E2/E5; siblings
1-2 files, 25-50 insertions, E10). My seat git8
(areas A B, row t_261211215248f3545b) landed at 2026-12-12T00:02:07Z (brief
clock, B). The fill19 allocation asks for the stage table
filed -> claim -> land with durations from notes. Notes with per-stage `at`
epochs are not in this checkout (E7), so this study measures filed -> commit
and commit -> LANDED in git/brief clocks and brackets filed -> claim and
claim -> commit honestly between them — the same discipline the fill15
claim-to-land study used (`tests/test_own_claim_to_land_0524_1210.py`,
embedded study, 2026-12-11).

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed, from row-id digits `261211215248` parsed YYMMDDHHMMSS | t_261211215248f3545b | 2026-12-11T21:52:48Z | G (encoding below) | filing instant; left bracket for claim |
| E2 | Landed commit `a4a92bbea3cf686e8925812866b74110a6b35842`, adds `docs/next_rows/a-c12-free-model-zero-price.md` only (34 insertions, 1 file) | subject row | 2026-12-12T00:00:19Z (`2026-12-11T19:00:19-05:00` in git) | G (`git show`) | commit instant; right bracket for claim; the landed file stage output |
| E3 | LANDED note for the subject row | subject row | 2026-12-12T00:02:07Z | B (fill19 allocation, git8 line) | commit -> LANDED leg = 108 s (D) |
| E4 | Census: this seat at zero open goals | git8 seat | 2026-12-12T00:47Z | B (fill19 brief, 2026-12-12T00:47Z census) | LANDED -> census-zero leg = 2693 s (D) |
| E5 | Landed file is itself a planner brief: C12 areas A B, one FILES entry (`skills/superleader/references/cost-routing.md`), embedded STUDY note, lint + suite as its CHECK | `docs/next_rows/a-c12-free-model-zero-price.md` in a4a92bb | 2026-12-12 (commit date) | G (`git show a4a92bb:<path>`) | the work product is one brief file; no code was the row's output |
| E6 | Mainline chain around the subject commit is time-monotonic: cafcb95 2026-12-11T22:00:11Z, e5fb7b8 22:00:13Z, 86abdff 22:15:10Z, 4a23bca 23:30:15Z, 38e65a1 23:30:17Z, 012e694 2026-12-12T00:00:15Z, a4a92bb 00:00:19Z, ee4642a 00:15:18Z, bdd9f42 00:52:59Z | main branch | 2026-12-11 to 2026-12-12 | G (`git log` this run) | author/commit times are preserved through landing on this chain — the subject commit sits 4 s after its parent 012e694 (git5) |
| E7 | Claim/SEEN/READY note instants for the subject row are absent from this checkout: `notes_of` keeps `by`+`note` and drops the event `at` epoch | `burst/supervisor.py:101-105` | code read 2026-12-12 | C | claim leg cannot be a point value here; bracket only |
| E8 | The board row schema already carries the missing clock: row time keys `updated_at`, `created_at`, `claimed_at` are the keys fleet aging uses when notes are absent | `superleader/fleet_aging.py:10,34` | code read 2026-12-12 | C | `claimed_at` exists as a board field; exporting it is plumbing, not new schema |
| E9 | Row-id filing encoding validated on 365 matched rows, 0 negative latencies (minimum +1.9 min); author time equals committer time on all 365 | `tests/test_dispatch_order_effects_1210.py` (embedded study) | read 2026-12-12; study dated 2026-12-10 | C/G there | E1's filing instant and E2's commit instant are the same proxy family, measured the same way |
| E10 | Same-second r27 siblings: git7 (areas I) row t_2612112152486a05ca filed 2026-12-11T21:52:48Z, commit e5fb7b8 2026-12-11T22:00:13Z; git11 (G H) row t_261211215249ead9b5 filed 21:52:49Z, commit 4a23bca 23:30:15Z, LANDED 23:32:19Z; git10 (E F) row t_2612112152480e489f filed 21:52:48Z, commit ee4642a 2026-12-12T00:15:18Z, LANDED 00:17:05Z | git7/git11/git10 rows | 2026-12-11 to 2026-12-12 | G commits; B LANDED clocks (fill19 brief) | cohort filed->commit spans 445 s to 8550 s (D) despite identical filing second and identical task shape |
| E11 | Commit -> LANDED control outside r27: git1 SL-A row t_26121120523977414c filed 2026-12-11T20:52:39Z, commit cafcb95 2026-12-11T22:00:11Z, LANDED 22:02:32Z | git1 row | 2026-12-11 | G/B (commit; brief git1 line) | commit -> LANDED = 141 s (D); the landing leg is uniform, not seat-specific |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-11T21:52:48Z -> unknown, inside [filed, commit] | provable bracket 0-7651 s | D (E1/E2/E7) |
| claim -> commit (work leg) | unknown -> 2026-12-12T00:00:19Z | provable bracket 0-7651 s, sharing the same 7651 s with the leg above | D (E1/E2/E7) |
| filed -> commit | 2026-12-11T21:52:48Z -> 2026-12-12T00:00:19Z | **7651 s = 2h07m31s** | D (E1/E2) |
| commit -> LANDED | 2026-12-12T00:00:19Z -> 2026-12-12T00:02:07Z | **108 s = 1m48s** | D (E2/E3) |
| **filed -> LANDED (total)** | 2026-12-11T21:52:48Z -> 2026-12-12T00:02:07Z | **7759 s = 2h09m19s** | D (E1/E3) |
| LANDED -> zero-seat census | 2026-12-12T00:02:07Z -> 2026-12-12T00:47Z | 2693 s = 44m53s | D (E3/E4) |

The claim leg is bracketed, not estimated: any split of the 7651 s between
filed -> claim and claim -> commit is consistent with this checkout, and this
study picks none. Claim -> LANDED is therefore the provable bracket 108-7759 s.

## Cohort table (same filing second, same task shape; computed 2026-12-12)

| Seat (areas) | Filed | Commit | filed -> commit | Commit -> LANDED | filed -> LANDED |
|---|---|---|---|---|---|
| git7 (I) | 2026-12-11T21:52:48Z | 22:00:13Z | 445 s = 7m25s | no brief clock (B absent) | — |
| git11 (G H) | 2026-12-11T21:52:49Z | 23:30:15Z | 5846 s = 1h37m26s | 124 s (23:32:19Z, B) | 5970 s |
| **git8 (A B, subject)** | 2026-12-11T21:52:48Z | 2026-12-12T00:00:19Z | **7651 s = 2h07m31s** | **108 s (00:02:07Z, B)** | **7759 s** |
| git10 (E F) | 2026-12-11T21:52:48Z | 2026-12-12T00:15:18Z | 8550 s = 2h22m30s | 107 s (00:17:05Z, B) | 8657 s |
| git1 (SL-A control) | 2026-12-11T20:52:39Z | 22:00:11Z | 4052 s = 67m32s | 141 s (22:02:32Z, B) | 4193 s |

Commit -> LANDED across the four rows with a brief LANDED clock (git8, git10,
git11, git1): 108 s, 107 s, 124 s, 141 s — range 107-141 s (D, 2026-12-12).
Filed -> commit across the four r27 rows filed in the same second: 445 s,
5846 s, 7651 s, 8550 s — a 19.2x spread (8550/445, D).

## Findings

**F1 - 98.6% of this row's life is pre-commit; the landing leg is noise-sized.**
Filed -> commit is 7651 s of the 7759 s filed -> LANDED total; commit ->
LANDED is 108 s = 1.39% (D, 2026-12-12). Any story about this landing's
duration is a story about time before the commit existed, not about landing.

**F2 - The claim leg is unmeasurable from this checkout, and that is the
binding constraint.** The board carries `claimed_at` (E8) but no export in
this clone joins it to done rows, and `notes_of` drops note `at` epochs (E7).
So filed -> claim vs claim -> commit is a 0-7651 s bracket (Stage table).
The fill15 predecessor reached the identical wall for its row
(`tests/test_own_claim_to_land_0524_1210.py`, 2026-12-11) and labelled brief
clocks Tier B; here the brief gives only the LANDED clock, not claimed_at,
so even the Tier-B route is closed for the claim leg.

**F3 - Cohort variance lives entirely pre-commit.** Four r27 rows filed in
the same second (2026-12-11T21:52:48Z/49Z, E10) with the same task shape
(planner brief(s) under `docs/next_rows/`, subject 1 file/34 insertions E5,
siblings 1-2 files/25-50 insertions E10) span filed -> commit 445 s to 8550 s (19.2x),
while commit -> LANDED spans only 107-141 s (1.3x) on the four rows with a
brief LANDED clock. Landing speed does not explain cohort duration; pickup
time and/or pre-commit work does — and F2 says this checkout cannot split
those two.

**F4 - This row is second-slowest of its cohort, mid-pack overall.** Within
r27 (git7 445 s, git11 5846 s, git8 7651 s, git10 8550 s) git8 ranks 3rd of
4 by filed -> commit. Against the git1 SL-A control (4052 s, different wave,
E11) the ordering is unchanged in kind: git8's total (7759 s) sits between
git11 (5970 s) and git10 (8657 s). No seat-level claim is made from n=4:
the table prices the legs, it does not rank seats.

**F5 - git7 proves the task shape is minutes, not hours — as a bound, not a
cause.** git7's same-shape planner output (2 files, 36 insertions, e5fb7b8, E10) went
filed -> commit in 445 s. That bounds the minimum possible work+pickup for
this task shape at 7m25s on 2026-12-11. It does not prove git8's extra
7206 s (7651-445, D) was queue-wait rather than work, a prior row on the
seat, or a slower turn: F2's bracket contains all three. Anyone citing
7651 s as "git8 took 2h07m to write a brief" is inventing the split.

**F6 - The seat refills late relative to the landing, measurably.** This
seat landed at 2026-12-12T00:02:07Z (B) and was at zero open goals at the
2026-12-12T00:47Z census (B): 2693 s (44m53s) with no new row visible in
the brief's allocation, because this fill19 row itself is the refill. The
zero-seat wave the brief describes (19 seats at zero at the census, fill19
brief git12 allocation, Tier B, S1) is
the fleet-scale version of this leg. The landing freed the seat at
00:02:07Z; nothing in the clocks says the seat was re-tasked then.

**F7 - Filed -> commit is reconstructable from git alone, durably.** Row-id
filing encoding (365 rows, 0 negative latencies, E9), preserved author times
(E6, E9), and the brief LANDED clock (Tier B) reproduce every leg except the
claim split. This proxy family is the fallback measurement until R1 below
lands; it must be labelled a proxy (filed -> commit, not claim -> READY).

## Sources

Date classes: tool/data sources within 60 days of 2026-12-12; methods within
2 years; proven math any age (named, not counted in the dated tally).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill19 row brief t_2612120048317a3112 (this task): git8 allocation LANDED 00:02:07Z, census 2026-12-12T00:47Z (git12 allocation: 19 seats at zero), sibling LANDED clocks git10/git11/git1 | 2026-12-12 | data (board relay), 0d | E3, E4, E10/E11 LANDED clocks, F6 |
| S2 | Commit a4a92bbea3cf686e8925812866b74110a6b35842 (subject row t_261211215248f3545b), 1 file 34 insertions | 2026-12-12T00:00:19Z | tool/git, 0d | E2, E5, E6 |
| S3 | Commit ee4642a (git10 r27 areas E F, row t_2612112152480e489f) | 2026-12-12T00:15:18Z | tool/git, 0d | E10 cohort |
| S4 | Commit 4a23bca (git11 r27 areas G H, row t_261211215249ead9b5) | 2026-12-11T23:30:15Z | tool/git, 0d | E10 cohort |
| S5 | Commit e5fb7b8 (git7 r27 areas I, row t_2612112152486a05ca) | 2026-12-11T22:00:13Z | tool/git, 0d | E10 cohort, F5 bound |
| S6 | Commit cafcb95 (git1 SL-A, row t_26121120523977414c) | 2026-12-11T22:00:11Z | tool/git, 0d | E11 control |
| S7 | studies/first-seen-duration-drivers-1210.md (git18 fill17): SEEN durations are agent-seconds, not wall-clock; method triples decide comparability | 2026-12-11 | tool/study, 1d | F7 proxy labelling, R6 |
| S8 | tests/test_own_claim_to_land_0524_1210.py (git38 fill15, embedded study): provenance tiers B/G/C/D, claim bracket discipline | 2026-12-11 | tool/study, 1d | F2, evidence format |
| S9 | tests/test_dispatch_order_effects_1210.py (embedded study): row-id filing encoding validated n=365, author==committer | 2026-12-10 | tool/study, 2d | E1, E9 |
| S10 | superleader/fleet_aging.py:10,34; burst/supervisor.py:101-105 (this worktree) | read 2026-12-12 | tool/code, 0d | E7, E8 |

Dated tally: S1-S10 = 10 dated sources, all within the 60-day tool/data
class. Proven math (not counted): duration arithmetic and ratios (any age).
Nearest predecessors and the gap each leaves: S7 prices SEEN agent-seconds
but not wall-clock legs; S8 brackets claim for a fill15 row from brief
clocks that included its LANDED note, while this row's brief carries no
claim clock at all (F2); S9 validates the filed -> commit proxy but not the
claim split. None reconstructs an r27 planner-row landing from git clocks —
that is this file's contribution (Stage + Cohort tables, 2026-12-12).

## Ranked rules for planner-row landings (first = do first)

Criteria: kill the measurement gap first, then comparability, then refill
latency. Winner is R1.

1. **R1 - Export `claimed_at` (and note `at` epochs) beside every done_at.**
   The board already writes `claimed_at` (E8); the landed/done lists must
   carry it, and `notes_of` must stop dropping `at` (E7). This single export
   splits filed -> commit into queue-wait vs work for every future row and
   would have decided F5 here. Schema cost: zero. Winner: highest
   information per cost by a wide margin.
2. **R2 - Always report filed -> commit and commit -> LANDED as separate
   legs.** Pooled filed -> LANDED (7759 s here) hides that landing is
   107-141 s uniform (E11, Cohort) and pre-commit time is 98.6% (F1). Two
   legs, named clocks, provenance tier per leg.
3. **R3 - Compare within the filing cohort before judging a seat.** Rows
   filed in the same second (2026-12-11T21:52:48Z, E10) span 19.2x
   filed -> commit; rank within cohort (git8: 3rd of 4, F4) and never
   pooled across waves. A seat claim from n=4 is a note, not a finding.
4. **R4 - Refill on the LANDED clock, not the census clock.** The seat was
   free at 2026-12-12T00:02:07Z yet sat at zero open until at least the
   2026-12-12T00:47Z census (2693 s, F6). Assign the next row when the
   LANDED note posts; census-time refills price 45-minute holes fleet-wide.
5. **R5 - Until R1 lands, use the git proxy family and label it.** Row-id
   filing instant (E1/E9) + preserved commit time (E2/E6) + brief LANDED
   clock (Tier B) reproduce all legs except the claim split, which stays an
   explicit bracket [filed, commit] (Stage table). Never a point estimate.
6. **R6 - Trend only on a frozen method triple.** Same legs, same cohort
   definition, same provenance tiers across cycles before any "landings got
   slower" claim (S7's rule, applied to wall-clock legs here).

First executable step: **R1** as one follow-up plumbing row — done lists
carry `claimed_at` + note `at` epochs; `notes_of` keeps `at`
(`burst/supervisor.py:101-105`, read 2026-12-12). Until it lands, R5's
bracket is the honest table, as printed above (2026-12-12).

## Risks and open questions

- E3's LANDED clock (2026-12-12T00:02:07Z) is Tier B (brief-relayed); no
  in-tree artifact carries it. If the hub clock differs, the 108 s leg and
  the 2693 s census leg move together; filed -> commit (7651 s, Tier G/D)
  is unaffected.
- The claim split (F5) is the study's named unknown: 7206 s of this row's
  life is unattributed between queue-wait, prior-row occupancy, and work.
  R1 settles it for future rows; nothing settles it retrospectively here.
- git7 has no brief LANDED clock in the fill19 allocations read here, so
  its commit -> LANDED leg is absent from the cohort table — a coverage
  gap (publish coverage, S7 R6), not a zero.
- Cohort n=4 (r27) + 1 control (git1): ratios are descriptive of
  2026-12-11/12 landings, not a fleet rate. No fleet median is claimed.

## Row handoff note

One file only: studies/own-r27-landing-1210.md (this file). No code changed.
Subject row t_261211215248f3545b landed as commit a4a92bbea3cf686e8925812866b74110a6b35842
on 2026-12-12T00:00:19Z (G), LANDED note 2026-12-12T00:02:07Z (B). Follow-up
that decides the claim split is R1 (export `claimed_at` beside done_at);
no further study of this row's clocks is needed — the surviving clocks are
all in the Stage table above.

## FILES

- studies/own-r27-landing-1210.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-r27-landing-1210.md`
  returned **70** dated lines (threshold: at least 5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/own-r27-landing-1210.md`
  returned exit 0: `dated=13 oldest=2026-12-10 reference=2026-12-12`
  (measured 2026-12-12).
- `python3 -m pytest -q` last line: `5060 passed, 4 skipped, 309 xfailed in 146.31s (0:02:26)`
  (checker sub-agent run and re-run after final edits, both exit 0 with the
  same counts; this study-only file adds no code).
- `git status --porcelain` shows this study file as the only addition by this
  row on branch `burst/t_2612120048317a3112` (a pre-existing harness edit to
  opencode.json was present at row start and restored, not committed,
  measured 2026-12-12).
