# git32 fix-landed-recovery-wave41 1214: FIX->LANDED recovery on the wave-41 cohort (3 landings 2026-12-14T22:13:38-48Z UTC, seats git32/git34/git6) — 0/3 own-row FIX markers, every wave-41 landing is round-1 clean, no FIX->LANDED leg exists at this freeze

Study date: 2026-12-14

Slug: `git32-fix-landed-recovery-wave41-1214` · Seat: git32 · This row: `t_261214222145b02f86`
(SL-GOAL fill3 cycle455; filed 2026-12-14T22:22:22Z by row-id decode, tier D) · Scope: of the
burst_lander wave named wave-41 by this fill's brief — 3 commits in the git committer window
2026-12-14T22:13:38-22:13:48Z UTC (tier M), hub LANDED window ~22:16:00Z UTC (the brief's
"22:16:00-05Z" band, tier B), one per landed seat git32/git34/git6 — which landings came back
from a FIX, what the recovery path cost, how much of the FIX->LANDED leg is measurable in-clone
when the hub FIX/READY seconds are not, and which single rule a lead should apply at the next
wave so a FIX-recovery row is priced by the right clock and a clean wave is not misread as a
fleet-wide FIX rate.

Gap-only vs the wave-41 siblings (cite landed rows, do not duplicate): git6
(`studies/git6-claimed-to-land-cycle-time-wave26-1214.md`, landed `2f05501`
2026-12-14T22:13:48Z UTC) owns its seat's claim->land cycle time; git34
(`studies/git34-help-escape-resolution-rate-wave35-1214.md`, landed `83d5ce8`
2026-12-14T22:13:44Z UTC) owns its seat's HELP escape rate; this file owns the FIX recovery
classification of the same 3-seat block - which landings are FIX recoveries, at which round,
in which form - and cites those allocations instead of re-deriving their legs.

FILE(S): studies/git32-fix-landed-recovery-wave41-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file `studies/git32-fix-landed-recovery-wave41-1214.md` answering the
  fill3 cycle455 git32 allocation: FIX->LANDED recovery on the wave-41 cohort (the 3 rows:
  git32 `t_26121419413441d81d`, git34 `t_26121420231543a08b`, git6 `t_261214181136b61a3e`,
  landed 22:13:38-48Z UTC). Done-when: question; method (row sets + time fields + bands);
  results table (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned
  scope; >=5 dated citations; full suite green; only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact question is fixed by this
  seat's predecessor studies `studies/git32-fix-landed-recovery-wave13-1214.md` and
  `studies/git32-fix-landed-recovery-wave32-1214.md` (both 2026-12-14): fix the cohort by the
  squash commits, decode row ids for filed times, read FIX rounds only from each landing's own
  quoted evidence (tier Mq) or the brief's allocation (tier B), never impute a stamp, score a
  ranked recipe. This file adds wave-41 to the series: 0/3 own-row FIX markers measured this
  run, every landing round-1 on the git gauge, no FIX->LANDED leg computable, scope one wave
  one day n=3.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `7b947d1` (committer
  2026-12-14T17:53:19-05:00 UTC = 22:53:19Z UTC, tier M) with stdlib `datetime` and git reads
  (`%cI` normalised to UTC with `TZ=UTC`, `--first-parent`, `rev-list --parents`,
  `log --all --grep=<row>`, `for-each-ref --contains`, `fsck --unreachable --no-reflogs`,
  `merge-base --is-ancestor`, `show --numstat`); audit freeze 2026-12-14T22:17Z UTC. Wave-41
  segment = 3 commits, each single-parent, one per landed row: git32 `946ee44`
  2026-12-14T17:13:38-05:00 = 22:13:38Z UTC (row `t_26121419413441d81d`, filed 19:41:34Z UTC,
  study `.md` only), git34 `83d5ce8` 2026-12-14T17:13:44-05:00 = 22:13:44Z UTC (row
  `t_26121420231543a08b`, filed 20:23:15Z UTC, study `.md` only), git6 `2f05501`
  2026-12-14T17:13:48-05:00 = 22:13:48Z UTC (row `t_261214181136b61a3e`, filed 18:11:36Z UTC,
  study `.md` only). 0 own-row `[burst_lander round N]` / `## FIX answer` markers in any of
  the 3 landed diffs (grep over each landed file this run); `burst_lander round` appears only
  as prose references inside git32's wave-32 study text (a citation of wave-32, not a marker
  for wave-41's own row). Each row id names exactly 2 commits in `git log --all` (its study
  carrier + this landing) and 0 unreachable objects exist in the clone
  (`fsck --unreachable --no-reflogs`, measured this run). Hub LANDED window ~22:16:00Z UTC
  (brief band "22:16:00-05Z", tier B); per-row hub FIX/READY seconds are NIC
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read verbatim this run).
- **PLAN:** (1) fix wave-41 by the 3 commits and the tier-B hub window; (2) decode each row-id
  filing time and compute filed->commit; (3) classify each landing by delivery form and by
  own-row FIX evidence (verbatim scan of each landed diff for `[burst_lander round N]` /
  `## FIX answer`, every case-insensitive `fix` hit read line by line); (4) bound rounds by
  first-parent main naming commits, `--all` naming commits and `burst/<row>` refs; (5) state
  that no FIX->LANDED leg exists for wave-41 and that the legacy `t(FIX)` leg is not priced;
  (6) score a ranked recipe; (7) checker sub-agent runs the brief CHECK, freshness and the full
  suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers; limits/unscanned scope stated; >=5 dated citations; freshness exit 0; only
  this file in the committed diff; full suite green.

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check for this note;
re-measured 2026-12-14 this run, `tools/` holds only `study_freshness_check.py`, so per
in-tree precedent (`studies/git3-double-landing-wave31-rework-1214.md` and
`studies/git34-help-escape-resolution-rate-wave31-1214.md`, both 2026-12-14) the note ships
inside the deliverable; no door pass is claimed.

