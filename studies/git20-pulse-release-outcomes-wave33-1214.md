# SL-GOAL study: git20 pulse-release-outcomes-wave33 - AGENT-PULSE claimed->todo releases -> reclaim/land outcomes on the wave-33 cohort (fill4 cycle440)

Slug: `git20-pulse-release-outcomes-wave33-1214` · Seat: git20 · Row: `t_261214195128f5faaf` (SL-GOAL fill4 cycle440, filed 2026-12-14T19:51:28Z by row-id decode, tier D) · Study date: 2026-12-14 ·
Subject: the wave-33 cohort - the 4 rows that emptied 4 seats when they landed at 2026-12-14T19:45:45-52Z (git15,16,20,33; proofs PASS) - and the reclaim/land outcome at this row's filing probe (claimed26/todo24/blocked15; zero-open git15,16,20,33). This row's own previous study (wave-27, row `t_2612141821137a01ce`) was itself landed inside this batch as commit `a7ef140` at 19:43:39Z.

Scope boundary vs siblings (all 2026-12-14, same fill4 cycle440): git15 owns seat-claim-age distribution (`studies/git15-seat-claim-age-distribution-wave33-1214.md`, in flight), git16 owns blocked-seat recovery (`studies/git16-blocked-seat-recovery-wave33-1214.md`, commit `0c06987`, landed in main), git33 owns FIX->LANDED recovery (`studies/git33-fix-landed-recovery-wave33-1214.md`, commit `0f1ae94` on `origin/burst/t_2612141951301b3abb`). The wave-33 landings are cited as the cohort; each sibling's facet is not duplicated here. This file owns only the wave-33 release -> refill(reclaim) -> land-outcome accounting of the 4-seat cohort.

