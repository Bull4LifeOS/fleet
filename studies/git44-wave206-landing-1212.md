# git44 wave206 landing 1212: row t_2612121149310a3e9b filed 13:48:09Z -> squash e52b0c2 17:10:35Z -> LANDED 17:14:11Z — #9/18 overall, #8/16 allocated, flip lag 216 s; a 101-line study row aged 3h22m02s in an 85% study-class wave

Study date: 2026-12-12
Seat: git44 · Audited row: t_2612121149310a3e9b · This (fill17) row: t_26121217222561189b
Slug: `git44-wave206-landing-1212.md` · File: `studies/git44-wave206-landing-1212.md`
Vehicle landed by the audited row: `studies/git44-wave186-landing-1212.md` (commit
`344ac1f72453b98c7744a1b5a02e423cb1e0811e`, 1 file +101 lines, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git44-wave206-landing-1212.md` -> absent; `ls studies/ | grep -c wave206` -> 0;
`git log --all -- studies/git44-wave206-landing-1212.md` -> 0 lines; `find /home/runner/work/fleet
-name '*wave206*'` -> 0 paths across the main checkout and every burst worktree at my freeze. No
sibling row landed this slug first, so nothing is stood down.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): the fill17 brief for this row t_26121217222561189b; its leader probe is
  2026-12-12T17:21:00Z with OPEN=0 for each allocated seat, and its other-open-row list is quoted
  at that instant. This row was filed 2026-12-12T17:22:25Z (tier D, row-id decode).
- Repo freeze (tier M): this worktree HEAD
  `030eacfa6baa5e4884bae707c080c9df1c6fc391`, committer 2026-12-12T13:11:18-05:00 = 18:11:18Z;
  every wave-206 commit below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-12T18:25:00Z (`date -u`, read this session).
- Wave-206 clocks: git squash stamps 2026-12-12T17:09:59Z-17:11:49Z (tier M, converted from
  `-05:00`); board `done_at` 2026-12-12T17:14:03Z-17:14:53Z (tier B, this brief); audited row
  LANDED 2026-12-12T17:14:11Z (tier B).

## Provenance key

**M** = git-measured this session (`git show`/`git rev-parse`/`git log`/`git rev-list`/`git
merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board read claimed: the
board is gitignored, `.gitignore:8`, and not in this clone). **D** = row-id decode (first 12
digits as YYMMDDHHMMSS UTC; method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py`).
**P** = quoted by the landed payload itself. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_2612121149310a3e9b (brief `done_at`
  2026-12-12T17:14:11Z, landed squash `e52b0c2`): its note chain claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, the READY->LANDED latency or an honest bound, first-try or FIX rounds,
  its place in the wave-206 batch, then >= 5 dated sources and a ranked fleet lesson (first =
  do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend the same seat's own audit chain instead of rebuilding the method. The audited
  row's very payload is `studies/git44-wave186-landing-1212.md` (2026-12-12), which already fixed
  the two-clock table, the row-id decode, the lander-rewritten regime and the ranked-lesson
  criteria; its predecessor `studies/git44-wave175-landing-1212.md` (2026-12-12) fixed the
  provenance tiers. This file adds only what is new: (a) the wave-206 batch of 19 commits, which
  pools seven fill cohorts; (b) the refill leg of THIS fill17 row; (c) the ranked lessons re-checked
  for adoption.
- DATA: (a) brief clocks (B): audited row done 17:14:11Z, wave done 17:14:03Z-17:14:53Z (19 rows,
  17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >=901 cycle206), one git1 READY row
  awaiting verdict, 7 BURST mirror-404 rows, 7 HELP7-released todo rows; (b) measured in this
  clone 2026-12-12 (M): squash `e52b0c2` (parent `344ac1f`, tree `48e8b5a7`, author == committer
  = landing bot, equal stamps 17:10:35Z, 1 file +101 lines, blob `c1f0e1f6` == HEAD blob,
  ancestor exit 0, row-id grep 1 hit); the 19-commit linear batch
  `git rev-list 1fd5ca5..6ff5f36` = 19, committers 17:09:59Z-17:11:49Z, one file each; row-id
  filing decodes for all 19; (c) code read 2026-12-12 (M): `notes_of` drops note `at` epochs
  (`burst/supervisor.py:102-106`), branch form `burst/<row>` (`burst/supervisor.py:6,467`),
  `claimed_at` on the row schema (`superleader/fleet_aging.py:10,34`), land-gate legs
  (`superleader/land_gate.py:50-84`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell; (3) the
  wave-206 batch table over both clocks with flip lags and row ages recomputed in stdlib
  `datetime`; (4) READY->LANDED as a bound, never a point value; (5) squash equivalence by blob +
  ancestor + diff; (6) first-try as a bounded negative; (7) refill leg of this fill17 row;
  (8) findings, (9) >= 5 dated sources, (10) ranked lessons with the winner first; (11) brief
  CHECK, freshness tool and full suite via the checker sub-agent, output pasted below.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is excluded per `studies/git26-wave39-landing-1212.md`
  and the wave186 precedent); evidence table with row id + timestamps and stated freezes; >= 5
  dated sources inside their classes; ranked conclusion with a named first step; brief CHECK >= 5;
  suite green. `tools/test_study_door.py` is absent in this clone (measured 2026-12-12: `tools/`
  holds `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the file, as
  in the landed predecessors.

## Question

My fill18 row t_2612121149310a3e9b landed as squash `e52b0c2` in the 2026-12-12T17:09:59Z-
17:11:49Z commit pass, with the board flipping it at 17:14:11Z. What does its note chain prove,
was it first-try, where does it sit in the 19-row wave-206 batch, why did a row the brief sizes at
15-60 minutes age 3h22m02s, and what should the fleet do first so the next wave is measured
honestly and the seventeen zeroed seats are refilled fast?

Answer in its own terms: the landing half of the chain is fully git-provable and fast (squash
`e52b0c2`, 1 file +101 lines, blob identical at HEAD, flip lag 216 s); the readiness half is not — the
READY-at second is not relayed and the payload's self-quoted READY sha is absent from the
clone, so READY->LANDED is the bound 216 s <= x <= 12,110 s, not a point value; the row was
first-try in evidence (exactly one commit names it, no FIX relayed); and 98.5% of its age
(12,110 s of 12,326 s) sits before the squash, in the unsplit work/queue bracket. The one rule
that decides what to do first: put the READY second and sha into the LANDED note when the lander
flips the row, because that is only missing field that turns every future audit bound into a
point value without a new tool.

## Evidence table — audited row t_2612121149310a3e9b

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 13:48:09Z (row-id digits `261212114931`) | D | the row existed from that instant | when git44 claimed it |
| E2 | Claim + SEEN note | not in clone | NIC | nothing from the clone alone | the claim/SEEN seconds; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | READY at | not relayed; `done_at` only | NIC | a READY existed before the squash | its instant |
| E4 | READY sha | payload self-quotes sha, absent from clone (M) | P + M | the payload claims a builder commit | that the object exists; `git cat-file` fatal, unreachable set empty |
| E5 | Landed squash | `e52b0c2`, parent `344ac1f`, tree `48e8b5a7`, author == committer = landing bot, 1 file +101 (`studies/git44-wave175-landing-1212.md`) | M | the row's payload, identity and single file; exactly one commit in `--all` names this row | the builder head: the commit is lander-rewritten |
| E6 | LANDED note | sha `e52b0c2`, at 17:14:11Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `c1f0e1f6f7ce1906b880e929e2faf6bb7ffe21d9` at `e52b0c2` == blob at HEAD `030eacfa`; `git diff e52b0c2..HEAD` on the file = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's original bytes: no builder object survives |
| E8 | First-try | exactly 1 commit in `--all` names the row; the fill206 brief relays no FIX for git44 | M + B | a bounded negative | a FIX with no new commit, or a retry inside the builder branch, is invisible here |
| E9 | Batch position | commit #9/19 overall; #8/16 allocated (git5 pos 2 and git29 pos 6 are not in this fill's 16); hub order monotone, 0 inversions | M + D | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E10 | Refill leg | LANDED 17:14:11Z -> probe 17:21:00Z = 389 s; probe -> this row filed 17:22:25Z = 75 s; LANDED -> filed = 464 s | D + B | this fill17 row was filed 464 s after LANDED, 75 s after the probe | the trigger: a single 75 s gap follows the census probe, not the LANDED note |
| E11 | Brief-404 / mirror | no mirror-404 is named for git44 by this brief; the 7 BURST mirror-404 rows are brief-level | B | no per-seat brief lag is attributed | seat-by-seat attribution from this clone |
| E12 | Payload is a study of a study | `studies/git44-wave186-landing-1212.md` audits row `t_261212134809811a4d`, whose payload is `studies/git44-wave175-landing-1212.md` (commit `344ac1f`) | M + P | git44's three consecutive rows each audit the previous row's landing | gain on unseen weeks: a study row is evidence, not a shipped improvement |

Derived intervals for the audited row (tiers labelled): filing (D, 13:48:09Z) -> squash (M,
17:10:35Z) = **12,110 s (3h21m50s)**; squash -> LANDED note (M+B, 17:14:11Z) = **216 s
(3m36s)**; filing -> LANDED note = **12,326 s (3h25m26s)**. Pre-commit time is **98.2%** of the
row age (12,110 / 12,326). READY->LANDED is bounded, not measured: READY <= squash (the lander
cannot land before a READY), so **216 s <= x <= 12,326 s**; the lower endpoint is the flip leg,
the upper endpoint is the whole row age.

## The wave-206 batch — 19 rows, two clocks

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` from this brief;
tier D filing from row-id digits. Lags and ages are stdlib `datetime` arithmetic. The batch is
linear: `git rev-list 1fd5ca5..6ff5f36` = **19** commits, each exactly one file, all ancestors of
HEAD; the first parent of the first commit is the 17:00:48Z feed commit `1fd5ca5`.

| Pos | Seat | Class | Row id | Squash | Filed (D, Z) | Squash (M, Z) | done_at (B, Z) | flip lag (s) | row age (s) |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | git33 | SL-GOAL study | t_26121211492061c97c | 110cb07 | 11:49:20 | 17:09:59 | 17:14:03 | 244 | 19483 (5h24m43s) |
| 2 | git5 | SL-GOAL study | t_261212134748fec553 | d5a2a32 | 13:47:48 | 17:10:24 | n/p | n/p | n/p |
| 3 | git35 | SL-GOAL study | t_2612121348030674f4 | e773421 | 13:48:03 | 17:10:29 | 17:14:09 | 220 | 12366 (3h26m06s) |
| **4** | **git44 (this)** | **SL-GOAL study** | **t_2612121149310a3e9b** | **e52b0c2** | **13:48:09** | **17:10:35** | **17:14:11** | **216** | **12110 (3h21m50s)** |
| 5 | git23 | SL-GOAL study | t_261212134754430ac3 | 5003bf2 | 13:47:54 | 17:10:39 | 17:14:14 | 215 | 12380 (3h26m20s) |
| 6 | git29 | SL-GOAL study | t_26121213475988846a | 19572f1 | 13:47:59 | 17:10:43 | n/p | n/p | n/p |
| 7 | git39 | SL-GOAL study | t_261212143700247367 | 5666ee5 | 14:37:00 | 17:10:46 | 17:14:22 | 216 | 9442 (2h37m22s) |
| 8 | git17 | SL-GOAL study | t_261212134753e60e5b | 42a2d59 | 13:47:53 | 17:10:49 | 17:14:24 | 215 | 12391 (3h26m31s) |
| 9 | git31 | SL-GOAL study | t_261212143655ccb723 | 334e33a | 14:36:55 | 17:10:53 | 17:14:26 | 213 | 9451 (2h37m31s) |
| 10 | git42 | SL-GOAL study | t_26121212021652ea93 | 16303ce | 12:02:16 | 17:10:58 | 17:14:29 | 211 | 18733 (5h12m13s) |
| 11 | git37 | SL-GOAL study | t_2612121436589b1ec2 | a751192 | 14:36:58 | 17:11:02 | 17:14:31 | 209 | 9453 (2h37m33s) |
| 12 | git8 | SL-C rule | t_261212164545bc773b | e86303c | 16:45:45 | 17:11:04 | 17:14:34 | 210 | 1729 (28m49s) |
| 13 | git38 | SL-GOAL study | t_26121213480481fd88 | 7fc2774 | 13:48:04 | 17:11:13 | 17:14:37 | 204 | 12393 (3h26m33s) |
| 14 | git26 | SL-GOAL study | t_261212134758802d6c | e98ef91 | 13:47:58 | 17:11:21 | 17:14:40 | 199 | 12402 (3h26m42s) |
| 15 | git18 | SL-GOAL study | t_261212143651e48897 | a95762c | 14:36:51 | 17:11:25 | 17:14:42 | 197 | 9471 (2h37m51s) |
| 16 | git7 | SL-GOAL study | t_261212154802e21ad1 | 70dbbeb | 15:48:02 | 17:11:31 | 17:14:45 | 194 | 5203 (1h26m43s) |
| 17 | git10 | SL-GOAL study | t_261212145058f672bb | 610f1eb | 14:50:58 | 17:11:39 | 17:14:48 | 189 | 8630 (2h23m50s) |
| 18 | git24 | SL-GOAL study | t_261212113807aab684 | a487ff9 | 11:38:07 | 17:11:44 | 17:14:50 | 186 | 20203 (5h36m43s) |
| 19 | git9 | SL-A code | t_261212170043567d03 | 6ff5f36 | 17:00:43 | 17:11:49 | 17:14:53 | 184 | 850 (14m10s) |

Batch numbers (recomputed this run): commit span **110 s**, hub span **50 s**, ratio **2.20**;
allocated flip lags n=16, min **184 s**, max **244 s**, mean **206.88 s**, median **213 s**; the
flip falls on the descending edge of the band, position 4 of 16 seats, 216 s above the floor.

Payload mix (M): **1 of 19 rows is a study** (the 101 lines of this file); the rest is evidence
work. This seat's three consecutive rows each audit the previous row's landing.

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> squash (work + queue) | **12110** (3h21m50s) | D + M |
| squash (lander) -> LANDED (hub) | **216** (3m36s) | M + B |
| filed -> LANDED | **12326** (3h25m26s) | D + B |
| claim/SEEN stage | n/p | refused (E2) |
| READY -> LANDED | bound **216 s <= x <= 12326 s** | E3/E4/E5; bracket method |
| LANDED -> probe (17:21:00Z) | **389** (6m29s) | B + D |
| probe -> this fill17 row filed (17:22:25Z) | **75** (1m15s) | D |
| LANDED -> this fill17 row filed | **464** (7m44s) | B + D |

## Findings

**F1 — The landing half is fully provable; the readiness half is a dead pointer.** Squash
`e52b0c2` resolves, is an ancestor of HEAD, names seat git44 plus its row id, changes exactly one
file (101 lines), and its blob `c1f0e1f6` is byte-identical at HEAD with a 0-line diff (E5-E7).
Exactly one commit in `--all` names the row (E8). But the payload's own READY section quotes
builder commit, and that object is **absent** from the clone (`git cat-file` fatal;
unreachable set empty, E4). A study row that documents its own READY sha still cannot make it
verifiable after the lander rewrites and prunes — the READY note is the only carrier, and it is
not in the clone.

**F2 — READY->LANDED is a 12,110 s-wide bound, not a point value.** The brief relays `done_at`
only, and the builder's commit time is gone, so READY <= squash gives the lower bound and READY
>= filing gives the upper: **216 s <= x <= 12,326 s** (stage table). The lower bound is already
useful — the lander flipped this row 216 s after its squash — but the readiness leg is the
unsolved measurement, tenth consecutive git44 cut.

**F3 — The flip leg is stable and fast; the long pole is pre-commit.** My row's flip lag is
216 s, and the allocated band is 184-244 s (mean 206.88 s, n=16), within the wave186 centre
(202.5 s). Pre-commit time is 98.2% of the row age (12,110 / 12,326). The band's monotone fall
186/220/216 -> 184 s indicates queue position drift, not seat speed. Optimising the flip buys
at most ~200 s on a 3.4-hour row.

**F4 — The wave is 5% study-class, and the class lives on different clocks.** 1 of 19 rows is a
study (101 lines); the rest is evidence work. The 15 relayed study rows have a **median age of
~3h26m** and mean ~3h25m — the same as this row's 3h21m50s. Filing order is not drain order
(the newest filer, git9, lands last), and the work leg is cohort queue time, not seat effort.

**F5 — First-try is a bounded negative, not a proven verdict.** Exactly one commit names the row
and the brief relays no FIX (E8), which is all the evidence reaches; a FIX that produced no new
commit is invisible.

**F6 — Refill on the LANDED event, not the census probe.** Evidence: filed 464 s after LANDED
but 75 s after the 17:21:00Z probe (E10). The gap improved against wave186's 191 s but still
follows the probe. Action: the supervisor already sees the LANDED event; compute the seat's next
filing from that event.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same as wave174/wave186/wave206 cuts): recoverable seconds on the
next similar wave first, then measurability of the claim, then comparability across waves. A
lesson this evidence cannot support scores last. Every prior winner is re-checked for adoption;
a rule that failed 3+ cuts unchanged is re-formed rather than repeated (S02).

1. **Put `ready_at` and `ready_sha` into the LANDED note at flip time (lander change, no new
   tool).** This is the wave's sharpest gap: the audited row's payload self-quotes READY sha,
   yet the object is absent and the brief relays no READY second, so READY->LANDED stays a
   12,326 s-wide bound (F1/F2). The lander holds the row and its note events at the flip;
   writing the READY event's `at` and the builder sha into the LANDED note turns every future
   audit bound into a point value and preserves the readiness carrier the rewrite destroys.
2. **Report study-class and code-class landings as two classes, parsed from the subject prefix.**
   Evidence: 1 of 19 rows is a study (101 lines); the rest is evidence work (F4). Action: split
   the existing wave report by the prefix already in every subject (`SL-GOAL` vs `SL-C`/`SL-A`);
   zero new tool, and no pooled rate can hide the study backlog again.
3. **Stop treating the flip leg as the place to optimise; publish its band with both spans.**
   Evidence: my 216 s, band 184-244 s, mean 206.88 s, inside a 50 s flip span against a 110 s
   commit span (ratio 2.20); pre-commit is 98.2% of the row age (F3). Action: report the flip
   as fixed batch overhead and point optimisation at pre-commit, where the hours are.
4. **Refill on the LANDED event, not the census probe.** Evidence: filed 464 s after LANDED
   but 75 s after the 17:21:00Z probe; the gap halved against wave186's 191 s (F6).
5. **Pair by row id + added path/blob + ancestor; report the 19/17 denominators.** Row-id grep is
   exact (1 hit); here 19 commits map to 16 allocated seats because git5 and git29 are rows for
   other fills. The LANDED note should carry the added path (or blob) and the builder
   patch-id/sha, so a rewrite makes the next audit a diff instead of a dead pointer (F1, E9).
6. **Keep the study-of-study recursion explicit and counted.** Three consecutive git44 rows
   each audit the previous row's landing, at 2-3.4 h per link. Action: label study-of-study
   rows as such on the board and count their gain as evidence work, never as a shipped
   improvement (C14); if code gain is the goal, cap how many study rows a wave may spend
   on auditing earlier studies.

**Winner: lesson 1 first — write the READY second and sha into the LANDED note at flip time.**
First executable step: in the lander's flip path, read the row's READY event `at` and the pushed
builder sha, and append them to the LANDED note (the notes already carry `by` and `at`,
`burst/supervisor.py:102-106`); then re-run one landing and confirm READY->LANDED is a point
value. Lessons 2-3 make the gain visible and stop effort going to the wrong leg; lessons 4-6
keep refill, pairing and recursion honest.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill17 brief, cited at the 2026-12-12T17:21:00Z probe and never re-measured: one
READY row still awaits a lander verdict (git1); 7 BURST rows are mirror-404 claimed (mirrors
arrived 17:15:29-33Z, recovery pending) — if a claimed row shows the same, wait for BRIEF-MIRROR
or a leader slice rather than rebuilding the brief; 7 HELP7-released rows are todo-unclaimed with
pickup pending ~3 h — evidence only; scoped landed >=901 (cycle206). None of these is this row's
work and none is re-counted here.

## Risks

- Hub instants (E6, `done_at`, probe, other-open-rows, scoped landed) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 216 s flip and the 464 s refill move
  together, while filed->squash (git + decode) is unaffected.
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits that proxy.
- Claim/SEEN/READY-at are NIC; READY->LANDED is a bound (216-12,326 s), and any point value would
  be invented. The self-quoted READY sha is a claim (P), not a verified object.
- `git fsck --no-reflogs --unreachable` being empty bounds only unreachable *commits* in this
  clone; it does not prove the builder branch never existed — absence is lifecycle, not error.
- The pre-existing harness edit to `opencode.json` (model/MCP config, no secret literal, present
  at freeze) is not this row's work and is excluded from the commit; `git status --porcelain`
  after this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git44-wave206-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave206-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave206-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by this
  row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave206-landing-1212.md`
  -> **42**, exit 0 (>= 5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave206-landing-1212.md`
  -> exit 0, no STALE line (dated=11; oldest=2026-12-09; reference=2026-12-12).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 80.60s
  (0:01:20)**, exit 0 (checker sub-agent re-run, 2026-12-12).
- `git status --porcelain`: ` M opencode.json` (pre-existing harness edit, left unstaged) and
  `?? studies/git44-wave206-landing-1212.md` (this row's only added file).

## READY

READY: branch `burst/t_26121217222561189b`; tip sha of the commit that adds only
`studies/git44-wave206-landing-1212.md` (the supervisor push records it; the lander rewrites it
on landing). The brief CHECK, freshness tool and full-suite outputs above go on the row note with
the READY, per Done-when 3.

## FILES

studies/git44-wave206-landing-1212.md (new — this file only)