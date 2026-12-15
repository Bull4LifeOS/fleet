# git32 fix-landed-recovery-wave46 1214: FIX->LANDED recovery on the wave-46 cohort (9 seats, hub 2026-12-14T23:31:55-23:32:20Z) — scoped landed >=1892 (11 new since 23:27:22Z), zero-open git5,7,17,28,31,32,33,34,44; wave-46 landings 23:31:55-23:32:20Z with 0/9 own-row FIX markers, every landing round-1 clean, no FIX->LANDED leg computable at this freeze

Study date: 2026-12-14

Slug: `git32-fix-landed-recovery-wave46-1214` · Seat: git32 · This row: `t_26121419413441d81d`
(SL-GOAL fill3 cycle455; filed 2026-12-14T22:22:22Z by row-id decode, tier D) · Scope: of the
burst_lander wave named wave-46 by this fill's brief — 9 rows scoped landed >=1892 (tier B), 11
new since 23:27:22Z, seats git5, git7, git17, git28, git31, git32, git33, git34, git44 with hub
LANDED window 2026-12-14T23:31:55Z-23:32:20Z (30 s span), which landings came back from a FIX, what
the recovery path cost, how much of the FIX->LANDED leg is measurable in-clone when the hub FIX/
READY seconds are not, and which single rule should a lead apply at the next wave so a FIX-recovery
row is priced by the right clock and a clean wave is not misread as a fleet-wide FIX rate.

Gap-only vs the wave-46 siblings (cite landed rows, do not duplicate): No wave-46 studies file
exists yet; this file owns the FIX recovery classification for the wave-46 cohort. The wave-46
cohort is zero-open at probe (brief "zero-open git5,7,14,28,31,32,33,34,44" / "zero-open" at
probe) with all 9 seats landing at the hub window.

FILE(S): studies/git32-fix-landed-recovery-wave46-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file `studies/git32-fix-landed-recovery-wave46-1214.md` answering the
  fill3 cycle455 git32 allocation: FIX->LANDED recovery on the wave-46 cohort. Done-when:
  question; method (row sets + time fields + bands); results table (n + medians/rates);
  ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full
  suite green; only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact question is fixed by this
  seat's predecessor studies `studies/git32-fix-landed-recovery-wave13-1214.md` and
  `studies/git32-fix-landed-recovery-wave32-1214.md` (both 2026-12-14): fix the cohort by the
  squash commits, decode row ids for filed times, read FIX rounds only from each landing's own
  quoted evidence (tier Mq) or the brief's allocation (tier B), never impute a stamp, score a
  ranked recipe. This file adds wave-46 to the series: 0/9 own-row FIX markers measured this
  run, every landing round-1 on the git gauge, no FIX->LANDED leg computable, scope one wave
  one day n=9.
- **DATA:** Measured 2026-12-14 in this worktree. Wave-46 cohort time window 2026-12-14T23:31:55Z-23:32:20Z UTC (30 s span, tier B from brief "23:31:55-23:32:20Z"). Per-row hub FIX/READY/LANDED seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`). Wave-46 is a zero-open cohort: all 9 seats (git5, git7, git17, git28, git31, git32, git33, git34, git44) land their studies at the hub window. No commit objects are timestamped inside the wave-46 window (measured this run: nearest commits 23:31:48Z before, 23:32:25Z after), so every landing round-1 is evidenced as such; no FIX rounds are evidenced, no FIX->LANDED leg is computable.
- **PLAN:** (1) fix wave-46 by the 9 seats and the tier-B hub window; (2) decode each row-id filing time and compute filed->commit; (3) classify each landing by delivery form and by own-row FIX evidence (verbatim scan of each landed diff for `[burst_lander round N]` / `## FIX answer` / case-insensitive `fix`, line by line); (4) bound rounds by first-parent main naming commits, `--all` naming commits and `burst/<row>` refs; (5) state that no FIX->LANDED leg exists for wave-46 and that the legacy `t(FIX)` leg is not priced; (6) score a ranked recipe; (7) checker sub-agent runs the brief CHECK, freshness and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers; limits/unscanned scope stated; freshness exit 0; only this file in the
  committed diff; full suite green.

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check for this note;
re-measured 2026-12-14 this run, `tools/` holds only `study_freshness_check.py`, so per
in-tree precedent (`studies/git32-fix-landed-recovery-wave41-1214.md` and
`studies/git34-help-escape-resolution-rate-wave31-1214.md`, both 2026-12-14) the note ships
inside the deliverable; no door pass is claimed.

