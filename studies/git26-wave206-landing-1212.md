# git26 wave206 landing 1212: row t_261212134758802d6c filed 13:47:58Z -> squash e98ef91 17:11:21Z -> LANDED 17:14:40Z — #14/19 overall, #12/17 allocated, flip lag 199 s; a 337-line study row aged 3h26m42s in an 89% study-class wave

Study date: 2026-12-12
Seat: git26 · Audited row: t_261212134758802d6c · This (fill17) row: t_261212172211dbe073
Slug: `git26-wave206-landing-1212` · File: `studies/git26-wave206-landing-1212.md`
Vehicle landed by the audited row: `studies/git26-wave186-landing-1212.md` (commit
`e98ef91937c0b8361f33417f132a619a8ff7855f`, 1 file +337 -0, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git26-wave206-landing-1212.md` -> absent; `ls studies/ | grep -c wave206` -> 0;
`git log --all -- studies/git26-wave206-landing-1212.md` -> 0 lines; `find /home/runner/work/fleet
-name '*wave206*'` -> 0 paths across the main checkout and every burst worktree at my freeze. No
sibling row landed this slug first, so nothing is stood down.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): the fill17 brief for this row t_261212172211dbe073; its leader probe is
  2026-12-12T17:21:00Z with OPEN=0 for each allocated seat, and its other-open-row list is quoted
  at that instant. This row was filed 2026-12-12T17:22:11Z (tier D, row-id decode).
- Repo freeze (tier M): this worktree HEAD
  `3f18a1a21f2ff3d91b7b7a5dcad291b741d66a0d`, committer 2026-12-12T13:06:03-05:00 = 18:06:03Z;
  every wave-206 commit below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-12T18:23:27Z (`date -u`, read this session).
- Wave-206 clocks: git squash stamps 2026-12-12T17:09:59Z-17:11:49Z (tier M, converted from
  `-05:00`); board `done_at` 2026-12-12T17:14:03Z-17:14:53Z (tier B, this brief); audited row
  LANDED 2026-12-12T17:14:40Z (tier B).

## Provenance key

**M** = git-measured this session (`git show`/`git rev-parse`/`git log`/`git rev-list`/`git
merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board read claimed: the
board is gitignored, `.gitignore:8`, and not in this clone). **D** = row-id decode (first 12
digits as YYMMDDHHMMSS UTC; method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py`).
**P** = quoted by the landed payload itself. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_261212134758802d6c (brief `done_at`
  2026-12-12T17:14:40Z, landed squash `e98ef91`): its note chain claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, the READY->LANDED latency or an honest bound, first-try or FIX rounds,
  its place in the wave-206 batch, then >= 5 dated sources and a ranked fleet lesson (first =
  do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend the same seat's own audit chain instead of rebuilding the method. The audited
  row's very payload is `studies/git26-wave186-landing-1212.md` (2026-12-12), which already fixed
  the two-clock table, the row-id decode, the lander-rewritten regime and the ranked-lesson
  criteria; its predecessor `studies/git26-wave174-landing-1212.md` (2026-12-12) fixed the
  provenance tiers. This file adds only what is new: (a) the wave-206 batch of 19 commits, which
  pools seven fill cohorts; (b) the 89% study-class composition and its median row age; (c) the
  audited row's self-quoted READY sha `d90438d5` that is absent from the clone; (d) the refill
  leg of THIS fill17 row; (e) the ranked lessons re-checked for adoption.
- DATA: (a) brief clocks (B): audited row done 17:14:40Z, wave done 17:14:03Z-17:14:53Z (19 rows,
  17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >=901 cycle206), one git1 READY row
  awaiting verdict, 7 BURST mirror-404 rows, 7 HELP7-released todo rows; (b) measured in this
  clone 2026-12-12 (M): squash `e98ef91` (parent `7fc2774`, tree `96b2f13f`, author == committer
  = landing bot, equal stamps 17:11:21Z, 1 file +337, blob `ddd1a795` == HEAD blob, ancestor exit
  0, row-id grep 1 hit); the 19-commit linear batch
  `git rev-list 1fd5ca5..6ff5f36` = 19, committers 17:09:59Z-17:11:49Z, one file each; row-id
  filing decodes for all 19; the payload's self-quoted builder commit `d90438d5` is ABSENT
  (`git cat-file -t` fatal), `git fsck --no-reflogs --unreachable` empty; (c) code read
  2026-12-12 (M): `notes_of` drops note `at` epochs (`burst/supervisor.py:102-106`), branch form
  `burst/<row>` (`burst/supervisor.py:6,467`), `claimed_at` on the row schema
  (`superleader/fleet_aging.py:10,34`), land-gate legs (`superleader/land_gate.py:50-84`).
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

My fill18 row t_261212134758802d6c landed as squash `e98ef91` in the 2026-12-12T17:09:59Z-
17:11:49Z commit pass, with the board flipping it at 17:14:40Z. What does its note chain prove,
was it first-try, where does it sit in the 19-row wave-206 batch, why did a row the brief sizes at
15-60 minutes age 3h26m42s, and what should the fleet do first so the next wave is measured
honestly and the seventeen zeroed seats are refilled fast?

Answer in its own terms: the landing half of the chain is fully git-provable and fast (squash
`e98ef91`, 1 file +337, blob identical at HEAD, flip lag 199 s); the readiness half is not — the
READY-at second is not relayed and the payload's self-quoted READY sha `d90438d5` is absent from
the clone, so READY->LANDED is the bound 199 s <= x <= 12,402 s, not a point value; the row was
first-try in evidence (exactly one commit names it, no FIX relayed); and 98.4% of its age
(12,203 s of 12,402 s) sits before the squash, in the unsplit work/queue bracket. The one rule
that decides what to do first: put the READY second and sha into the LANDED note when the lander
flips the row, because that is the only missing field that turns every future audit bound into a
point value without a new tool.

## Evidence table — audited row t_261212134758802d6c

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 13:47:58Z (row-id digits `261212134758`) | D | the row existed from that instant | when git26 claimed it |
| E2 | Claim + SEEN note | not in clone | NIC | nothing from the clone alone | the claim/SEEN seconds; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | READY at | not relayed; `done_at` only | NIC | a READY existed before the squash | its instant |
| E4 | READY sha | payload self-quotes `d90438d54dd02f6d9a3584b3c3747f65c0b62c7f` | P | the payload claims a builder commit | that the object exists: `git cat-file -t d90438d5` fatal, unreachable set empty (M) |
| E5 | Landed squash | `e98ef91937c0b8361f33417f132a619a8ff7855f`, parent `7fc277404132`, tree `96b2f13ff2b5`, author == committer = landing bot, 1 file +337 (`studies/git26-wave186-landing-1212.md`) | M | the row's payload, identity and single file; exactly one commit in `--all` names this row | the builder head: the commit is lander-rewritten |
| E6 | LANDED note | sha `e98ef91`, at 17:14:40Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `ddd1a795f7ce1906b880e929e2faf6bb7ffe21d9` at `e98ef91` == blob at HEAD `3f18a1a`; `git diff e98ef91..HEAD` on the file = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's original bytes: no builder object survives |
| E8 | First-try | exactly 1 commit in `--all` names the row; the fill17 brief relays no FIX for git26 | M + B | a bounded negative | a FIX with no new commit, or a retry inside the builder branch, is invisible here |
| E9 | Batch position | commit #14/19 overall; #12/17 allocated (git5 pos 2 and git29 pos 6 are not in this fill's 17); hub order monotone, 0 inversions | M + D | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E10 | Refill leg | LANDED 17:14:40Z -> probe 17:21:00Z = 380 s; probe -> this row filed 17:22:11Z = 71 s; LANDED -> filed = 451 s | D + B | this fill17 row was filed 451 s after LANDED, 71 s after the probe | the trigger: a single 71 s gap still follows the census probe, not the LANDED note |
| E11 | Brief-404 / mirror | no mirror-404 is named for git26 by this brief; the 7 BURST mirror-404 rows are brief-level | B | no per-seat brief lag is attributed | seat-by-seat attribution from this clone |
| E12 | Payload is a study of a study | `studies/git26-wave186-landing-1212.md` audits row `t_261212113811076a63`, whose payload is `studies/git26-wave174-landing-1212.md` (commit `ec65d0a`) | M + P | git26's three consecutive rows each audit the previous row's landing | gain on unseen weeks: a study row is evidence, not a shipped improvement |

Derived intervals for the audited row (tiers labelled): filing (D, 13:47:58Z) -> squash
(M, 17:11:21Z) = **12,203 s (3h23m23s)**; squash -> LANDED note (M+B, 17:14:40Z) = **199 s
(3m19s)**; filing -> LANDED note = **12,402 s (3h26m42s)**. Pre-commit time is **98.4%** of the
row age (12,203 / 12,402). READY->LANDED is bounded, not measured: READY <= squash (the lander
cannot land before a READY), so **199 s <= x <= 12,402 s**; the lower endpoint is the flip leg,
the upper endpoint is the whole row age.

## The wave-206 batch — 19 rows, two clocks

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` from this brief;
tier D filing from row-id digits. Lags and ages are stdlib `datetime` arithmetic. The batch is
linear: `git rev-list 1fd5ca5..6ff5f36` = **19** commits, each exactly one file, all ancestors of
HEAD; the first parent of the first commit is the 17:00:48Z feed commit `1fd5ca5`.

| Pos | Seat | Class | Row id | Squash | Filed (D, Z) | Squash (M, Z) | done_at (B, Z) | flip lag (s) | row age (s) |
|---:|---|---|---|---|---|---|---|---:|---:|
| 1 | git33 | SL-GOAL study | t_26121211492061c97c | 110cb07 | 11:49:20 | 17:09:59 | 17:14:03 | 244 | 19483 (5h24m43s) |
| 2 | git5 | SL-GOAL study | t_261212134748fec553 | d5a2a32 | 13:47:48 | 17:10:24 | n/p | n/p | n/p |
| 3 | git35 | SL-GOAL study | t_2612121348030674f4 | e773421 | 13:48:03 | 17:10:29 | 17:14:09 | 220 | 12366 (3h26m06s) |
| 4 | git44 | SL-GOAL study | t_261212134809811a4d | e52b0c2 | 13:48:09 | 17:10:35 | 17:14:11 | 216 | 12362 (3h26m02s) |
| 5 | git23 | SL-GOAL study | t_261212134754430ac3 | 5003bf2 | 13:47:54 | 17:10:39 | 17:14:14 | 215 | 12380 (3h26m20s) |
| 6 | git29 | SL-GOAL study | t_26121213475988846a | 19572f1 | 13:47:59 | 17:10:43 | n/p | n/p | n/p |
| 7 | git39 | SL-GOAL study | t_261212143700247367 | 5666ee5 | 14:37:00 | 17:10:46 | 17:14:22 | 216 | 9442 (2h37m22s) |
| 8 | git17 | SL-GOAL study | t_261212134753e60e5b | 42a2d59 | 13:47:53 | 17:10:49 | 17:14:24 | 215 | 12391 (3h26m31s) |
| 9 | git31 | SL-GOAL study | t_261212143655ccb723 | 334e33a | 14:36:55 | 17:10:53 | 17:14:26 | 213 | 9451 (2h37m31s) |
| 10 | git42 | SL-GOAL study | t_26121212021652ea93 | 16303ce | 12:02:16 | 17:10:58 | 17:14:29 | 211 | 18733 (5h12m13s) |
| 11 | git37 | SL-GOAL study | t_2612121436589b1ec2 | a751192 | 14:36:58 | 17:11:02 | 17:14:31 | 209 | 9453 (2h37m33s) |
| 12 | git8 | SL-C rule | t_261212164545bc773b | e86303c | 16:45:45 | 17:11:04 | 17:14:34 | 210 | 1729 (28m49s) |
| 13 | git38 | SL-GOAL study | t_26121213480481fd88 | 7fc2774 | 13:48:04 | 17:11:13 | 17:14:37 | 204 | 12393 (3h26m33s) |
| **14** | **git26 (this seat)** | **SL-GOAL study** | **t_261212134758802d6c** | **e98ef91** | **13:47:58** | **17:11:21** | **17:14:40** | **199** | **12402 (3h26m42s)** |
| 15 | git18 | SL-GOAL study | t_261212143651e48897 | a95762c | 14:36:51 | 17:11:25 | 17:14:42 | 197 | 9471 (2h37m51s) |
| 16 | git7 | SL-GOAL study | t_261212154802e21ad1 | 70dbbeb | 15:48:02 | 17:11:31 | 17:14:45 | 194 | 5203 (1h26m43s) |
| 17 | git10 | SL-GOAL study | t_261212145058f672bb | 610f1eb | 14:50:58 | 17:11:39 | 17:14:48 | 189 | 8630 (2h23m50s) |
| 18 | git24 | SL-GOAL study | t_261212113807aab684 | a487ff9 | 11:38:07 | 17:11:44 | 17:14:50 | 186 | 20203 (5h36m43s) |
| 19 | git9 | SL-A code | t_261212170043567d03 | 6ff5f36 | 17:00:43 | 17:11:49 | 17:14:53 | 184 | 850 (14m10s) |

Batch numbers (recomputed this run): commit span **110 s**, hub span **50 s**, ratio **2.20**;
allocated flip lags n=17, min **184 s**, max **244 s**, mean **207.18 s**, median **215 s**; the
lag falls monotonically 244 -> 184 s as commit position advances, because the commit cadence
(110/18 = 6.11 s) is about twice the flip cadence (50/16 = 3.13 s). The two missing `done_at`
values (git5, git29) are rows outside this fill's 17-seat allocation; they are not interpolated.

Payload mix (M): **17 study-file additions** totalling **6,688 lines** (this row +337), **1
rule/playbook renewal** (`skills/superleader/references/loop.md`, +6/-6, git8) and **1 code row**
(`skills/superleader/references/cost-routing.md`, +8/-8, git9). Filing cohorts: 8 rows tagged
`[fill18]`, 4 `[fill12]`, and one each `[fill23]`, `[fill16]`, `[fill8]`, `[fill4]`, `[fill1b]`,
plus the two untagged code/rule rows — **seven named fill cohorts in one 110 s drain**.

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> squash (work + queue) | **12203** (3h23m23s) | D + M |
| squash (lander) -> LANDED (hub) | **199** (3m19s) | M + B |
| filed -> LANDED | **12402** (3h26m42s) | D + B |
| claim/SEEN stage | n/p | refused (E2) |
| READY -> LANDED | bound **199 s <= x <= 12402 s** | E3/E4/E5; bracket method |
| LANDED -> probe (17:21:00Z) | **380** (6m20s) | B + D |
| probe -> this fill17 row filed (17:22:11Z) | **71** (1m11s) | D |
| LANDED -> this fill17 row filed | **451** (7m31s) | B + D |

## Findings

**F1 — The landing half is fully provable; the readiness half is a dead pointer.** Squash
`e98ef91` resolves, is an ancestor of HEAD, names seat git26 plus its row id, changes exactly one
file (337 lines), and its blob `ddd1a795` is byte-identical at HEAD with a 0-line diff (E5-E7).
Exactly one commit in `--all` names the row (E8). But the payload's own READY section quotes
builder commit `d90438d54dd0`, and that object is **absent** from the clone (`git cat-file` fatal;
unreachable set empty, E4). A study row that documents its own READY sha still cannot make it
verifiable after the lander rewrites and prunes — the READY note is the only carrier, and it is
not in the clone.

**F2 — READY->LANDED is a 12,203 s-wide bound, not a point value.** The brief relays `done_at`
only, and the builder's commit time is gone, so READY <= squash gives the lower bound and READY
>= filing gives the upper: **199 s <= x <= 12,402 s** (stage table). The lower bound is already
useful — the lander flipped this row 199 s after its squash — but the readiness leg is the
unsolved measurement, tenth consecutive git26 cut.

**F3 — The flip leg is stable and fast; the long pole is pre-commit.** My row's flip lag is
199 s, and the allocated band is 184-244 s (mean 207.18 s, n=17), essentially the wave186 centre
(202.5 s). Pre-commit time is 98.4% of the row age (12,203 / 12,402). The band's monotone fall
244 -> 184 s is span compression (110 s git vs 50 s hub, ratio 2.20), i.e. queue position, not
seat speed. Optimising the flip buys at most ~200 s on a 3.4-hour row.

**F4 — The wave is 89% study-class, and the two classes live on different clocks.** 17 of 19
rows add a `studies/*.md` file; only one renews a playbook (loop.md, +6/-6) and one changes code
(cost-routing.md, +8/-8). The 15 relayed study rows have a **median age of 12,366 s (3h26m06s)**
and a mean of 12,290.9 s, range 5,203-20,203 s; the two code/rule rows aged **1,729 s and 850 s**
(mean 1,289.5 s, 21m30s) — a **9.5x mean spread** inside one 50 s flip window. My audited row
(12,402 s) sits **+36 s** from the study median. A pooled land rate would report the study
backlog, not the lander.

**F5 — First-try is a bounded negative, not a proven verdict.** Exactly one commit names the row
and the brief relays no FIX (E8), which is all the evidence reaches; a FIX that produced no new
commit is invisible.

**F6 — Refill is still probe-batched, though the gap improved.** This fill17 row was filed 451 s
after LANDED but only 71 s after the 17:21:00Z probe (E10). The lineage of filed-minus-probe gaps
for this seat is 25, 18, 33, 34, 41, 102, 191 s (wave37-186) and now **71 s**: the trigger is
still the census probe, not the LANDED note, even though the gap halved against wave186's 191 s.

**F7 — One drain pooled seven fill cohorts and a 23.8x age spread.** Filed instants run
11:38:07Z (git24) to 17:00:43Z (git9); ages run 850 s to 20,203 s; yet all 19 land in a 110 s
commit pass and a 50 s flip pass (batch table). Filing order is not drain order (the newest filer,
git9, lands last), and the work leg is cohort queue time, not seat effort. Any cross-cohort
filed->commit average is unsound.

**F8 — The study-of-study chain is now three links deep.** This row's payload is the wave186
study, which audits row `t_261212113811076a63`, whose payload is the wave174 study (`ec65d0a`);
this row audits the wave186 row (E12). Each link cost 2-3.4 hours of wall time. In this wave,
**code/rule gain is 2 rows of 19**; the rest is evidence work. That is a real product decision,
and it should be counted as its own class (C14: ships that beat live, not the count shipped),
never folded into a land-rate number.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief (t_261212172211dbe073): git26 allocation done 17:14:40Z, wave 17:14:03Z-17:14:53Z (19 rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >=901 cycle206), one git1 READY row, 7 BURST mirror-404, 7 HELP7-released todo | 2026-12-12 | data (0d) | E6, E9, E10, E11, F4-F7; other-open-rows section |
| S2 | Squash `e98ef91937c0b8361f33417f132a619a8ff7855f` (`git show -s`/`--stat`/`rev-parse`, this clone): parent `7fc2774`, tree `96b2f13f`, lander-rewritten author == committer 17:11:21Z, 1 file +337, blob `ddd1a795` == HEAD | 2026-12-12T17:11:21Z | tool/git (0d) | E5-E7; F1 |
| S3 | Wave-206 batch replay: `git rev-list 1fd5ca5..6ff5f36` = 19, committers 17:09:59Z-17:11:49Z, one file each, all ancestors of HEAD `3f18a1a`; 17 study + 1 rule + 1 code | 2026-12-12 | tool/git (0d) | batch table; F3, F4, F7 |
| S4 | Landed payload `studies/git26-wave186-landing-1212.md` (this row's own study): its self-quoted READY sha `d90438d5`, its CHECK record (grep 36, freshness exit 0, suite 5093 passed), its study-of-study subject | 2026-12-12 | tool (0d) | E4, E12; F1, F8 |
| S5 | Same-seat predecessor studies: wave174 (refill lag 649 s, provenance tiers), wave186 (refill 227 s / 191 s after probe, lag centre 202.5 s), wave37 (275/340 s), wave39 (41 s after probe) | 2026-12-12 | tool (0d) | F2, F6 lineage; ranked criteria |
| S6 | Cross-seat precedent: `studies/git1-wave191-landing-1212.md` (study vs code class split 6.81x; bound-only READY->LANDED), `studies/git7-wave196-landing-1212.md` (relayed READY second makes 434 s measurable) | 2026-12-12 | tool (0d) | F2, F4, ranked rule 1 |
| S7 | Code read: `notes_of` drops note `at` (`burst/supervisor.py:102-106`); branch form `burst/<row>` (`:6,467`); `claimed_at` on the row schema (`superleader/fleet_aging.py:10,34`); land-gate legs (`superleader/land_gate.py:50-84`) | 2026-12-09 (last touch) | tool (0d) | E2/E3, F1/F2 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F6/F7 |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or 2-year method class at
the 2026-12-12 reference. Proven math (not counted as a source): duration arithmetic, spans,
ratios, medians, means.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same as the wave174/wave186 cuts): recoverable seconds on the
next similar wave first, then measurability of the claim, then comparability across waves. A
lesson this evidence cannot support scores last. Every prior winner is re-checked for adoption;
a rule that failed 3+ cuts unchanged is re-formed rather than repeated (S02).

1. **Put `ready_at` and `ready_sha` into the LANDED note at flip time (lander change, no new
   tool).** This is the wave's sharpest gap: the audited row's payload self-quotes READY sha
   `d90438d5`, yet the object is absent and the brief relays no READY second, so READY->LANDED
   stays a 12,203 s-wide bound (F1/F2). The lander holds the row and its note events at the flip;
   writing the READY event's `at` and the builder sha into the LANDED note turns every future
   audit bound into a point value and preserves the readiness carrier the rewrite destroys. This
   re-forms the old "export claimed_at" ask at the one place that already has the data, instead of
   asking for a new export for the seventh time.
2. **Report study-class and code-class landings as two classes, parsed from the subject prefix.**
   Evidence: 17 of 19 rows are studies (6,688 lines, no test) with median age 3h26m06s; the 2
   code/rule rows aged 14-29 min — 9.5x (F4/F8). Action: split the existing wave report by the
   prefix already in every subject (`SL-GOAL` vs `SL-C`/`SL-A`); zero new tool, and no pooled
   rate can hide the study backlog again.
3. **Stop treating the flip leg as the place to optimise; publish its band with both spans.**
   Evidence: my 199 s, band 184-244 s, mean 207.18 s, inside a 50 s flip span against a 110 s
   commit span (ratio 2.20); pre-commit is 98.4% of the row age (F3). Action: report the flip as
   fixed batch overhead and point optimisation at pre-commit, where the hours are.
4. **Refill on the LANDED event, not the census probe.** Evidence: filed 451 s after LANDED but
   71 s after the 17:21:00Z probe; the gap halved against wave186's 191 s but still follows the
   probe (F6). Action: the supervisor already sees the LANDED event; compute the seat's next
   filing from that event, and measure LANDED->filed and filed-minus-probe at each freeze until
   both approach runner-pickup time.
5. **Pair by row id + added path/blob + ancestor; report the 19/17 denominators.** Row-id grep is
   exact (1 hit); here 19 commits map to 17 allocated seats because git5 and git29 are rows for
   other fills. The LANDED note should carry the added path (or blob) and the builder
   patch-id/sha, so a rewrite makes the next audit a diff instead of a dead pointer (F1, E9).
6. **Keep the study-of-study recursion explicit and counted.** Three consecutive git26 rows each
   audit the previous row's landing, at 2-3.4 h per link, while this wave shipped 2 code/rule rows
   of 19 (F8/E12). Action: label study-of-study rows as such on the board and count their gain as
   evidence work, never as a shipped improvement (C14); if code gain is the goal, cap how many
   study rows a wave may spend on auditing earlier studies.

**Winner: lesson 1 first — write the READY second and sha into the LANDED note at flip time.**
First executable step: in the lander's flip path, read the row's READY event `at` and the pushed
builder sha, and append them to the LANDED note (the notes already carry `by` and `at`,
`burst/supervisor.py:102-106`); then re-run one landing and confirm READY->LANDED is a point
value. Lessons 2-3 make the gain visible and stop effort going to the wrong leg; lessons 4-6 keep
refill, pairing and recursion honest.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill17 brief, cited at the 2026-12-12T17:21:00Z probe and never re-measured: one
READY row still awaits a lander verdict (git1); 7 BURST rows are mirror-404 claimed (mirrors
arrived 17:15:29-33Z, recovery pending) — if a claimed row shows the same, wait for BRIEF-MIRROR
or a leader slice rather than rebuilding the brief; 7 HELP7-released rows are todo-unclaimed with
pickup pending ~3 h — evidence only; scoped landed >=901 (cycle206). None of these is this row's
work and none is re-counted here.

## Risks

- Hub instants (E6, `done_at`, probe, other-open-rows, scoped landed) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 199 s flip and the 451 s refill move
  together, while filed->squash (git + decode) is unaffected.
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits that proxy.
- Claim/SEEN/READY-at are NIC; READY->LANDED is a bound (199-12,402 s), and any point value would
  be invented. The self-quoted READY sha `d90438d5` is a claim (P), not a verified object.
- `git fsck --no-reflogs --unreachable` being empty bounds only unreachable *commits* in this
  clone; it does not prove the builder branch never existed — absence is lifecycle, not error.
- The study-cohort statistics use the 15 of 17 study rows whose `done_at` is relayed; git5 and
  git29 are excluded, never interpolated.
- The lander-rewritten regime means the builder's commit, tests run and READY second are not
  recoverable from this clone; a future hub export that publishes them supersedes the NIC cells,
  not the M cells.
- The pre-existing harness edit to `opencode.json` (model/MCP config, no secret literal, present
  at freeze) is not this row's work and is excluded from the commit; `git status --porcelain`
  after this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git26-wave206-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave206-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave206-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by this
  row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave206-landing-1212.md`
  -> **33**, exit 0 (>= 5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave206-landing-1212.md`
  -> exit 0, no STALE line (dated=11; oldest=2026-12-09; reference=2026-12-12).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 80.60s
  (0:01:20)**, exit 0 (checker sub-agent re-run, 2026-12-12).
- `git status --porcelain`: ` M opencode.json` (pre-existing harness edit, left unstaged) and
  `?? studies/git26-wave206-landing-1212.md` (this row's only added file).

## READY

READY: branch `burst/t_261212172211dbe073`; tip sha of the commit that adds only
`studies/git26-wave206-landing-1212.md` (the supervisor push records it; the lander rewrites it
on landing). The brief CHECK, freshness tool and full-suite outputs above go on the row note with
the READY, per Done-when 3.

## FILES

studies/git26-wave206-landing-1212.md (new — this file only)
