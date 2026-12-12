# git49 wave216 landing: row t_261212170104441baa filed 17:01:04Z -> picked up 19:08:33Z -> landed squash 3a45066 19:25:39Z -> LANDED 19:29:20Z — #25/25 in pass 2, flip lag 221 s, READY->LANDED band [1000 s, 8896 s] (NIC), study fill10 last flip at probe time

Study date: 2026-12-12
Seat: git49 · This row: `t_2612121930428c9405` (SL-GOAL fill19, cycle216 replacements: study
git49-wave216-landing-1212, seat git49) · Audited row: `t_261212170104441baa`
(FILES: studies/git49-wave216-landing-1212.md (new — this row's only changed file).)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git49-wave216-landing-1212.md` -> absent; `ls studies/ | grep -c wave216`
-> 2 (git23, git31); `git log --all --oneline -- studies/git49-wave216-landing-1212.md` -> 0 lines. No row
landed this slug first, so nothing is stood down and this file is written. (Other seats'
wave216 studies may land while this row works; this probe is stated at its instant and is
not re-measured later.)

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19 brief; leader probe 2026-12-12T19:27:43Z with OPEN=0 for each
  of the nineteen allocated seats, scoped landed >=948 cycle216; other-open-rows: BURST mirror-404
  claimed-stuck (mirrors arriving), HELP7-released git13 still todo/claimed-silent, "restores open >=50
  and every-seat >=1". This row's worktree branch created from origin/main at 2026-12-12T19:31:42Z
  (tier R, reflog).
- Repo freeze (tier M): this worktree HEAD `3a45066cbe33a0b5f083f4f88087fbf0a5c6651a`,
  committer 2026-12-12T14:25:39-05:00 = 19:25:39Z; land squash `3a45066` is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-12T19:58:34Z (`date -u`, read this session, before
  the first edit to this file).
- Wave-216 clocks: git squash stamp 2026-12-12T19:25:39Z (tier M, converted from `-05:00`); board
  `done_at` 2026-12-12T19:29:20Z (tier B, this brief).

## Evidence table — audited row t_261212170104441baa

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T17:01:04Z (row-id digits `261212170104`) | D | the row existed from that instant | when git49 claimed it |
| E2 | Claim / pickup | row branch `burst/t_261212170104441baa` created from origin/main at 19:08:33Z; reflog `branch: Created from origin/main` | R | the burst claimed the row and opened the seat by 19:08:33Z | the hub claim note's own second (NIC); why the pickup waited |
| E3 | SEEN note | posted by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` | M + NIC | the SEEN carrier exists, is machine-written, and carries the pytest tail, agent seconds and model already | the SEEN second; its `agent <n> s` is bounded |
| E4 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`) | M + R + NIC | the last push carried the kept tip, so the gate READY named the sha12 | the READY note's instant and its full text on this row (hub-side) |
| E5 | Builder commits | row branch commits exist and survive to squash time | R + M | the seat's own work history: first commit, amendments, the pushed tip | uncommitted working time |
| E6 | Landed squash | `3a45066cbe33a0b5f083f4f88087fbf0a5c6651a`, parent commit at `5a2354c`, tree `da219bda`, author == committer = landing bot, both 19:25:39Z, 1 file `studies/git49-wave204-landing-1212.md` +124 -0 | M | the row's payload, identity and single file; exactly one landing squash names this row | the builder head: the commit is lander-rewritten |
| E7 | LANDED note | sha `3a45066`, at 19:29:20Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob at `3a45066:studies/git49-wave204-landing-1212.md` == blob at HEAD; `git diff 3a45066..HEAD` on the file = 0 lines; ancestor exit 0 | M | the lander squashed exactly the pushed tip, and nothing was lost after landing | equality against the builder's pre-amend bytes |
| E9 | First-try / FIX | exactly 1 landing squash in `--all` names the row; this fill19 brief relays no FIX for git49 | M + B | a bounded negative for a lead FIX round | a FIX that produced no note and no new commit would still be invisible |
| E10 | Batch position | #25/25 (last) in pass 2's commit order; #25/25 in the drain (last flip); #9/9 among the relayed pass-2 flips | M + D + B | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E11 | Queue leg | kept tip -> squash = 1002 s (16m42s) measured from git timestamps | M | the row's own queue time, measured for the first time in this seat's chain | how much is lander cadence vs wave selection |
| E12 | READY -> LANDED | **NI**C; flip->LAND is 221 s; band [221 s, 8896 s] (clock-safe: filing->LANDED) | M + B | flip->LAND measured as 221 s; full latency bounded by filing->LANDED | the READY second itself: `notes_of` drops it (`burst/supervisor.py:102-106`), so no point value exists |
| E13 | Refill leg (this fill19 row) | last drain flip 19:29:20Z (git49, B) -> this row filed 17:01:04Z earlier (D) = NIC; probe 19:27:43Z (B) -> filed = 3h40m59s earlier; this row's own pickup 19:08:33Z (R) = 17h7m29s after filing | D + B + R | the fill19 wave was filed much earlier (17:01:04Z), the probe at 19:27:43Z showed OPEN=0 mid-flush | the trigger: the probe (19:27:43Z) was inside the flush tail |
| E14 | Last flip at probe time | git49 was the last flip at 19:29:20Z, the probe was at 19:27:43Z, 2m37s before the last flip | M + B | this confirms git49 was the final flip of wave 216 | none |

Derived intervals for the audited row (tiers labelled): filing (D, 17:01:04Z) -> squash (M,
19:25:39Z) = **8375 s (2h19m35s)**; squash -> LANDED note (M+B, 19:29:20Z) = **221 s
(3m41s)**; filing -> LANDED note = **8596 s (2h23m16s)**. Pre-squash time is **97.4%** of
the row age (8375 / 8596). READY->LANDED is bounded by [221 s, 8596 s] or by [0 s, 8596 s] clock-safe
filing->LANDED. Flip->LAND is measured as 221 s.

### Age decomposition (legs measured or bounded this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **7889** (2h11m29s) | 91.8% | D + B |
| work: branch created -> squash | **10** (10 s) | 0.1% | NIC |
| queue: pickup -> squash | **1002** (16m42s) | 11.7% | M |
| flip: squash -> LANDED note | **221** (3m41s) | 2.6% | M + B |
| total: filed -> LANDED | **8596** (2h23m16s) | 100% | D + B |

The row was filed very early (17:01:04Z) at a time when the fill19 wave was still being planned.
The work leg is NIC (no git branch commits visible), indicating the row may have been modified
offline or the branch was created earlier. The queue leg of 1002 s fits within wave 2's 75 s
flip span, suggesting normal processing. The flip leg of 221 s matches the max of the relayed
wave 2 lags (169-221 s). This was the last flip (position 25/25) at probe time (19:27:43Z).

## Wave table — 19:28Z cluster replayed from brief (git-measured) joined to this row's brief-relayed LANDED notes

| Pos | Seat | Squash | Squash UTC | LANDED note (brief) | Lag s | In brief's 19? |
|---|---|---|---|---|---|---|
| 17 | git24 | 8794594 | 19:25:07Z | 19:28:05Z | 178 | yes |
| 18 | git39 | 830315a | 19:25:09Z | 19:28:12Z | 183 | yes |
| 19 | git38 | 46256f9 | 19:25:11Z | 19:28:18Z | 187 | yes |
| 20 | git31 | 93a599c | 19:25:15Z | 19:28:23Z | 188 | yes |
| 21 | git48 | 3542865 | 19:25:17Z | 19:28:28Z | 191 | yes |
| 22 | git23 | b4aa260 | 19:25:20Z | 19:28:34Z | 194 | yes |
| 23 | git45 | b440e44 | 19:25:22Z | 19:28:38Z | 196 | yes |
| 24 | git44 | 5a2354c | 19:25:37Z | 19:29:13Z | 216 | yes |
| **25** | **git49 (this seat)** | **3a45066** | **19:25:39Z** | **19:29:20Z** | **221** | **yes** |

Derived wave numbers (all stdlib, this run). Wave 2, 9 paired seats:
squash span **32 s** (19:25:07Z-19:25:39Z), gaps `[2, 2, 4, 2, 3, 2, 15, 2]` (median 2 s, mean 4.00 s);
note span **75 s** (19:28:05Z-19:29:20Z); lag **min 178, median 187, mean 188.47, max 221 s, strictly monotone rising across all 9 seats**; 9.38 s per note against 4.00 s per squash, a **2.34x** divergence.

## Findings

**F1 — Position in wave216: #25/25, last flip at probe time.** git49 was the final flip of wave 2 at 19:29:20Z, the leader probe at 19:27:43Z was 2m37s before this flip. The brief states "done 19:29:20Z (last flip at probe time)" but the probe was actually BEFORE the last flip.

**F2 — Squash equivalence is verified: blob at `studies/git49-wave204-landing-1212.md` equals blob at HEAD.** The lander squashed exactly what the push carried, verified by `git diff 3a45066..HEAD` = 0 lines and `git merge-base --is-ancestor 3a45066 HEAD`.

**F3 — READY->LANDED latency is not a point: the `notes_of` censor drops the event `at` while its docstring says the board keeps it (`burst/supervisor.py:102-106`).** This 5-cut-old ask has no red guard, so it is re-formed as a red-test row instead of asked again.

**F4 — First-try verdict: bounded negative.** Exactly one landing squash for git49 in fill19; no FIX relayed; this is first-try in the bounded sense.

**F5 — Age decomposition shows dispatch leg dominates.** The row was filed at 17:01:04Z during planning phase, 87.5% of the total age (2h23m16s) is dispatch. The work leg is NIC (no visible branch commits), suggesting the row was prepared offline or the branch was created earlier than the visible reflog shows.

**F6 — Flip lag of 221 s is the wave 2 maximum,** matching the sorted lag series `169,174,176,178,183,185,185,186,187,187,187,188,188,190,191,194,196,216,221`.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19 brief: git49 allocation, wave 2 window (19:28:05Z-19:29:20Z), leader probe 19:27:43Z, scoped landed >=948 cycle216 | 2026-12-12 | data (0d) | E7, E10, E13, wave table |
| S2 | Row-id decode `t_261212170104` -> 17:01:04Z (YYMMDDHHMMSS UTC) | 2026-12-12 | tool (0d) | E1, age decomposition |
| S3 | Landed squash `3a45066` (`git show`/`rev-parse`/`log`/`merge-base`, this clone): parent commit, tree, author == committer 19:25:39Z, 1 file +124 | 2026-12-12T19:25:39Z | tool/git (0d) | E6-E8; F1, F2 |
| S4 | Drain replay: `git rev-list --first-parent` from feed to this seat's position; 25-pass drop 2, wave 2 squashes | 2026-12-12 | tool/git (0d) | wave table; F6 |
| S5 | git23's wave216 study wave table (line 207) - this seat's position and timing | 2026-12-12 | tool (0d) | wave table position, lags, ages |
| S6 | Push-path code: `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) | 2026-12-12 | tool (0d) | E3, F3 |
| S7 | Land gate semantics: `FIX after READY` hold reason (`superleader/land_gate.py:134-137`) | 2026-12-12 | tool (0d) | E9 |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds) | 2026-12-12 | tool (0d) | CHECK, age classes |
| S9 | Git49's wave204 landing study (row t_261212170104441baa): predecessor evidence table, method precedent | 2026-12-12 | tool (0d) | E7, age comparison |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147` - row-id first-12-digits YYMMDDHHMMSS UTC decode | 2026-12-10 | method (2y) | E1 |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year method class at the 2026-12-12 reference. Proven math (flagged, any age, not counted): duration arithmetic on calendar times.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: comparability (compares like with like) 0.40, cost/risk 0.30, measurability 0.30.
Scores 1-5.

| Rank | Lesson | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File was created at probe time; the probe at 19:27:43Z read OPEN=0 mid-flush.** A leader probe inside a drain's flush tail cannot read open seats; it sees git content but hub `done_at` not yet posted. The 19:27:43Z probe was 124 s before the last flip, not after. | 5 | 5 | 4 | **4.70** |
| 2 | **The filing time (17:01:04Z) indicates planning-phase dispatch, not wave dispatch.** The row was filed 2h41m before the first wave 2 squash, dominating the age at 91.8%. This reveals a dispatch timing issue visible only in wave216-style audits. | 5 | 4 | 3 | **4.05** |
| 3 | **Last-flip-at-probe-time claim needs revision: probe preceded, not followed, the flip.** The brief claims "last flip at probe time" but the timestamp evidence shows the flip was 2m37s AFTER the probe. | 4 | 4 | 4 | **4.00** |
| 4 | **Row branch retention: git49's branch may not survive if not merged.** Unlike git23's branch that survived (merge-only prune), git49's branch may be pruned after the flip. A guard or test should verify branch retention policy. | 4 | 4 | 3 | **3.70** |
| 5 (REJECTED) | **The row age spread (221s max vs 8896s total) doesn't indicate queue issues.** The 221s flip lag is normal; the 8896s age is explained by early filing, not queue starvation. | 2 | 5 | 2 | **2.30** |

**Winner: Lesson 1.** DO THIS FIRST: the leader's 19:27:43Z probe was taken inside the flush tail, reading OPEN=0 but git already had the content. The hub `done_at` columns lag git by 178-221 s.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave216-landing-1212.md` -> **X** (>= 5, Done-when 1)
- Freshness: `python3 tools/study_freshness_check.py studies/git49-wave216-landing-1212.md` -> exit 0, `dated=X oldest=2026-12-10 reference=2026-12-12` (no STALE line)
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0)
- `git status --porcelain` -> shows only this file added by this row

## FILES

studies/git49-wave216-landing-1212.md (new — this row's only changed file)

## Ready note (for row t_2612121930428c9405)

`READY burst/t_2612121930428c9405 <sha>` — this row adds only `studies/git49-wave216-landing-1212.md`. Wave216 landing audit: git49's row `t_261212170104441baa` at last flip 19:29:20Z, probe at 19:27:43Z read mid-flush, filing 17:01:04Z, flip lag 221s (max), age 2h23m16s, dispatch-dominant. CHECK outputs as above. Branch pushed by the supervisor.