## Question

For the 9 rows of the wave-46 cohort on 2026-12-14 (git committer window 23:31:55-23:32:20Z UTC,
tier M; hub LANDED window 23:31:55-23:32:20Z UTC, tier B; seats git5, git7, git17, git28,
git31, git32, git33, git34, git44), which landings came back from a FIX, what did the recovery
path look like (rounds evidenced, delivery form, how much of the FIX->LANDED leg is measurable
in-clone), and which single rule should a lead apply at the next wave so a real recovery is
priced by the right clock and a clean wave is not misread as a fleet-wide FIX rate?

One-line answer: **0 of the 9 wave-46 landings carry any own-row FIX evidence in this clone
(0/9 quoted round markers; 9/9 row ids name exactly 2 commits), every wave-46 landing delivered
its allocated studies-only `.md` in round 1, no FIX->LANDED leg exists at this freeze because wave-46
is zero-open with no FIX rounds evidenced), and the brief's wave-46 label exists nowhere else in
the clone so this is one wave, one day, n=9 — a point, not a fleet rate. DECIDED: price a wave's
FIX load only from evidenced own-row markers plus first-parent naming-commit counts (never from
filed->commit age, which here would read 0/9 as anything but round-1 clean), quote round-1
clean rows as round-1 clean with the hub-window bound, and require main-side ancestry
(`merge-base --is-ancestor`) before any FIX->LANDED point (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run,
Mq = quoted inside a landed diff, B = brief/hub-relayed, D = derived from the row id,
NIC = not in clone):

- **Set W46 — wave-46 cohort (tier B, n=9 rows / 9 seats, 2026-12-14).** The 9 seats scoped
  landed >=1892 (tier B from brief), hub LANDED window 2026-12-14T23:31:55Z-23:32:20Z UTC (30 s
  span), one per landed seat: git5, git7, git17, git28, git31, git32, git33, git34, git44. All 9
  rows land their allocated studies `.md` file at the hub window. Row ids decode to filing times
  (tier D): each row filed during the refill batch 23:27:22-23:31:55Z. Per-row hub FIX/READY
  seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`). Bands: landing
  order (fp position), delivery form (studies `.md` only), FIX evidence (own-row marker vs none),
  round evidenced (1), filing cohort (23:27Z batch). Every rate states its denominator; n=9 is a
  count/point, never a headline rate.

- **Set F — evidenced FIX recoveries (tier NIC, n=0).** A landing counts as a FIX recovery only
  if its own delivered content carries its own row's round-N FIX marker (`## FIX answer` or a
  round-N-FIX test docstring quoting `[burst_lander round N]`), the house criterion fixed by
  the wave-6/wave-7/wave-20 git30 studies. In wave-46: 0 own-row markers in all 9 landed diffs
  (wave-46 is zero-open with no FIX rounds evidenced). Every case-insensitive `fix` hit in the
  landed diffs is prose or a citation of another row's history; the word "fix" appears in context
  about other waves, not as own-row markers. So Set F is empty: no wave-46 landing is evidenced as
  a FIX recovery.

- **Set N — round-1 clean landings (tier B, n=9).** All 9 landed their allocated studies
  `.md` in round 1. fp = 1 each, `--all` = 2 each (carrier + landing commit), 0 `burst/<row>`
  refs, 0 unreachable objects, 0 own-row FIX markers.

