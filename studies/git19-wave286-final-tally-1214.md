# SL-GOAL study: git19 wave286-final-tally - final disposition of the wave286 rows

Slug: `git19-wave286-final-tally-1214` - Seat: git19 - Row: t_2612140656364f033a
(SL-GOAL fillA cycle372) - Study date: 2026-12-14 - Freeze: HEAD `013856c`,
committer 2026-12-14T07:59:30Z (measured this run, round 3).

FILES: studies/git19-wave286-final-tally-1214.md (new; this file only)

## STUDY note (5 parts, written before the first body line, per FIRST-GO)

- **ASKS:** Final disposition of every wave286 row at the clone freeze: landed git
  (a commit in this clone names the row), routed / done non-git (a hub LANDED instant
  is cited for a non-git destination and no git commit names the row), or routed with
  no landed instant cited - one tally table with n and rates/medians, a ranked counting
  rule with deciding numbers, and limits/unscanned scope. The brief allocates "all 23
  wave286 rows"; this study tests that count against the clone and carries any
  unexplained residual as NIC instead of inventing rows.
- **BEST:** Reuse, do not rebuild. The 20-row filed census, the seat partition and the
  early landed instants come from `studies/git8-wave286-landing-1213.md` (15adc2c,
  2026-12-13); routed destinations/landed instants come from
  `studies/git19-wave286-routing-tail-1214.md` (f8e37db, 2026-12-14),
  `studies/git14-route-latency-1214.md` (bd71d00, 2026-12-14),
  `studies/git35-verify-fix-rate-1214.md` (db63391, 2026-12-14) and
  `studies/git3-route-window-age-1214.md` (746043e, 2026-12-14); landed-git rows are
  re-measured from `git log` this run (tier M), not copied. Gap only this file fills:
  no predecessor closes the whole cohort - each covers one seat's landing or the
  routing tail at its own freeze (latest cited freeze 2026-12-14T02:42Z, before the
  six late git landings of 2026-12-14T04:43-05:00Z).
- **DATA:** (M) `git log --all --grep=fill19g` this run: 10 commits naming wave286
  rows, committer timestamps 2026-12-13T12:26:18Z..2026-12-14T05:00:31Z; per-row
  `git log --grep=<row id>` = 0 for the four routed rows whose id is cited.
  (D) Creation decoded from row-id digits `t_YYMMDDHHMMSS...` (method
  `tests/test_fill23_claim_to_land_1210.py:147-149`, cited in git3 study).
  (B) Routed claim/landed instants as cited in the predecessor studies above.
  Hub rows are not in this clone (`.gitignore:7-8` excludes `.superleader/`); every
  non-git landed instant is tier B and is never upgraded to M.
- **PLAN:** (1) stand-down check; (2) fix the row set by seat partition and test the
  brief's 23 against the enumerated 20; (3) classify each seat landed-git /
  routed-landed / routed-pending from M+B evidence; (4) compute creation->landed and
  routed->landed medians only over rows with both endpoints; (5) ranked counting
  rule; (6) limits; (7) brief CHECK + freshness + full suite; (8) commit this file only.
- **DONE-10/10:** this file exists; question/method/results table (n + medians/rates)/
  ranked recipe/limits present; >= 5 dated citations; git status shows only this new
  file (pre-existing harness `opencode.json` never staged); freshness exit 0; suite green.

Stand-down and round-3 restoration: this file was absent on HEAD `013856c` before
this write (`test -f` -> exit 1, the red run). Content is restored from the same-row
round-2 commit `cdb82dc` on the remote burst ref
`origin/burst/t_2612140656364f033a` (round 1 was `31174eb`; neither is an ancestor
of HEAD `013856c`) and re-verified live on 2026-12-14 at this freeze:
`git log --all --grep=fill19g` still finds the same 10 commits with the same committer
instants, per-row `git log --grep=<id>` still 1 for each landed-git id and 0 for
git13/git19/git20/git32, the `*wave286*` file list is still 11 files, and every median
reproduced exactly (pooled creation->commit 1075.51 min, late-six median 1082.38 min,
early three 98.18-128.13 min, routed legs median 450 s). No finding, band, or ranked
rule changed in round 3; only the freeze, the band-C censoring minutes, and the scope
note below moved. Note this seat's earlier
`studies/git19-wave286-routing-tail-1214.md` (2026-12-14) is cited as data, not
duplicated: it froze at 2026-12-14T01:17Z with 6 routed rows pending analysis; this file
closes the cohort at the 2026-12-14T07:59:30Z freeze.

