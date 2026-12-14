# SL-GOAL study: git20 pulse-release-outcomes-wave27 - AGENT-PULSE claimed->todo releases -> reclaim/land outcomes on the wave-27 cohort (fill8 cycle432)

Slug: `git20-pulse-release-outcomes-wave27-1214` · Seat: git20 · Row: `t_2612141821137a01ce` (SL-GOAL fill8 cycle432, filed 2026-12-14T18:21:13Z by row-id decode, tier D) · Study date: 2026-12-14 ·
Subject: the wave-27 cohort - the 8 rows that emptied 8 seats when they landed at 2026-12-14T18:16:10-31Z (git11,20,24,26,32,43,46,49; proofs PASS) - and the reclaim/land outcome at this row's filing probe (claimed7/todo40/blocked13; zero-open git11,20,24,26,32,43,46,49). This row's own previous study (wave-23, `t_26121416354964cd14`) was itself landed inside this batch as commit `e572c23` at 18:13:34Z.

Scope boundary vs siblings (all 2026-12-14, same fill8 cycle432): git11 owns claimed->land cycle time (`git11-claimed-to-land-cycle-time-wave27-1214`, committed 021b961 at 19:14:26Z), git26 owns squash/share (`git26-squash-share-wave27-1214`, committed 13f732f at 18:58:53Z), git24 owns READY->LAND speed, git32 owns FIX->LANDED recovery, git43 owns verdict ordering, git46 owns FIX->READY->LANDED paths, git49 owns verdict cluster timing. The wave-27 landings are cited as the cohort; each sibling's facet is not duplicated here. This file owns only the wave-27 release -> refill(reclaim) -> land-outcome accounting of the 8-seat cohort.