FILES: studies/git20-pulse-release-outcomes-wave33-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file answering the fill4 cycle440 git20 allocation: after the wave-33 landings emptied 4 seats at 2026-12-14T19:45:45-52Z, what actually happened - who landed under their own seat and row id, did anything duplicate, which seats came out clean (zero-open, not blocked), how fast did the engine refill the emptied seats, and which clock (sweep, hub note, or refill) decides what a lead should expect? Done-when: question; method (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with deciding numbers and a named winner; limits/unscanned scope; >=5 dated citations; only this new file in the committed diff; full suite green.
- **BEST:** Reuse-after-audit, gap-only. The release->outcome method and the outcome classes (L-same, D, L-other, U, B, R-hold, recovered) are owned by `studies/git20-pulse-release-outcomes-wave27-1214.md` (this seat, 2026-12-14: L-same 8/8, recovered 7/8, B 1/8 git24, refill median 242 s n=3). The cross-wave cohorts are `studies/git25-pulse-release-outcomes-wave9-1214.md` (L-same 6/6, recovered 3/6, B 1/6, R-hold 2/6), `studies/git25-pulse-release-outcomes-wave6-1214.md` (13/13, 10/13, 3/13), `studies/git20-pulse-release-outcomes-wave7-1214.md` (12/12, 0/12, 12/12) and `studies/git20-pulse-release-outcomes-wave23-1214.md` (3/3, 2/3, 1/3). The pulse pre-state cohorts are `studies/pulse-revert-outcomes-1210.md` (2026-12-11/12: five claimed->todo flips, seat-matched landed 5/5) and `studies/git36-pulse-to-landed-lag-1214.md` / `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). Gap owned here: the wave-33 cohort itself (n=4, first fully measured landing set with all 4 row ids, all 4 refill row ids and all 4 landing commits readable in `--all` this run), the refill leg measured on n=4 for the first time, and git16 as the wave's landed-but-blocked seat.
- **DATA:** Tier B = this row's brief (row `t_261214195128f5faaf`, fill4 cycle440, 2026-12-14): 4 landings git15,16,20,33 at hub 2026-12-14T19:45:45-52Z, proofs PASS; filing probe claimed26/todo24/blocked15; zero-open git15,16,20,33; doubles git1,2,9,10,13,14,19,21,24,27,34,40,41,42; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1819 (4 new since 19:41:38Z). Tier C = measured in this clone this run via `git log --all --date=iso-strict` and `--grep=<row id>`: exactly 4 commits in 19:43:25-45Z (`4c225bf` 19:43:30Z, `3877e40` 19:43:33Z, `50e1d8d` 19:43:36Z, `a7ef140` 19:43:39Z; author time = committer time on each; committer offset -05:00, converted), exactly one commit per row id in all refs, one file changed per commit; the two refill rows that have landed since (`0c06987` 20:28:49Z naming row `t_2612141951270119bb`, `0f1ae94` 21:53:49Z naming row `t_2612141951301b3abb`); the git15 refill branch `burst/t_2612141951252bee66` (tip `606b1c1`, no commit yet). Tier D = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) and stdlib `datetime` interval arithmetic. Wave-33 AGENT-PULSE / `claimed_at` / reclaim stamps are **NIC** in this clone (repo-wide `pulse` grep across `burst/`, `superleader/`, `docs/` = 0 hits this run; `find` for a board export returns 0 files - `.superleader/` does not exist in this checkout, measured this run; `notes_of` drops event `at`, `burst/supervisor.py:102-106`). That gap is stated, not filled.
- **PLAN:** (1) stand-down check (slug absent from main; the only history for the path is the abandoned `3a3f00d`, not an ancestor of this branch after the rebase); (2) freeze the wave-33 probe mix and cohort from the brief; (3) measure the 4 landing commits, the sweep span, the commit->window bracket and the duplicate count; (4) decode the 4 refill row ids and measure window-close->filed plus refill->land for the two that landed; (5) score outcome classes incl. B (git16) and censored R-hold; (6) contrast with waves 6/7/9/23/27 and the recorded pulse cohorts; (7) ranked recipe with deciding numbers; (8) brief CHECK, freshness, full suite; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; question/method/results/ranked recipe/limits present; `tools/study_freshness_check.py` exits 0 at reference 2026-12-14; full `python3 -m pytest -q` green; `git status --porcelain` shows only this new file added (the harness `opencode.json` edit is restored to HEAD, never committed); lander FIX answered - branch rebased onto origin/main, the duplicate of git16's landed wave-33 file is not on this branch (DECIDED below).

DECIDED (H05, the lander FIX): rebase this branch onto `origin/main` and land only this row's own new file. The branch previously carried, from the abandoned commit `3a3f00d`, a duplicate of `studies/git16-blocked-seat-recovery-wave33-1214.md` that conflicted with git16's own landed version (`0c06987`, in main) plus wave-33 copies of git15's and git33's files, which belong to their own rows and would re-conflict when those rows land. Main's version of git16's file stands; the two other seats deliver their own files. A branch that is `origin/main` + this one new file cannot conflict at landing.

Stand-down: `git ls-tree HEAD studies/` after the rebase shows `studies/git16-blocked-seat-recovery-wave33-1214.md` exactly once, at main's blob `56a546e` (measured this run). The path `studies/git20-pulse-release-outcomes-wave33-1214.md` has exactly one commit in `--all` - the abandoned `3a3f00d` ("the agent left these changes uncommitted", not an ancestor of this branch). That old version is not reused: it named a different cohort (git11,16,20,24 / fill13 cycle449) and commit shas/times (`39d72505`, `e572c233`, `ef1298b3`, `981e4d90` at 19:45:45-48Z) that do not reproduce in `--all` this run - those shas are the wave-27 commits at 18:13:21-34Z. Every number below is measured this run or cited.

## Question

An AGENT-PULSE `claimed`->`todo` release is the mechanism that lets the next supervisor loop re-claim a row: the seat loop claims only `todo`/`open` (`burst/supervisor.py:38`, `:612-613`), and a refused claim still lets the seat work the row unclaimed (`:612-621`). In wave-33 the seats were emptied by landing, not by a readable pulse stamp: 4 rows landed in one 9 s git sweep and the next probe found all 4 seats zero-open, one of them still blocked. So the release does not by itself say whether the row will be reclaimed by the same seat, taken by another agent, land, or stall.

Question: **on the wave-33 cohort, after the landings that emptied the 4 seats at 2026-12-14T19:45:45-52Z, what actually happened - who landed under their own seat and row id, did anything duplicate, which seats came out clean, how fast was the refill that gave them work again, and which clock decided when the seat had work again?**

One-line answer: **4/4 wave-33 rows landed under their own seat and row id, 0 duplicates and 0 other-agent landings, but only 3/4 seats came out clean: git16 landed and stayed in the blocked list (landed-but-blocked), so a lead should score a release on the landing commit plus next-probe clearance, budget the refill at ~5.6 min (median 335.5 s, n=4 - the slowest fully measured fill yet on this slug), read the hub note 126-142 s after the sweep, and never on the pulse stamp - none exists in this clone.**

## Method

Row sets, time fields and bands (all dates/times UTC, 2026-12-14 unless stated; tiers as in the STUDY note):

- **Set W - wave-33 landing cohort (n=4; B seats + window + M commits + D row ids).** The brief names the 4 seats: git15,16,20,33, landed at hub 2026-12-14T19:45:45-52Z (B). This run matched each seat to the single landing commit that names its row id (M): git33 `4c225bf` 19:43:30Z, git15 `3877e40` 19:43:33Z, git16 `50e1d8d` 19:43:36Z, git20 `a7ef140` 19:43:39Z. Exactly 4 commits in `--all` fall inside 19:43:25-45Z (counted this run), one per seat, so the sweep has no double-landing inside the pass; exactly one commit in all refs names each of the 4 row ids (counted this run). Fields per row: `t(filed)` from the row id (D); `t(commit)` = commit time converted to UTC (M; committer offset -05:00, so an unconverted 14:43:30-39 reading is 5 h wrong, verified this run - author time equals committer time on all 4); `filing->commit` = t(commit)-t(filed) (D); form = study file in the landed diff (M); files changed (M); commits naming that row id in all refs (M); probe outcome from this row's filing probe (B: claimed26/todo24/blocked15; zero-open git15,16,20,33; the blocked 14-seat list includes git16 among the 4; the doubles 14-seat list does not).
- **Set R - zero-open refill chain (n=4 seats; B zero-open + D + M).** All 4 seats were zero-open at the filing probe (B). Their fill4 cycle440 refill rows are measurable for all 4 this run: git15 `t_2612141951252bee66` filed 19:51:25Z (branch `burst/t_2612141951252bee66` exists, tip `606b1c1`, no commit yet - seat attribution by elimination in the fill batch, see L6), git16 `t_2612141951270119bb` filed 19:51:27Z (commit `0c06987` 20:28:49Z names the row id - certain), git20 `t_261214195128f5faaf` filed 19:51:28Z (this row, certain), git33 `t_2612141951301b3abb` filed 19:51:30Z (commit `0f1ae94` 21:53:49Z names the row id - certain). `landing-window-end -> refill-filed` is measured for all 4; `refill-filed -> refill-landed` for the 2 that landed inside this row's turn.
- **Set C - recorded pulse cohorts, context only, never pooled.** C5 = the 2026-12-11T00:40:33-39Z claimed->todo batch, 5 flips in 6 s, seat-matched landed 5/5, median flip->land 5624 s (`studies/pulse-revert-outcomes-1210.md`, 2026-12-11/12). P2 git36 = the 2026-12-14T09:11:52Z pulse, live holder, L-same, pulse->SEEN 321 s, ->LANDED 1332 s (`studies/git36-pulse-to-landed-lag-1214.md`, 2026-12-14). P2 git20 = the 2026-12-14T09:11:45Z pulse, row id NIC, censored (>4601 s to HEAD at wave-9). T4 = the 2026-12-13T12:04:16Z pulse on a silent `todo` row, routed claims at median 818.79 min, 0/4 git-seat claims (`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14).
- **Outcome classes (defined before counting; wave-27 classes):**
  - **L-same:** a landing commit names the row id under the row's own seat.
  - **L-other:** the row lands under another agent/seat.
  - **D (duplicate):** more than one landing commit names the same row id.
  - **U (open):** no landing commit and the seat is not zero-open at the probe.
  - **B (landed-but-blocked):** an L-same landing exists **and** the seat is in the probe's blocked list - a landing that did not recover the seat.
  - **R-hold (landed-and-reoccupied):** an L-same landing exists, the seat is **not** zero-open at the probe and **not** blocked - the seat took other work inside the same cycle.
  - **Recovered:** L-same **and** zero-open at the probe **and** not blocked.
