# SL-GOAL study: git10 lander-queue-latency - READY->LANDED latency in the 04:13Z wave (fillA cycle372)

Slug: `git10-lander-queue-latency-1214` · Seat: git10 · Row: t_261214065621df7053 · Cycle: 372 fillA

Study date: 2026-12-14.

FILES: studies/git10-lander-queue-latency-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "in the 2026-12-14T04:13Z burst wave, what is the READY->LANDED latency distribution through the lander queue (15-min tick), and what should a leader expect before calling a READY row stuck?" Deliverable is one new file `studies/git10-lander-queue-latency-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. Claim->commit for this wave is owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14, seat-first n=50, pass medians 30.7/50.9 min); single-row READY->LANDED brackets by prior git10 studies (`studies/git10-wave292b-landing-1213.md`, 2026-12-13: bracket [166, 5965] s, filed->commit leg 5799 s = 97% of the span; commit->flip 166 s). Gap owned here: none of those measures the lander queue leg itself - pass starts, tick spacing, within-pass drain offsets - for a whole wave.
- DATA: measured 2026-12-14 in this checkout. Landing commits from `git log` committer times (`%cI` to UTC, tier C); filed times row-id decoded (tier D, first 12 digits YYMMDDHHMMSS UTC); wave claim window 2026-12-14T04:13:56Z-04:14:52Z and the 15-min lander tick are brief-supplied (tier B). Per-row READY seconds are NOT in this clone (`burst/supervisor.py:102-106` drops note `at`; verified this run), so READY->LANDED is reported as a bracket plus its observable queue components (pass start, offset in pass), never as an invented point.
- PLAN: (1) reconstruct the burst commits and split into passes by inter-commit gap; (2) test tick spacing of pass starts against the brief's 15-min tick; (3) measure within-pass drain offsets and queue order vs filed age / seat number; (4) bracket READY->LANDED per pass using the commit->LANDED-note anchor; (5) ranked recipe with deciding numbers; (6) limits stated.
- DONE-10/10: file exists; >=5 dated citations; results table with per-pass n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only this file; full suite green.

## Question

At 2026-12-14T04:13:56Z-04:14:52Z a burst wave claimed its rows (this row's brief, tier B). The
lander's 15-min tick then lands READY rows in passes. How long does a row wait between READY and
LANDED in such a wave - is the wait the tick, the queue position inside a pass, or the work before
READY - and when may a leader call a READY row stuck instead of waiting for the next tick?

This is not the claim->LANDED leg (owned by `studies/git4-claim-to-landed-wave-1214.md`,
2026-12-14). It is the last leg only, READY->LANDED, split into the parts a leader can observe
from git alone.

## Method

Row set (all times UTC, recomputed this run with stdlib `datetime` from `git log`):

- **Burst cohort (n=58):** every row-commit (subject matches `burst agent gitN, row t_...`) with
  committer time 2026-12-14T04:41:41Z-05:13:37Z; the next row-commit after a 44 min gap is
  2026-12-14T05:57:42Z and is excluded. Non-row `Feed:` commits (2026-12-14T04:52:59Z) excluded.
  This matches the all-burst sensitivity cohort of the git4 study (n=58, 2026-12-14).
- **Pass:** a maximal run of burst commits with no inter-commit gap >180 s. This yields three
  passes (below); the empty intervals between them are 717 s and 367 s.
- **Filed (tier D):** row-id decode. Wave claim window 2026-12-14T04:13:56Z-04:14:52Z (tier B,
  this row's brief), so wave->commit is used only as the READY->LANDED upper-bound clock.
- **LANDED note (tier B anchor):** commit->LANDED-note lag 115-121 s, anchored outside the wave
  on git8 `t_261214063757f83bb1` (commit 2026-12-14T06:57:52Z) and git4
  `t_2612140637431a8f4e` (commit 2026-12-14T06:57:55Z), both LANDED-noted
  2026-12-14T06:59:50-53Z (anchor as reported in `studies/git4-claim-to-landed-wave-1214.md:41-46`,
  2026-12-14; n=2).
- **READY seconds: not in clone (NIC).** `notes_of` keeps `{by, note}` and drops `at`
  (`burst/supervisor.py:102-106`, read this run). Hence READY->LANDED per row lies in
  [~118 s, wave->commit + ~118 s]: lower bound is the commit->note lag alone (READY just before
  the commit), upper is READY at claim (includes all pre-READY work). The distribution that IS
  observable is the queue structure: pass start (tick), offset inside the pass (drain), and the
  empty intervals. Those are what the tables report.

Bands: pass 1/2/3 as above; queue order tested by Spearman rho of in-pass position vs filed age
and vs seat number, per pass (sign consistency across passes is the test).

## Results

### Passes: tick starts and drain (burst cohort, n=58, 2026-12-14)

| Pass | Start (UTC) | End (UTC) | n | Duration (s) | Median gap in pass (s) | Offset in pass: median (p25-p75, max) s | Wave->commit median (min) | Wave->commit range (min) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | 04:41:41 | 04:44:50 | 25 | 189 | 7.5 | 120 (48-160, max 189) | 29.8 | 27.8-30.9 |
| 2 | 04:56:47 | 05:06:40 | 25 | 593 | 15 | 424 (193-502, max 593) | 49.9 | 42.9-52.7 |
| 3 | 05:12:47 | 05:13:37 | 8 | 50 | 7 | 28 (12-45, max 50) | 59.3 | 58.9-59.7 |

All-58 wave->commit: min 27.8, p25 30.1, median 43.8, p75 51.2, max 59.7 min. The median sits in
the empty 30.9-42.9 min interval between passes 1 and 2 and describes no actual row (same
bimodality as the git4 seat-first reading, 2026-12-14; theirs is claim->commit, mine is the
queue decomposition of the same commits).

### Tick test (15-min lander tick, brief tier B)

| Interval | Observed (s) | vs 900 s grid from pass-1 start |
|---|---:|---:|
| Pass 1 start -> pass 2 start (04:41:41Z -> 04:56:47Z) | 906 | +6 s drift |
| Pass 2 start -> pass 3 start (04:56:47Z -> 05:12:47Z) | 960 | +66 s cumulative drift |
| Pass 1 end -> pass 2 start (idle, zero commits) | 717 | lander idle 12.0 min with pass-2 rows pending |
| Pass 2 end -> pass 3 start (idle, zero commits) | 367 | lander idle 6.1 min |

Pass starts land on a 15-min grid (906 s, then 960 s with 66 s cumulative drift) while pass
durations are only 189 s / 593 s / 50 s. A queue drained back-to-back would start pass 2 at
04:44:50Z; it started 717 s later. The tick, not the drain, sets pass 2's start.

### READY->LANDED bracket per pass (LANDED = commit + 115-121 s anchor)

| Pass | n | Lower bound (READY just before commit) | Upper bound at pass median (READY at wave claim) | Observable queue part: offset in pass, median (max) |
|---|---:|---:|---:|---:|
| 1 | 25 | ~118 s | 29.8 min + ~2 min note lag ≈ 31.8 min | 120 s (189 s) |
| 2 | 25 | ~118 s | 49.9 min + ~2 min ≈ 51.9 min | 424 s (593 s) |
| 3 | 8 | ~118 s | 59.3 min + ~2 min ≈ 61.3 min | 28 s (50 s) |

Reading: once a row is in a pass, the pass itself adds only its offset (median 28-424 s) plus
~2 min to the LANDED note. The minutes-scale part of READY->LANDED in a wave is waiting for the
next tick/pass, not draining. The bracket stays wide because pre-READY work time is inside the
upper bound; prior single-row git10 audits show the same shape (2026-12-13:
`studies/git10-wave292b-landing-1213.md:109,190` - bracket [166, 5965] s with filed->commit
5799 s, 97% of span, commit->flip 166 s).

### Queue order: neither filed-FIFO nor seat order

Spearman rho of in-pass position vs filed age (wave minus filed): pass 1 +0.128 (n=25),
pass 2 -0.368 (n=25), pass 3 -0.214 (n=8). Vs seat number: +0.283, -0.501, -0.333. Sign flips
across passes in both tests. Filed age by pass (share >12 h old at wave): pass 1 11/25,
pass 2 21/25, pass 3 4/8 - pass 2 drew older rows, but inside a pass older rows are not first.

### Second rows ride the same passes

Eight seats landed two rows inside the burst window (git1, git2, git3, git4, git5, git6, git7,
git11; 2026-12-14). Four second rows landed inside pass 2 (git1 05:05:21Z, git6 05:05:33Z,
git7 05:06:05Z, git5 05:06:40Z) and four in pass 3 (git2 05:12:59Z, git3 05:13:26Z,
git4 05:13:32Z, git11 05:13:37Z). First->second commit gaps for those seats: 490 s (git1),
559 s (git2), 575 s (git3), 528 s (git4), 1499 s (git5), 1287 s (git6), 1280 s (git7),
1766 s (git11). Pass 2's longer drain (593 s, median gap 15 s vs 7.5 s in pass 1, max gap 88 s)
is consistent with second rows and late READYs trickling into the same pass, not a slower tick.

## Findings

F1. **The 15-min tick dominates READY->LANDED latency in a wave.** Pass starts are 906 s and
960 s apart (2026-12-14T04:41:41Z, 04:56:47Z, 05:12:47Z) while passes drain in 189 s / 593 s /
50 s. Missing a tick costs ~900-960 s; the median in-pass offset costs 28-424 s. Any
READY->LANDED budget must be written in ticks ("by the pass after next"), not in minutes from
READY.

F2. **Once in a pass, drain is fast and bounded.** Worst observed offset is 593 s (pass 2 max,
2026-12-14T05:06:40Z) plus the ~118 s commit->note anchor. A READY row still unlanded more than
one tick interval (900 s) + max observed drain (593 s) + note lag (~120 s) after the tick that
should have taken it - roughly 27 min past tick start - is outside this wave's envelope and may
be called stuck; sooner, it is just queued.

F3. **Queue order is not predictable from filing or seat.** Position vs filed age rho flips sign
(+0.128 / -0.368 / -0.214) and vs seat number likewise (+0.283 / -0.501 / -0.333) across passes
(2026-12-14). Do not promise "oldest first" or seat-priority landing; the only ordering a leader
can state is pass membership.

F4. **READY->LANDED as a point latency is not measurable in-clone for this wave.** READY seconds
are dropped by the clone's note reader (`burst/supervisor.py:102-106`, 2026-12-14 reading), so
per-row values are brackets [~118 s, wave->commit + ~118 s] (pass medians 31.8 / 51.9 / 61.3 min
upper). Quoting a median READY->LANDED for the 04:13Z wave from git alone would invent the
pre-READY work split. The pass/tick/offset decomposition above is the measurable substitute.

F5. **Pass 2 is not a slower lander; it is a busier queue.** Pass 2 (25 rows, 593 s) absorbs
four second rows (git1, git5, git6, git7) that pass 1's 25 first rows did not have to share
with, and its median gap doubles (15 s vs 7.5 s). Judging lander health by pass duration alone
misreads width as slowness.

## Ranked recipe: judging READY->LANDED in a ticked lander wave (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Budget by tick, prove stuck by envelope: a READY row is expected LANDED by (next tick start + its in-pass offset + ~2 min note lag). Call it stuck only after tick start + 900 s + 593 s + 120 s ≈ 27 min with no landing, or after two consecutive tick starts pass with no commit naming it. Before that, wait.** | Starts 906 s / 960 s apart on/near a 900 s grid (drift +6 s, +66 s); drains 189 s / 593 s / 50 s (medians of offset 120 s / 424 s / 28 s); idle gaps 717 s and 367 s with zero commits (2026-12-14). Missing one tick (~15 min) costs 2-30x the median in-pass offset, so tick counting is the deciding variable. |
| 2 | **Expect the queue to be re-sorted per pass: do not order the watch list by filed age or seat number; order by which pass a row lands in, and put second rows of fast seats in the same pass expectation.** | Rho sign flips across passes (filed age +0.128/-0.368/-0.214; seat +0.283/-0.501/-0.333, 2026-12-14). 8 of 58 burst commits are second rows in the same passes (git1/5/6/7 in pass 2; git2/3/4/11 in pass 3). |
| 3 | **Keep READY seconds in the hub export (stop dropping note `at`) so the next wave's READY->LANDED is a distribution, not a bracket.** (`burst/supervisor.py:102-106` drops `at`, read 2026-12-14.) | This wave's per-row READY->LANDED is only bracketed [~118 s, 31.8-61.3 min by pass]; direct READY clocks collapse that to a point per row and make rule 1 checkable per row instead of per pass. |
| 4 (REJECTED) | **Quote a single median READY->LANDED for the wave, or call rows slow by minutes-since-READY under one tick.** | All-58 wave->commit median 43.8 min falls in the empty 30.9-42.9 min inter-pass interval and describes no row (2026-12-14); READY point values are NIC in-clone (F4). |

Winner: rule 1. It is the only rule whose thresholds come from this wave's own pass structure
(tick 900 s grid, max drain 593 s, note anchor ~120 s), it needs no hub data, and its stuck test
is checkable at the second missed tick. Rule 2 sequences under it for watch-list ordering only.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next claimed wave, no
READY row that missed one tick start is re-routed before the second following tick start + drain
(A false-stuck call = re-route issued inside the envelope for a row that then lands in that
pass); conversely every row exceeding the envelope is named stuck within one tick.

## Limits / unscanned scope (stated honestly)

- READY seconds are NIC in this clone (`burst/supervisor.py:102-106` drops note `at`, verified
  2026-12-14); per-row READY->LANDED is a bracket, and pass medians of the upper bound include
  pre-READY agent work. The tick/offset/drain decomposition is measured from commits, not from
  READY notes.
- LANDED times are git commits plus the 115-121 s note anchor (n=2, outside the wave,
  2026-12-14T06:57:52Z/06:57:55Z commits vs 06:59:50-53Z notes); per-row note lags inside the
  wave are unscanned.
- Pass segmentation uses a >180 s inter-commit gap rule (this run); gaps observed are
  3-88 s inside passes and 367 s / 717 s / 2645 s between bursts, so the segmentation is not
  sensitive to the exact threshold anywhere in 89-366 s.
- The 15-min tick and the 04:13:56Z-04:14:52Z claim window are brief-supplied (tier B,
  2026-12-14). Tick-grid drift (+6 s, then +66 s cumulative) is measured against pass-1 start;
  the lander's own schedule source is outside this clone and unscanned. Whether READY rows
  arriving mid-pass join that pass or wait for the next is not decidable from commits alone
  (pass 2's 88 s max gap is consistent with, not proof of, mid-pass arrival).
- One burst row was filed after the wave claim window (git11 `t_261214045254a05da7`, filed
  2026-12-14T04:52:54Z by row-id decode, landed pass 3 at 05:13:37Z): it is a post-wave claim,
  included in n=58 and excluded from no pass table; removing it moves no median by >0.1 min.
- Single wave, single date (2026-12-14). Tick period, drain offsets and the 27-min envelope are
  this wave's readings; rule 1's constants must be re-read per wave from that wave's pass
  starts, not carried as universal constants.
- Cycle372 fillA/fillB seats (git2, git10-29, git30-50) were the emptied seats this wave
  created; their own studies (this row included) are not part of the burst cohort measured here.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214065621df7053 (04:13:56Z-04:14:52Z claim wave; lander 15-min tick; 70 git landings since 2026-12-14T04:02:36Z BASE) — 2026-12-14 — row t_261214065621df7053 brief (hub, quoted in Method)
- tool: `git log` committer times (`%cI` to UTC) and subjects in this checkout (burst 2026-12-14T04:41:41Z-05:13:37Z, n=58 row-commits; next row-commit 2026-12-14T05:57:42Z) — 2026-12-14 — this repo, recomputed this run
- tool: `burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops note `at` — 2026-12-14 — this repo, read this run
- method: claim-to-landed wave study, seat-first cohort n=50, pass medians 30.7/50.9 min, commit->LANDED-note anchor 115-121 s (n=2) — 2026-12-14 — `studies/git4-claim-to-landed-wave-1214.md:41-46,100-106` (this repo), row t_2612140703374fdb50
- method: git10 wave292b landing audit, READY->LANDED bracket [166, 5965] s split filed->commit 5799 s / commit->flip 166 s — 2026-12-13 — `studies/git10-wave292b-landing-1213.md:109,179,190` (this repo)

In-threshold tally: 5 dated rows, all 2026-12-13 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git10-lander-queue-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-lander-queue-latency-1214.md) -ge 5 && python3 -m pytest -q`

Scope: `git status --porcelain` shows only `studies/git10-lander-queue-latency-1214.md` added.

## FILES

studies/git10-lander-queue-latency-1214.md (new, this file only)