FILES: studies/git20-pulse-release-outcomes-wave27-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file answering the fill8 cycle432 git20 allocation: after the wave-27 landings emptied 8 seats at 2026-12-14T18:16:10-31Z, what actually happened - who landed under their own seat and row id, did anything duplicate, which seats came out clean (zero-open, not blocked) vs landed-but-blocked, how fast did the engine refill the emptied seats, and which clock (sweep, hub note, or refill) decides what a lead should expect? Done-when: question; method (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with deciding numbers and a named winner; limits/unscanned scope; >=5 dated citations; only this new file in the committed diff; full suite green.
- **BEST:** Reuse-after-audit, gap-only. The release->outcome method and the outcome classes (L-same, D, L-other, U, B, R-hold, recovered) are owned by `studies/git20-pulse-release-outcomes-wave23-1214.md` (this seat, 2026-12-14: L-same 3/3, recovered 2/3, B 1/3 git19, refill median 321 s n=3). The pulse pre-state cohorts are owned by `studies/pulse-revert-outcomes-1210.md` (2026-12-11/12: five claimed->todo flips, seat-matched landed 5/5), `studies/git36-pulse-to-landed-lag-1214.md` (2026-12-14: P2 git36 pulse->SEEN 321 s, ->LANDED 1332 s), and `studies/git32-pulse-claim-lag-1214.md` (2026-12-14: T4 silent-todo routed claims median 818.79 min, 0/4 git-seat claims). The wave-9 and wave-6 cohort cuts are `studies/git25-pulse-release-outcomes-wave9-1214.md` (2026-12-14: L-same 6/6, recovered 3/6, B 1/6, refill 695 s n=1) and `studies/git25-pulse-release-outcomes-wave6-1214.md` (2026-12-14: L-same 13/13, recovered 10/13, B 3/13, refill 33 s n=4). The wave-7 cut is `studies/git20-pulse-release-outcomes-wave7-1214.md` (2026-12-14: L-same 12/12, recovered 0/12, B 12/12). Gap owned here: the wave-27 cohort itself (n=8, first fully measured landing set with all 8 row ids and commits in `--all`), the refill leg measured on n=3 at a 242s median (faster than wave-23's 321s), and git24 as the single landed-but-blocked seat of this wave.
- **DATA:** Tier B = this row's brief (8 landings git11,20,24,26,32,43,46,49 at hub 2026-12-14T18:16:10-31Z, proofs PASS; filing probe claimed7/todo40/blocked13; zero-open git11,20,24,26,32,43,46,49; doubles git1,2,9,10,13,14,16,19,21,27,40,41,42; blocked13 git1,2,9,10,13,14,16,19,21,24,27,40,42; scoped landed >=1786, 8 new since 18:11:38Z). Tier C = measured in this clone this run via `git log --all --date=iso-strict` and `--grep=<row id>`: exactly 8 landing commits in 2026-12-14T18:13:21Z-18:13:34Z (13 s sweep), one per seat, one study file per commit, all ancestors of `origin/main` tip `e572c23` (this branch's HEAD, committer 18:13:34Z); row-id filing decodes (tier D) for all 8 rows. Tier D = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) and stdlib `datetime` interval arithmetic. Wave-27 AGENT-PULSE / `claimed_at` / reclaim stamps are **NIC** in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`; repo-wide grep for `pulse` across `burst/`, `superleader/`, `docs/` returns 0 hits); `.superleader/board.db` exists but its `rows` table is empty (0 rows, measured this run). That gap is stated, not filled.
- **PLAN:** (1) stand-down check (slug absent, 0 prior commits for this file); (2) tabulate the 8 wave-27 rows: row id -> seat -> filing (D) -> landing commit (M) -> filing->commit -> probe outcome class; (3) score outcome classes incl. B (git24, zero-open + blocked13) and censored R-hold; (4) measure the refill chain for the 3 zero-open seats whose refill rows exist as branches (git11 18:21:11Z, git20 18:21:13Z this row, git26 18:21:16Z) against wave-23's 321s and wave-9's 695s; (5) compute the sweep span and commit->hub-note bracket; (6) contrast with the recorded pulse cohorts (C5/P2/T4/wave-6/wave-7/wave-9); (7) ranked recipe with deciding numbers; (8) brief CHECK, freshness, full suite; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; question/method/results/ranked recipe/limits present; `tools/study_freshness_check.py` exits 0 at reference 2026-12-14; full `python3 -m pytest -q` green; `git status --porcelain` shows only this new file added (pre-existing harness `opencode.json` edit restored and never committed).

Stand-down: `git log --all --oneline -- studies/git20-pulse-release-outcomes-wave27-1214.md` returned 0 lines and the path is absent before the first write (measured 2026-12-14, this run). `tools/test_study_door.py` is absent in this checkout (`tools/` holds `study_freshness_check.py` only, measured this run), so no door pass is claimed and the 5-part note ships inside the deliverable, as in the wave-6/wave-7/wave-9/wave-23 precedents. Gap-only vs siblings: the wave-27 landing commits and row ids are read once here (tier C, my own `git log --all` measurement) and cited, not re-derived, in the sibling studies; this file's facet (release -> refill -> outcome) is distinct from git11's cycle time, git26's squash/share, git24's READY->LAND, git32's FIX->LANDED, git43's verdict ordering, git46's FIX->READY->LANDED, and git49's verdict cluster timing.

## Question

An AGENT-PULSE `claimed`->`todo` release is the mechanism that lets the next supervisor loop re-claim a row: the seat loop claims only `todo`/`open` (`burst/supervisor.py:38`, `:612-613`), and a refused claim still lets the seat work the row unclaimed (`:612-621`). In wave-27 the seats were emptied by landing, not by a readable pulse stamp: 8 rows landed in one 13 s git sweep and the next probe found all 8 seats zero-open, one of them still blocked. So the release does not by itself say whether the row will be reclaimed by the same seat, taken by another agent, land, or stall.

Question: **on the wave-27 cohort, after the landings that emptied the 8 seats at 2026-12-14T18:16:10-31Z, what actually happened - who landed under their own seat and row id, did anything duplicate, which seats came out clean, how fast was the refill that gave them work again, and which clock decided when the seat had work again?**

One-line answer: **8/8 wave-27 rows landed under their own seat and row id, 0 duplicates and 0 other-agent landings, but only 7/8 seats came out clean: git24 landed its row and stayed in blocked13 (zero-open + blocked13), so a lead should score a release on the landing commit plus next-probe clearance, budget the refill at ~4 min (median 242 s, n=3, one engine fill), and never on the pulse stamp - none exists in this clone.**

## Method

Row sets, time fields and bands (all dates/times UTC, 2026-12-14 unless stated; tiers as in the STUDY note):

- **Set W - wave-27 landing cohort (n=8; B seats + window + M commits + D row ids).** The brief names the 8 seats: git11,20,24,26,32,43,46,49, landed at hub 2026-12-14T18:16:10-31Z (B). This run matched each seat to the single landing commit that names its row id (M): git46 `ef1298b3` 18:13:21Z, git24 `39d72505` 18:13:22Z, git26 `b751c51a` 18:13:24Z, git11 `425f6209` 18:13:26Z, git49 `981e4d90` 18:13:29Z, git32 `2b3f437d` 18:13:30Z, git43 `97e30670` 18:13:32Z, git20 `e572c233` 18:13:34Z. Exactly 8 commits in `--all` fall inside 18:13:21-34Z (counted this run), one per seat, so the sweep has no double-landing inside the pass. Fields per row: `t(filed)` from the row id (D); `t(commit)` = commit time converted to UTC (M; committer offset -05:00, so an unconverted 13:13:21-34 reading is 5 h wrong, verified this run); `filing->commit` = t(commit)-t(filed) (D); form = study file in the landed diff (M); files changed (M); commits naming that row id in all refs (M); probe outcome from this row's filing probe (B: claimed7/todo40/blocked13; zero-open git11,20,24,26,32,43,46,49; blocked13 includes git24 among the 8).
- **Set R - zero-open refill chain (n=8 seats; B zero-open + D + M).** All 8 seats were zero-open at the filing probe (B). Their fill8 cycle432 refill rows are measurable where they exist as branches: `t_261214182111dd07d4` filed 18:21:11Z is git11's (branch exists), `t_2612141821137a01ce` filed 18:21:13Z is git20's (this row, certain), `t_261214182116d6bc7a` filed 18:21:16Z is git26's (commit `13f732f` in `--all`, no local branch). The other 5 refill row ids (git24, git32, git43, git46, git49) are not in branches or `--all` at filing time (NIC). `landing-window-end -> refill-filed` is measured for the 3 available refill rows; the fill-level bracket is reported for all 3.
- **Set C - recorded pulse cohorts, context only, never pooled.** C5 = the 2026-12-11T00:40:33-39Z claimed->todo batch, 5 flips in 6 s, seat-matched landed 5/5, median flip->land 5624 s (`studies/pulse-revert-outcomes-1210.md`, 2026-12-11/12). P2 git36 = the 2026-12-14T09:11:52Z pulse, live holder, L-same, pulse->SEEN 321 s, ->LANDED 1332 s (`studies/git36-pulse-to-landed-lag-1214.md`, 2026-12-14). P2 git20 = the 2026-12-14T09:11:45Z pulse, row id NIC, censored (>4601 s to HEAD at wave-9). T4 = the 2026-12-13T12:04:16Z pulse on a silent `todo` row, routed claims at median 818.79 min, 0/4 git-seat claims (`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14).
- **Outcome classes (defined before counting; wave-23 classes, wave-9 classes):**
  - **L-same:** a landing commit names the row id under the row's own seat.
  - **L-other:** the row lands under another agent/seat.
  - **D (duplicate):** more than one landing commit names the same row id.
  - **U (open):** no landing commit and the seat is not zero-open at the probe.
  - **B (landed-but-blocked):** an L-same landing exists **and** the seat is in the probe's blocked list - a landing that did not recover the seat.
  - **R-hold (landed-and-reoccupied):** an L-same landing exists, the seat is **not** zero-open at the probe and **not** blocked - the seat took other work inside the same cycle.
  - **Recovered:** L-same **and** zero-open at the probe **and** not blocked.
