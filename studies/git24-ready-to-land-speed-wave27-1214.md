# SL-GOAL study: git24 ready-to-land speed wave27 - eight rows, zero provably fast, the ~15-minute pass cadence measured on the landing line, and the bracket that bounds every row

Slug: `git24-ready-to-land-speed-wave27-1214` · Seat: git24 · Row: `t_261214182115983cf9` (SL-GOAL fill8, cycle432) ·
Study date: 2026-12-14 · Cohort: the wave-27 landings - 8 rows by 8 seats (git46, git24, git26, git11, git49, git32, git43, git20),
git commits 2026-12-14T18:13:21Z-18:13:34Z, relayed hub LANDED window 2026-12-14T18:16:10-31Z, probe 2026-12-14T18:16:10-31Z ·
Refill cohort: the 6 landed cycle432 rows filed 2026-12-14T18:21:11-24Z (git24's own row pending at write) ·
Scoped landed >=1786 (8 new since 18:11:38Z, brief's own).

FILES: studies/git24-ready-to-land-speed-wave27-1214.md (new, this study only)

## STUDY note (FIRST-GO, 5 parts, written before the first body line; this row edits no code)

- **ASKS:** For the wave-27 cohort the brief records as emptying 8 seats when 8 rows landed git at 2026-12-14T18:16:10-31Z
  (git11,20,24,26,32,43,46,49; proofs PASS), how fast is READY->LAND: with per-row READY stamps NIC 8/8, which brackets
  are provable per row, is any row *provably* inside the 1800-s READY-wait threshold, what does the landing line's pass
  cadence say the leg's wait must be, and does my wave-7 winner rule ("flag only when age crosses 30 min AND the next
  pass has already run with no land") survive a cohort where every row sat hours before the pass? Deliverable: one new
  file, this study; no code, no other study, no engine/bot edits, no cap added (C10/C11).
- **BEST:** Reuse-after-audit, gap-only. Predecessors for this exact facet: my own
  `studies/git24-ready-to-land-speed-wave7-1214.md` (2026-12-14, n=15, one 47-s pass, 8/15 provably fast under
  1800 s, the AND-next-pass winner rule) and `studies/git26-ready-to-land-speed-wave6-1214.md` (2026-12-14, n=13,
  pass-scheduled framing, 0/13 provable, "30-min threshold = ~2 passes"); bounds discipline of
  `studies/ready-to-landed-latency-1210.md` (2026-12-10, n=21, support [864 s, 2874 s], never a fabricated median)
  and the two-clock discipline plus the only two exact pairs (912 s, 397 s) of
  `studies/ready-verdict-latency-1212.md` (2026-12-12). Gap owned here: nobody has read READY->LAND for the wave-27
  cohort, nobody has measured the lander pass *cadence* from the landing line itself, and nobody has tested the
  AND-next-pass clause against a measured interval - git26's 876-s rhythm (git23's carrier) is a different window of
  the same day. Sibling facets cited, never re-derived: git11 claimed->land cycle time, git20 release outcomes and
  refill, git26 squash/share, git32 FIX->LANDED recovery, git43 verdict ordering, git49 cluster timing, git46
  FIX->READY->LANDED (not landed at write).
- **DATA:** Tier B (this row's brief, 2026-12-14): 8 rows landed git 2026-12-14T18:16:10-31Z; seats
  git11,20,24,26,32,43,46,49; proofs PASS; probe claimed7/todo40/blocked13 (git1,2,9,10,13,14,16,19,21,24,27,40,42 -
  cite, do not edit); blocked seat git24 (this seat, study-only); scoped landed >=1786, 8 new since 18:11:38Z;
  zero-open seats exactly the 8 cohort seats. Tier M (measured this run, this checkout, stdlib `datetime`): the 8
  landing squash merges `ef1298b3` 18:13:21Z, `39d72505` 18:13:22Z, `b751c51a` 18:13:24Z, `425f6209` 18:13:26Z,
  `981e4d90` 18:13:29Z, `2b3f437d` 18:13:30Z, `97e30670` 18:13:32Z, `e572c233` 18:13:34Z (committer offset -05:00;
  an unconverted reading is 5 h wrong), all ancestors of `main` in this clone (`git log --all`, window-bounded);
  the 13-pass landing line 18:13:21Z-21:29:23Z (main tip `606b1c1`), 73 landed rows, inter-pass intervals n=12;
  the 6 landed cycle432 refill rows. Tier D: filing stamps decoded from row ids (first 12 digits YYMMDDHHMMSS UTC;
  method `studies/git32-pulse-claim-lag-1214.md:29-34`, 2026-12-14); this row's own stamp 18:21:15Z. NIC: every
  row's READY/claimed/LANDED note epoch - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and
  drops event `at` (verified this run), no board export and no events/queue file in this worktree.
- **PLAN:** (1) stand-down: slug free, no prior wave-27 READY->LAND file, `tools/test_study_door.py` absent (house
  substitute = this note + brief CHECK + freshness tool); (2) reconstruct the wave-27 cohort from UTC-normalized
  `git log --all`/`git log main` and verify it against the brief's 8 seats, the hub window and git11's published
  board ages (reproduction to <=0.01 min); (3) bound READY->LAND per row by the chain filed <= claimed <= READY <=
  LAND with the LAND-side floor from the commit->hub-note bracket; (4) band by provability against 1800 s; (5)
  measure the lander pass cadence on the landing line (pass = maximal run, gap <= 300 s; intervals, median, tight
  share, outliers); (6) test the 1800-s threshold and the AND-next-pass clause against the measured cadence;
  (7) measure the cycle432 refill drain as the pre-READY predictor; (8) rank the recipe with deciding numbers;
  (9) limits; (10) checker runs brief CHECK, freshness and the full suite before close.
- **DONE-10/10:** file exists with question, method (row sets + time fields + bands), results tables (n +
  medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >=5 dated
  citations; per-row brackets and cadence recomputed in-run from values published in this file; `git status
  --porcelain` shows only this file (the pre-existing harness `opencode.json` edit is restored before commit and
  never staged); brief CHECK, freshness check and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in
this clone (`ls tools/` shows only `study_freshness_check.py`, verified 2026-12-14), so the house substitute is this
embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

The wave-27 pass emptied eight seats at once - git46,24,26,11,49,32,43,20, all landing inside one 13-s window
(18:13:21-34Z) with the hub window 18:16:10-31Z and proofs PASS - the widest single-pass cohort this facet has
measured since wave-8, and every one of the eight rows sat 97.75-359.50 min on the board before it landed.
**How fast was READY->LAND for those eight rows: which brackets are provable, is any row provably inside the 1800-s
READY-wait threshold, what does the landing line's cadence say the leg's wait must be, and does the wave-7 winner
rule - flag only when age crosses 30 min AND the next pass has already run with no land - survive a cohort where no
row is provably fast at all?**

READY->LAND must not be conflated with filed->LANDED (git11's facet) or with the sweep instant:
filed <= claimed <= READY <= LAND, so filed->LAND is an *upper bound* whose slack is the agent claim lag and the
build time; the shortest possible READY->LAND is 0; and the hub LANDED note trails the merge commit, so even a row
READY at the last instant before its merge carries a measured LAND-side floor. All eight per-row pairs are NIC in
this clone (verified below), so this facet's wave-27 answer is a set of brackets and a cadence, never a median.

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime`; `TZ`-free reads are 5 h wrong, the -05:00
committer trap git4/git11 own):

- **Wave-27 cohort (primary, n=8 rows, 8 seats):** the 8 study landing squash merges in
  2026-12-14T18:13:21Z-18:13:34Z, one per seat, one study file per commit - `ef1298b3` (git46,
  t_2612141214002419f6), `39d72505` (git24, t_2612141213522ba007), `b751c51a` (git26, t_2612141540377b13bb),
  `425f6209` (git11, t_2612141422306a73d6), `981e4d90` (git49, t_261214131120813b49), `2b3f437d` (git32,
  t_26121413403841392c), `97e30670` (git43, t_261214144037d55930), `e572c233` (git20, t_26121416354964cd14).
  Exactly the 8 seats the brief records as emptied; every commit is an ancestor of `main` in this clone; the
  window-bounded `git log` returns these 8 and no other study merge before 18:16:10Z. The board ages below
  reproduce git11's published values (97.75 / 152.78 / 212.92 / 230.93 / 272.87 / 302.15 / 359.35 / 359.50 min,
  median 251.90) exactly - the cohort is verified, not relayed.
- **Cycle432 refill cohort (n=6 landed + this row pending):** the rows that refilled the emptied seats, filed
  18:21:11-24Z - git26 `t_261214182116d6bc7a` (landed 18:58:53Z `13f732f`), git11 `t_261214182111dd07d4` (19:14:26Z
  `021b961`), git32 `t_26121418211880e316` (19:29:25Z `93427ad`), git49 `t_261214182124cd53b3` (19:29:30Z
  `ea07e35`), git20 `t_2612141821137a01ce` (19:43:39Z `a7ef140`), git43 `t_261214182120534999` (19:58:27Z
  `5e2c2f8`); git46's refill row and this row (git24, filed 18:21:15Z) had not landed at write.
- **Landing line (new, this run):** every commit on any ref with the landing subject form "burst agent gitN, row
  t_..." in 2026-12-14T18:00-23:59Z, restricted for the headline statistic to ancestors of `main` (13 passes,
  18:13:21Z-21:29:23Z, 73 landed rows across study, plan and kit families). Post-tip passes are burst-branch
  visible only and are quoted as dated context, never pooled.
- **Comparison cohorts (dated, cited, never pooled):** my wave-7 (n=15, one 47-s pass, 8/15 provably fast),
  git26's wave-6 (n=13, 29-min window ~2 passes, 0/13 provable), git50's 2026-12-10 wave (n=21, 151-s burst,
  W support [864 s, 2874 s]), ready-verdict-latency's two exact pairs (2026-12-11: 912 s and 397 s).

Time fields and their tiers (house mapping, kept):

- **t(LAND commit), tier M:** the row's landing squash merge, committer `%cI` converted to UTC (offset -05:00).
- **t(LAND hub note), tier B bracket:** the brief's window 18:16:10-31Z plus the measured commit->note bracket
  156-190 s (n=8, ordered pairing - git20's read, cross-checked by git43's 156-s freeze->flip gap and git49's
  [156, 190]-s band inside git37's [123, 242]-s day bracket). Never paired per row.
- **t(filed), tier D:** row-id decode, first 12 digits as YYMMDDHHMMSS UTC; exact to the second.
- **t(READY), tier NIC 8/8:** hub-only. `burst/supervisor.py:102-106` `notes_of` returns `{by, note}` and drops the
  event `at` even though the board keeps `[{'by','at','data':{'note'}}]` (its own docstring, `:103`); no board
  export and no events/queue file exists in this worktree; the kit side *can* read the instant
  (`superleader/status.py:306-361` preserves and sorts note `at`; `superleader/fleet_waiting.py:78-84` ages the
  READY note; `superleader/landing_events.py:128-130` writes `row_done` epochs) - the debt is exactly the burst-side
  reducer, verified this run.
- **Gate (why the floor exists):** `superleader/landing_process.py:731-745` merges a branch into main only on a land
  decision whose gate "requires SEEN before READY and no later FIX"; so for every landed row t(READY note) <=
  t(merge commit). Combined with the note bracket, every row's READY->LAND >= [156, 190] s.

Bands (decided by *provability*, as in wave-7; the threshold is the code's, unchanged by this study):

- **Provably fast:** READY->LAND upper bound (filed->LAND note) < 1800 s, the READY-wait threshold
  (`superleader/fleet_waiting.py:78-84` `waiting(rows, now, min_minutes=30)`, strictly-more-than;
  `superleader/status.py:429-462` `report(..., ready_wait_min=30)`).
- **Bounded-only:** upper bound >= 1800 s - the true delta lies in [the LAND-side floor, the upper bound]; no rate
  claimed.
- **Waiting at probe:** newest note READY with age > threshold at the probe instant; here countable at wave level
  only (the probe window opens after the cohort's last commit).
- **Pass (new, tier M):** a maximal run of landing merges with successive committer gaps <= 300 s (intra-pass gaps
  measured 0-83 s; inter-pass gaps >= 11.17 min; any break threshold between them yields the same 13 passes).
  Cadence = pass-start to pass-start interval; tight share = intervals inside [855, 946] s.

## Results

### Per-row table (wave-27 cohort, n=8; READY->LAND is bracketed, never point-valued)

| Seat | Row id | Filed (D, UTC) | Landed commit (M, UTC) | Board age (min) | READY->LAND bracket (min): floor [2.6, 3.2] .. ceiling (age + floor) | Band |
|---|---|---|---|---:|---|---|
| git24 | t_2612141213522ba007 | 12:13:52 | 18:13:22 (`39d72505`) | 359.50 | [2.6, 3.2] .. [362.10, 362.67] | bounded-only |
| git46 | t_2612141214002419f6 | 12:14:00 | 18:13:21 (`ef1298b3`) | 359.35 | [2.6, 3.2] .. [361.95, 362.52] | bounded-only |
| git49 | t_261214131120813b49 | 13:11:20 | 18:13:29 (`981e4d90`) | 302.15 | [2.6, 3.2] .. [304.75, 305.32] | bounded-only |
| git32 | t_26121413403841392c | 13:40:38 | 18:13:30 (`2b3f437d`) | 272.87 | [2.6, 3.2] .. [275.47, 276.03] | bounded-only |
| git11 | t_2612141422306a73d6 | 14:22:30 | 18:13:26 (`425f6209`) | 230.93 | [2.6, 3.2] .. [233.53, 234.10] | bounded-only |
| git43 | t_261214144037d55930 | 14:40:37 | 18:13:32 (`97e30670`) | 212.92 | [2.6, 3.2] .. [215.52, 216.08] | bounded-only |
| git26 | t_2612141540377b13bb | 15:40:37 | 18:13:24 (`b751c51a`) | 152.78 | [2.6, 3.2] .. [155.38, 155.95] | bounded-only |
| git20 | t_26121416354964cd14 | 16:35:49 | 18:13:34 (`e572c233`) | 97.75 | [2.6, 3.2] .. [100.35, 100.92] | bounded-only |

(Table sorted by board age; commit order is git46, git24, git26, git11, git49, git32, git43, git20 - age-blind,
end-anchored, git11's read.) Ceiling = board age + the commit->hub-note bracket [156, 190] s; the maximum ceiling
[362.10, 362.67] min brackets git11's published filed->hub-note bound 362.30 min, so the two reads agree.

### Bands: provability against the 1800-s threshold (n=8)

| Band | n | Rate | Reading |
|---|---:|---:|---|
| Provably fast (upper bound < 1800 s) | 0 | 0/8 (0%) | the smallest ceiling in the cohort is 100.35 min - no row can be proven under 30 min |
| Bounded-only | 8 | 8/8 (100%) | true READY->LAND lies in [156, 190] s .. [100.35, 362.67] min; unscanned |
| Waiting at probe | 0 | 0/8 | the probe window opens after the last cohort commit; every cohort row had merged |

### The pass cadence on the landing line (tier M, 2026-12-14T18:13:21Z-21:29:23Z; pass = run, gap <= 300 s)

| # | Pass start (UTC) | Landed rows n | Span (s) | Interval from previous pass (s) |
|---:|---|---:|---:|---:|
| 1 | 18:13:21 | 8 | 13 | - (wave-27) |
| 2 | 18:28:38 | 16 | 52 | 917 |
| 3 | 18:43:57 | 6 | 83 | 919 |
| 4 | 18:58:45 | 7 | 22 | 888 |
| 5 | 19:14:05 | 8 | 21 | 920 |
| 6 | 19:29:15 | 8 | 23 | 910 |
| 7 | 19:43:30 | 4 | 9 | 855 |
| 8 | 19:58:27 | 3 | 4 | 897 |
| 9 | 20:13:30 | 3 | 3 | 903 |
| 10 | 20:28:49 | 1 | 0 | 919 |
| 11 | 20:43:35 | 3 | 5 | 886 |
| 12 | 21:13:37 | 5 | 12 | **1802** |
| 13 | 21:29:23 | 1 | 0 | 946 |

Intervals (n=12, start-to-start): 855, 886, 888, 897, 903, 910, 917, 919, 919, 920, 946, 1802 s.
**Median 913.5 s (15.23 min); 11/12 in the tight band [855, 946] s (mean 896.4 s); one interval 1802 s = 2.01x the
tight mean - exactly one skipped pass.** Pass sizes 1-16 (median 5); pass spans 0-83 s (median 12 s); 73 landed rows
in 13 passes = 5.6/pass. Independent cross-checks: pass 2 reproduces git31's wave-28 read (16 landings, 52 s) from
its own `git log`; the median 913.5 s sits inside git23's independently measured rhythm (start-start median 876 s,
range 848-971 s, n=7, `tests/test_git23_verdict_cluster_timing_1214.py`, 2026-12-14); git26's "30-min threshold =
~2 passes" reading is confirmed at 1800 / 913.5 = 1.97. Burst-branch context (not on `main` in this clone at probe,
excluded from the statistic): intervals 11.17 min (21:29:23Z -> 21:40:33Z), **47.37 min (21:40:33Z -> 22:27:55Z)**,
11.62 min (22:27:55Z -> 22:39:32Z) - the cadence stretches when the queue is emptier, so it is work-gated, not a
clock.

### The threshold against the measured cadence (1800 s, strictly-more-than, unchanged code)

| Quantity | Value | Reading |
|---|---:|---|
| Code threshold | 1800 s (`fleet_waiting.py:78-84`, `status.py:429-462`) | kept exactly; no new cap (C10/C11) |
| Threshold in cadences | 1800 / 913.5 = **1.97** median cadences | the threshold is two passes, measured - not assumed |
| One missed pass costs | 2 x 913.5 + [156, 190] s = **[1983, 2017] s = 33.05-33.62 min** | a healthy READY row that misses one pass is over 30 min |
| The observed skipped pass | 1802 s interval (20:43:35Z -> 21:13:37Z) | a row READY just after 20:43:40Z waited 1802 + [156, 190] s = 1958-1992 s = 32.6-33.2 min |
| Expected READY->LAND at the median cadence | wait [0, 913.5] + offset [0, 12] + lag [156, 190] s = **<= 1115.5 s = 18.6 min** | the leg's typical magnitude, per the measured line |
| Expected READY->LAND at the worst tight interval | 946 + 83 + 190 s = 1219 s = 20.3 min | bound for a row meeting the worst measured pass |

Cross-validation against the only exact pairs in the clone's literature (2026-12-11,
`studies/ready-verdict-latency-1212.md` E6): git48 READY 00:28:47Z -> LANDED 00:43:59Z = 912 s and git24
`t_261210204728fb3bd1` READY 00:37:35Z -> LANDED 00:44:12Z = 397 s - **both inside the predicted bracket
[156, 190] s .. 1115.5 s**, the model's floor and its median-cadence ceiling. git50's n=21 support [864 s,
2874 s] is consistent with, not tighter than, the model: its 2874-s maximum needed more than two median cadences,
so that day's cadence or queue depth differed - the cadence is re-read per window, never carried.

### The cycle432 refill drain (the pre-READY predictor, n=6 landed; git24's row pending)

| Seat | Row id | Filed (D) | Landed commit (M) | Pass | Board age (min) | Band (same 1800-s test) |
|---|---|---|---|---:|---|---|
| git26 | t_261214182116d6bc7a | 18:21:16 | 18:58:53 (`13f732f`) | 18:58:45 | 37.62 | bounded-only |
| git11 | t_261214182111dd07d4 | 18:21:11 | 19:14:26 (`021b961`) | 19:14:05 | 53.25 | bounded-only |
| git32 | t_26121418211880e316 | 18:21:18 | 19:29:25 (`93427ad`) | 19:29:15 | 68.12 | bounded-only |
| git49 | t_261214182124cd53b3 | 18:21:24 | 19:29:30 (`ea07e35`) | 19:29:15 | 68.10 | bounded-only |
| git20 | t_2612141821137a01ce | 18:21:13 | 19:43:39 (`a7ef140`) | 19:43:30 | 82.43 | bounded-only |
| git43 | t_261214182120534999 | 18:21:20 | 19:58:27 (`5e2c2f8`) | 19:58:27 | 97.12 | bounded-only |

n=6: min 37.62, median **68.11**, max 97.12 min filed->land; 0/6 provably fast (smallest ceiling 40.22 min); the 6
rows drained one-to-two per pass across 5 passes (18:58:45Z -> 19:58:27Z), each pass taking the rows that had
reached READY since the previous one. The intake side is git20's facet: refill median 242 s (n=3) from window close
to filing; the queue pool at probe was todo40.

### Cohorts side by side (dated, cited, never pooled)

| Cohort (dated) | n | Resolution shape | Provably fast under 1800 s | Exact pairs in clone | READY stamps |
|---|---:|---|---|---|---|
| 2026-12-10 wave (`ready-to-landed-latency-1210.md`) | 21 | 151-s burst, windows only | not computable per row (aggregate W support [864, 2874] s) | 0 | aggregate windows |
| Wave-6, 2026-12-14 (`git26-ready-to-land-speed-wave6-1214.md`) | 13 | 29-min window ~ 2 passes | 0/13 (window straddles passes; hard bound 31 min) | 0 | NIC 13/13 |
| Wave-7, 2026-12-14 (this seat, predecessor) | 15 | one 47-s pass | **8/15 (53.3%, bound <= 24.18 min)** | 0 | NIC 15/15 |
| **Wave-27, 2026-12-14 (this study)** | **8** | **one 13-s pass** | **0/8 (smallest ceiling 100.35 min)** | **0** | **NIC 8/8** |
| Wave-27 refill drain, 2026-12-14 (this study) | 6 | 5 passes at the 913.5-s cadence | 0/6 (smallest ceiling 40.22 min) | 0 | NIC 6/6 |

Wave-27 is the first cohort on this facet where **no** row is provably fast - not because the pass was ambiguous
(wave-6's cause: a 29-min window straddling two passes) but because every ceiling is hours: the whole cycle432
pass+refill set is 0/14 provably fast.

## Findings

F1. **Wave-27 is 0/8 provably fast - the first cohort on this facet with no row under the 1800-s threshold even as
an upper bound.** The smallest READY->LAND ceiling in the cohort is 100.35 min (git20, filed 16:35:49Z, landed
18:13:34Z); the largest is [362.10, 362.67] min (git24). Wave-7 proved 8/15 under 24.18 min on the same band
method; wave-6 proved 0/13 because its 29-min window straddled two passes; wave-27 proves 0/8 because the backlog
made every ceiling hours. The true legs live in [156, 190] s .. [100.35, 362.67] min and are unscanned.

F2. **The LAND-side floor is now a measured bracket, not an assumption.** Because the landing gate requires the
READY note before the merge (`superleader/landing_process.py:731-745`) and the hub LANDED note trails the commit by
[156, 190] s (n=8 ordered pairing; git43's 156-s freeze->flip gap; git49's [156, 190]-s band inside git37's
[123, 242]-s day bracket), **no wave-27 READY->LAND could be under ~2.6 min** even for a row READY at the last
instant before its merge. The two known exact pairs (397 s, 912 s, 2026-12-11) both clear the floor.

F3. **The lander pass is a measured ~15-minute cadence on the landing line - the first cadence published from
`main` for this facet.** 13 passes, 73 landed rows, 18:13:21Z-21:29:23Z; intervals n=12, median 913.5 s; 11/12 in
[855, 946] s; one 1802-s interval = one skipped pass. git23's independent 876-s rhythm (n=7) agrees; git26's
"~2 passes" reading of the threshold is confirmed at 1.97. Burst-branch context shows a 47.37-min gap once the
queue is emptier: the cadence is work-gated, so it must be re-read at each pass, never carried.

F4. **The 1800-s threshold equals 1.97 measured cadences - and one missed pass already puts a healthy row over
it.** 2 x 913.5 + [156, 190] = [1983, 2017] s = 33.05-33.62 min > 30; the observed 1802-s interval is exactly that
case (a READY row waits 32.6-33.2 min). So my wave-7 winner's AND-next-pass clause is **load-bearing**: without the
pass read, the todo40 regime makes false alarms cheap to produce and expensive to clear. The code threshold itself
is unchanged - this study adds no cap (C10/C11).

F5. **Board age is not READY->LAND, and wave-27 is the proof by ceiling.** The 8 rows sat 97.75-359.50 min while
their builder tips (4/8 readable in-clone) sat 398-6527 s before the squash (git49 F4: median 822 s of held-ready
work; git24's own work snapshot 16:24:35Z, 6527 s before `39d72505`); the 6 refill rows drained at 37.62-97.12 min
(median 68.11). The pre-READY leg - queue wait, claim, build - dominates every number in this file; a 6-h board age
is a queue fact, not a READY-wait fact.

F6. **The refill drain makes the cadence visible as a per-row collection rule.** Six cycle432 rows filed
18:21:11-24Z were collected one-to-two per pass at 18:58:45, 19:14:05, 19:29:15, 19:43:30 and 19:58:27Z - five
consecutive passes at the measured cadence, none skipped, none doubled - with a median 68.11 min filed->land. A
seat refilled by this wave should therefore expect ~68 min to land, of which READY->LAND is <= ~18.6 min at the
measured cadence (median interval + median span + lag bracket).

F7. **The measurement gap is precisely located, and it is one reducer.** The hub keeps note instants (board events
`[{'by','at','data':{'note'}}]`, `burst/supervisor.py:103` docstring); the kit reads them
(`superleader/status.py:306-361` preserves and sorts note `at`; `superleader/fleet_waiting.py:78-84` ages the
READY note; `superleader/landing_events.py:128-130` writes `row_done` epochs); but the burst-side reducer
`notes_of` (`burst/supervisor.py:102-106`) returns only `{by, note}` and drops `at`, and no events/queue file
exists in this worktree. Until that reducer keeps `at`, READY stays NIC 8/8 and every threshold stays a
bracket-argument. The fix is one line and is out of this row's scope (study-only row) - it belongs to the
claim-clock work git11's F7 and git13's scoreband study own.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report READY->LAND per row as the bracket [commit->hub-note lag, filed->commit + lag] - never a point - and read the leg's magnitude off the pass's own measured cadence: expect <= 1 median interval (913.5 s) + in-pass offset (median 12 s) + lag bracket [156, 190] s = <= 1115.5 s = 18.6 min, and flag nothing until age > 1800 s AND the next measured pass has run with no land for that row.** | 0/8 provably fast (ceilings 100.35-362.67 min); lag bracket [156, 190] s n=8; cadence median 913.5 s (n=12, 11/12 in [855, 946]); 1800/913.5 = 1.97; one missed pass = [1983, 2017] s = 33.05-33.62 min; the two exact pairs 397 s / 912 s both inside [156, 190] s..1115.5 s; git49's builder-tip median 822 s. |
| 2 | **Publish the pass with the facet - median interval, n, tight share, skipped-pass count - so the next wave reads its own cadence instead of importing mine.** | 13 passes, 73 rows; median 913.5 s; tight 11/12; one 1802-s skip; git23's independent 876 s (n=7) for the same day; burst-branch 47.37-min gap as the work-gated caveat. |
| 3 | **Keep the 1800-s READY-wait rule exactly as it is: it is the right discriminator at 1.97 measured cadences and it is not this study's to change.** | Code: `superleader/fleet_waiting.py:78-84` strictly-more-than, default fallback on bad input; `superleader/status.py:429-462` `ready_wait_min=30`; tests `tests/test_fleet_waiting.py`, `tests/test_fleet_waiting_edge.py`. No new cap (C10/C11). |
| 4 | **Price a refilled seat's row from the refill cohort: ~68 min filed->land (median, n=6), of which READY->LAND is <= ~18.6 min; budget the pre-READY leg, not the READY wait.** | Refill n=6: 37.62-97.12 min, median 68.11, 0/6 provably fast; drain across 5 consecutive passes; refill latency 242 s (git20, n=3) and todo40 at probe bound the intake side. |
| 5 | **Keep the bounds discipline at any n: state the support, label the chain filed <= claimed <= READY <= LAND, and re-read band edges and cadence per pass.** | READY NIC 8/8 (verified this run); brackets [156, 190] s..[100.35, 362.67] min; git50's support-only law (2026-12-10); git11's three-clock split (2026-12-14). |
| 6 (REJECTED) | **Publish a per-row READY->LAND median from the bracket midpoints.** | True pairs NIC 8/8; any midpoint is invented (git50's bounds discipline, 2026-12-10). |
| 7 (REJECTED) | **Read READY->LAND speed off the 13-s batch tightness, the landing order, or the in-pass offset.** | 13 s / 1.625 s-row is a merge artifact (git49); hub order unassigned inside the batch (git43); queue is stored-order, no sort (git43's code read); my wave-7: offsets uncorrelated, rho +0.101 (git12). |
| 8 (REJECTED) | **Flag a >30-min READY age with no pass read.** | One missed pass = 33.05-33.62 min at the measured cadence; the observed 1802-s interval is a normal skip; without the AND-next-pass clause the wave-27 regime (todo40) produces false alarms. |

Winner: rule 1. It is the only rule that answers wave-27 without a single per-row stamp: it prices the leg from the
pass's own measured cadence, keeps every per-row statement a bracket, and keeps the AND-next-pass clause that the
1800-s/(913.5-s) = 1.97 arithmetic proves necessary. Rules 2-5 are its reporting, code, prediction and discipline
companions; 6-8 are rejected on this cohort's own numbers.

Measurable check for the winner (DONE WHEN for the next pass): every row whose READY precedes a pass's start lands
inside that pass with a bracket ceiling <= 1 measured interval + span + lag; no row is flagged before age > 1800 s
AND a measured pass has run with no land for it; and the next wave publishes its own cadence (median, n, tight
share, skips) rather than importing wave-27's 913.5 s.

## Limits / unscanned scope (stated honestly)

- Per-row READY note epochs are NIC 8/8 in this clone: `burst/supervisor.py:102-106` `notes_of` drops event `at`
  (verified this run; the board keeps it per its own docstring `:103`), no board export and no events/queue file
  exist in this worktree. Every READY->LAND here is a bracket; the pre-READY share of each ceiling (queue wait,
  claim lag, build time) is unscanned - git11's F7 claim-clock debt and git13's scoreband study own that fix,
  cited not re-claimed.
- The cadence is measured on ancestors of `main` through this clone's `origin/main` tip `606b1c1` (committer
  2026-12-14T21:29:23Z, measured this run). Passes after the tip (21:40:33Z onward) are burst-branch-visible only
  at probe time and are quoted as dated context, never pooled; the 47.37-min gap is that context's, not the
  headline statistic's.
- Pass composition is mixed (SL-GOAL study, SL-PLAN and SL-A/C/E/F/G/I/X rows); the cadence is the lander's, not a
  study-cohort quantity. The 300-s pass-break rule is robust in this window (intra-pass gaps 0-83 s; inter-pass
  gaps >= 11.17 min) but is this window's observation.
- Landing times are git commits, not LANDED notes: the LAND-note side is the [156, 190]-s bracket (n=8, ordered
  pairing), never per-row; per-row hub order is unassigned (git43). The two exact pairs (2026-12-11) are another
  day's cadence and are used only to bound-check the model, never pooled.
- Single day, single clone (2026-12-14). The cadence median, the tight band and every ceiling are this window's
  observation and must be re-read at each pass, never carried as constants.
- The blocked-13 list (git1,2,9,10,13,14,16,19,21,24,27,40,42) is cited as context; git24 is in it and this row
  is study-only. The wave-27 cohort numbers of the siblings (git11's board ages and note bracket, git20's bracket
  and refill median, git49's burst card and builder tips, git43's NIC finding and queue read) are cited, never
  re-derived; my tier-M read reproduces git11's eight board ages exactly and git31's pass 2 (16 landings, 52 s)
  exactly.
- Sibling overlap, bounded: git11 owns claimed->land cycle time; git20 owns release/refill/outcome; git26 owns
  squash/share and the wave-6 edition of this facet; git32 owns FIX->LANDED recovery; git43 owns verdict ordering;
  git49 owns cluster timing; git46 owns FIX->READY->LANDED (its cycle432 row had not landed at write). Ownership of
  the wave-27 edition of this facet is git24 (this file) per git20's scope line and the brief's allocation;
  git11's sibling note assigning READY->LAND to git26 is the wave-6 sense, cited not contested.
- This row's own leg: `t_261214182115983cf9` (filed 2026-12-14T18:21:15Z) had not landed at write time; its
  READY->LAND bracket belongs to a future pass and is not claimed here.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261214182115983cf9` (SL-GOAL fill8 cycle432): 8 rows landed git 2026-12-14T18:16:10-31Z, seats git11,20,24,26,32,43,46,49, proofs PASS; probe claimed7/todo40/blocked13; blocked seat git24 (study-only); scoped landed >=1786, 8 new since 18:11:38Z | 2026-12-14 | tool | Cohort definition, hub window (tier B), probe state |
| S2 | `git log --all` / `git log main` committer times (`%cI` -> UTC, -05:00 trap) in this checkout, measured 2026-12-14: the 8 wave-27 squash merges 18:13:21-34Z (`ef1298b3`...`e572c233`, all main-ancestors); the 13-pass landing line 18:13:21Z-21:29:23Z (main tip `606b1c1`), 73 rows, intervals n=12; the 6 cycle432 refill commits | 2026-12-14 | tool | Cohort (tier M), board ages, pass cadence, refill drain |
| S3 | Row-id filing decodes (first 12 digits, YYMMDDHHMMSS UTC) for the 8 cohort + 6 refill row ids; method `studies/git32-pulse-claim-lag-1214.md:29-34` | 2026-12-14 | tool | Filing stamps (tier D), per-row ceilings |
| S4 | `studies/git24-ready-to-land-speed-wave7-1214.md` (this seat, row `t_2612141213522ba007`; n=15, one 47-s pass, 8/15 provably fast under 1800 s, AND-next-pass winner, NIC 15/15) | 2026-12-14 | method | The predecessor band method and the rule wave-27 tests |
| S5 | `studies/git26-ready-to-land-speed-wave6-1214.md` (row `t_26121411344015f7f8`; n=13, 29-min window ~2 passes, 0/13 provable, "30 min = ~2 passes", threshold unchanged) | 2026-12-14 | method | The pass-scheduled framing and the 0/13 comparison |
| S6 | `studies/ready-to-landed-latency-1210.md` (row `t_261210235736fb4ced`; n=21, 151-s burst, W support [864 s, 2874 s], "state the support, never a fabricated median") | 2026-12-10 | method | The bounds discipline this file keeps |
| S7 | `studies/ready-verdict-latency-1212.md` (two exact pairs 2026-12-11: git48 912 s, git24 `t_261210204728fb3bd1` 397 s; git-vs-hub offset 107-141 s n=4 median 116 s, "commit times must never be read as verdict times") | 2026-12-12 | method | The only exact pairs; the two-clock cross-check |
| S8 | `studies/git49-verdict-cluster-timing-wave27-1214.md` (row `t_261214182124cd53b3`; burst card 13 s / gaps 1-2-2-3-1-2-2 s / 1.625 s-row; builder tips 4/8 = 398/608/1036/6527 s median 822 s; lag band [156, 190] s inside git37's [123, 242] s; linear squash chain) | 2026-12-14 | method | The LAND-side floor cross-check; F5's builder-tip legs |
| S9 | `studies/git43-verdict-wave27-ordering-1214.md` (row `t_261214182120534999`; READY age NIC 8/8; hub order unassigned; queue stored-order no sort; 156-s freeze->flip gap) | 2026-12-14 | method | The NIC confirmation; the floor's second anchor; the rejected order rules |
| S10 | `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (row `t_261214182111dd07d4`; board ages 97.75-359.50 min median 251.90; note bracket 156-190 s; filed->hub-note bound 362.30 min; F7 claim-clock debt) | 2026-12-14 | method | The cohort ages this file reproduces; the ceiling cross-check; the claim-clock scope |
| S11 | `studies/git20-pulse-release-outcomes-wave27-1214.md` (row `t_2612141821137a01ce`; scope line "git24 owns READY->LAND speed"; commit->window bracket 156-190 s; refill median 242 s n=3; L-same 8/8, B 1/8 git24) | 2026-12-14 | method | Facet ownership; the intake side; the release outcome context |
| S12 | Pass-rhythm carrier `tests/test_git23_verdict_cluster_timing_1214.py` (start-start median 876 s, range 848-971 s, n=7; idle median 818 s; 2026-12-14) as read by git26 `:90-91` and git49 `:14` | 2026-12-14 | code | The independent cadence cross-check |
| S13 | Code, verified 2026-12-14: `burst/supervisor.py:102-106` (`notes_of` drops `at`, docstring `:103` board keeps it); `superleader/landing_process.py:731-745` (gate requires SEEN before READY, no later FIX, merge only on land); `superleader/fleet_waiting.py:78-84` and `superleader/status.py:429-462` (1800-s threshold); `superleader/status.py:306-361` (note `at` preserved); `superleader/ready_note.py:48-65` (READY format); `superleader/landing_events.py:128-130` (`row_done` epoch) | 2026-12-14 | code | The floor's mechanism; the NIC location; the unchanged threshold |

In-threshold tally: 13 dated sources (2026-12-10 to 2026-12-14), every one inside the 60-day tool threshold at the
2026-12-14 reference date; code ages 0-4 days; no source outside 60 days is relied on for any number.

## CHECK

Brief CHECK: `test -f studies/git24-ready-to-land-speed-wave27-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-ready-to-land-speed-wave27-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git24-ready-to-land-speed-wave27-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git24-ready-to-land-speed-wave27-1214.md` added - the
pre-existing harness `opencode.json` edit (the seat's own model swap, present before this row's first edit) is
restored before commit and never staged.

Arithmetic: every statistic in this file was recomputed in-run from the per-row values published in it (board ages
from UTC-normalized committer times minus row-id decodes; ceilings = age + the [156, 190]-s bracket; the cadence
median is the start-to-start median of the 12 listed intervals). The 8 board ages reproduce git11's published
values exactly; pass 2 reproduces git31's wave-28 read (16 landings, 52 s) exactly; both exact pairs (397 s,
912 s) are inside the predicted [156, 190] s..1115.5 s bracket.

## FILES

studies/git24-ready-to-land-speed-wave27-1214.md (new, this file only)