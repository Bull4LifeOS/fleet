# git25 refill-lag-wave 1214: lag from a landing emptying a seat to the next open row on it, by refill source

Study date: 2026-12-14

Slug: `git25-refill-lag-wave-1214` · Seat: git25 · This row: `t_261214090839afe956`
(SL-GOAL fill1 cycle384) · Scope: for landings on 2026-12-14 that took a git seat to
zero-open, how long until the next row was filed for that seat, split by refill source
(engine round filings vs leader fill briefs) — ending in a ranked rule for when the
leader must file immediately vs wait for engine refills.

FILES: studies/git25-refill-lag-wave-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new study file measuring refill lag after landings empty a seat
  (seat -> zero-open to next filed row on that seat), split by refill source
  (engine `Feed:` round filings vs leader `fillN cycleNNN` batches), ending in a
  ranked rule: file immediately vs wait for the engine. Deliverable: this file
  only — question, method, results table (per source: n, median lag, range),
  ranked rule with deciding numbers, limits, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The lag decomposition (landing -> probe ->
  filing), the feed-spell census and the missed-seat tail are already measured
  in `tests/test_git38_zero_seat_refill_lag_1214.py` (git38, cycle372, 2026-12-14)
  and `tests/test_git48_landed_seat_refill_lag_1214.py` (git48, cycle382 case +
  07:52Z feed, 2026-12-14). Gap owned here: nobody has put both sources in one
  per-source table on one day and turned it into a file-vs-wait rule; this file
  re-tabulates those dated measurements (re-derived arithmetic, no new hub data
  claimed) and adds the cycle380/383/387 leader brackets from
  `tests/test_git45_lander_pass_ordering_1214.py` (2026-12-14),
  `tests/test_git33_landed_after_fix_share_1214.py` (2026-12-14) and
  `studies/git13-batch-evidence-signature-1214.md` / `studies/git27-help-landed-recovery-1214.md`
  (2026-12-14).
- **DATA:** Measured 2026-12-14 in this clone. Three stamp tiers, never pooled:
  tier M = git committer stamp; tier B = hub/brief LANDED window or probe stamp;
  tier D = filing stamp decoded from the row id (YYMMDDHHMMSS prefix). Per-seat
  hub seconds and any `created_by` field are not in this clone (no `.superleader/`
  board export; `burst/supervisor.py` `notes_of` drops the event `at`,
  `tests/test_git38_zero_seat_refill_lag_1214.py:127-129`), so refill source is
  identified by proxy (see Method) and hub-clock lags are window brackets.
- **PLAN:** (1) fix the landed-seat sets per batch; (2) identify each refill's
  source (`Feed:` commit same minute = engine; `fillN cycleNNN` brief label =
  leader); (3) tabulate per source n / median / range, keeping clocks separate;
  (4) decompose lag into landing->batch phase vs probe->filing execution;
  (5) rank file-immediately vs wait-for-engine on the deciding numbers;
  (6) state brief-vs-repo stamp discrepancies and limits; (7) brief CHECK +
  full suite via checker; commit only this file.
- **DONE-10/10:** file exists; dated-citation count >= 5; question, method,
  per-source results table, ranked rule, limits all present with row ids +
  timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO
check; sibling 1214 studies record that path does not exist in this clone
(`studies/git13-batch-evidence-signature-1214.md:19`, 2026-12-14), so the house
substitute is this embedded STUDY note plus the brief CHECK. No door pass is
claimed.

## Question

When a git row lands and its seat goes to zero-open on 2026-12-14, how many
minutes pass before the next row is filed for that seat — and does the answer
depend on who refills it (engine `Feed:` round filing vs leader `fillN` batch)?
From that split: when must the leader file immediately, and when is waiting for
the next engine refill the better move?

## Method