- **Bands:** a landing sweep is a maximal run of commits whose consecutive gaps are < 60 s; wave-27 is one sweep of 8 commits in 13 s; the commit->hub-note bracket is the full pairing range of (hub window, commit span), the convention waves 8/9/23 used; filing cohorts are cut at the row-id hour. Medians are ordinary medians of the stated n; rates are counts with a denominator, never fleet rates.
- **Unscanned scope:** wave-27 AGENT-PULSE and hub `claimed_at`/reclaim stamps; the probe second; the hub LANDED note instant per row (commit time is the landing proxy); the R-hold path (claim vs refill); the 5 unbranched refill rows and their land outcomes (in flight at this row's commit); live session reads. No board export exists in this clone (`.superleader/board.db` rows table empty, 0 rows, measured this run).

Mechanism anchors (read 2026-12-14): `AGENT_S = 60*60` (`burst/supervisor.py:34`) bounds one turn; `LIST_STATUS = ('todo','open','claimed')` (`:37`) and `CLAIM_STATUS = ('todo','open')` (`:38`) are why a `claimed`->`todo` flip is exactly a re-claim opportunity, and why a release is only observable on the hub side in this clone; `hub.claim` (`:93`, `:614`) and the 403 path that works unclaimed (`:612-621`); `notes_of` keeps `by` and `note` but drops event `at` (`:102-106`), which is why hub clocks are NIC.

## Results

### Set W - the 8 wave-27 rows, filing to landing (D/M), probe outcome (B)

| Seat | Row id | Filed (D, UTC) | Landing commit (M, UTC) | Filing->commit (min) | Form | Files | Commits naming row | Probe outcome |
|------|--------|----------------|-------------------------|----------------------|------|-------|--------------------|---------------|
| git24 | t_2612141213522ba007 | 12:13:52Z | 39d72505 18:13:22Z | 359.50 | study | 1 | 1 | **B** (zero-open + blocked13) |
| git46 | t_2612141214002419f6 | 12:14:00Z | ef1298b3 18:13:21Z | 359.35 | study | 1 | 1 | recovered (zero-open, not blocked) |
| git49 | t_261214131120813b49 | 13:11:20Z | 981e4d90 18:13:29Z | 302.15 | study | 1 | 1 | recovered |
| git32 | t_26121413403841392c | 13:40:38Z | 2b3f437d 18:13:30Z | 272.87 | study | 1 | 1 | recovered |
| git11 | t_2612141422306a73d6 | 14:22:30Z | 425f6209 18:13:26Z | 230.93 | study | 1 | 1 | recovered |
| git43 | t_261214144037d55930 | 14:40:37Z | 97e30670 18:13:32Z | 212.92 | study | 1 | 1 | recovered |
| git26 | t_2612141540377b13bb | 15:40:37Z | b751c51a 18:13:24Z | 152.78 | study | 1 | 1 | recovered |
| git20 | t_26121416354964cd14 | 16:35:49Z | e572c233 18:13:34Z | 97.75 | study | 1 | 1 | recovered |

Aggregates (n=8, D/M): filing->commit **median 221.92 min, range 97.75-359.50 min, spread 3.68x**. Every filing stamp re-derived from its row id this run; every landing time is the merge commit's committer time in UTC. The cohort splits into filing groups that land in the *same* sweep: early filings (git24/git46, 12:13-14Z) and late filings (git20, 16:35Z) land 13 s apart - filing age does not order landings (wave-6/9/23 read the same). This row's own previous study (wave-23, filed 16:35:49Z) is the git20 row landed here as `e572c233` at 18:13:34Z - the landing that emptied git20's seat and produced this replacement row.

### The sweep clock and the hub-note bracket (M + B)

| Measure | Wave-27 (this run) | Wave-23 (cited) | Wave-9 (cited) | Wave-8 (cited) |
|---------|--------------------|-----------------|----------------|----------------|
| Commits in the cohort sweep | **8 in 13 s** (18:13:21-18:13:34Z; gaps 1,2,2,3,1,2,2 s) | 3 in 3 s (16:28:12-15Z) | 6 in 18 s (12:28:08-12:28:26Z) | 8 in 26 s (12:13:12-12:13:38Z) |
| Hub landing window (B) | 18:16:10Z-18:16:31Z | 16:30:22Z-16:30:27Z | 12:30:50Z-12:31:02Z | 12:15:54Z-12:16:44Z |
| Commit -> window bracket | **156-190 s** (ordered pairing) | 127-135 s | 144-174 s | 136-212 s |
| Filing ages landing in that sweep | 97.75-359.50 min (3.68x) | 13539-15271 s (1.13x) | 1231-11319 s (9.2x) | 20.57-200.37 min |

The hub note trails the commit by ~2.6-3.2 min in all three waves (156-190 s, 127-135 s, 144-174 s; wave-5 read 139-181 s in `studies/git46-wave5-seat-latency-1214.md`, 2026-12-14), and the sweep again lands a wide filing-age spread inside a sub-30 s window: the landing instant is gated by the sweep, not by the row's age. The 13 s sweep is the tightest yet on this slug (wave-23: 3 s on n=3; wave-8: 26 s on n=8).

### Outcome classes (n=8; brief B + M)

| Class | Definition | n | Rate |
|-------|------------|---:|---:|
| L-same | same-seat landing commit names the row id | 8 | 8/8 = 100% |
| D | more than one commit names the row id | 0 | 0/8 |
| L-other | another agent/seat lands the row | 0 | 0/8 |
| U | no landing and not zero-open at probe | 0 | 0/8 |
| B | landed, but seat in blocked13 at probe | 1 | 1/8 = 12.5% (git24) |
| R-hold | landed, seat back on a row, not blocked | 0 observed | **censored** (see below) |
| Recovered | landed and zero-open and not blocked | 7 | 7/8 = 87.5% (git11,20,26,32,43,46,49) |

Three details a landing-only count hides:

1. **git24 is landed-but-blocked, the single B of this wave.** It landed `39d72505` at 18:13:22Z under its own row id `t_2612141213522ba007` (proofs PASS) and is in blocked13 at the 18:21:13Z probe (blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42). git24 is also zero-open at the probe, so it is B, not R-hold. A landing does not clear a block - the same standing pattern wave-9 saw for git19 (blocked across two landings ~4 h apart) now appears once for git24 in wave-27.
2. **R-hold is censored here, not absent.** All 8 seats were zero-open at the probe because their refill rows had just been filed (18:21:11-16Z), so "zero-open at the probe" means "the refill just filed". Whether a seat later self-serves from the todo pool (40 rows at the probe) instead of working its refill row is unobserved at this instant; wave-9's R-hold 2/6 cannot be re-measured here.
3. **The probe counts move against the landing count.** claimed7/todo40/blocked13 at 18:21:13Z against claimed4/todo44/blocked13 at the wave-23 probe (16:35:49Z) and claimed20/todo32/blocked11 at 10:33:02Z (tier B, quoted as relayed): the claimed pool grew 4 -> 7 while the todo pool shrank 44 -> 40, and blocked held at 13. No mechanism is claimed - the engine's claim accounting is not in this clone (L5).

### Set R - landing -> refill chain (n=8 seats; B zero-open + D + M; n=3 measured)

| Seat | State at filing probe (B) | Refill row | Refill filed (D) | Window-end -> filed (s) |
|------|---------------------------|------------|------------------|-------------------------|
| git11 | zero-open | `t_261214182111dd07d4` | 18:21:11Z | **240** |
| git20 | zero-open | `t_2612141821137a01ce` (this row) | 18:21:13Z | **242** |
| git26 | zero-open | `t_261214182116d6bc7a` | 18:21:16Z | **245** |
| git24 | zero-open + blocked13 | NIC (not branched at filing) | - | - |
| git32 | zero-open | NIC | - | - |
| git43 | zero-open | NIC | - | - |
| git46 | zero-open | NIC | - | - |
| git49 | zero-open | NIC | - | - |

Measured bracket: the landing window closed 18:16:31Z and the three available refill rows were filed 18:21:11-16Z - **240-245 s (median 242 s = 4.03 min) after the window closed**, one fill (fill8 cycle422) for the three measurable zero-open seats. git20's own commit (18:13:34Z) to its refill filing (18:21:13Z) is 219 s. This updates wave-23's median 321 s (n=3, window anchor) downward and wave-9's 695 s (n=1) further; wave-6's 33 s (probe anchor) is on a different anchor and not comparable. The 5 unmeasured refill rows are NIC at this row's commit; the next wave can attribute them once their branches appear.

### Contrast with the recorded pulse cohorts (context, not pooled)

| Cohort | Pre-state | n | Outcome | Deciding lag |
|--------|-----------|---|---------|--------------|
| C5 (2026-12-11T00:40:33-39Z) | claimed, released | 5 | seat-matched landed 5/5 | flip->land median 5624 s; 87.9% burst-off |
| P2 git36 (2026-12-14T09:11:52Z) | claimed, live holder | 1 | L-same | pulse->SEEN 321 s; ->LANDED 1332 s |
| P2 git20 (2026-12-14T09:11:45Z) | claimed, row id NIC | 1 | censored | >4601 s to HEAD at wave-9; still unscanned |
| T4 (2026-12-13T12:04:16Z) | todo, silent | 4 | routed claims (0/4 git) | pulse->claim median 818.79 min |
| Wave-6 (2026-12-14) | zero-open/blocked seats refilled | 13 | L-same 13/13; recovered 10/13; B 3/13 | refill median 33 s (probe anchor) |
| Wave-7 (2026-12-14, seats emptied by landing) | seats emptied by landing | 13 commits / 12 seats | L-same 12/12; recovered 0/12; B 12/12 | sweep span ~15 min rhythm; fresh vs carried legs |
| Wave-9 (2026-12-14) | seats emptied by landing | 6 | L-same 6/6; D 0/6; recovered 3/6; B 1/6; R-hold 2/6 | sweep 18 s; bracket 144-174 s; refill 695 s (n=1) |
| Wave-23 (2026-12-14) | seats emptied by landing | 3 | L-same 3/3; D 0/3; recovered 2/3; B 1/3; R-hold censored | sweep 3 s; bracket 127-135 s; refill median 321 s (n=3) |
| Wave-27 (2026-12-14) | seats emptied by landing | 8 | L-same 8/8; D 0/8; recovered 7/8; B 1/8; R-hold censored | **sweep 13 s; bracket 156-190 s; refill median 242 s (n=3)** |

Wave-27 repeats the same-seat shape of C5, wave-6, wave-7, wave-9 and wave-23 (5/5, 13/13, 12/12, 6/6, 3/3, 8/8) while landing 8 seats in one sweep - the largest same-seat landing on this slug - and adds the fastest refill measurement yet on the window anchor (median 242 s, n=3). T4 remains the opposite pre-state (silent todo -> routed, 818.79 min), so no single pulse clock fits both pre-states. Wave-27's pulse stamp is again NIC: no 18:1x-18:2x pulse timestamp exists in this clone (repo-wide `pulse` grep 0 hits), `.superleader/board.db` rows table is empty (0 rows), and the latest AGENT-PULSE stamp recorded anywhere in `studies/` is the 2026-12-14T09:11:45-52Z pair.

## Deciding numbers

1. **Same-seat landing is total and duplication is zero, yet recovery is not 100%.**
   8/8 rows landed under their own seat and row id; 0/8 have a second commit naming the row; every landing changed exactly 1 study file (M). But recovered is 7/8: L-same is 100% in all six measured cohorts (wave-6 13/13, wave-7 12/12, wave-9 6/6, wave-23 3/3, wave-27 8/8) while recovery ranges 0/12 (wave-7) to 10/13 (wave-6) to 7/8 (wave-27). The landing field never predicts the recovery field.
2. **git24 is landed-but-blocked: a landing does not clear a block.**
   git24 landed `39d72505` at 18:13:22Z under its own row id and is in blocked13 at the 18:21:13Z probe, zero-open but never cleared. 12 of 13 blocked seats are doubles; git24 is the B seat of this wave. A blocked seat is its own population - count an escape only when the seat leaves the blocked list.
3. **The refill is the ~4-minute leg, now measured on n=3.**
   Landing window close 18:16:31Z -> refill rows filed 18:21:11-16Z = 240-245 s (median 242 s = 4.03 min), one fill for the three measurable zero-open seats. This updates wave-23's 321 s (n=3) and wave-9's 695 s (n=1); budget 4-6 min from the landing window, and remember the 40-row todo pool lets a seat self-serve meanwhile.
4. **The sweep owns the landing instant; the hub note trails it ~2.6-3.2 min.**
   8 commits in 13 s against filing ages 97.75-359.50 min (3.68x spread); commit->window bracket 156-190 s (wave-23: 127-135 s; wave-9: 144-174 s; wave-8: 136-212 s). A row queued behind a sweep waits for the sweep, not for its age - and a note-side window read is ~2.6-3.2 min behind the git evidence.
5. **The pulse stamp is again the least informative field.**
   No 18:1x-18:2x pulse stamp exists in this clone (0 hits; `board.db` rows empty; `notes_of` drops `at`), and the latest pulse stamp recorded in any study is the 09:11:45-52Z pair. The two-field record (landed commit + probe clearance) classifies all 8 rows; the pulse alone would classify none.

## Ranked recipe: reading a claimed->todo release outcome (first = do first; winner named)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Totals /25; ties break on G.

| Rank | Rule | G | M | D | C | N | Total |
|------|------|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Score every release on two fields - (a) landed = a same-seat commit naming the row id; (b) cleared = zero-open AND absent from the blocked list at the next probe - and report three outcomes separately: recovered, B (landed-but-blocked), R-hold (landed-and-reoccupied). Never call a landing a recovery.** Deciding numbers: wave-27 L-same 8/8, D 0/8, but recovered 7/8; B 1/8 (git24); R-hold censored, not absent. L-same is 100% in all six cohorts (13/13, 12/12, 6/6, 3/3, 8/8) while recovery spans 0/12 (wave-7) to 10/13 (wave-6) to 7/8 (wave-27), so the two fields carry different information and only the pair classifies a row. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Treat a blocked seat as its own population: count an escape only when the seat leaves the blocked list, and never read a blocked seat's landing as clearance.** Deciding numbers: git24 landed `39d72505` at 18:13:22Z and is in blocked13 at 18:21:13Z, zero-open + blocked, never cleared; 12 of 13 blocked seats are doubles, git24 is the single B of this wave. New this wave - wave-9 could only see git19 once; now git24 reads it once more for a different seat. | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Budget a zero-open seat's refill at 4-6 min from the landing window, in the engine's fill cycle - and let the seat self-serve from the todo pool instead of waiting.** Deciding numbers: window close 18:16:31Z -> refill rows filed 18:21:11-16Z = 240-245 s, median 242 s (n=3, one fill), vs wave-23's 321 s (n=3) and wave-9's 695 s (n=1); todo40 waited at the probe. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Read the landing instant from the sweep and the hub note ~2.6-3.2 min after the commit; never read filing->commit as seat speed.** Deciding numbers: 8 commits in 13 s vs filing ages 97.75-359.50 min (3.68x); commit->window bracket 156-190 s (wave-23 127-135 s, wave-9 144-174 s, wave-8 136-212 s). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Log per row: pulse_at, pre-flip status, holder-live verdict, reclaim_at, commit_at, refill_at, and next-probe state; join on row id.** Deciding numbers: wave-27 pulse/reclaim stamps are NIC again (0 hits; `board.db` rows empty; `notes_of` drops `at`), so the R-hold path (claim vs refill), 5 of 8 refill row attributions and the probe second are unobservable; without the log the next wave inherits the same censoring. | 5 | 5 | 3 | 4 | 4 | **21** |
| 6 (REJECTED) | **Count the landing window as seats freed, or auto-reassign on the pulse stamp.** Deciding numbers against: 8 landed, 7 clean (1.14x overcount if landing is read as recovery); git24 landed and stayed blocked; a live holder's commit can arrive in 219 s while a silent todo row routes at 818.79 min (T4), so one pulse clock mixes opposite pre-states, and auto-reassign risks two holders on one row (flip/re-claim is mechanical, `burst/supervisor.py:38,612-613`). | 1 | 2 | 3 | 5 | 1 | **12** |

**Winner: rule 1.** It is the only rule that separates "landed" from "recovered" before the next wave spends anything, and wave-27 keeps it at 100% L-same against 87.5% recovery. Rule 2 ties it on 24: a blocked seat is its own population, and git24 landed without clearing is the deciding evidence. Rule 3 turns the refill from an anecdote (695 s, n=1) into a budget (median 242 s, n=3); rule 4 stops the lead from reading a ~2.6-3.2-min-stale note window as the landing instant; rule 5 makes the next measurement a count instead of a harvest. Falsifiable check for the winner pair: on the next wave, if seats that land a same-seat commit are zero-open-clean at the next probe far more often than 7/8, the three-way split can be collapsed; and if a blocked seat that lands clears its block even once (git24 has not, across this landing), rule 2 relaxes - if the pattern repeats, both rules are confirmed and the landing-as-recovery overcount is structural.

## Limits and unscanned scope

- **L1. Wave-27 pulse stamps are NIC.** No 2026-12-14 pulse timestamp in the 18:1x-18:2x window exists in this clone (repo-wide `pulse` grep across `burst/`, `superleader/`, `docs/` = 0 hits this run); `.superleader/board.db` exists but its `rows` table is empty (0 rows, measured this run), so there is no local board export either; the brief supplies the landing window and the filing probe lists only; and the latest AGENT-PULSE stamp recorded anywhere in `studies/` is the 2026-12-14T09:11:45-52Z pair. This study measures the outcome side and uses the probe's zero-open list as the recorded release-side state; it does not claim a pulse time for any of the 8 rows.
- **L2. n=8, one cohort, landed-only.** 8 is a count of landings, not a fleet rate; there is no control group, and the R-hold class is censored at this row's commit rather than observed, so no R-hold rate is quoted for wave-27.
- **L3. Row-id decode is a tier-D assumption.** Filing times come from the first 12 digits after `t_`. The decodes reproduce the fill batches (git24/git46 filed 12:13-14Z; git49/git32 filed 13:11-40Z; git11/git43 filed 14:22-40Z; git26 filed 15:40Z; git20 filed 16:35:49Z). A mis-decoded id would move a delta, never the landing/outcome counts.
- **L4. Landing proxy.** Commit time (M) is the landing instant; the hub LANDED note time is NIC. The brief's window (18:16:10-31Z) sits 156-190 s after the measured commits (18:13:21-34Z); window statements are approximate, commit deltas exact.
- **L5. Probe lists are tier B at this row's filing (18:21:13Z, D).** The claimed7/todo40/blocked13 counts are quoted as relayed, not re-measured; a seat that cleared before that instant would be misread, and a live board read is unavailable here. The claimed/todo trend quoted is therefore a relay of tier-B readings, not a measurement of claim flow.
- **L6. Refill seat attribution.** git11's refill row (`t_261214182111dd07d4`, 18:21:11Z, branch exists), git20's refill row (this row, 18:21:13Z), and git26's refill row (`t_261214182116d6bc7a`, 18:21:16Z, commit `13f732f` in `--all`) are certain; the other 5 refill row ids are not in branches or `--all` at filing time, so their seats are NIC and the fill-level bracket 240-245 s is measured for the 3 available rows only.
- **L7. Sibling scopes.** `git24-ready-to-land-speed-wave27` owns READY->LAND; `git32-fix-landed-recovery-wave27` owns FIX->LANDED; `git43-verdict-wave27-ordering` owns verdict ordering; `git46-fix-to-landed-wave27` owns FIX->READY->LANDED; `git49-verdict-cluster-timing-wave27` owns verdict cluster timing; `git11-claimed-to-land-cycle-time-wave27-1214` owns claimed->land cycle time. The wave-27 landing commits and row ids are read once here (tier C) and cited by the siblings, not re-derived. This file's facet (release -> refill -> outcome) is distinct and not duplicated.
- **L8. Form and cohort are fully confounded.** All 8 rows are study-form, so no form/speed claim is possible; the filing groups (12:13Z vs 16:35Z) land 13 s apart, which already bounds any filing-age effect at the sweep scale.
- Fleet repo only; one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days, method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|--------|------|-------|----------|
| S1 | This row's brief (`t_2612141821137a01ce`, SL-GOAL fill8 cycle432): 8 landings git11,20,24,26,32,43,46,49 at hub 2026-12-14T18:16:10-31Z, proofs PASS; filing probe claimed7/todo40/blocked13; zero-open git11,20,24,26,32,43,46,49; doubles git1,2,9,10,13,14,16,19,21,27,40,41,42; blocked13 git1,2,9,10,13,14,16,19,21,24,27,40,42; scoped landed >=1786 (8 new since 18:11:38Z) | 2026-12-14 | data (0 d) | Set W row set, probe outcome classes, refill allocation, scoped landed |
| S2 | Measured this run: `git log --all --date=iso-strict` of the 8 wave-27 landing commits (`ef1298b3`, `39d72505`, `b751c51a`, `425f6209`, `981e4d90`, `2b3f437d`, `97e30670`, `e572c233`; commit times 18:13:21-18:13:34Z UTC; offsets -05:00 converted; 1 file each; exactly one commit per row id; all ancestors of `e572c23`), `--grep` per row id (exactly 1 SL-GOAL landing commit each), exactly 8 commits in `--all` inside 18:13:21-34Z, refill branches `burst/t_261214182111dd07d4` (18:21:11Z) and `burst/t_261214182116d6bc7a` (commit `13f732f`), `.superleader/board.db` rows table empty (0 rows), repo-wide `pulse` grep 0 hits | 2026-12-14 | tool (0 d) | Landing instants, form, files, duplicate count, brackets, refill rows, NIC bounds |
| S3 | `studies/git20-pulse-release-outcomes-wave23-1214.md` (this seat, 2026-12-14): wave-23 L-same 3/3, D 0/3, recovered 2/3, B 1/3 (git19), refill median 321 s (n=3), sweep 3 s, bracket 127-135 s; class definitions L-same/D/L-other/U/B/R-hold/recovered | 2026-12-14 | tool (0 d) | Wave-23 cohort contrast, class definitions, refill anchor |
| S4 | `studies/git25-pulse-release-outcomes-wave9-1214.md` (2026-12-14): wave-9 6 commits in 18 s vs hub window 12:30:50-12:31:02Z (bracket 144-174 s); L-same 6/6, D 0/6, recovered 3/6, B 1/6 (git19), R-hold 2/6; refill 695 s (n=1) | 2026-12-14 | tool (0 d) | Wave-9 cohort contrast, bracket, R-hold |
| S5 | `studies/git25-pulse-release-outcomes-wave6-1214.md` (2026-12-14): wave-6 L-same 13/13, recovered 10/13, B 3/13; refill 30-36 s, median 33 s (n=4, probe anchor) | 2026-12-14 | tool (0 d) | Wave-6 contrast, refill anchor (different anchor, not comparable) |
| S6 | `studies/git20-pulse-release-outcomes-wave7-1214.md` (2026-12-14): wave-7 L-same 12/12, recovered 0/12, B 12/12 | 2026-12-14 | tool (0 d) | Wave-7 contrast (this seat's own predecessor row) |
| S7 | `studies/git25-pulse-release-outcomes-1214.md:36-41` (2026-12-14): 10:33:02Z probe claimed20/todo32/blocked11 incl. git19; C5 and T4 numbers | 2026-12-14 | tool (0 d) | Probe trend, C5/T4 context |
| S8 | `studies/pulse-revert-outcomes-1210.md`: five claimed->todo flips 2026-12-11T00:40:33Z-00:40:39Z, seat-matched landed 5/5, median flip->land 5624 s, 87.9% burst-off; scan 2026-12-12 | 2026-12-11 / 12 | tool (3 d) | C5 cohort |
| S9 | `studies/git36-pulse-to-landed-lag-1214.md`: git36 pulse 09:11:52Z -> SEEN 321 s -> LANDED 1332 s; git20 leg censored >4601 s to HEAD, row id NIC | 2026-12-14 | tool (0 d) | P2 cohort, censoring boundary |
| S10 | `studies/git32-pulse-claim-lag-1214.md`: 2026-12-13T12:04:16Z pulse on a silent todo row, routed claims median 818.79 min, 0/4 git-seat claims | 2026-12-14 | tool (0 d) | T4 cohort, pre-state contrast |
| S11 | `studies/git19-blocked-seat-recovery-wave9-1214.md`: winner rule (a landed carrier is not a recovery; count landings separately from recovery) | 2026-12-14 | tool (0 d) | Landing-vs-recovery rule |
| S12 | `studies/git46-wave5-seat-latency-1214.md`: wave-5 commit->LANDED bracket 139-181 s (n=4), precedent band 115-121 s | 2026-12-14 | tool (0 d) | Third bracket point |
| S13 | `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (2026-12-14): wave-27 per-row board ages 97.75-359.50 min, cohort n=8, commit order git46,24,26,11,49,32,43,20 | 2026-12-14 | tool (0 d) | Wave-27 board ages cited, not duplicated (git11 owns cycle time) |
| S14 | `burst/supervisor.py:34` (AGENT_S 3600 s), `:37-38` (LIST_STATUS incl. claimed; CLAIM_STATUS todo/open), `:93`,`:614` (hub.claim), `:102-106` (notes_of drops `at`), `:612-621` (works unclaimed on 403); `grep` for `pulse` across `burst/`, `superleader/`, `docs/` = 0 hits this run | 2026-12-09 / 14 | tool (5 d) | Mechanism, NIC boundary |

In-threshold tally: 14 dated sources, 2026-12-09 to 2026-12-14 (all within 60 days for tool and data sources). Proven math (flagged, not counted): ordinary medians/ratios of stated n, stdlib `datetime` interval arithmetic, row-id decoding - all recomputed this run.

## CHECK

Brief CHECK: `test -f studies/git20-pulse-release-outcomes-wave27-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-pulse-release-outcomes-wave27-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git20-pulse-release-outcomes-wave27-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git20-pulse-release-outcomes-wave27-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git20-pulse-release-outcomes-wave27-1214.md (new, this file only)