## Question

For the 3 rows of the wave-41 cohort on 2026-12-14 (git committer window
22:13:38-22:13:48Z UTC, tier M; hub LANDED window ~22:16:00Z UTC, tier B; seats git32/git34/
git6), which landings came back from a FIX, what did the recovery path look like (rounds
evidenced, delivery form, how much of the FIX->LANDED leg is measurable in-clone), and which
single rule should a lead apply at the next wave so a real recovery is priced by the right
clock and a clean wave is not misread as a fleet-wide FIX rate?

One-line answer: **0 of the 3 wave-41 landings carry any own-row FIX evidence in this clone
(0/3 quoted round markers; 3/3 row ids name exactly 2 commits; 0 unreachable objects; every
landing delivered a studies-only `.md` in round 1; no FIX->LANDED leg exists at this freeze),
and the brief's wave-41 label exists nowhere else in the clone so this is one wave, one day,
n=3 — a point, not a fleet rate. DECIDED: price a wave's FIX load only from evidenced own-row
markers plus first-parent naming-commit counts (never from filed->commit age, which here would
read 0/3 as anything but round-1 clean), quote round-1 clean rows as round-1 clean with the
hub-window bound, and require main-side ancestry (`merge-base --is-ancestor`) before any
FIX->LANDED point (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run,
Mq = quoted inside a landed diff, B = brief/hub-relayed, D = derived from the row id,
NIC = not in clone):