Scope note (answers the burst_lander round-3 FIX "changed files outside the brief's
FILES: studies/git19-wave286-final-tally-1214.md"): measured live on HEAD `013856c`
on 2026-12-14, `superleader.files_disjoint.files_of` on the brief's template FILES
section ("- One new file per seat: studies/<seat>-<slug>-1214.md ...") returns
`['One']` - `_clean_entry` (`superleader/files_disjoint.py:103-118`) keeps only the
first token of an entry - while a concrete FILES section returns
`['studies/git19-wave286-final-tally-1214.md']` (both re-run this round). DECIDED:
resubmit this allocation file as the only changed file at the brief's named concrete
path and touch no code - the wrong allowlist `['One']` is a brief-parser gap on the
unexpanded `<seat>-<slug>` template, not this file being out of scope; the allocation
line names git19 / wave286-final-tally for exactly this path, and this study's brief
allows this one new file only. A standalone FILES section is carried at the end of
this file and in the commit message body (the round-3 pattern of sibling cycle372
study branches, e.g. git34 `e1851e5`, 2026-12-14).

## Question

What is the final disposition of the wave286 (fill19g, cycle286) rows - landed git,
routed and done non-git, or routed with no landing cited - and what counting rule
keeps the next tally honest when a brief's headline count (23) disagrees with the
enumerated population (20)?

## Method

- **Row set (seat partition, tier M/D/B).** The fill19g batch replaced the 20 seats
  zeroed in the 2026-12-13T10:45Z sweep; `studies/git8-wave286-landing-1213.md`
  (2026-12-13) records "20 filed, 3 done, 1 claimed, 16 still todo" at
  2026-12-13T22:40Z and lists the 20 sweep seats: git8, 13, 14, 16, 17, 18, 19, 20,
  23, 26, 29, 32, 34, 35, 37, 38, 40, 44, 47, 50. This run's git evidence splits
  those 20 exactly: 10 seats have a `[fill19g]` commit naming their row (landed git),
  the other 10 are each cited as routed to a non-git destination. The two sets are
  disjoint and union to the 20 - a partition cross-check, not an assumption.
- **The 23 discrepancy (disposition band D).** The brief for this row says "all 23
  wave286 rows". No in-clone source enumerates 23: the filed census is 20
  (2026-12-13T22:40Z), the seat partition is 20, and `git log --grep=wave286` finds
  the 10 fill19g landings plus the routing-tail study (a different row). The 3-row
  residual (23 - 20) is carried as band **D = NIC residual**: unscanned, never
  allocated to a disposition. Rates are computed on the enumerated n = 20 and also
  bounded over 23. Hypotheses for the gap (23 planned vs 20 filed; early-done double
  count; hub rows outside this clone) are untestable here and are not decided.
- **Bands.** A = landed git (M: commit in clone names the row). B = routed, landed
  non-git (B: hub LANDED instant cited; M-negative: no commit names the row and no
  `studies/<seat>-wave286-landing-1213.md` file exists in clone). C = routed, no
  landed instant cited at the last freeze that names the row. D = NIC residual (3).
  A hybrid flag marks git8 (paid claim first, git landing final) inside band A.
- **Label conflict resolved by clock, not by label.** `studies/git3-route-window-age-1214.md`
  (2026-12-14) tags the git14/16/17/18 routed rows "fill4 row", while
  `studies/git14-route-latency-1214.md` and `studies/git17-landing-to-verify-gap-1214.md`
  (both 2026-12-14) call the same seats' rows wave286 routings. The routed instants
  (2026-12-14T00:15:23Z..00:35:38Z) precede those seats' fill4 study rows
  (filed 2026-12-14T00:53:33Z..00:53:37Z by row-id decode), so the routed row cannot
  be the fill4 row: classified here by seat partition + filing clock as wave286.
  Routed rows whose seat is outside the partition (git3 -> forge,
  git33-wave290 -> forge, git9's lost row) are excluded from the tally.
- **Time fields.** Creation = row-id decode (D). Landed git = committer timestamp
  of the `[fill19g]` commit (M). Claim/landed non-git = brief-relayed hub second (B).
  Medians are computed only where both endpoints exist; NIC cells are never filled.
  Tiers: M measured in git this run; B brief-relayed hub clock; D decode; NIC not in clone.

## Results

### Summary table - disposition bands (freeze 2026-12-14T07:59:30Z)

| Band | Disposition | n | Share of enumerated 20 | Share bounds over brief's 23 | Creation->landed median |
|---|---|---:|---:|---|---|
| A | Landed git (commit names row) | 10 | 50.0% | 43.5%-56.5% | 1075.51 min (n=10, M+D; bimodal, see below) |
| B | Routed, landed non-git (hub LANDED cited, no git commit/file) | 6 | 30.0% | 26.1%-39.1% | routed->landed 450 s (n=5 with both ends, B) |
| C | Routed, no landed instant cited | 4 | 20.0% | 17.4%-26.1% | n/a (censored) |
| D | NIC residual (brief 23 - enumerated 20) | 3 | - | - | NIC |
| | Enumerated total | 20 | 100% | landed any = 80.0% of 20; 69.6%-82.6% of 23 | |

Final landed (A+B) = 16/20 = 80.0%. Ever routed-claimed (B+C+hybrid git8) = 11/20 = 55.0%.

### Per-row tally (all 20 enumerated seats)

| Seat | Row id (D creation 2026-12-13) | Final disposition | Destination / commit | Landed or last cited instant (tier) | Creation->landed |
|---|---|---|---|---|---|
| git8 | t_26121310475101abf6 (10:47:51) | A, hybrid: paid claim 2026-12-13T22:39:55Z, then git landing | `15adc2c` | 2026-12-13T23:27:11Z (M) | 759.33 min |
| git13 | t_261213104752962a9a (10:47:52) | B routed-landed | sirius | LANDED 2026-12-14T00:10:24Z (B) | 802.53 min |
| git14 | NIC (seat-row routing cited, id not in clone) | B routed-landed, VERIFY FAIL | rigel | routed 00:15:23Z -> LANDED 00:25:15Z, CODEX-VERIFY FAIL 00:25:16Z (B) | routed->landed 592 s |
| git16 | NIC | B routed-landed | forge | routed 00:35:35Z -> LANDED 01:14:38Z (B) | routed->landed 2343 s |
| git17 | NIC | C routed, no landed cited | altair | routed 00:35:37Z; STUDY note 00:42:51Z; no landed by 02:35Z freeze (B) | censored |
| git18 | NIC | B routed-landed | lyra | routed 00:35:38Z -> LANDED 00:43:08Z (B) | routed->landed 450 s |
| git19 | t_261213104800c3cac8 (10:48:00) | C routed, no landed cited | forge | claimed 01:14:49Z (B) | creation->claim 866.82 min |
| git20 | t_261213104802c123a9 (10:48:02) | C routed, no landed cited | gemini_paid | claimed 01:35:44Z (B) | creation->claim 887.70 min |
| git23 | t_261213104804edd9fb (10:48:04) | A landed git | `5d405af` | 2026-12-13T12:56:12Z (M) | 128.13 min |
| git26 | t_261213104805834b8d (10:48:05) | A landed git | `ef888a7` | 2026-12-13T12:26:22Z (M) | 98.28 min |
| git29 | t_261213104807b515c4 (10:48:07) | A landed git | `925602e` | 2026-12-13T12:26:18Z (M) | 98.18 min |
| git32 | t_2612131048095189c3 (10:48:09) | B routed-landed, VERIFY-FIX | forge | claimed 02:33:49Z -> LANDED 02:38:30Z (B) | creation->landed 950.35 min |
| git34 | NIC | C routed, no landed cited | engine_helper2 | claimed 02:35:43Z (B); no landed by 03:44Z freeze citing it (B) | censored |
| git35 | NIC | B routed-landed | gemini_paid | claimed 02:35:47Z -> LANDED 02:40:55Z (B) | claim->landed 308 s |
| git37 | t_261213104814849d6b (10:48:14) | A landed git | `0d23329` | 2026-12-14T04:58:32Z (M) | 1090.30 min |
| git38 | t_261213104815588819 (10:48:15) | A landed git | `17fe87d` | 2026-12-14T04:43:05Z (M) | 1074.83 min |
| git40 | t_2612131048174ce412 (10:48:17) | A landed git | `baeacb5` | 2026-12-14T05:00:31Z (M) | 1092.23 min |
| git44 | t_261213104818838c3e (10:48:18) | A landed git | `627a48e` | 2026-12-14T04:44:29Z (M) | 1076.18 min |
| git47 | t_26121310482060ad61 (10:48:20) | A landed git | `5dd2de2` | 2026-12-14T04:56:47Z (M) | 1088.45 min |
| git50 | t_261213104821bdc0e2 (10:48:21) | A landed git | `c466d60` | 2026-12-14T04:44:39Z (M) | 1076.30 min |

M-negatives measured this run: `git log --grep=<id>` = 0 commits for the four
id-known routed rows (git13, git19, git20, git32), and `studies/<seat>-wave286-landing-1213.md`
is absent for all 10 routed seats. Band B therefore rests on tier-B landed instants
plus a measured absence in git - the strongest evidence this clone can carry.

### Deciding numbers

- **Partition closes exactly:** 10 landed-git seats and 10 routed seats are disjoint
  and union to the 20-seat sweep partition - no seat is counted twice or dropped.
- **Git-landed times are bimodal, so the pooled median misleads:** early cluster
  n = 3 at 98.18-128.13 min creation->commit (2026-12-13, answered the 12:04Z pulse);
  hybrid git8 at 759.33 min; late cluster n = 6 at 1074.83-1092.23 min (median
  1082.38 min, commits 2026-12-14T04:43:05Z-05:00:31Z). Pooled median 1075.51 min
  (n = 10) hides the split - report clusters, never the pool alone.
- **Routed tails are minutes, routed waits were hours:** routed->landed legs
  n = 5 (281, 308, 450, 592, 2343 s; median 450 s) vs creation->claim/landed
  712.07-950.35 min for the id-known routed rows - routing's own leg is ~1% of total.
- **Verify follow-ups concentrate in band B:** 2 of 6 routed landings carry a cited
  verify failure (git14 -> rigel CODEX-VERIFY FAIL 2026-12-14T00:25:16Z; git32 ->
  forge VERIFY-FIX following its 02:38:30Z landing) = 33.3%; 0 of 10 band-A landings
  has a verify failure cited in clone (hub verify notes NIC - a bounded negative).
- **Band C is censored, not failed:** routed/claimed->HEAD-freeze censoring at
  2026-12-14T07:59:30Z is git17 443.9 min, git19 404.7 min, git20 383.8 min,
  git34 323.8 min with no landed instant cited by any predecessor.
- **Pure vs hybrid:** without the hybrid flag, landed-git = 9 pure + 1 hybrid
  (git8). Counting final disposition by landing vehicle gives A = 10; counting by
  first claim gives A = 9 and ever-routed = 11. Both numbers are stated; the tally
  uses final vehicle and flags the claim.

## Ranked recipe (winner first) - how to tally a wave cohort

1. **Close the cohort by seat partition before counting dispositions.** Deciding
   number: partition = 20 seats, landed-git 10 + routed 10, disjoint, union exact.
   A tally whose bands do not partition a named seat set is not closed; the
   brief's 23 fails this test in-clone (enumerated 20) and the 3-row gap is band D.
2. **Landed git (A) requires a commit naming the row (M); routed-landed (B)
   requires a cited hub LANDED instant plus measured git absence (0 commits, no
   file).** Deciding numbers: band A 10/10 commits resolve; band B 6/6 have cited
   landed instants and 10/10 routed seats have no wave286 file in clone, 4/4
   id-known routed rows have 0 commits. Claim alone never counts as landed
   (git19 claimed 01:14:49Z, still band C).
3. **Report every share over the enumerated n, with bounds over the brief's n when
   they differ.** Deciding numbers: landed-git 50.0% of 20, bounded 43.5%-56.5% of
   23; final landed 80.0% of 20, bounded 69.6%-82.6% of 23. A point rate over an
   unenumerated denominator is invented precision.
4. **Split landed times by cluster; never quote a pooled median over a bimodal
   cohort.** Deciding numbers: 98.18-128.13 min (n = 3) vs 1074.83-1092.23 min
   (n = 6) vs pooled median 1075.51 min that represents neither early nor hybrid rows.
5. **Flag hybrids by final vehicle, and state the first-claim count beside it.**
   Deciding number: git8 paid-claimed 2026-12-13T22:39:55Z but landed git
   2026-12-13T23:27:11Z - final-vehicle A = 10, first-claim A = 9, ever-routed = 11.
   One seat, both counts named, no silent choice.

## Limits / unscanned scope

- Hub board rows are not in this clone: every band-B/C instant is tier B (brief- or
  predecessor-relayed), and band-C rows (git17, git19, git20, git34) may have landed
  on the hub after their last cited freeze without any in-clone citation; at the
  2026-12-14T07:59:30Z freeze no git file/commit for them exists, which bounds but
  does not close band C.
- The brief's 23 vs enumerated 20 residual (band D, n = 3) is unscanned: no in-clone
  source enumerates the extra 3 row ids, seats, or titles. If a hub query later
  names them, bands A-C must be re-tallied; until then shares over 23 are bounds only.
- Six routed seats (git14, git16, git17, git18, git34, git35) have no row id cited
  in this clone, so their creation times are NIC and they enter no creation-based
  median. Only 14 of the 20 rows carry a decoded creation.
- Verify outcomes for band A are NIC from hub notes (bounded negative: no failure
  cited in clone for 10/10); band-B verify rates rest on cited failures only
  (2/6), with unscanned verify verdicts for the other 4.
- Commit timestamps (M) are lander squash times, not hub flip seconds; early-cluster
  hub LANDED instants run ~2-3 min after commit (cross-checked in git3 study,
  2026-12-14). Creation->commit and creation->LANDED are not pooled.
- Out of scope by partition: git3 -> forge and git33-wave290 -> forge routings and
  git9's lost row (seats outside the 20-seat wave286 partition); adjacent fill1/fill4
  study rows of the same seats are cited as clocks, never counted as wave286 rows.

## Sources (dated)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillA cycle372, git19 allocation "all 23 wave286 rows"; filing probe 2026-12-14T06:55:57Z) | 2026-12-14 | B | Headline count 23, band-D residual definition |
| S2 | `studies/git8-wave286-landing-1213.md` (`15adc2c`) - 20 filed / 3 done / 1 claimed / 16 todo at 2026-12-13T22:40Z; 20-seat sweep table; git8 paid claim 22:39:55Z | 2026-12-13 | M/B/D | Row set, partition seats, census 20 |
| S3 | `git log --all --grep=fill19g` measured this run - 10 commits, 2026-12-13T12:26:18Z..2026-12-14T05:00:31Z; per-row grep = 0 for git13/git19/git20/git32 ids | 2026-12-14 | M | Band A membership, M-negatives |
| S4 | `studies/git19-wave286-routing-tail-1214.md` (`f8e37db`) - routed destinations and landed instants at 2026-12-14T01:17Z freeze; rigel CODEX-VERIFY FAIL | 2026-12-14 | B | Bands B/C membership (git13/14/16/17/18/19) |
| S5 | `studies/git14-route-latency-1214.md` (`bd71d00`) + `studies/git17-landing-to-verify-gap-1214.md` (`e181bb2`) - routed/landed/verify seconds for git13-18 cohort | 2026-12-14 | B | Band B legs 592/450 s, verify fail, git17 STUDY note |
| S6 | `studies/git35-verify-fix-rate-1214.md` (`db63391`) + `studies/git34-idle-route-window-1214.md` (`bc8e30b`) - git32 landed 02:38:30Z VERIFY-FIX, git35 landed 02:40:55Z, git34 claim 02:35:43Z | 2026-12-14 | B | Bands B/C (git32/34/35) |
| S7 | `studies/git20-backlog-routing-trigger-1214.md` (`3b95c52`) - git20 row `t_261213104802c123a9` -> gemini_paid claimed 2026-12-14T01:35:44Z | 2026-12-14 | B | Band C (git20), creation decode |
| S8 | `studies/git3-route-window-age-1214.md` (`746043e`) - creation->claim ages 712.07-945.67 min; routed set through 2026-12-14T02:40:31Z; label conflict on git14/16/17/18 | 2026-12-14 | B/D | Age medians context, label-conflict clocks |
| S9 | `tools/study_freshness_check.py` - 60-day/2-year source classes; `datetime` stdlib arithmetic (proven math, excluded from tally) | 2026-12-14 | tool | Freshness classes, all derived intervals |

Dated tally: S1-S8 = 8 dated sources within 60 days at 2026-12-14; S9 tool class
2026-12-14 inside threshold; stdlib datetime is proven math, named, excluded.

## CHECK

- `test -f studies/git19-wave286-final-tally-1214.md` -> pass (red before write: exit 1)
- `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave286-final-tally-1214.md) -ge 5` -> pass, count 59 (2026-12-14, round 3)
- `python3 tools/study_freshness_check.py studies/git19-wave286-final-tally-1214.md --today 2026-12-14` -> exit 0 (`dated=18 oldest=2026-12-13 reference=2026-12-14`)
- `python3 -m pytest -q` -> 5114 passed, 4 skipped, 315 xfailed (2026-12-14, round 3; checker sub-agent re-run this round)
- `git status --short` -> only this new study file (harness `opencode.json` restored to HEAD, never staged)

## FILES

studies/git19-wave286-final-tally-1214.md
