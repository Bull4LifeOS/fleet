# SL-GOAL study: git14 mirror-lag-burst - BRIEF-MIRROR lag under burst load

Slug: `git14-mirror-lag-burst-1214` · Study date: 2026-12-14 · Seat: git14 ·
Row: t_2612140656285e8e75 (SL-GOAL fillA cycle372) ·
Burst window: BASE 2026-12-14T04:02:36Z; claim wave 2026-12-14T04:13:56Z-04:14:52Z.

FILES: studies/git14-mirror-lag-burst-1214.md (new, this study only)

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: one study (15-60 min) for seat git14, fillA cycle372, answering its one
  question: what is the BRIEF-MIRROR lag (filing -> first mirror note / `brief_rel`
  flip) under burst load - the 2026-12-14T04:13:56-04:14:52Z claim wave that
  consumed the backlog (70 git landings since the 2026-12-14T04:02:36Z BASE)?
  Deliverable: one new study file with question, method (row set + time fields,
  bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned scope, >= 5 dated citations. No code edits.
- BEST: reuse-after-audit. The filing->mirror distribution before this wave is
  already measured in `studies/git16-mirror-lag-quantiles-1214.md` (2026-12-14:
  n = 12 uncensored, median 626 s, p90 731 s, max 1780 s; 1 right-censored
  >= 14455 s) and its batched-writer signature in
  `studies/mirror-note-cadence-1210.md` (2026-12-11: fill8 filed
  2026-12-10T23:42:26Z, mirrors 2026-12-10T23:52:51-53Z, 2 s spread over 8 rows).
  The gap this file owns is the burst facet only: (a) the wave286 burst cohort
  filed 2026-12-13T10:47-10:48Z with per-row mirror stamps, and (b) the
  2026-12-14 burst window measured in git, where per-row mirror stamps are not
  in this clone (NIC) and filed->commit is used only as an explicit upper bound,
  never pooled as a mirror lag.
- DATA: three evidence tiers, labelled per row. B = brief-relayed hub stamp
  (first BRIEF-MIRROR note second, quoted in an in-tree study); D = row-id
  decode (first 12 digits of `t_...` = YYMMDDHHMMSS UTC filing second);
  M = git-measured committer instant (UTC) of the landed squash naming the row.
  All intervals recomputed this run (2026-12-14) with stdlib `datetime` from the
  quoted stamps and from `git log --all` over [2026-12-14T04:02:36Z,
  2026-12-14T06:55:57Z]. Rows without a quoted mirror stamp are marked NIC and
  excluded from mirror medians, never imputed.
- PLAN: (1) stand-down check (slug free in tree); (2) table the direct mirror
  lags: prior-wave pool from git16 plus the wave286 burst cohort (n = 3 decoded
  rows); (3) measure the 2026-12-14 burst in git (70 non-Feed landings, filing
  cohorts, landing batches) and derive filed->commit upper bounds on mirror lag
  per cohort; (4) compare burst vs non-burst medians/spreads; (5) rank the
  posting/waiting recipe with deciding numbers; (6) state limits and unscanned
  scope; (7) >= 5 dated sources; (8) freshness + full suite; (9) commit only
  this file.
- DONE-10/10: file exists; question/method/results (n + medians/rates)/ranked
  recipe/limits present; >= 5 dated citations; `git status` shows only this
  study file added (the harness-written `opencode.json` modification present at
  round start was reverted with `git checkout -- opencode.json` before the
  first edit and is not staged); freshness check exits 0; full suite green.

Stand-down: `studies/git14-mirror-lag-burst-1214.md` did not exist in this
worktree before this write (verified 2026-12-14); no predecessor owns the
burst facet (git16 quantiles stop at waves filed <= 2026-12-12).

## Question

Under burst load - many rows filed and claimed inside one minute, then landed
in trains - does the BRIEF-MIRROR lag (filing -> first mirror note, the stamp
that makes a brief readable) stay in its usual batched band, or does the burst
stretch it? And what follows for a leader: wait for the mirror, or post a
slice/pulse?

A mirror landing is a batched board pass, not per-row polling: on a mirror
404 the supervisor posts `BURST ... not readable ... row waits`
(`burst/supervisor.py:470-475`) and re-admits the row only when `brief_rel`
changes (`burst/supervisor.py:591,627`). No writer of the BRIEF-MIRROR note
exists in-tree (`burst/supervisor.py:96-99` fetches the brief; the stamp is
board-side), so the lag is measured from quoted stamps, not explained.

## Method

- **Direct set (B/D): filing -> first BRIEF-MIRROR stamp.** Prior pool (git16,
  filed 2026-12-10 to 2026-12-12): fill8 n = 8 at 625-627 s; git1 wave237 /
  git13 wave238 373 s each; git1 cycle276 743 s; git21 wave266b 299 s; git7
  mirror-recovery 1780 s; git8 wave227 right-censored >= 14455 s
  (`studies/git16-mirror-lag-quantiles-1214.md`, 2026-12-14).
- **Burst set (B/D): wave286 cohort**, filed 2026-12-13T10:47:51-10:48:09Z
  (tier D, 18 s span, 20 rows filed per `studies/git8-wave286-landing-1213.md`,
  2026-12-13), mirror stamps 2026-12-13T11:01:37-11:01:41Z (tier B band; exact
  per-row second quoted only for git8). Three rows carry a decoded filing:
  git8 `t_26121310475101abf6`, git19 `t_261213104800c3cac8`,
  git32 `t_2612131048095189c3` (`studies/git3-route-window-age-1214.md`,
  2026-12-14, Table A).
- **Burst window set (M/D): the 2026-12-14 wave.** `git log --all` commits in
  [2026-12-14T04:02:36Z BASE, 2026-12-14T06:55:57Z probe]: 76 commits = 70
  non-Feed + 6 Feed. Per-row mirror stamps for the rows claimed in the
  2026-12-14T04:13:56-04:14:52Z wave are NIC in this clone (no board export is
  committed), so for this window filed->commit (M minus D) is reported only as
  an **upper bound** on filing->mirror lag: mirror <= commit always, because a
  row cannot land before its brief was readable. Bands: B1 fast batch
  <= 743 s (git16 p90 neighbourhood), B2 burst batch 800-850 s (wave286),
  B3 slow tail >= 1780 s, censored >= 14455 s (git16 bands, kept for comparability).

## Results table A - direct filing->mirror lags (tier B/D)

| Cohort | Filed (D) | Mirror (B) | n | Lag per row (s) | Median (s) | Mirror spread |
|---|---|---|---:|---|---:|---:|
| fill8 (2026-12-10) | 2026-12-10T23:42:26Z | 2026-12-10T23:52:51-53Z | 8 | 625-627 | ~626 | 2 s |
| git1 wave237 / git13 wave238 | - | - | 2 | 373, 373 | 373 | - |
| git1 cycle276 | - | - | 1 | 743 | 743 | - |
| git21 wave266b | 2026-12-13T05:26:30Z* | 2026-12-13T05:31:29Z | 1 | 299 | 299 | - |
| **wave286 (2026-12-13 burst)** | **2026-12-13T10:47:51-10:48:09Z** | **2026-12-13T11:01:37-11:01:41Z** | **3 decoded of 20 filed** | **829 (git8), 820 (git19), 808 (git32)** | **820** | **4 s** |
| git7 mirror-recovery (2026-12-12) | 2026-12-12T02:24:15Z | 2026-12-12T02:53:55Z | 1 | 1780 | 1780 | - |

\* git21 wave266b: filed 05:26:30Z -> mirror 05:31:29Z = 299 s on 2026-12-13
(`studies/git27-wave266b-landing-1212.md:46`); the wave286 mirror band is
2026-12-13T11:01:37-11:01:41Z per `studies/git8-wave286-landing-1213.md:71,97`
and `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). git19/git32 mirror
seconds are the cohort band bounds, so 820 s / 808 s are band-edge values, not
per-row seconds. git8's leg split is exact: BURST-404 at 2026-12-13T10:48:36Z
-> BRIEF-MIRROR 2026-12-13T11:01:40Z = **784 s** after the 404, **829 s** after
filing (2026-12-13T10:47:51Z).

Prior pool (git16, 2026-12-14): uncensored n = 12, min 299 s, p25/median 626 s,
p75 627 s, p90 731 s, p95 1210 s, max 1780 s, mean 684 s; with the censored
point n = 13, median still 626 s, max >= 14455 s. Adding the wave286 burst
cohort (n = 3 at 808/820/829 s) gives n = 15 uncensored: the median stays in
the 626 s fill8 cluster (8th of 15 ordered points), while p90 moves up to the
wave286 band (~820 s). The burst cohort median 820 s is **1.31x** the prior
median 626 s (820/626) and 1.10x the prior p75 627 s - a modest stretch, in
band B2, far below the B3 slow tail (1780 s) and the censored tail (>= 14455 s).

## Results table B - the 2026-12-14 burst window in git (tier M/D, upper bounds only)

| Cohort (filed, D) | n landed in window | Filed span | Commit span (M) | Filed->commit lags (s) | Median bound on mirror lag |
|---|---:|---:|---:|---|---:|
| 2026-12-14T00:53:33-38Z | 4 | 5 s | 153 s | 13695, 13698, 13806, 13844 | <= 13752 s (useless bound) |
| 2026-12-14T04:09:10-12Z (round 47) | 5 | 2 s | 1383 s | 1950, 2095, 2133, 3281, 3333 | <= 2133 s |
| all 2026-12-14-filed rows landed in window | 33 | - | 7275 s | min 1236, p25 2120, median 3390, p75 8752, max 16280 | <= 3390 s median; tightest single bound 1236 s |

Window shape (M): 70 non-Feed commits after BASE 2026-12-14T04:02:36Z; the
claim wave 2026-12-14T04:13:56-04:14:52Z (56 s span) produced **zero** commits,
and the first landing batch starts 1609 s after the claim wave ends
(2026-12-14T04:41:41Z, commit `83b8948`, row `t_26121404091198dc3c` filed
2026-12-14T04:09:11Z). Landing batches (gap > 300 s breaks a batch):
25 commits in 189 s (04:41:41-04:44:50Z), 25 in 593 s (04:56:47-05:06:40Z),
8 in 50 s (05:12:47-05:13:37Z), then 6/3/2/1-row batches. The 04:09 cohort
filed in 2 s and landed across 1383 s (691x dilation) - the spread is created
downstream (work + lander queue), not at filing or mirroring, whose spreads
measured in table A are 2-4 s.

Deciding comparisons:

- Burst stretch on the direct measure: wave286 median 820 s vs prior median
  626 s = **+194 s (+31%)**; mirror spread 4 s (wave286, 20 filed) vs 2 s
  (fill8, 8 filed). Filing 20 rows inside ~1 min did not break the batched
  writer; it landed ~13-14 min after filing for every decoded row.
- The 2026-12-14 window cannot tighten this: the best available bound for its
  own 04:09 cohort is median <= 2133 s filed->commit, which is **2.6x** the
  wave286 median (2133/820) - reading filed->commit as mirror lag under burst
  would overstate the mirror leg by at least that factor, because the lander
  queue (1609 s from claim-wave end to first commit alone) sits between mirror
  and commit.
- Rate, not stretch, is what burst changes: 70 non-Feed landings landed across
  a 7275 s commit clock (2026-12-14T04:41:41Z first, 06:42:56Z last Dec-14-filed
  row), in trains of 25/25/8/6/3/2/1, vs fill8's 8 mirrors in one 2 s pass.
  The mirror writer's output shape is unchanged (one pass, seconds of spread);
  the burst multiplies rows per pass and trains downstream of it.

## Ranked recipe: mirror-wait vs slice/pulse under burst (winner first)

Deciding numbers: prior median 626 s (n = 12), wave286 burst median 820 s
(n = 3, spread 4 s, filing span 18 s for 20 rows), slow tail >= 1780 s,
censored >= 14455 s, burst-window filed->commit median bound 2133 s (04:09,
n = 5) / 3390 s (all Dec-14-filed, n = 33), claim-wave-end -> first commit
1609 s.

1. **Plan on a batched mirror at ~626-829 s (plan figure ~820 s under burst);
   post slice together with the mirror flip.** Deciding numbers: burst median
   820 s is only 1.31x the quiet median 626 s, mirror spread stays 4 s even
   when 20 rows file inside a minute, and the supervisor re-admits a capped row
   only on a `brief_rel` change (`burst/supervisor.py:591,627`) - so the slice
   must ride the mirror pass to be usable at all.
2. **If no mirror stamp by 1780 s after filing, escalate: slice + pulse, then
   re-check the mirror pass.** Deciding number: 1780 s is the prior uncensored
   maximum (git7, 2026-12-12); beyond it the row is in the observed tail
   (>= 1780 s, and one censored case >= 14455 s), where waiting has already
   cost more than twice the burst median.
3. **Never infer mirror lag from filed->commit under burst.** Deciding numbers:
   the 04:09 cohort bound (median <= 2133 s) overstates the wave286-type lag
   (820 s) by >= 2.6x, and the 00:53 cohort bound (<= 13752 s) by >= 16x,
   because the 1609 s claim-wave->first-commit gap and the lander trains
   (25 commits in 189 s) sit downstream of the mirror. Quote the stamp or mark
   NIC.
4. **Do not post a slice note alone and wait.** Deciding numbers: a slice alone
   changes neither the tries key nor `brief_rel`, so a capped seat re-reads
   nothing (measured silence 4912 s / 4913 s in the only timed cases,
   `studies/slice-note-efficacy-1210.md` via git16, 2026-12-14); the mirror,
   not the slice, is the re-admission event.

## Limits / unscanned scope

- Per-row BRIEF-MIRROR stamps for the 2026-12-14T04:13:56-04:14:52Z claim wave
  are **NIC in this clone**: no board export is committed and no in-tree writer
  exists (`burst/supervisor.py:96-99,470-475`). Table B therefore bounds, never
  measures, mirror lag for that wave; the direct burst evidence is the wave286
  cohort of 2026-12-13 (n = 3 decoded of 20 filed).
- git19/git32 wave286 mirror seconds are cohort-band bounds
  (2026-12-13T11:01:37-11:01:41Z), so their 820 s / 808 s lags carry up to
  +-4 s of band error; the median 820 s is a band value, not a per-row median
  of exact seconds. Only git8 (829 s filed->mirror, 784 s BURST-404->mirror)
  is second-exact.
- Small samples throughout: prior pool n = 12 (8 of them one fill8 pass),
  burst cohort n = 3. The 1.31x burst stretch is descriptive, not fitted; one
  more burst cohort could move it either way.
- Filing instants are row-id decodes (tier D), a convention, not board stamps;
  mirror instants are brief-relayed (tier B). A wrong decode convention shifts
  every lag by the same offset per cohort.
- Unscanned: any mirror lag whose stamp was never quoted in-tree (including
  every wave290/291 mirror second and all 2026-12-14 fillA rows), BURST-404 ->
  mirror legs other than git8's 784 s, and any feeder placement change after
  2026-12-14T06:55:57Z. No engine/bot code, keys, or account ids are touched.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillA cycle372, row t_2612140656285e8e75): BASE 2026-12-14T04:02:36Z, 70 git landings verified, claim wave 2026-12-14T04:13:56-04:14:52Z, zero-open probe 2026-12-14T06:55:57Z | 2026-12-14 | brief-relayed hub evidence | Window, claim span, probe clock |
| S2 | `studies/git16-mirror-lag-quantiles-1214.md` (commit 2322964, 2026-12-14T04:43:41Z): uncensored n = 12, median 626 s, p90 731 s, max 1780 s, censored >= 14455 s | 2026-12-14 | in-tree study (B/D) | Prior pool, bands B1/B3 |
| S3 | `studies/mirror-note-cadence-1210.md` (study date 2026-12-11): fill8 filed 2026-12-10T23:42:26Z, mirrors 2026-12-10T23:52:51-53Z, 625-627 s, 2 s spread | 2026-12-11 | in-tree study (B) | Batched-pass signature |
| S4 | `studies/git8-wave286-landing-1213.md` (2026-12-13): git8 row BURST-404 2026-12-13T10:48:36Z -> BRIEF-MIRROR 2026-12-13T11:01:40Z (784 s), filed 2026-12-13T10:47:51Z (829 s) | 2026-12-13 | in-tree study (B/D) | Burst cohort anchor row |
| S5 | `studies/git3-route-window-age-1214.md` (2026-12-14, Table A): wave286 mirror band 2026-12-13T11:01:37-11:01:41Z, decoded filings git8/git19/git32 | 2026-12-14 | in-tree study (B/D) | Burst cohort lags 808/820/829 s |
| S6 | `git log --all` measured 2026-12-14: 70 non-Feed commits in [2026-12-14T04:02:36Z, 06:55:57Z]; first batch 2026-12-14T04:41:41Z (`83b8948`); 04:09 cohort lags 1950/2095/2133/3281/3333 s | 2026-12-14 | git-measured (M/D) | Table B bounds, batch shape |
| S7 | `burst/supervisor.py:96-99,470-475,591,627` (read 2026-12-14): brief fetch drops stamps, BURST not-readable note, re-entry keyed on `brief_rel` | 2026-12-14 | tool (this repo) | Mechanism, NIC honesty |
| S8 | `studies/git32-pulse-claim-lag-1214.md` (2026-12-14): BRIEF-MIRROR 2026-12-13T11:01:41Z for row t_2612131048095189c3 | 2026-12-14 | in-tree study (B) | git32 mirror band edge |

Dated tally: S1-S8 = 8 dated sources, all within 60 days of 2026-12-14
(oldest 2026-12-11). Interval arithmetic is stdlib `datetime` (proven math,
any age, named here and excluded from the tally).

## FILES

studies/git14-mirror-lag-burst-1214.md (new - this file only)

## CHECK

- `test -f studies/git14-mirror-lag-burst-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-mirror-lag-burst-1214.md) -ge 5`
- `python3 tools/study_freshness_check.py studies/git14-mirror-lag-burst-1214.md`
- `git status --porcelain` shows only `studies/git14-mirror-lag-burst-1214.md` added
- `python3 -m pytest -q`

## CHECK output (measured this run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-mirror-lag-burst-1214.md
63
# >= 5 dated citations verified (Done-when 2)

$ python3 tools/study_freshness_check.py studies/git14-mirror-lag-burst-1214.md
studies/git14-mirror-lag-burst-1214.md: dated=29 oldest=2026-12-10 reference=2026-12-14
# exit 0 (no STALE line)

$ git status --porcelain
?? studies/git14-mirror-lag-burst-1214.md
# only this study file added (Done-when 3); opencode.json reverted before first edit, not staged

$ python3 -m pytest -q
5114 passed, 4 skipped, 315 xfailed in 117.77s
```