- **Set W41 — wave-41 cohort (tier M + D + B, n=3 rows / 3 seats, 2026-12-14).** The 3
  commits on main's first-parent line, 2026-12-14T22:13:38Z-22:13:48Z UTC (local -05:00 stamps
  17:13:38-48Z, converted with `TZ=UTC`), one per landed row:
  git32 `946ee44` 22:13:38Z (row `t_26121419413441d81d`), git34 `83d5ce8` 22:13:44Z (row
  `t_26121420231543a08b`), git6 `2f05501` 22:13:48Z (row `t_261214181136b61a3e`). Each commit
  single-parent (2 words in `rev-list --parents`, re-measured this run). Row ids decode to
  filing times (tier D): git32 filed 19:41:34Z UTC, git34 filed 20:23:15Z UTC, git6 filed
  18:11:36Z UTC. Time fields: `t(filed)` = row-id decode, `t(commit)` = commit committer time
  (`%cI` to UTC), `age` = commit - filed. `t(FIX)` and `t(re-READY)` are NIC (below). Hub
  LANDED window ~22:16:00Z UTC (brief band "22:16:00-05Z", tier B); per-row hub LANDED/FIX/
  READY note seconds are NIC. Bands: landing order (fp position 1/2/3), delivery form (studies
  `.md` only), FIX evidence (own-row marker vs none), round evidenced (1), filing cohort
  (18:11Z vs 19:41Z vs 20:23Z UTC), study-file gauge (materialized on main). Every rate states
  its denominator; n=3 is a count/point, never a headline rate.

- **Set F — evidenced FIX recoveries (tier Mq, n=0).** A landing counts as a FIX recovery only
  if its own delivered content carries its own row's round-N FIX marker (`## FIX answer` or a
  round-N-FIX test docstring quoting `[burst_lander round N]`), the house criterion fixed by
  the wave-6/wave-7/wave-20 git30 studies. In wave-41: 0 own-row markers in all 3 landed
  diffs. Every case-insensitive `fix` hit in the 3 landed diffs was read line by line (git32's
  wave-41 landing carries no `[burst_lander round]` marker at all; the two `burst_lander round`
  strings inside git32's landed file are prose references to git32's *wave-32* study, not a
  marker for its own wave-41 row); git34's and git6's landed diffs carry no `fix` marker at
  all. So Set F is empty: no wave-41 landing is evidenced as a FIX recovery.

- **Set N — round-1 clean landings (tier M + D, n=3).** All 3 landed their allocated studies
  `.md` in round 1: git32 `studies/git32-fix-landed-recovery-wave32-1214.md` (+385), git34
  `studies/git34-help-escape-resolution-rate-wave35-1214.md` (+217), git6
  `studies/git6-claimed-to-land-cycle-time-wave26-1214.md` (+79). fp = 1 each, `--all` = 2
  each (carrier + landing), 0 `burst/<row>` refs, 0 unreachable objects naming any wave-41 row.

- **Set C — context, never pooled (tier Mq/B, 2026-12-14).** Wave-7 cohort
  (`studies/git30-fix-landed-recovery-wave7-1214.md`): 4/15 (26.7%) evidenced FIX recoveries,
  all test carriers, all round 1->2 by form change; filed->squash 9518-12872 s (median 10616.5
  s) for the recoveries. Wave-32 cohort (this seat's wave-41 landing's sibling study,
  `studies/git32-fix-landed-recovery-wave32-1214.md`): 0/25 evidenced FIX recoveries, 25/25 one
  commit each. Wave-13 (`studies/git32-fix-landed-recovery-wave13-1214.md`): 2/4 recoveries,
  git32 round 1->3 identical-resubmission instance. Leg scales (cited, never pooled): git47
  FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), end-to-end 1643 s (n=4); git47
  FIX->LANDED median 1603 s (n=4); git39 FIX->READY median 1274 s (n=13); git46
  FIX->re-READY 911 s / re-READY->LANDED 732 s (n=4 each). All 2026-12-14.

- **Bands.** Delivery form (studies `.md` only); FIX evidence (own-row marker vs none); rounds
  evidenced (1); filing cohort (git6 18:11Z / git32 19:41Z / git34 20:23Z UTC); landing status
  (all on main, all materialized); study-file gauge (all materialized). n=3 -> count/point,
  never headline.

## Results table (n + medians/rates)

### Set W41 — the 3 wave-41 rows, in landing order (tier M/D)