- **Bands:** a landing sweep is a maximal run of commits whose consecutive gaps are < 60 s; wave-33 is one sweep of 4 commits in 9 s; the commit->hub-note bracket is the full pairing range of (hub window, commit span), the convention waves 8/9/23/27 used: [window start - last commit, window end - first commit]; filing cohorts are cut at the row-id hour. Medians are ordinary medians of the stated n; rates are counts with a denominator, never fleet rates.
- **Unscanned scope:** wave-33 AGENT-PULSE and hub `claimed_at`/reclaim stamps; the probe second; the hub LANDED note instant per row (commit time is the landing proxy); the R-hold path (claim vs refill); git15's and this row's refill land outcomes (in flight at this file's commit); live session reads. No board export exists in this clone (`.superleader/` absent, `find` returns 0 files, measured this run).

Mechanism anchors (read 2026-12-14): `AGENT_S = 60*60` (`burst/supervisor.py:34`) bounds one turn; `LIST_STATUS = ('todo','open','claimed')` (`:37`) and `CLAIM_STATUS = ('todo','open')` (`:38`) are why a `claimed`->`todo` flip is exactly a re-claim opportunity, and why a release is only observable on the hub side in this clone; `hub.claim` (`:93-94`) and the 403 path that works unclaimed (`:612-621`); `notes_of` keeps `by` and `note` but drops event `at` (`:102-106`), which is why hub clocks are NIC.

## Results

### Set W - the 4 wave-33 rows, filing to landing (D/M), probe outcome (B)

| Seat | Row id | Filed (D, UTC) | Landing commit (M, UTC) | Filing->commit (min) | Form | Files | Ins | Commits naming row | Probe outcome |
|------|--------|----------------|-------------------------|----------------------|------|-------|-----|--------------------|---------------|
| git33 | t_261214190653ed1e84 | 19:06:53Z | `4c225bf` 19:43:30Z | 36.62 | study | 1 | 236 | 1 | recovered (zero-open, not blocked) |
| git15 | t_26121419064576373e | 19:06:45Z | `3877e40` 19:43:33Z | 36.80 | study | 1 | 203 | 1 | recovered (zero-open, not blocked) |
| git16 | t_2612141906465fe7f1 | 19:06:46Z | `50e1d8d` 19:43:36Z | 36.83 | study | 1 | 222 | 1 | **B** (zero-open + blocked15 list) |
| git20 | t_2612141821137a01ce | 18:21:13Z | `a7ef140` 19:43:39Z | 82.43 | study | 1 | 198 | 1 | recovered (zero-open, not blocked) |

This row's own previous study (wave-27, row `t_2612141821137a01ce`, filed 18:21:13Z in fill8 cycle432) is the git20 row landed here as `a7ef140` at 19:43:39Z - the landing that emptied git20's seat and produced this replacement row.

Aggregates (n=4, D/M): filing->commit **median 36.82 min, range 36.62-82.43 min, spread 2.25x**. Every filing stamp re-derived from its row id this run; every landing time is the commit's committer time in UTC. Three of the 4 rows were filed 25 s apart in fill7 cycle436 (19:06:45-53Z) and land 9 s apart; git20's row was filed 82 min earlier in fill8 cycle432 and lands in the same sweep - filing age does not order landings (waves 6/9/27 read the same).

### The sweep clock and the hub-note bracket (M + B)

| Measure | Wave-33 (this run) | Wave-27 (cited) | Wave-23 (cited) | Wave-9 (cited) | Wave-8 (cited) |
|---------|--------------------|-----------------|-----------------|----------------|----------------|
| Commits in the cohort sweep | **4 in 9 s** (19:43:30-39Z; gaps 3,3,3 s) | 8 in 13 s (18:13:21-34Z) | 3 in 3 s (16:28:12-15Z) | 6 in 18 s (12:28:08-26Z) | 8 in 26 s (12:13:12-38Z) |
| Hub landing window (B) | 19:45:45Z-19:45:52Z | 18:16:10Z-18:16:31Z | 16:30:22Z-16:30:27Z | 12:30:50Z-12:31:02Z | 12:15:54Z-12:16:44Z |
| Commit -> window bracket | **126-142 s** | 156-190 s | 127-135 s | 144-174 s | 136-212 s |
| Filing ages landing in that sweep | 36.62-82.43 min (2.25x) | 97.75-359.50 min (3.68x) | 2.4-254.5 min | 20.57-200.37 min | 20.57-200.37 min |

The hub note trails the sweep by 126-142 s this wave - the lowest note-trail yet on this slug (wave-23's lower bound was 127 s; wave-27: 156-190 s; wave-9: 144-174 s; wave-8: 136-212 s; wave-5 read 139-181 s in `studies/git46-wave5-seat-latency-1214.md`, 2026-12-14). git33's own wave-33 study independently measured a commit->LANDED bracket of 126-142 s (`0f1ae94`, 2026-12-14), which matches this band exactly - an independent replication of both bounds. The 9 s sweep is the second-tightest on this slug after wave-23's 3 s (n=3), and it again lands a filing-age spread (2.25x) inside a sub-10 s window: the landing instant is gated by the sweep, not by the row's age.

### Outcome classes (n=4; brief B + M)

| Class | Definition | n | Rate |
|-------|------------|---:|---:|
| L-same | same-seat landing commit names the row id | 4 | 4/4 = 100% |
| D | more than one commit names the row id | 0 | 0/4 |
| L-other | another agent/seat lands the row | 0 | 0/4 |
| U | no landing and not zero-open at probe | 0 | 0/4 |
| B | landed, but seat in the blocked list at probe | 1 | 1/4 = 25.0% (git16) |
| R-hold | landed, seat back on a row, not blocked | 0 observed | **censored** (see below) |
| Recovered | landed and zero-open and not blocked | 3 | 3/4 = 75.0% (git15, git20, git33) |

Three details a landing-only count hides:

1. **git16 is landed-but-blocked, the single B of this wave.** It landed `50e1d8d` at 19:43:36Z under its own row id `t_2612141906465fe7f1` (proofs PASS) and is in the probe's blocked list at 19:51:28Z (blocked15 rows on 14 seats: git1,2,9,10,13,14,16,19,21,24,27,34,40,42). git16 is zero-open at the probe, so it is B, not R-hold. A landing does not clear a block - the pattern wave-9 saw for git19 and wave-27 for git24 now reads once more for git16. git16 is also the only one of the 14 blocked seats that is **not** in the doubles list (git1,2,9,10,13,14,19,21,24,27,34,40,41,42): 13 of 14 blocked seats are doubles, git16 is not.
2. **The engine refilled the blocked seat anyway.** git16's fill4 refill row `t_2612141951270119bb` was filed at 19:51:27Z, 335 s after the landing window closed - a blocked, zero-open seat still gets its replacement study. "Blocked" therefore does not mean "no work"; it means the HELP original is still held.
3. **R-hold is censored here, not absent.** All 4 seats were zero-open at the probe because their refill rows had just been filed (19:51:25-30Z), so "zero-open at the probe" means "the refill just filed". Whether a seat later self-serves from the todo pool (todo24 at the probe) instead of working its refill row is unobserved at this instant; wave-9's R-hold 2/6 cannot be re-measured here.

### Set R - landing -> refill chain (n=4 seats; B zero-open + D + M; n=4 filing, n=2 land)

| Seat | State at filing probe (B) | Refill row | Refill filed (D, UTC) | Window-end -> filed (s) | Refill landed (M) | Filed -> landed (min) |
|------|---------------------------|------------|-----------------------|-------------------------|-------------------|------------------------|
| git15 | zero-open | `t_2612141951252bee66` | 19:51:25Z | **333** | in flight (branch tip `606b1c1`) | - |
| git16 | zero-open + blocked list | `t_2612141951270119bb` | 19:51:27Z | **335** | `0c06987` 20:28:49Z | 37.37 |
| git20 | zero-open | `t_261214195128f5faaf` (this row) | 19:51:28Z | **336** | this file's commit | - |
| git33 | zero-open | `t_2612141951301b3abb` | 19:51:30Z | **338** | `0f1ae94` 21:53:49Z | 122.32 |

Measured bracket: the landing window closed 19:45:52Z and the 4 refill rows were filed 19:51:25-30Z - **333-338 s (median 335.5 s = 5.59 min) after the window closed**, one fill (fill4 cycle440) for all 4 zero-open seats, filed inside a 5 s row batch (spread 1.02x). This updates wave-27's median 242 s (n=3) and wave-23's 321 s (n=3) upward and wave-9's 695 s (n=1) downward: the refill leg is fill-cycle dependent, not monotonically improving, and wave-33 is the slowest fully measured fill yet while still inside the 4-6 min budget; git20's own filing to its landing cannot be measured inside its own row (self-reference). The two refill rows that have already landed show the second, longer clock a lead must not confuse with the refill leg: 37.37 min (git16) vs 122.32 min (git33), a 3.27x spread on n=2 - again the sweep gates the landing instant, not the filing age.

### Aggregate over the six measured landing cohorts (context, not pooled)

| Cohort | Date | n | L-same | D | Recovered | B | R-hold | Refill median (s, anchor) |
|--------|------|---|--------|---|-----------|---|--------|---------------------------|
| Wave-6 | 2026-12-14 | 13 | 13/13 | 0 | 10/13 (76.9%) | 3/13 | not observed | 33 (probe anchor, n=4) |
| Wave-7 | 2026-12-14 | 12 | 12/12 | 0 | 0/12 (0%) | 12/12 | not observed | - |
| Wave-9 | 2026-12-14 | 6 | 6/6 | 0 | 3/6 (50%) | 1/6 | 2/6 | 695 (n=1) |
| Wave-23 | 2026-12-14 | 3 | 3/3 | 0 | 2/3 (66.7%) | 1/3 | censored | 321 (n=3) |
| Wave-27 | 2026-12-14 | 8 | 8/8 | 0 | 7/8 (87.5%) | 1/8 | censored | 242 (n=3) |
| Wave-33 | 2026-12-14 | 4 | 4/4 | 0 | 3/4 (75.0%) | 1/4 | censored | **335.5 (n=4)** |
| All six | 2026-12-14 | 46 | **46/46 = 100%** | **0/46** | **25/46 = 54.3%** | **19/46 = 41.3%** | 2 observed (wave-9 only) | - |

The pulse stamp is NIC again: no 19:4x-19:5x pulse timestamp exists in this clone (repo-wide `pulse` grep = 0 hits this run), no board export file exists in this checkout (`.superleader/` absent, `find` returns 0 files), and the latest AGENT-PULSE stamp recorded anywhere in `studies/` is the 2026-12-14T09:11:45-52Z pair. Probe counters move against the landing count: claimed26/todo24/blocked15 at 19:51:28Z (tier B) against wave-27's claimed7/todo40/blocked13 at 18:21:13Z and wave-23's claimed4/todo44/blocked13 at 16:35:49Z (both cited) - the claimed pool grew while the todo pool shrank and the blocked stock grew. No mechanism is claimed: the engine's claim accounting is not in this clone (L5).

## Deciding numbers

1. **Same-seat landing is total and duplication is zero, yet recovery is not 100%.**
   4/4 rows landed under their own seat and row id; 0/4 have a second commit naming the row; every landing changed exactly 1 study file (M). But recovered is 3/4. Across the six measured cohorts L-same is 46/46 while recovery spans 0/12 (wave-7) to 10/13 (wave-6) to 3/4 (wave-33): reading a landing as a recovery overcounts by 1.84x overall (46/25) and 1.33x on this wave. The landing field never predicts the recovery field.
2. **git16 is landed-but-blocked: a landing does not clear a block, and a block does not stop the fill.**
   git16 landed `50e1d8d` at 19:43:36Z under its own row id and is in the blocked list at 19:51:28Z, zero-open but never cleared; its fill4 refill row was filed 335 s after the window closed. A blocked seat is its own population - count an escape only when the seat leaves the blocked list - and never read "landed" or even "refilled" as clearance.
3. **The refill is the ~4-6-minute leg, now measured on n=4 with all four rows attributed.**
   Window close 19:45:52Z -> refill rows filed 19:51:25-30Z = 333-338 s, median 335.5 s, one fill, spread 1.02x. This updates wave-27's 242 s (n=3), wave-23's 321 s (n=3) and wave-9's 695 s (n=1); the leg is fill-cycle dependent, so budget 4-6 min from the window close, not a single number.
4. **The sweep owns the landing instant; the hub note trails it 126-142 s.**
   4 commits in 9 s against filing ages 36.62-82.43 min (2.25x spread); bracket 126-142 s (wave-27: 156-190 s; wave-23: 127-135 s; wave-9: 144-174 s; wave-8: 136-212 s), and git33's independent 126-142 s read agrees exactly. A row queued behind a sweep waits for the sweep, not for its age - and a note-side window read is now only ~2 min behind the git evidence.
5. **The pulse stamp is the least informative field, and the board export is absent.**
   No 19:4x-19:5x pulse stamp exists in this clone (0 hits; `.superleader/` absent; `notes_of` drops `at`), and the latest pulse stamp recorded in any study is the 09:11:45-52Z pair. The two-field record (landed commit + probe clearance) classifies all 4 rows; the pulse alone would classify none. The second clock is already visible on n=2 (refill filed -> refill landed 37.4 vs 122.3 min), so a lead who reads the 4-6 min refill leg as the whole cycle will be wrong by up to ~2 h.

## Ranked recipe: reading a claimed->todo release outcome (first = do first; winner named)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Totals /25; ties break on G.

| Rank | Rule | G | M | D | C | N | Total |
|------|------|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Score every release on two fields - (a) landed = a same-seat commit naming the row id; (b) cleared = zero-open AND absent from the blocked list at the next probe - and report three outcomes separately: recovered, B (landed-but-blocked), R-hold (landed-and-reoccupied). Never call a landing a recovery.** Deciding numbers: wave-33 L-same 4/4, D 0/4, recovered 3/4; B 1/4 (git16); R-hold censored, not absent. L-same is 46/46 across six cohorts while recovery spans 0/12 to 10/13 to 3/4 (25/46 overall), so the two fields carry different information and only the pair classifies a row. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Treat a blocked seat as its own population: count an escape only when the seat leaves the blocked list, and never read a landing or a refill as clearance - but do expect the fill.** Deciding numbers: git16 landed `50e1d8d` at 19:43:36Z, is zero-open + in the blocked list at 19:51:28Z, never cleared, and still got refill row `t_2612141951270119bb` 335 s after the window; git16 is the only one of the 14 blocked seats that is not a double. Third independent seat after wave-9's git19 and wave-27's git24. | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Budget a zero-open seat's refill at 4-6 min from the hub window close, one fill for all emptied seats - and let the seat self-serve from the todo pool instead of waiting.** Deciding numbers: window close 19:45:52Z -> refills filed 19:51:25-30Z = 333-338 s, median 335.5 s (n=4, one fill, spread 1.02x), vs wave-27's 242 s (n=3), wave-23's 321 s (n=3) and wave-9's 695 s (n=1): fill-cycle dependent, so a budget not a point; todo24 waited at the probe. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Read the landing instant from the sweep and the hub note 126-142 s after the commits; never read filing->commit as seat speed, and never read the 4-6 min refill leg as the whole cycle.** Deciding numbers: 4 commits in 9 s vs filing ages 36.62-82.43 min (2.25x); bracket 126-142 s (wave-27 156-190 s, wave-23 127-135 s, wave-9 144-174 s, wave-8 136-212 s), git33's independent 126-142 s; refill filed -> refill landed already spans 37.4 vs 122.3 min (n=2). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Log per row: pulse_at, pre-flip status, holder-live verdict, reclaim_at, commit_at, refill_at, refill_landed_at and next-probe state; join on row id.** Deciding numbers: wave-33 pulse/reclaim stamps are NIC again (0 grep hits; `.superleader/` absent this run; `notes_of` drops `at`), so the R-hold path (claim vs refill), git15's and this row's refill land outcomes and the probe second are unobservable; the two-clock spread (4-6 min vs 37-122 min) is only visible on n=2 and needs the log to become a count. | 5 | 5 | 3 | 4 | 4 | **21** |
| 6 (REJECTED) | **Count the landing window as seats freed, or auto-reassign on the pulse stamp.** Deciding numbers against: 4 landed, 3 clean (1.33x overcount on this wave; 1.84x across the six cohorts); git16 landed, was refilled and stayed blocked; a pulse stamp is NIC, and auto-reassign risks two holders on one row (flip/re-claim is mechanical, `burst/supervisor.py:38,612-613`). | 1 | 2 | 3 | 5 | 1 | **12** |

**Winner: rule 1.** It is the only rule that separates "landed" from "recovered" before the next wave spends anything, and wave-33 keeps it at 100% L-same against 75% recovery. Rule 2 ties it on 24: a blocked seat is its own population, and git16 landed without clearing - while still being refilled - is the deciding evidence. Rule 3 turns the refill into a budget (median 335.5 s, n=4) instead of an anecdote (695 s, n=1); rule 4 stops the lead from reading a stale note window or a filing age as the landing instant, and from reading the 4-6 min leg as the whole cycle; rule 5 makes the next measurement a count instead of a harvest. Falsifiable check for the winner pair: on the next wave, if seats that land a same-seat commit are zero-open-clean at the next probe far more often than 3/4, the three-way split can be collapsed; and if a blocked seat that lands clears its block even once (git16 has not, across this landing; git19 and git24 did not either), rule 2 relaxes - if the pattern repeats, both rules are confirmed and the landing-as-recovery overcount is structural.

## Limits and unscanned scope

- **L1. Wave-33 pulse stamps are NIC.** No 2026-12-14 pulse timestamp in the 19:4x-19:5x window exists in this clone (repo-wide `pulse` grep across `burst/`, `superleader/`, `docs/` = 0 hits this run); `.superleader/` does not exist in this checkout, so no local board export exists either (`find` for `board.db` returns 0 files, measured this run - a stricter statement than wave-27's "board.db exists with 0 rows"); the brief supplies the landing window and the filing probe lists only; and the latest AGENT-PULSE stamp recorded anywhere in `studies/` is the 2026-12-14T09:11:45-52Z pair. This study measures the outcome side and uses the probe's zero-open list as the recorded release-side state; it does not claim a pulse time for any of the 4 rows.
- **L2. n=4, one cohort, landed-only.** 4 is a count of landings, not a fleet rate; there is no control group, and the R-hold class is censored at this file's commit rather than observed, so no R-hold rate is quoted for wave-33.
- **L3. Row-id decode is a tier-D assumption.** Filing times come from the first 12 digits after `t_`. The decodes reproduce the fill batches (git15/16/33 filed 19:06:45-53Z in fill7 cycle436; git20 filed 18:21:13Z in fill8 cycle432; the 4 refills filed 19:51:25-30Z). A mis-decoded id would move a delta, never the landing/outcome counts.
- **L4. Landing proxy.** Commit time (M) is the landing instant; the hub LANDED note time per row is NIC. The brief's window (19:45:45-52Z) sits 126-142 s after the measured commits (19:43:30-39Z); window statements are approximate, commit deltas exact.
- **L5. Probe lists are tier B at this row's filing (19:51:28Z, D).** The claimed26/todo24/blocked15 counts and the doubles/blocked lists are quoted as relayed, not re-measured; the refill filings (19:51:25-30Z) straddle that instant, so a seat's "zero-open" reading is the post-fill state; a live board read is unavailable here. The claimed/todo trend quoted is therefore a relay of tier-B readings, not a measurement of claim flow.
- **L6. Refill seat attribution.** git16 (`t_2612141951270119bb`, landed `0c06987`), git33 (`t_2612141951301b3abb`, landed `0f1ae94`) and git20 (this row) are certain - a commit or this row names each. git15's (`t_2612141951252bee66`, branch `burst/t_2612141951252bee66`, tip `606b1c1`, no commit yet) is attributed by elimination: it is the only fill4 row id in the 19:51:25-30Z batch not otherwise named, and the batch order matches the brief's seat order (git15,16,20,33 -> 25,27,28,30Z). No commit names git15's refill row yet, so its seat attribution is the weakest link in Set R.
- **L7. Sibling scopes.** `studies/git16-blocked-seat-recovery-wave33-1214.md` (`0c06987`, landed in main) owns blocked-seat recovery; `studies/git33-fix-landed-recovery-wave33-1214.md` (`0f1ae94`, on `origin/burst/t_2612141951301b3abb`) owns FIX->LANDED recovery (0/4 FIX rounds evidenced, bracket 126-142 s); `studies/git15-seat-claim-age-distribution-wave33-1214.md` owns seat-claim-age (in flight); wave-27's siblings own claimed->land cycle time, READY->LAND speed, squash/share, verdict ordering and verdict cluster timing. The wave-33 landing commits and row ids are read once here (tier C) and cited, not re-derived. This file's facet (release -> refill -> outcome) is distinct and not duplicated.
- **L8. Form and cohort are fully confounded.** All 4 rows are study-form, so no form/speed claim is possible; the three cycle436 filings land 9 s apart from the one cycle432 filing, which already bounds any filing-age effect at the sweep scale.
- Fleet repo only; one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days, method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|--------|------|-------|----------|
| S1 | This row's brief (`t_261214195128f5faaf`, SL-GOAL fill4 cycle440): 4 landings git15,16,20,33 at hub 2026-12-14T19:45:45-52Z, proofs PASS; filing probe claimed26/todo24/blocked15; zero-open git15,16,20,33; doubles git1,2,9,10,13,14,19,21,24,27,34,40,41,42; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1819 (4 new since 19:41:38Z) | 2026-12-14 | data (0 d) | Set W row set, probe outcome classes, refill allocation, scoped landed |
| S2 | Measured this run: `git log --all --date=iso-strict` of the 4 wave-33 landing commits (`4c225bf` 19:43:30Z, `3877e40` 19:43:33Z, `50e1d8d` 19:43:36Z, `a7ef140` 19:43:39Z; author time = committer time; offset -05:00 converted; 1 file and 198-236 insertions each); exactly 4 commits in `--all` inside 19:43:25-45Z; `--grep` per row id returns exactly 1 commit each (`t_261214190653ed1e84`, `t_26121419064576373e`, `t_2612141906465fe7f1`, `t_2612141821137a01ce`); row-id filing decodes for all 4 rows | 2026-12-14 | tool (0 d) | Landing instants, form, files, duplicate count, brackets |
| S3 | Measured this run: fill4 refill rows - `0c06987` (20:28:49Z) names `t_2612141951270119bb`; `0f1ae94` (21:53:49Z) names `t_2612141951301b3abb`; branch `burst/t_2612141951252bee66` tip `606b1c1` (git15, no commit); this row `t_261214195128f5faaf`; repo-wide `pulse` grep = 0 hits; `.superleader/` absent, `find` for a board export = 0 files | 2026-12-14 | tool (0 d) | Refill rows, refill->land legs, NIC bounds |
| S4 | `studies/git20-pulse-release-outcomes-wave27-1214.md` (this seat, landed as `a7ef140` 19:43:39Z this run, 2026-12-14): wave-27 L-same 8/8, D 0/8, recovered 7/8, B 1/8 (git24), refill median 242 s (n=3), sweep 13 s, bracket 156-190 s; class definitions L-same/D/L-other/U/B/R-hold/recovered | 2026-12-14 | tool (0 d) | Wave-27 cohort contrast, class definitions, refill anchor |
| S5 | `studies/git25-pulse-release-outcomes-wave9-1214.md` (2026-12-14): wave-9 6 commits in 18 s vs hub window 12:30:50-12:31:02Z (bracket 144-174 s); L-same 6/6, D 0/6, recovered 3/6, B 1/6 (git19), R-hold 2/6; refill 695 s (n=1) | 2026-12-14 | tool (0 d) | Wave-9 cohort contrast, bracket, R-hold |
| S6 | `studies/git25-pulse-release-outcomes-wave6-1214.md` (2026-12-14): wave-6 L-same 13/13, recovered 10/13, B 3/13; refill 30-36 s, median 33 s (n=4, probe anchor) | 2026-12-14 | tool (0 d) | Wave-6 contrast, refill anchor (different anchor, not comparable) |
| S7 | `studies/git20-pulse-release-outcomes-wave7-1214.md` (2026-12-14): wave-7 L-same 12/12, recovered 0/12, B 12/12 | 2026-12-14 | tool (0 d) | Wave-7 contrast (this seat's own predecessor row) |
| S8 | `studies/git20-pulse-release-outcomes-wave23-1214.md` (2026-12-14): wave-23 L-same 3/3, recovered 2/3, B 1/3 (git19), refill median 321 s (n=3), sweep 3 s, bracket 127-135 s | 2026-12-14 | tool (0 d) | Wave-23 cohort contrast, refill anchor |
| S9 | `studies/git33-fix-landed-recovery-wave33-1214.md` (commit `0f1ae94` 21:53:49Z on `origin/burst/t_2612141951301b3abb`, 2026-12-14): 0/4 FIX rounds evidenced (one commit, one file each), commit->LANDED bracket 126-142 s | 2026-12-14 | tool (0 d) | Sibling FIX->LANDED facet, independent bracket check |
| S10 | `studies/git16-blocked-seat-recovery-wave33-1214.md` (commit `0c06987` 20:28:49Z, in main, 2026-12-14): git16's own wave-33 blocked-seat recovery study; main's version stands after this branch's rebase | 2026-12-14 | tool (0 d) | Sibling blocked-recovery facet; lander-FIX boundary |
| S11 | `studies/pulse-revert-outcomes-1210.md`: five claimed->todo flips 2026-12-11T00:40:33Z-00:40:39Z, seat-matched landed 5/5, median flip->land 5624 s, 87.9% burst-off; scan 2026-12-12 | 2026-12-11 / 12 | tool (3 d) | C5 cohort |
| S12 | `studies/git36-pulse-to-landed-lag-1214.md`: git36 pulse 09:11:52Z -> SEEN 321 s -> LANDED 1332 s; git20 leg censored >4601 s to HEAD, row id NIC | 2026-12-14 | tool (0 d) | P2 cohort, censoring boundary |
| S13 | `studies/git32-pulse-claim-lag-1214.md`: 2026-12-13T12:04:16Z pulse on a silent todo row, routed claims median 818.79 min, 0/4 git-seat claims | 2026-12-14 | tool (0 d) | T4 cohort, pre-state contrast |
| S14 | `studies/git46-wave5-seat-latency-1214.md`: wave-5 commit->LANDED bracket 139-181 s (n=4) | 2026-12-14 | tool (0 d) | Fifth bracket point |
| S15 | `burst/supervisor.py:34` (AGENT_S 3600 s), `:37-38` (LIST_STATUS incl. claimed; CLAIM_STATUS todo/open), `:93-94` (hub.claim), `:102-106` (notes_of drops `at`), `:612-621` (works unclaimed on 403); repo-wide `pulse` grep across `burst/`, `superleader/`, `docs/` = 0 hits this run | 2026-12-09 / 14 | tool (5 d) | Mechanism, NIC boundary |

In-threshold tally: 15 dated sources, 2026-12-09 to 2026-12-14 (all within 60 days for tool and data sources). Proven math (flagged, not counted): ordinary medians/ratios of stated n, stdlib `datetime` interval arithmetic, row-id decoding - all recomputed this run.

## CHECK

Brief CHECK: `test -f studies/git20-pulse-release-outcomes-wave33-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-pulse-release-outcomes-wave33-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git20-pulse-release-outcomes-wave33-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git20-pulse-release-outcomes-wave33-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git20-pulse-release-outcomes-wave33-1214.md (new, this file only)

## CHECK output

- `test -f studies/git20-pulse-release-outcomes-wave33-1214.md` -> OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-pulse-release-outcomes-wave33-1214.md` -> 41 (exit 0, >= 5 required; 15 dated source rows plus dated stamps throughout).
- `python3 tools/study_freshness_check.py studies/git20-pulse-release-outcomes-wave33-1214.md --today 2026-12-14` -> exit 0: "dated=28 oldest=2026-12-09 reference=2026-12-14", no STALE line.
- `python3 -m pytest -q` -> 5727 passed, 4 skipped, 409 xfailed in 78.39s (0:01:18) (full suite green; this row adds no code).
- `git status --porcelain` -> only this new study file after the harness `opencode.json` edit is restored to HEAD (never staged).