- **Landed-seat set (seat emptying):** a seat whose last claimed row landed in
  the batch window and which the following probe shows zero-open. Cohorts used
  (all 2026-12-14): cycle372 zero set = git2 + git10-git50 (n=42, probe
  2026-12-14T06:55:57Z, tier B; git38 R1); cycle382 case set = git12, git15,
  git32, git34, git35, git37, git43, git48 (n=8, probe 2026-12-14T08:43:03Z,
  tier B; git48 R1); the 08:18Z batch (n=8: git17, git26, git31, git39, git45,
  git47, git49, git50, hub 2026-12-14T08:18:37Z-08:18:54Z, tier B) refilled by
  the 08:24 leader batch; the 08:47Z batch (n=14, hub
  2026-12-14T08:47:05Z-08:47:55Z, tier B) refilled by fill15 cycle383; the
  09:34Z batch (n=4: git13, git19, git27, git36, hub 2026-12-14T09:34:04Z-09:34:17Z,
  tier B) refilled by fill4 cycle387 (`studies/git13-batch-evidence-signature-1214.md:5,33`,
  2026-12-14). This row's own context: a filing-time probe on 2026-12-14T09:08:11Z
  (tier B, this row's brief) showed git claimed40 / todo10 / blocked11 with
  zero-open(excl) git25 only — that probe stamp is brief-only in this clone.
- **Refill identification (source split):** no `created_by` export exists in the
  clone (tier NIC), so source is read from the brief/commit pattern, the only
  in-clone signal: **engine** = the next filing falls in a same-minute filing
  batch stamped by a `Feed:` commit (git48 Method, 2026-12-14); **leader** =
  the next filing carries a `fillN cycleNNN` brief label in its carrying study
  and lands 33-83 s after a leader probe stamp. Filing stamps are tier D
  (row-id decode) unless a `Feed:` committer stamp (tier M) covers the batch.
- **Lag:** next-filed (tier D) minus seat-emptied stamp. On the git clock the
  emptied stamp is the landing committer stamp (tier M), which precedents put
  181-226 s before the hub LANDED flip (2026-12-12/13); for the 2026-12-14 case
  batch the flip bracket is 465-698 s (`tests/test_git48_landed_seat_refill_lag_1214.py:295-299`)
  — so git-clock and hub-clock lags are tabulated separately and never pooled.
  Hub per-seat instants inside a batch window are NIC, therefore hub-clock lags
  are brackets [window-start -> filed, window-end -> filed].
- **Landing-visible only:** a refill counts only when a landing commit for a row
  filed in that batch exists in this clone. Filed-but-never-landed rows are
  hub-only (NIC), so coverage figures are floors and missed-seat lags are
  prev-landing -> next-landing-visible-filed upper bounds on true empty time
  (git48 R4 caveat, 2026-12-14). Non-positive spells (next row filed before the
  previous landing = concurrent claim, not a refill) are counted and excluded.
- **Statistics:** median / min / max per source; medians of n=2 are midpoints
  and say so. All conversions s -> min are arithmetic on the cited stamps.

## Results

### Per-source table (2026-12-14; clocks kept separate)

| Source | Cohort | n | Median lag | Range |
|---|---|---:|---|---|
| Engine, feed-soon spells (in scope, feed fires just after landing) | batches filed 2026-12-14T04:52:54Z-06:07:40Z, 07:03:37Z-07:03:39Z, 07:52:51Z (tier M->D) | 16 | **588 s = 9.8 min** | 342-1 048 s = 5.7-17.5 min |
| Engine, single 07:52Z case (git50) | landed 2026-12-14T07:44:23Z (M) -> filed 2026-12-14T07:52:51Z (D), feed stamped 07:52:44Z (M) | 1 | 508 s = 8.5 min | 508 s |
| Engine, missed-by-census seats (out of scope) | git2: 2026-12-14T06:42:56Z -> 08:22:41Z; git10: 2026-12-14T05:13:19Z -> 08:22:45Z (feed 08:22:44Z) | 2 | **8 675.5 s = 144.6 min** (midpoint) | 5 985-11 366 s = 99.8-189.4 min |
| Leader, recent batches cycle380 / cycle382-case / cycle383 / cycle387 (hub clock) | hub windows 08:18:37Z-08:47:55Z and 09:34:04Z-09:34:17Z -> filed 08:24:06Z-08:53:29Z and 09:36:43Z-09:36:46Z (B->D brackets) | 4 batches | 259 s = 4.3 min (midpoint of per-batch brackets, derived) | 146-384 s = 2.4-6.4 min |
| Leader, cycle372 fill batch (stale probe; git clock to probe) | 42 zero seats emptied 2026-12-14T04:41:48Z-06:42:56Z (M) -> probe 2026-12-14T06:55:57Z (B); fillB subset n=21 | 42 (fillB 21) | **7 121.5 s = 118.7 min** (fillB 7 867 s = 131.1 min) | 781-8 049 s = 13.0-134.2 min (fillB 6 183-8 022 s = 103.1-133.7 min) |
| Leader, probe -> filing execution leg (all cycles above) | probes 2026-12-14T06:55:57Z, 08:23:11Z, 08:34:28Z, 08:43:03Z, 08:52:39Z, 09:35:45Z -> own-row filed (D), n=1 exact per cycle except bracketed batches | 6 | **~46 s** (median of exact/bracket legs) | 33-83 s |

Sources, row by row:

- Engine feed-soon median 588 s (n=16, range 342-1 048 s) and the git50 508 s
  spell: `tests/test_git48_landed_seat_refill_lag_1214.py:334-345` (2026-12-14).
  The 13 intermediate spells inside the same window (median 598 s) are
  `tests/test_git38_zero_seat_refill_lag_1214.py:259-268` (2026-12-14).
- Engine missed seats git2 (5 985 s) and git10 (11 366 s), next filed by the
  2026-12-14T08:22:44Z feed; missed-six median 12 617.5 s = 210.3 min (the other
  four — git13, git16, git19, git27 — waited for the 08:35 leader fill6 cycle381
  batch, 9 437-13 965 s): `tests/test_git48_landed_seat_refill_lag_1214.py:359-375`
  (2026-12-14).
- Leader recent brackets: cycle380 hub 2026-12-14T08:18:37Z-08:18:54Z -> filed
  08:24:06Z-08:24:11Z = 312-334 s per seat (rows `t_26121408240616e430` git31,
  `t_2612140824091f8e9f` git45; probe 08:23:11Z, `tests/test_git45_lander_pass_ordering_1214.py:71,186,226-228`,
  2026-12-14); cycle382-case git48 hub bracket 149-240 s (filed
  2026-12-14T08:43:49Z as `t_261214084349bcf052`, probe 08:43:03Z;
  `tests/test_git48_landed_seat_refill_lag_1214.py:312-314`, 2026-12-14);
  cycle383 hub 2026-12-14T08:47:05Z-08:47:55Z -> filed 08:53:22Z-08:53:29Z =
  327-384 s (row `t_26121408532242ec2b` git33 filed 08:53:22Z, probe 08:52:39Z;
  `tests/test_git33_landed_after_fix_share_1214.py:47-50`, 2026-12-14);
  cycle387 hub 2026-12-14T09:34:04Z-09:34:17Z -> filed 09:36:43Z (`t_26121409364367b0ec`
  git13) / 09:36:46Z (git27) = 146-162 s, probe 09:35:45Z
  (`studies/git13-batch-evidence-signature-1214.md:5,33`, 2026-12-14).
- Leader cycle372 median-to-probe 7 121.5 s (n=42; fillB 7 867 s, n=21) and
  median-to-filing proxy 7 950 s for fillB: `tests/test_git38_zero_seat_refill_lag_1214.py:215-221,241-245`
  (2026-12-14). Own-row exact leg n=1: row `t_261214065720e96931` (git38) filed
  2026-12-14T06:57:20Z, 83 s after the 06:55:57Z probe (same lines).
- Engine feed cadence feeding the wait: `Feed:` committer stamps on 2026-12-14
  at 04:09:01Z, 04:52:59Z, 05:22:50Z, 06:07:41Z, 06:22:42Z, 06:37:44Z, 07:07:28Z,
  07:52:44Z, 08:22:44Z — gaps median 1 795.5 s = 29.9 min, range 901-2 716 s =
  15.0-45.3 min (n=8): `tests/test_git48_landed_seat_refill_lag_1214.py:323-329`
  (2026-12-14).

### Decomposition: the lag is phase, not execution

Probe -> filing is 33-83 s in every leader cycle on 2026-12-14 (exact legs:
83 s cycle372 n=1, 46 s cycle382-case n=1; brackets 55-60 s cycle380, 33-40 s
cycle381 fill6, 43-50 s cycle383, 58-61 s cycle387). Everything above that is
landing -> next-batch phase: which batch fires next, and whether its scope
includes the seat. Cycle372 proves the phase term dominates — 99 % of the fillB
median lag-to-filing is landing -> probe (7 867 of 7 950 s;
`tests/test_git38_zero_seat_refill_lag_1214.py:247-250`, 2026-12-14) — while the
06:56 batch executed in <=104 s spread and still reached only 32/42 zero seats
landing-visible (76.2 % floor; git48 R4, 2026-12-14). Same execution, different
phase: cycle382-case final-spell median on the git clock is 696.5 s (n=8) vs
cycle372's 7 121.5 s (n=42), a 10.2x gap bought purely by the probe firing ~11 min
after the landings instead of ~2 h (`tests/test_git48_landed_seat_refill_lag_1214.py:289-299`,
2026-12-14).

### Brief stamps vs this clone (discrepancies, stated not smoothed)

- This row's brief (2026-12-14, tier B) cites git25 fillA row
  `t_26121406564669ddc4` LANDED 2026-12-14T09:01:42Z with evidence `4fbd46974ed3`.
  In this clone that row's landing commit is HEAD `4fbd469` at git-clock
  2026-12-14T08:58:26Z (`tests/test_git33_landed_after_fix_share_1214.py:183-184`,
  2026-12-14) — 196 s before the brief's hub stamp, inside the 181-226 s
  git->hub flip precedent; the burst sha `91351dfebe8b` cited in the brief has
  no hit in this clone. The 09:01:42Z stamp is used here as brief-tier context
  only, never pooled with git-clock lags.
- The brief's "engine refilled 07:42Z, landed seats at 07:52:33-52Z" does not
  match the clone: the feed is stamped 2026-12-14T07:52:44Z with filings
  07:52:33Z-07:52:52Z, and the only 07:42:29Z stamp in-clone is a git46 branch
  commit, not a feed (`tests/test_git48_landed_seat_refill_lag_1214.py:323-326,338-339`,
  2026-12-14; `tests/test_git46_fix_note_patterns_wave_1214.py:82`, 2026-12-14).
- The brief labels the 08:24Z leader filing "fill9-cycle382"; the clone labels
  the 08:24:06Z-08:24:11Z rows fill9 **cycle380** and reserves cycle382 for the
  08:43:49Z git48 batch (`tests/test_git45_lander_pass_ordering_1214.py:69-71`,
  2026-12-14; `tests/test_git48_landed_seat_refill_lag_1214.py:75`, 2026-12-14).
  This study uses the clone labels; the 08:18Z batch and hub stamps agree.
- The 2026-12-14T09:08:11Z backlog probe (claimed40 / todo10 / blocked11,
  zero-open(excl) git25 only) is brief-tier only: 0 hits in this clone. Nearest
  in-clone probes are 2026-12-14T08:52:39Z (claimed20 / todo16 / blocked11;
  `tests/test_git40_help_escape_latency_1214.py:164`) and 2026-12-14T09:35:45Z
  (claimed44 / todo12 / blocked11; `studies/git27-help-landed-recovery-1214.md:265`).

## Ranked rule: file immediately vs wait for the engine

1. **File immediately at the landing event (leader batch scoped to currently
   zero seats) — the default.** Deciding numbers: recent leader batches refill
   in 146-384 s on the hub clock (2.4-6.4 min) with a 33-83 s probe->filing leg,
   i.e. at or below the engine's best feed-soon median (588 s = 9.8 min) — and
   without betting on feed phase or feed scope. Trigger the batch on the
   landing itself, not on the next scheduled probe: cycle372 shows a scheduled
   probe arriving ~2 h after the landings manufactures a 118.7 min median lag
   and 4 885.6 seat-minutes for 42 seats even though execution took 83 s.
2. **Wait for the engine only when a feed is due within about one leader filing
   leg (~1 min) AND the seat is known in that feed's scope.** Deciding numbers:
   feed gaps run 15.0-45.3 min (median 29.9 min), so "wait for the next feed"
   costs up to ~45 min even when it works, and the feed-soon median itself is
   9.8 min — slower than rule 1's observed 2.4-6.4 min. A wait longer than the
   ~1 min leader leg buys nothing but phase risk.
3. **Never wait on a feed whose scope you have not verified for the seat.**
   Deciding numbers: seats the 06:56 census scoped out waited a median
   210.3 min (missed six, n=6); the two whose next visible refill was the engine
   (git2 99.8 min, git10 189.4 min) waited 14.8x the feed-soon median
   (8 675.5 s midpoint vs 588 s). Scope, not poll speed, is the tail: the seat
   loop polls every `NAP_S=60` s (`burst/supervisor.py`, engine 12-10), which is
   0.5-10 % of these lags (git48 F5, 2026-12-14).

In one line: **the leader files at the landing; waiting for the engine is only
rational inside ~1 min of a known-scope feed, and a scheduled probe is never a
refill mechanism.**

## Limits

- One day, one wave: all lags are 2026-12-14 stamps. Feed cadence (median
  29.9 min) and scope behaviour may differ on other days; no cross-day claim.
- Hub per-seat LANDED seconds are NIC in this clone (no board export;
  `notes_of` drops `at`), so hub-clock lags are batch-window brackets and the
  per-source "recent leader" median (259 s) is a midpoint of brackets, not a
  per-seat median. Git-clock lags carry the 181-698 s commit->hub flip leg and
  are never pooled with hub lags.
- Source identification is by proxy (`Feed:` same-minute stamp vs `fillN
  cycleNNN` brief label) because `created_by` never reaches git in this clone;
  a filing with no in-clone label would be misclassified. Counted here: every
  batch above carries its label in a dated 2026-12-14 source.
- Landing-visible floor: filed-but-never-landed rows are NIC, so the 32/42
  cycle372 coverage and the missed-seat lags are bounds (floor / upper bound),
  and a "missed" seat may have held an unlanded filed row in between.
- Blocked HELP seats (the brief's 11: git2, git10, git13, git14, git16, git19,
  git21, git24, git27, git40, git42) empty by HELP notes, not landings; they are
  cited as context and excluded from the landing-lag cohorts (git21's HELP-empty
  spell is bracketed separately in git48, 2026-12-14).
- Unscanned: live hub rows after the in-clone HEAD freeze, any `.superleader/`
  board state, and other seats' filed-but-unlanded refills.

## Citations (dated)

1. 2026-12-14 — cycle372 zero-seat cohort, probe 06:55:57Z, fillB median 7 867 s,
   probe->filing 83 s (`tests/test_git38_zero_seat_refill_lag_1214.py:215-250`).
2. 2026-12-14 — cycle382-case + engine feed census: feed-soon median 588 s
   (n=16), git50 508 s spell, feed gaps median 1 795.5 s, missed-six median
   12 617.5 s (`tests/test_git48_landed_seat_refill_lag_1214.py:323-375`).
3. 2026-12-14 — cycle380 fill9 rows filed 08:24:06Z-08:24:11Z after the
   08:18:37Z-08:18:54Z hub batch (`tests/test_git45_lander_pass_ordering_1214.py:69-71,226-228`).
4. 2026-12-14 — cycle383 fill15: probe 08:52:39Z, row `t_26121408532242ec2b`
   filed 08:53:22Z for the 08:47:05Z-08:47:55Z batch
   (`tests/test_git33_landed_after_fix_share_1214.py:47-50`).
5. 2026-12-14 — cycle387 fill4: hub batch 09:34:04Z-09:34:17Z, rows filed
   09:36:43Z-09:36:46Z (`studies/git13-batch-evidence-signature-1214.md:5,33`;
   `studies/git27-help-landed-recovery-1214.md:265`).
6. 2026-12-14 — git25 fillA `t_26121406564669ddc4` landing commit `4fbd469` at
   08:58:26Z git clock vs brief hub stamp 09:01:42Z
   (`tests/test_git33_landed_after_fix_share_1214.py:183-184`; this row's brief).
7. 2026-12-14 — nearest in-clone backlog probes 08:52:39Z and 09:35:45Z against
   the brief-only 09:08:11Z probe (`tests/test_git40_help_escape_latency_1214.py:164`;
   `studies/git27-help-landed-recovery-1214.md:265`).