| Pos | Seat · row | Filed (D, UTC) | Commit (M, UTC 2026-12-14) | Age filed->commit | Form | Own-row FIX evidence | Main fp commits naming row | `--all` commits naming row | Landing status at freeze |
|---|---|---|---|---|---|---|---:|---:|---|
| 1 | git6 · `t_261214181136b61a3e` | 18:11:36Z | `2f05501` 22:13:48Z | 14532 s (242.2 min) | study `.md` only (+79) | none | 1 | 2 | landed on main, materialized |
| 2 | git32 · `t_26121419413441d81d` | 19:41:34Z | `946ee44` 22:13:38Z | 10904 s (181.7 min) | study `.md` only (+385) | none (2 `burst_lander round` strings cite wave-32, not own row) | 1 | 2 | landed on main, materialized |
| 3 | git34 · `t_26121420231543a08b` | 20:23:15Z | `83d5ce8` 22:13:44Z | 5429 s (90.5 min) | study `.md` only (+217) | none | 1 | 2 | landed on main, materialized |

Note: pos 2 commits at 22:13:38Z before pos 1's 22:13:48Z despite later filing — the block is
not ordered by age; landing order on main is git32, git34, git6 by commit time.

### Summary bands (n + medians/rates; recomputed 2026-12-14 with stdlib datetime)

| Band | n | Median age filed->commit | Range | FIX recoveries | Rounds evidenced | Study-file gauge |
|---|---:|---:|---|---:|---|---|
| Wave-41 cohort (3 rows) | 3 | 10904 s (181.7 min) | 5429-14532 s | **0/3 = 0% (lower bound)** | 3/3 round 1 | 3/3 materialized on main |
| git6 row | 1 | 14532 s | point | 0/1 | 1 round 1 | materialized |
| git32 row | 1 | 10904 s | point | 0/1 | 1 round 1 | materialized |
| git34 row | 1 | 5429 s | point | 0/1 | 1 round 1 | materialized |

Deciding numbers:

- **0/3 wave-41 landings carry any own-row FIX evidence.** 0/3 landed diffs quote a
  `[burst_lander round N]` marker or a `## FIX answer` section; every case-insensitive `fix`
  hit read line by line is prose or a citation of another row's history (git32's two
  `burst_lander round` strings cite its *wave-32* study, not its own wave-41 row); 3/3 row ids
  name exactly 2 commits (carrier + landing) and 0 unreachable objects exist in the clone.
  The wave-41 recovery share is 0/3 = 0% as a lower bound, never as a measured fleet FIX rate.
- **Every wave-41 landing is round-1 clean on the git gauge.** fp = 1 each, `--all` = 2
  each (carrier + landing), 0 `burst/<row>` refs, 0 unreachable naming commits, all 3
  materialized as studies `.md` on main. The landed git gauge shows no second commit, no
  branch-side READY and no rework pair for any wave-41 row.
- **Filed->commit age does not price recovery here.** Ages span 5429 s (git34) to 14532 s
  (git6) with no recovery on either end: the oldest-filed row (git6, 18:11Z, age 14532 s) and
  the middle-filed row (git32, 19:41Z, age 10904 s) both landed round-1 clean, as did the
  latest-filed row (git34, 20:23Z, age 5429 s). Age is the filing-cohort queue clock across
  three filing instants ~90-150 min apart, not a FIX price; no in-band age screen can be
  drawn from n=3.
- **No FIX->LANDED leg exists for wave-41 at this freeze.** Hub FIX/READY/LANDED note seconds
  are NIC per row (`notes_of` drops the event `at`), no row has an own-row FIX marker, and
  no round-2/round-3 submission exists for any wave-41 row. The only computable legs are
  filed->commit (D->M) above; no FIX leg is interpolated, and none is priced.

## Findings

F1. **Wave-41 landed 3/3 rows round-1 with zero evidenced FIX recoveries.** Each row
  delivered its allocated studies `.md` in round 1 (git6 `2f05501` 22:13:48Z, git34 `83d5ce8`
  22:13:44Z, git32 `946ee44` 22:13:38Z), fp = 1 each, 0 branch refs, 0 unreachable objects,
  0 own-row FIX markers. Recovery share 0/3 = 0% (lower bound; hub FIX seconds NIC).