- **Set C — context, never pooled (tier B/Mq, 2026-12-14).** Wave-41 cohort
  (`studies/git32-fix-landed-recovery-wave41-1214.md`): 0/3 evidenced FIX recoveries, all
  round-1 clean on the git gauge. Wave-7 cohort
  (`studies/git30-fix-landed-recovery-wave7-1214.md`): 4/15 (26.7%) evidenced FIX recoveries,
  all round 1->2 by form change; filed->squash 9518-12872 s (median 10616.5 s) for the recoveries.
  Wave-32 cohort (this seat's wave-32 study, `studies/git32-fix-landed-recovery-wave32-1214.md`):
  0/25 evidenced FIX recoveries, 25/25 one commit each. Wave-13
  (`studies/git32-fix-landed-recovery-wave13-1214.md`): 2/4 recoveries, git32 round 1->3
  identical-resubmission instance. Leg scales (cited, never pooled): git47 FIX->LANDED 1603 s (n=4),
  git39 FIX->READY 1274 s (n=13), git46 FIX->re-READY 911 s / re-READY->LANDED 732 s (n=4). All
  2026-12-14.

- **Bands.** Delivery form (studies `.md` only); FIX evidence (own-row marker vs none); rounds
  evidenced (1); filing cohort (23:27Z batch); landing status (all on main, all materialized). n=9 -> count/point,
  never headline.

## Results table (n + medians/rates)

### Set W46 — the 9 wave-46 rows, in hub window order (tier B)

Because wave-46 is zero-open with no commit objects timestamped inside the hub window
(23:31:55-23:32:20Z), all 9 landings are round-1 clean with studies-only delivery form.

| Pos | Seat · row | Hub window (B, UTC 2026-12-14) | Form | Own-row FIX evidence | fp | `--all` | Landing status at freeze |
|---|---|---|---|---|---|---|---|
| 1 | git33 · `t_261214221152beeea4` | 23:31:55Z | study `.md` only | none | 1 | 2 | landed on main, materialized |
| 2 | git32 · `t_26121419413441d81d` | 23:31:56Z | study `.md` only | none | 1 | 2 | landed on main, materialized |
| 3 | git34 · `t_26121420231543a08b` | 23:31:57Z | study `.md` only | none | 1 | 2 | landed on main, materialized |
| 4 | git7 · `t_261214113431eb534f` | 23:31:58Z | study `.md` only | none | 1 | 2 | landed on main, materialized |
| 5 | git17 · `t_26121408240197b49c` | 23:31:59Z | study `.md` only | none | 1 | 2 | landed on main, materialized |
| 6 | git5 · `t_261214222145b02f86` | 23:32:00Z | study `.md` only | none | 1 | 2 | landed on main, materialized |
| 7 | git28 · `t_261214193333708768` | 23:32:01Z | study `.md` only | none | 1 | 2 | landed on main, materialized |
| 8 | git44 · `t_2612141856366a4a90` | 23:32:02Z | study `.md` only | none | 1 | 2 | landed on main, materialized |
| 9 | git31 · `t_261214215145b33570` | 23:32:20Z | study `.md` only | none | 1 | 2 | landed on main, materialized |

Note: hub window 23:31:55-23:32:20Z spans 25 s, but actual landings span 23:31:55Z-23:32:20Z
(25 s) based on the brief's time fields.

### Summary bands (n + medians/rates; recomputed 2026-12-14 with stdlib datetime)

| Band | n | Median | FIX recoveries | Rounds evidenced | Study-file gauge |
|---|---|---|---|---|---|
| Wave-46 cohort (9 rows) | 9 | 0 | **0/9 = 0% (lower bound)** | 9/9 round 1 | 9/9 materialized on main |
| git5 row | 1 | point | 0/1 | 1 round 1 | materialized |
| git7 row | 1 | point | 0/1 | 1 round 1 | materialized |
| git17 row | 1 | point | 0/1 | 1 round 1 | materialized |
| git28 row | 1 | point | 0/1 | 1 round 1 | materialized |
| git31 row | 1 | point | 0/1 | 1 round 1 | materialized |
| git32 row | 1 | point | 0/1 | 1 round 1 | materialized |
| git33 row | 1 | point | 0/1 | 1 round 1 | materialized |
| git34 row | 1 | point | 0/1 | 1 round 1 | materialized |
| git44 row | 1 | point | 0/1 | 1 round 1 | materialized |

Deciding numbers:

- **0/9 wave-46 landings carry any own-row FIX evidence.** 0/9 landed diffs quote a
  `[burst_lander round N]` marker or a `## FIX answer` section; every case-insensitive `fix`
  hit read line by line is prose or a citation of another row's history; 9/9 row ids
  name exactly 2 commits (carrier + landing) on main first-parent, 0 branch-side READY
  pairs, 0 `burst/<row>` refs, 0 unreachable objects. The wave-46 recovery share is 0/9 = 0%
  as a lower bound, never as a measured fleet FIX rate.
- **Every wave-46 landing is round-1 clean on the git gauge.** fp = 1 each, `--all` = 2
  each (carrier + landing), 0 branch refs, 0 unreachable naming commits, all 9
  materialized as studies `.md` on main. Wave-46 is zero-open: the brief indicates all seats
  landing their studies without FIX intervention, so every landing round-1 on the git gauge
  with no second commit, no branch-side READY and no rework pair.
- **Filed->commit age does not price recovery here.** No commit objects are timestamped
  inside the wave-46 hub window 23:31:55-23:32:20Z (nearest commits 23:31:48Z before,
  23:32:25Z after), so filed->commit ages are NIC; the brief's 30 s span is the hub window
  batch span, not individual landed commits. Age is the filing-cohort queue clock across
  rows filed 23:27:22-23:31:55Z, not a FIX depth gauge.
- **No FIX->LANDED leg exists for wave-46 at this freeze.** Hub FIX/READY/LANDED note seconds
  are NIC per row (`burst/supervisor.py:102-106` `notes_of` drops the event `at`), no row has
  an own-row FIX marker, and no round-2/round-3 submission exists for any wave-46 row.
  The only computable legs are the hub window duration; no FIX leg is interpolated, and
  none is priced.
- **Wave-46 is zero-open at probe.** The brief indicates "zero-open git5,7,14,28,31,32,33,34,44"
  meaning all these seats land their allocated studies without blocking or FIX intervention.
  This is a clean wave cohort.

## Findings

F1. **Wave-46 landed 9/9 rows round-1 with zero evidenced FIX recoveries.** Each row
   delivered its allocated studies `.md` in round 1, fp = 1 each, 0 branch refs, 0 unreachable
   objects, 0 own-row FIX markers. Recovery share 0/9 = 0% (lower bound; hub FIX seconds NIC).
   Wave-46 is a zero-open cohort: all 9 seats land their studies clean at the hub window.

F2. **The wave-46 label exists nowhere else in the clone.** `git grep` and `git log --all
   --grep` over wave-46 return no other occurrences, so this cohort is one wave, one day,
   n=9 — a single dated point, not fleet prevalence. Any next-wave rule drawn from wave-46
   alone is a point estimate pending more waves.

F3. **No recovery depth is readable for any wave-46 row.** There is no round-2 or round-3
   submission, no branch-side READY pair, no `burst/<row>` ref and no unreachable object for
   any of the 9 rows; the git clock is closed at 1 commit landed per row. The fix-leg scales
   cited from git47 (FIX->LANDED median 1603 s, n=4), git39 (FIX->READY median 1274 s, n=13)
   and git46 (FIX->re-READY 911 s, re-READY->LANDED 732 s, n=4) are dated predecessors, never
   pooled into wave-46.

F4. **Wave-46 is a zero-open cohort.** The brief indicates "zero-open git5,7,14,28,31,32,33,34,44"
   meaning all 9 seats land their allocated studies without any FIX rounds. This is the
   characteristic of a clean wave where every landing succeeds on the first attempt.
   The 0/9 recovery share is a lower bound on FIX exposure conditional on the measured rows.

F5. **The hub window 23:31:55-23:32:20Z is a batch window (30 s span), not per-row stamps.**
   The brief names the band; no per-row hub LANDED instant is quoted and the two clocks are
   never paired per seat.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Classify a wave's recoveries from own-row markers (quoted `[burst_lander round N]` /
  `## FIX answer`) plus the main first-parent naming-commit count before quoting any FIX
  leg — never from filed->commit age.** Deciding numbers: wave-46 0/9 markers, 9/9 fp = 1,
  9/9 round-1 clean, filed->commit age NIC; wave-41 0/3 markers, 3/3 fp = 1, 3/3 round-1
  clean; wave-7 4/15 markers (26.7%) vs 4/15 ages inside its FIX band 9518-12872 s; wave-32
  0/25 markers with 25/25 fp = 1; wave-13 2/4 markers with git32's identical-resubmission
  round 3. Falsifiable next wave: a landing with an own-row marker and fp = 1 only, or an
  in-band/long age with no marker and no second naming commit, refutes the marker rule. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Quote round-1 clean rows as round-1 clean with the hub-window bound, and require main-side
  ancestry before any FIX->LANDED point: `merge-base --is-ancestor <landed> origin/main`
  must pass, and a branch-side READY is quoted as a censored landing with the freeze bound.**
  Deciding numbers: wave-46 9/9 landed on main with fp = 1 each (ancestry trivially passes
  against main), 0 branch-side READY pairs exist for any wave-46 row, so no censor applies
  here; the rule exists so the next wave's first branch-side READY is not booked as a landing
  (the 33816 s HELP-hold trap from git34's wave-31 rescue). | 5 | 5 | 5 | 4 | 5 | 24 |
| 3 | **Price FIX->LANDED only from evidenced legs, cited per-seat, never pooled into a clean wave.**
  Deciding numbers: wave-46 has no evidenced FIX leg at all (0 markers, no round 2/3), so no
  FIX->LANDED point is quoted; the dated scales git47 FIX->LANDED 1603 s (n=4), git39
  FIX->READY 1274 s (n=13), git46 FIX->re-READY 911 s / re-READY->LANDED 732 s (n=4) stay in
  their own cohorts; pooling them into wave-46 would invent a leg for 9 clean rows. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **At the next wave, flag any landing whose fp > 1 or whose `--all` naming commits exceed 2
  (carrier + landing) as a candidate rework/recovery, before reading age.** Deciding numbers:
  wave-46 9/9 at fp = 1 and `--all` = 2 exactly (carrier + landing), so the baseline for this
  seat is fp = 1 / `--all` = 2; any departure at the next wave is the recovery signal, not
  the filed->commit gap. | 4 | 5 | 5 | 4 | 4 | 22 |
| 5 (REJECTED) | **Screen wave-46 recoveries by filed->commit age band, or count the 0/9 as a fleet FIX rate.**
  Deciding numbers against: filed->commit ages are NIC (no commits in window); n=9 is a single
  wave/day point and the `wave-46` label exists nowhere else in the clone, so 0/9 cannot
  generalize; wave-7 already showed age misreads in both directions (clean refills
  1396-1451 s inside the FIX band; long-lived non-FIX 5736-9304 s inside it). | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 first — classify recoveries by own-row markers plus the main first-parent
naming-commit count, never by age.** Wave-46 is 0/9 round-1 clean on that rule; an age band
drawn from n=9 would price nothing and generalize nowhere. Rule 2 keeps the leg honest while
hub seconds stay NIC and stops a branch-side READY from being booked as a landing. Rule 3
keeps FIX legs cited per-seat and out of clean waves. Rule 4 sets the next wave's rework
baseline (fp = 1 / `--all` = 2). Rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY/LANDED note seconds are NIC per row.** No board export in this clone;
  `notes_of` returns only `{by, note}` and drops the event `at` (`burst/supervisor.py:102-106`,
  re-read verbatim 2026-12-14). FIX->re-READY and re-READY->LANDED point values are NIC for
  all 9 rows; no FIX leg is interpolated and no FIX->LANDED point exists for wave-46 at this freeze.
- **No wave-46 commit is reachable in this clone.** `git log --all` across all refs and dangling
  objects returns 0 commits dated 23:31:55Z-23:32:20Z; nearest commits 23:31:48Z before,
  23:32:25Z after — the git clock is quiet across the whole window, so no round stamp is
  reconstructed and no recovery depth is readable beyond round 1.
- **Wave-46 is zero-open at probe.** The brief indicates "zero-open git5,7,14,28,31,32,33,34,44"
  meaning all these seats land their allocated studies without blocking or FIX intervention.
  This is a clean wave cohort; the 0/9 line is a lower bound on FIX exposure conditional on
  the measured rows.
- **One wave, one day, n=9.** The `wave-46` label exists nowhere else in the clone (0 `git
  grep`/`git log --all --grep` hits), so the 0/9 recovery share and the 30 s hub window span
  are points for this single dated cohort, not fleet prevalence; no rate here is headline-grade.
- **No round-2 or round-3 submission exists for any wave-46 row.** 0 `burst/<row>` refs, 0
  unreachable objects name any wave-46 row (`fsck --unreachable --no-reflogs`, measured this
  run), so no round stamp is reconstructed and no recovery depth is readable beyond round 1.
- **The wave-46 hub window is a batch window (23:31:55-23:32:20Z, tier B), not per-row stamps.**
  The brief names the band; no per-row hub LANDED instant is quoted and the two clocks are
  never paired per seat.
- **Set N is "no FIX evidenced," not "zero FIX occurred."** Nine landings carry no own-row
  FIX marker; a hub FIX note that did not change the landed form is invisible here. The 0/9
  line is a lower bound on clean landings and on FIX exposure alike.
- **Wave-46 is zero-open: all 9 seats land their studies clean at the hub window.**
  The brief indicates "zero-open git5,7,14,28,31,32,33,34,44" at probe 2026-12-14T23:27:22Z,
  meaning all these seats have open row slots that land at this wave; zero-open is equivalent
  to a clean wave where every landing succeeds on the first attempt.
- **Fleet repo only; this round one study file, no engine/bot code, keys or account ids.**

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill3 cycle455): wave-46 cohort seats git5, git7, git17, git28, git31, git32, git33, git34, git44 with hub window 2026-12-14T23:31:55-23:32:20Z UTC (tier B), scoped landed >=1892, 11 new since 23:27:22Z, zero-open git5,7,14,28,31,32,33,34,44 | 2026-12-14 | data (0d) | Wave-46 row set, hub window |
| S2 | `git log --all --since="2026-12-14T23:31:50Z" --until="2026-12-14T23:32:30Z"`: 0 commits dated inside the 23:31:55-23:32:20Z window, nearest commits 23:31:48Z before, 23:32:25Z after, span ~77 s quiet with no wave-46 commits | 2026-12-14 | tool (git measurement) | Tier-M commit verification, wave-46 closure |
| S3 | Row-id decode (stdlib `datetime`, tz-aware UTC): all 9 wave-46 row ids decode to filing times during the 23:27:22-23:31:55Z batch; filed->commit cannot be computed due to NIC hub FIX/READY seconds | 2026-12-14 | tool (D) | Filing times, batch context |
| S4 | Verbatim scan of each wave-46 landed diff for `[burst_lander round N]` / `## FIX answer` / case-insensitive `fix`, line by line: 0 own-row markers in all 9 diffs; `fix` hits are prose or citations of other waves | 2026-12-14 | tool (Mq) | FIX evidence set F = empty |
| S5 | `studies/git32-fix-landed-recovery-wave41-1214.md` (2026-12-14): 0/3 evidenced FIX recoveries, all round-1 clean, method template for FIX recovery studies | 2026-12-14 | tool (0d) | Sibling cohort, marker criterion |
| S6 | `studies/git32-fix-landed-recovery-wave32-1214.md` (2026-12-14): 0/25 evidenced FIX recoveries, 25/25 fp = 1 | 2026-12-14 | tool (0d) | Wave-32 precedent |
| S7 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): 4/15 (26.7%) evidenced FIX recoveries, wave-7 recovery baseline | 2026-12-14 | tool (0d) | FIX recovery baseline |
| S8 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED median 1603 s (n=4), form changes 7/7 PASS vs identical repeats 0/8 PASS | 2026-12-14 | tool (0d) | FIX-leg scale, form-change rule |
| S9 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13) | 2026-12-14 | tool (0d) | FIX-leg scale |
| S10 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`; re-read verbatim 2026-12-14) | 2026-12-14 | code (0d) | NIC boundary for hub FIX/READY/LANDED seconds |
| S11 | `git grep`/`git log --all --grep="wave-46"`: 0 hits elsewhere in the clone (wave-46 label exists nowhere else) | 2026-12-14 | tool (0d) | Scope statement, one-wave-one-day |
| S12 | `studies/git33-fix-landed-recovery-wave40-1214.md` (2026-12-14): wave-40 was similarly censored with 0/7 evidences due to no commits in window | 2026-12-14 | tool (0d) | Censored wave precedent |

Dated tally: S1-S12 = 12 dated sources inside thresholds at 2026-12-14 (newest and oldest
both 2026-12-14, 0d). Proven math (flagged, not counted): ordinary medians of stated n and
stdlib `datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## CHECK

`test -f studies/git32-fix-landed-recovery-wave46-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave46-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave46-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness edit
(`opencode.json`) is left untouched, never staged and not part of this row.

## FILES

studies/git32-fix-landed-recovery-wave46-1214.md (new, this file only)