F2. **The wave-41 label exists nowhere else in the clone.** `git grep` and `git log --all
  --grep` over wave-41 return no other occurrences, so this cohort is one wave, one day,
  n=3 — a single dated point, not fleet prevalence. Any next-wave rule drawn from wave-41
  alone is a point estimate pending more waves.

F3. **No recovery depth is readable for any wave-41 row.** There is no round-2 or round-3
  submission, no branch-side READY pair, no `burst/<row>` ref and no unreachable object for
  any of the 3 rows; the git clock is closed at 1 commit landed per row. The fix-leg scales
  cited from git47 (FIX->LANDED median 1603 s, n=4), git39 (FIX->READY median 1274 s, n=13)
  and git46 (FIX->re-READY 911 s, re-READY->LANDED 732 s, n=4) are dated predecessors, never
  pooled into wave-41.

F4. **git32's own wave-41 landing is round-1 clean and its cited `burst_lander round` strings
  are not its own markers.** git32 landed `studies/git32-fix-landed-recovery-wave32-1214.md`
  (+385) at `946ee44` 22:13:38Z carrying its *wave-32* study (which itself measures 0/25
  evidenced FIX recoveries). The two `burst_lander round` substrings inside git32's wave-41
  landed text quote git32's wave-32 study as prose; they are not a round marker for git32's
  own wave-41 row, and git32's wave-41 row carries no own-row FIX marker.

F5. **Filed->commit age spans three filing cohorts and sorts nothing by recovery.** git6 filed
  18:11Z (age 14532 s, oldest), git32 filed 19:41Z (age 10904 s), git34 filed 20:23Z (age
  5429 s, youngest) — all three landed round-1 clean in a 10 s commit span (22:13:38-48Z).
  Age is the wait-to-sweep clock, not a FIX depth gauge; an age-based triage of wave-41 would
  flag nothing (0 recoveries) but for the wrong reason (no recovery exists to price).

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Classify a wave's recoveries from own-row markers (quoted `[burst_lander round N]` /
  `## FIX answer`) plus the main first-parent naming-commit count before quoting any FIX
  leg — never from filed->commit age.** Deciding numbers: wave-41 0/3 markers, 3/3 fp = 1,
  3/3 round-1 clean, ages 5429-14532 s with 0 recoveries at either end (age would price
  nothing); wave-7 4/15 markers (26.7%) vs 4/15 ages inside its FIX band 9518-12872 s; wave-32
  0/25 markers with 25/25 fp = 1; wave-13 2/4 markers with git32's identical-resubmission
  round 3. Falsifiable next wave: a landing with an own-row marker and fp = 1 only, or an
  in-band/long age with no marker and no second naming commit, refutes the marker rule. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Quote round-1 clean rows as round-1 clean with the hub-window bound, and require main-side
  ancestry before any FIX->LANDED point: `merge-base --is-ancestor <landed> origin/main`
  must pass, and a branch-side READY is quoted as a censored landing with the freeze bound.**
  Deciding numbers: wave-41 3/3 landed on main with fp = 1 each (ancestry trivially passes
  against main), 0 branch-side READY pairs exist for any wave-41 row, so no censor applies
  here; the rule exists so the next wave's first branch-side READY is not booked as a landing
  (the 33816 s HELP-hold trap from git34's wave-31 rescue). | 5 | 5 | 5 | 4 | 5 | 24 |
| 3 | **Price FIX->LANDED only from evidenced legs, cited per-seat, never pooled into a clean wave.**
  Deciding numbers: wave-41 has no evidenced FIX leg at all (0 markers, no round 2/3), so no
  FIX->LANDED point is quoted; the dated scales git47 FIX->LANDED 1603 s (n=4), git39
  FIX->READY 1274 s (n=13), git46 FIX->re-READY 911 s + re-READY->LANDED 732 s (n=4) stay in
  their own cohorts; pooling them into wave-41 would invent a leg for 3 clean rows. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **At the next wave, flag any landing whose fp > 1 or whose `--all` naming commits exceed 2
  (carrier + landing) as a candidate rework/recovery, before reading age.** Deciding numbers:
  wave-41 3/3 at fp = 1 and `--all` = 2 exactly (carrier + landing), so the baseline for this
  seat is fp = 1 / `--all` = 2; any departure at the next wave is the recovery signal, not
  the filed->commit gap. | 4 | 5 | 5 | 4 | 4 | 22 |
| 5 (REJECTED) | **Screen wave-41 recoveries by filed->commit age band, or count the 0/3 as a fleet FIX rate.**
  Deciding numbers against: ages 5429-14532 s sort nothing by recovery (0/3 at either end),
  n=3 is a single wave/day point and the `wave-41` label exists nowhere else in the clone, so
  0/3 cannot generalize; wave-7 already showed age misreads in both directions (clean refills
  1396-1451 s inside the FIX band; long-lived non-FIX 5736-9304 s inside it). | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 first — classify recoveries by own-row markers plus the main first-parent
naming-commit count, never by age.** Wave-41 is 0/3 round-1 clean on that rule; an age band
drawn from n=3 would price nothing and generalize nowhere. Rule 2 keeps the leg honest while
hub seconds stay NIC and stops a branch-side READY from being booked as a landing. Rule 3
keeps FIX legs cited per-seat and out of clean waves. Rule 4 sets the next wave's rework
baseline (fp = 1 / `--all` = 2). Rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY/LANDED note seconds are NIC per row.** No board export in this clone;
  `notes_of` returns only `{by, note}` and drops the event `at` (`burst/supervisor.py`,
  re-read verbatim 2026-12-14). FIX->re-READY and re-READY->LANDED point values are NIC for
  all 3 rows; the computable leg is filed->commit (D->M) only. No FIX leg is interpolated and
  no FIX->LANDED point exists for wave-41 at this freeze.
- **One wave, one day, n=3.** The `wave-41` label exists nowhere else in the clone (0 `git
  grep`/`git log --all --grep` hits), so the 0/3 recovery share, the 5429-14532 s age span and
  the 10 s commit span are points for this single dated cohort, not fleet prevalence; no rate
  here is headline-grade alone.
- **No round-2 or round-3 submission exists for any wave-41 row.** 0 `burst/<row>` refs, 0
  unreachable objects name any wave-41 row (`fsck --unreachable --no-reflogs`, measured this
  run), so no round stamp is reconstructed and no recovery depth is readable beyond round 1.
- **The wave-41 hub window is a batch window (~22:16:00Z UTC, tier B), not per-row stamps.**
  The brief names the band; the 3 commits span 22:13:38-48Z UTC; no per-row hub LANDED
  instant is quoted and the two clocks are never paired per seat.
- **Set N is "no FIX evidenced," not "zero FIX occurred."** Three landings carry no own-row
  FIX marker; a hub FIX note that did not change the landed form is invisible here. The 0/3
  line is a lower bound on FIX exposure conditional on the measured rows.
- **Sibling overlap, bounded.** git6 owns claim->land cycle time on this cohort; git34 owns
  its seat's HELP escape rate; this file owns the FIX recovery classification for wave-41 and
  cites those allocations.
- **Blocked rows are cited, not edited.** The brief lists blocked seats; this study does not
  re-judge them and does not count them as wave-41 landings.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill3 cycle455): wave-41 cohort seats git32/git34/git6, git committer window 2026-12-14T22:13:38-22:13:48Z UTC, hub LANDED band ~22:16:00Z UTC ("22:16:00-05Z"), one landing per seat | 2026-12-14 | data (0d) | Wave-41 row set, hub window |
| S2 | `git log`/`show --numstat`/`rev-list --parents`/`for-each-ref --contains`/`fsck --unreachable --no-reflogs`/`merge-base --is-ancestor` measured this run at HEAD `7b947d1` (committer 2026-12-14T22:53:19Z UTC): the 3 wave-41 commits `946ee44` 22:13:38Z / `83d5ce8` 22:13:44Z / `2f05501` 22:13:48Z UTC, one per row, single-parent each, fp = 1 / `--all` = 2 each, 0 `burst/<row>` refs, 0 unreachable naming commits, each landed diff one studies `.md` (+79/+385/+217) | 2026-12-14 | tool (git measurement) | Tier-M commit instants, fp/`--all` counts, forms |
| S3 | Row-id decode (stdlib `datetime`, tz-aware UTC): git6 `t_261214181136b61a3e` filed 18:11:36Z UTC, git32 `t_26121419413441d81d` filed 19:41:34Z UTC, git34 `t_26121420231543a08b` filed 20:23:15Z UTC; ages 14532 / 10904 / 5429 s | 2026-12-14 | tool (D) | Filing times, filed->commit ages |
| S4 | Verbatim scan of each wave-41 landed diff for `[burst_lander round N]` / `## FIX answer` / case-insensitive `fix`, line by line: 0 own-row markers in all 3 diffs; git32's two `burst_lander round` strings cite its wave-32 study as prose, not a marker for its own wave-41 row | 2026-12-14 | tool (Mq) | FIX evidence set F = empty |
| S5 | `studies/git32-fix-landed-recovery-wave32-1214.md` (this seat's wave-32 study, landed `946ee44` in this same wave-41 block): 0/25 evidenced FIX recoveries, 25/25 fp = 1, criterion definition (own-row marker required) | 2026-12-14 | tool (0d) | Sibling cohort, marker criterion |
| S6 | `studies/git32-fix-landed-recovery-wave13-1214.md` (this seat's predecessor): wave-13 2/4 recoveries, git32 round 1->3 identical-resubmission instance | 2026-12-14 | tool (0d) | Series placement, identical-resubmit precedent |
| S7 | `studies/git30-fix-landed-recovery-wave7-1214.md` (landed `fd10910` 2026-12-14T15:28:14Z): 4/15 (26.7%) evidenced FIX recoveries, all round 1->2 by form change; filed->squash 9518-12872 s (median 10616.5 s) for recoveries | 2026-12-14 | tool (0d) | FIX age band, recovery census baseline |
| S8 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED median 1603 s (n=4), form changes 7/7 PASS vs identical repeats 0/8 PASS | 2026-12-14 | tool (0d) | FIX-leg scale, form-change rule (cited, not pooled) |
| S9 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13) | 2026-12-14 | tool (0d) | FIX-leg scale (cited, not pooled) |
| S10 | `studies/git30-fix-landed-recovery-wave20-1214.md` (landed `89d8ddd` 2026-12-14T19:14:14Z): 0/5 evidenced recoveries, criterion definition, age-inversion precedent | 2026-12-14 | tool (0d) | Clean-wave precedent |
| S11 | `burst/supervisor.py:102-106` `notes_of` (returns `{by, note}`, drops the event `at`), re-read verbatim this run | 2026-12-14 | code (0d) | NIC boundary for hub FIX/READY/LANDED seconds |
| S12 | `git grep`/`git log --all --grep="wave-41"`: 0 hits elsewhere in the clone (wave-41 label exists nowhere else) | 2026-12-14 | tool (0d) | Scope statement, one-wave-one-day |

Dated tally: S1-S12 = 12 dated sources inside thresholds at 2026-12-14 (newest and oldest
both 2026-12-14, 0d). Proven math (flagged, not counted): ordinary medians of stated n and
stdlib `datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## CHECK

`test -f studies/git32-fix-landed-recovery-wave41-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave41-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave41-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness edit
(`opencode.json`) is left untouched, never staged and not part of this row.

## FILES

studies/git32-fix-landed-recovery-wave41-1214.md (new, this file only)
