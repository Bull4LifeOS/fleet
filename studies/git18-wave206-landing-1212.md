# git18 wave206 landing 1212: row t_261212143651e48897 filed 14:36:51Z -> squash a95762c 17:11:25Z -> LANDED 17:14:42Z — #15/19 overall, #13/17 allocated, flip lag 197 s; a 546-line wave191 study whose own CHECK block deferred its numbers and never carried them

Study date: 2026-12-12
Seat: git18 · Audited row: t_261212143651e48897 · This (fill17) row: t_2612121722071f9350
Slug: `git18-wave206-landing-1212` · File: `studies/git18-wave206-landing-1212.md`
Vehicle landed by the audited row: `studies/git18-wave191-landing-1212.md` (commit
`a95762ce3b6b4c215439641e20effa5e8893e10d`, 1 file +546 -0, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git18-wave206-landing-1212.md` -> absent; `git log --all --oneline --
studies/git18-wave206-landing-1212.md` -> 0 lines; `find /home/runner/work/fleet -name
'git18-wave206-landing-1212.md'` -> 0 paths across the main checkout and every burst
worktree at my freeze. No sibling row landed this slug first, so nothing is stood down.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): the fill17 brief for this row t_2612121722071f9350; its leader probe
  is 2026-12-12T17:21:00Z with OPEN=0 for each allocated seat, and its other-open-row list is
  quoted at that instant. This row was filed 2026-12-12T17:22:07Z (tier D, row-id decode).
- Repo freeze (tier M): this worktree HEAD
  `1e04f00098d9a48c3425fa082a5c8f1c335973d5`, committer 2026-12-12T13:40:28-05:00 = 18:40:28Z;
  every wave-206 commit below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-12T19:07:19Z (`date -u`, read this session).
- Wave-206 clocks: git squash stamps 2026-12-12T17:09:59Z-17:11:49Z (tier M, converted from
  `-05:00`); board `done_at` 2026-12-12T17:14:03Z-17:14:53Z (tier B, this brief); audited row
  LANDED 2026-12-12T17:14:42Z (tier B).

## Provenance key

**M** = git-measured this session (`git show`/`git rev-parse`/`git log`/`git rev-list`/`git
merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board read claimed: the
board is gitignored, `.gitignore:7-8`, and not in this clone). **D** = row-id decode (first 12
digits as YYMMDDHHMMSS UTC; method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py`).
**P** = quoted by the landed payload itself. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_261212143651e48897 (brief `done_at`
  2026-12-12T17:14:42Z, landed squash `a95762c`): its note chain claim/SEEN -> READY at/by/sha
  -> LANDED note sha/at, the READY->LANDED latency or an honest bound, first-try or FIX rounds,
  its place in the wave-206 batch, then >= 5 dated sources and a ranked fleet lesson (first =
  do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend the same seat's own audit chain instead of rebuilding the method. The audited
  row's payload is `studies/git18-wave191-landing-1212.md` (2026-12-12), which already fixed the
  G/B/D provenance split, the wave-table method, the row-id decode and the ranked-lesson
  criteria; its predecessor `studies/git18-wave174-landing-1212.md` (2026-12-12) fixed the
  refill-leg accounting. This file adds only what is new: (a) the wave-206 batch of 19 commits,
  which pools seven fill cohorts; (b) the audited row's self-quoted READY shas `39fc29cce40a` /
  `39fc29c1d0a1` and their measured absence from the clone; (c) the audited payload's own CHECK
  block, which defers every number and carries none; (d) the fill17 refill leg of THIS row; (e)
  the ranked lessons re-checked for adoption against the auditor's own first-ranked rule.
- DATA: (a) brief clocks (B): audited row done 17:14:42Z, wave done 17:14:03Z-17:14:53Z (19
  rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >=901 cycle206), one git1 READY
  row awaiting verdict, 7 BURST mirror-404 rows, 7 HELP7-released todo rows; (b) measured in this
  clone 2026-12-12 (M): squash `a95762c` (parent `e98ef91`, tree `7fd2523a`, author == committer
  = landing bot, equal stamps 17:11:25Z, 1 file +546, blob `5614e193` == HEAD blob, ancestor
  exit 0, row-id grep 1 hit, child `70dbbeb`); the 19-commit linear batch
  `git rev-list 1fd5ca5..6ff5f36` = 19, committers 17:09:59Z-17:11:49Z, one file each; row-id
  filing decodes for all 19; the payload's self-quoted READY shas `39fc29cce40a` and
  `39fc29c1d0a1` are ABSENT (`git cat-file -t` fatal for both), `git fsck --no-reflogs
  --unreachable` empty; (c) code read 2026-12-12 (M): `notes_of` drops note `at` epochs
  (`burst/supervisor.py:102-105`), branch form `burst/<row>` (`burst/supervisor.py:6,467`),
  land-gate legs (`superleader/land_gate.py:50-84`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell; (3) the
  wave-206 batch table over both clocks with flip lags and row ages recomputed in stdlib
  `datetime`; (4) READY->LANDED as a bound, never a point value; (5) squash equivalence by blob +
  ancestor + diff; (6) first-try as a bounded negative; (7) the audited payload's CHECK block
  held against its own claims; (8) refill leg of this fill17 row; (9) findings, (10) >= 5 dated
  sources, (11) ranked lessons with the winner first; (12) brief CHECK, freshness tool and full
  suite via the checker sub-agent, output pasted below.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is excluded per `studies/git18-wave191-landing-1212.md`
  and the wave174 precedent); evidence table with row id + timestamps and stated freezes; >= 5
  dated sources inside their classes; ranked conclusion with a named first step; brief CHECK >= 5;
  suite green. `tools/test_study_door.py` is absent in this clone (measured 2026-12-12: `tools/`
  holds `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the file, as
  in the landed predecessors.

## Question

My fill12 row t_261212143651e48897 landed as squash `a95762c` in the 2026-12-12T17:09:59Z-
17:11:49Z commit pass, with the board flipping it at 17:14:42Z. What does its note chain prove,
was it first-try, where does it sit in the 19-row wave-206 batch, and — since its payload is the
seat's own wave191 audit — did that audit carry the evidence it promised? Then what should the
fleet do first so the next wave is measured honestly and the seventeen zeroed seats are refilled
fast?

Answer in its own terms: the landing half of the chain is fully git-provable and fast (squash
`a95762c`, 1 file +546, blob identical at HEAD, flip lag 197 s); the readiness half is not — the
READY-at second is not relayed and the payload's self-quoted READY shas `39fc29cce40a` /
`39fc29c1d0a1` are absent from the clone, so READY->LANDED is the bound 197 s <= x <= 9,471 s,
not a point value; the row was first-try in evidence (exactly one commit names it, no FIX
relayed); and 97.92% of its age (9,274 s of 9,471 s) sits before the squash, in the unsplit
work/queue bracket. The audited payload's own CHECK block is the sharp finding: it says the grep
count is "carried below" with nothing below, freshness "expected exit 0", and pytest "see the
checker-reported ... RESULT line" with no RESULT line — yet the row landed, so the gate accepted a
self-check that names no number. The one rule that decides what to do first: make the land gate
reject a CHECK block that does not contain the literal command output, because a study row that
promises evidence and omits it is exactly the class-4/class-12 failure this kit exists to stop.

## Evidence table — audited row t_261212143651e48897

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 14:36:51Z (row-id digits `261212143651`) | D | the row existed from that instant | when git18 claimed it |
| E2 | Claim + SEEN note | not in clone | NIC | nothing from the clone alone | the claim/SEEN seconds; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-105`, M) |
| E3 | READY at | not relayed; `done_at` only | NIC | a READY existed before the squash | its instant |
| E4 | READY sha | payload self-quotes tip `39fc29cce40a` and first-carrier `39fc29c1d0a1` (`studies/git18-wave191-landing-1212.md:523-524`) | P | the payload claims a builder commit | that either object exists: `git cat-file -t` fatal for both, unreachable set empty (M) |
| E5 | Landed squash | `a95762ce3b6b4c215439641e20effa5e8893e10d`, parent `e98ef91937c0`, tree `7fd2523a8089`, author == committer = landing bot, 1 file +546 (`studies/git18-wave191-landing-1212.md`), child `70dbbeb` | M | the row's payload, identity and single file; exactly one commit in `--all` names this row | the builder head: the commit is lander-rewritten |
| E6 | LANDED note | sha `a95762c`, at 17:14:42Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `5614e19375995771da03c94d0127d9f3b87dc5df` at `a95762c` == blob at HEAD `1e04f00`; `git diff a95762c..HEAD` on the file = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's original bytes: no builder object survives |
| E8 | First-try | exactly 1 commit in `--all` names the row; the fill17 brief relays no FIX for git18 | M + B | a bounded negative | a FIX with no new commit, or a retry inside the builder branch, is invisible here |
| E9 | Batch position | commit #15/19 overall; #13/17 allocated (git5 pos 2 and git29 pos 6 are not in this fill's 17) | M + D | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E10 | Refill leg | LANDED 17:14:42Z -> probe 17:21:00Z = 378 s; probe -> this row filed 17:22:07Z = 67 s; LANDED -> filed = 445 s | D + B | this fill17 row was filed 445 s after LANDED, 67 s after the probe | the trigger: a single 67 s gap still follows the census probe, not the LANDED note |
| E11 | Audited payload's CHECK block | grep count "carried below" (`:502`), freshness "expected exit 0" (`:506`), pytest "see the ... RESULT line" (`:518-519`); no RESULT line exists | P | the payload self-reports measured checks | any measured number: the file carries none of the three |
| E12 | Payload is a study of a study | `studies/git18-wave191-landing-1212.md` audits row `t_2612121137590f0102`, whose payload is `studies/git18-wave174-landing-1212.md` (commit `5dba3be`), which audits `t_261212103357a6551d` (payload `studies/git18-pool-health-first-try-rate-1212.md`) | M + P | git18's rows form a four-link audit chain | gain on unseen weeks: a study row is evidence, not a shipped improvement |

Derived intervals for the audited row (tiers labelled): filing (D, 14:36:51Z) -> squash
(M, 17:11:25Z) = **9,274 s (2h34m34s)**; squash -> LANDED note (M+B, 17:14:42Z) = **197 s
(3m17s)**; filing -> LANDED note = **9,471 s (2h37m51s)**. Pre-commit time is **97.92%** of the
row age (9,274 / 9,471). READY->LANDED is bounded, not measured: READY <= squash (the lander
cannot land before a READY), so **197 s <= x <= 9,471 s**; the lower endpoint is the flip leg,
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
| 14 | git26 | SL-GOAL study | t_261212134758802d6c | e98ef91 | 13:47:58 | 17:11:21 | 17:14:40 | 199 | 12402 (3h26m42s) |
| **15** | **git18 (this seat)** | **SL-GOAL study** | **t_261212143651e48897** | **a95762c** | **14:36:51** | **17:11:25** | **17:14:42** | **197** | **9471 (2h37m51s)** |
| 16 | git7 | SL-GOAL study | t_261212154802e21ad1 | 70dbbeb | 15:48:02 | 17:11:31 | 17:14:45 | 194 | 5203 (1h26m43s) |
| 17 | git10 | SL-GOAL study | t_261212145058f672bb | 610f1eb | 14:50:58 | 17:11:39 | 17:14:48 | 189 | 8630 (2h23m50s) |
| 18 | git24 | SL-GOAL study | t_261212113807aab684 | a487ff9 | 11:38:07 | 17:11:44 | 17:14:50 | 186 | 20203 (5h36m43s) |
| 19 | git9 | SL-A code | t_261212170043567d03 | 6ff5f36 | 17:00:43 | 17:11:49 | 17:14:53 | 184 | 850 (14m10s) |

Batch numbers (recomputed this run): commit span **110 s**, hub span **50 s**, ratio **2.20**;
allocated flip lags n=17, min **184 s**, max **244 s**, mean **207.18 s**, median **210 s**. The
lag falls overall from 244 s to 184 s as commit position advances, but **not strictly
monotonically**: there are two small inversions (pos 7 at 216 s > pos 5 at 215 s; pos 12 at
210 s > pos 11 at 209 s), because the commit cadence (110/18 = 6.11 s) is only about twice the
flip cadence (50/16 = 3.13 s). The two missing `done_at` values (git5, git29) are rows outside
this fill's 17-seat allocation; they are not interpolated.

Payload mix (M): **17 study-file additions** totalling **6,688 lines** (this row +546), **1
rule/playbook renewal** (`skills/superleader/references/loop.md`, +6/-6, git8) and **1 code row**
(`skills/superleader/references/cost-routing.md`, +8/-8, git9), total 6,702 insertions. Filing
cohorts: 8 rows tagged `[fill18]`, 4 `[fill12]`, and one each `[fill23]`, `[fill16]`, `[fill8]`,
`[fill4]`, `[fill1b]`, plus the two untagged code/rule rows — **seven named fill cohorts in one
110 s drain**.

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---:|---|
| filed -> squash (work + queue) | **9274** (2h34m34s) | D + M |
| squash (lander) -> LANDED (hub) | **197** (3m17s) | M + B |
| filed -> LANDED | **9471** (2h37m51s) | D + B |
| claim/SEEN stage | n/p | refused (E2) |
| READY -> LANDED | bound **197 s <= x <= 9471 s** | E3/E4/E5; bracket method |
| LANDED -> probe (17:21:00Z) | **378** (6m18s) | B + D |
| probe -> this fill17 row filed (17:22:07Z) | **67** (1m07s) | D |
| LANDED -> this fill17 row filed | **445** (7m25s) | B + D |

## Findings

**F1 — The landing half is fully provable; the readiness half is a dead pointer.** Squash
`a95762c` resolves, is an ancestor of HEAD, names seat git18 plus its row id, changes exactly one
file (546 lines), and its blob `5614e193` is byte-identical at HEAD with a 0-line diff (E5-E7).
Exactly one commit in `--all` names the row (E8). But the payload's own READY note quotes builder
shas `39fc29cce40a` (tip) and `39fc29c1d0a1` (first carrier), and **both objects are absent**
from the clone (`git cat-file` fatal; unreachable set empty, E4). A study row that documents its
own READY shas still cannot make them verifiable after the lander rewrites and prunes — the
READY note is the only carrier, and it is not in the clone. This repeats git26's `d90438d5`
defect on a second seat, so it is systemic, not a one-off.

**F2 — The audited payload's CHECK block promises measurements and carries none.** The wave191
study — a row whose entire subject is evidence discipline — ends with: grep "measured count
carried below by the checker" (`:502`, and nothing is carried below it), freshness "expected exit
0" (`:506`), and pytest "see the checker-reported ... pass count carried on the RESULT line"
(`:518-519`, and no RESULT line exists anywhere in the file; the only `RESULT` tokens are the two
promises themselves). The row still landed as `a95762c`. So the land gate accepted a CHECK
section that contains **no literal number, exit code or command output** (E11). That is the exact
class-4/class-12 failure the kit's exam names; shipping a study that models the failure is the
strongest evidence this wave produced.

**F3 — The flip leg is stable and fast; the long pole is pre-commit.** My row's flip lag is
197 s, and the allocated band is 184-244 s (mean 207.18 s, median 210 s, n=17), essentially the
wave186/wave191 centre. Pre-commit time is **97.92%** of the row age (9,274 / 9,471). The band's
overall fall 244 -> 184 s is span compression (110 s git vs 50 s hub, ratio 2.20) with two small
inversions, i.e. queue position, not seat speed. Optimising the flip buys at most ~200 s on a
2.6-hour row.

**F4 — The wave is 89% study-class, and the two classes live on different clocks.** 17 of 19
rows add a `studies/*.md` file; only one renews a playbook (loop.md, +6/-6) and one changes code
(cost-routing.md, +8/-8). The 15 relayed study rows have a **median age of 12,366 s (3h26m06s)**
and a mean of 12,290.9 s, range 5,203-20,203 s; the two code/rule rows aged **1,729 s and 850 s**
(mean 1,289.5 s, 21m30s) — a **9.5x mean spread** inside one 50 s flip window. My audited row
(9,471 s) sits **2,895 s below** the study median, because it filed in the 14:36 cohort, not the
13:47 one; age tracks filing cohort, not seat effort (F7). A pooled land rate would report the
study backlog, not the lander.

**F5 — First-try is a bounded negative, not a proven verdict.** Exactly one commit names the row
and the brief relays no FIX (E8), which is all the evidence reaches; a FIX that produced no new
commit is invisible.

**F6 — Refill is still probe-batched, though the gap is small.** This fill17 row was filed 445 s
after LANDED but only 67 s after the 17:21:00Z probe (E10). The seat's refill-after-probe lineage
is 53 s (wave191 payload, `studies/git18-wave191-landing-1212.md:182`), 90 s (wave174,
`studies/git18-wave174-landing-1212.md:313-316`) and now **67 s**: the trigger is still the census
probe, not the LANDED note, even though the probe gap is stable in the 53-90 s band.

**F7 — One drain pooled seven fill cohorts and a 23.8x age spread.** Filed instants run
11:38:07Z (git24) to 17:00:43Z (git9); ages run 850 s to 20,203 s; yet all 19 land in a 110 s
commit pass and a 50 s flip pass (batch table). Filing order is not drain order (the newest
filer, git9, lands last, and the oldest filer, git24, lands 18th), and the work leg is cohort
queue time, not seat effort. The 14:3x filing cohort (git18, git31, git37, git39) ages 9,442-
9,471 s, 2,895-2,924 s below the 13:47 cohort — any cross-cohort filed->commit average is
unsound.

**F8 — The study-of-study chain is now four links deep.** This file audits the wave191 study,
which audits row `t_2612121137590f0102` (payload wave174), which audits `t_261212103357a6551d`
(payload pool-health) (E12). Each link cost 2-3.4 hours of wall time, and in this wave **code/rule
gain is 2 rows of 19**; the rest is evidence work. That is a real product decision, and it should
be counted as its own class (C14: ships that beat live, not the count shipped), never folded into
a land-rate number.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief (t_2612121722071f9350): git18 allocation done 17:14:42Z, wave 17:14:03Z-17:14:53Z (19 rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >=901 cycle206), one git1 READY row, 7 BURST mirror-404, 7 HELP7-released todo | 2026-12-12 | data (0d) | E6, E9, E10, F4-F7; other-open-rows |
| S2 | Squash `a95762ce3b6b4c215439641e20effa5e8893e10d` (`git show -s`/`--stat`/`rev-parse`, this clone): parent `e98ef91`, tree `7fd2523a`, lander-rewritten author == committer 17:11:25Z, 1 file +546, blob `5614e193` == HEAD, child `70dbbeb` | 2026-12-12T17:11:25Z | tool/git (0d) | E5-E7; F1 |
| S3 | Wave-206 batch replay: `git rev-list 1fd5ca5..6ff5f36` = 19, committers 17:09:59Z-17:11:49Z, one file each, all ancestors of HEAD `1e04f00`; 17 study + 1 rule + 1 code | 2026-12-12 | tool/git (0d) | batch table; F3, F4, F7 |
| S4 | Landed payload `studies/git18-wave191-landing-1212.md` (this row's vehicle): self-quoted READY shas `39fc29cce40a`/`39fc29c1d0a1` (`:523-524`), CHECK block deferrals (`:502,506,518-519`), freeze 16:49:45Z (`:8,47,190`), audited row `t_2612121137590f0102` | 2026-12-12 | tool (0d) | E4, E11, E12; F1, F2, F8 |
| S5 | Same-seat predecessors: `studies/git18-wave191-landing-1212.md` (refill 53 s after probe, row age 10,229 s), `studies/git18-wave174-landing-1212.md` (refill 90 s after probe, 604 s after LANDED), `studies/git18-pool-health-first-try-rate-1212.md` (first-try 23/26, cycle121) | 2026-12-12 | tool (0d) | F4, F6, F8; ranked criteria |
| S6 | Cross-seat precedent: `studies/git26-wave206-landing-1212.md` (same wave, pos 14; READY sha `d90438d5` absent; bound-only READY->LANDED; 9.5x study/code split) | 2026-12-12 | tool (0d) | F1, F2, F4; ranked lesson 1 adoption check |
| S7 | Code read: `notes_of` drops note `at` (`burst/supervisor.py:102-105`); branch form `burst/<row>` (`:6,467`); `claimed_at` on the row schema (`superleader/fleet_aging.py:10,34`); land-gate legs (`superleader/land_gate.py:50-84`) | 2026-12-09 (last touch) | tool (0d) | E2/E3; F2; ranked lesson 1 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F6/F7 |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or 2-year method class at
the 2026-12-12 reference. Proven math (not counted as a source): duration arithmetic, spans,
ratios, medians, means, percentages.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same as the wave174/wave191 cuts): recoverable seconds or
prevented wrong-claim on the next similar wave first, then measurability of the claim, then
comparability across waves. A lesson this evidence cannot support scores last. Every prior winner
is re-checked for adoption; a rule that failed 3+ cuts unchanged is re-formed rather than repeated
(S02).

1. **Make the land gate reject a CHECK block that carries no literal output.** This is the
   wave's sharpest, most general gap: the audited payload says the grep count is "carried below"
   (nothing below), freshness is "expected", and pytest is "see the RESULT line" (no RESULT line),
   yet it landed (F2/E11). Action: in `superleader/land_gate.py`, for every check named on the
   row, require a line that contains the command and its number/exit (e.g. `grep ... -> 33`, or a
   pasted pass count); red on absence, red-first test with a fixture CHECK block. This is the same
   gate that already reads the row, needs no new tool, and it turns class-4/12 from a prose
   expectation into a mechanical refusal.
2. **Put `ready_at` and `ready_sha` into the LANDED note at flip time (lander change, no new
   tool).** The audited row's payload self-quotes READY shas `39fc29cce40a`/`39fc29c1d0a1`, yet
   both are absent and the brief relays no READY second, so READY->LANDED stays a 9,274 s-wide
   bound (F1). The lander holds the row and its note events at the flip; writing the READY event's
   `at` and the builder sha into the LANDED note turns every future audit bound into a point value
   and preserves the readiness carrier the rewrite destroys. This is the same ask as git26's
   winner, so it has now failed across two seats: keep it at rank 2 and escalate if it misses a
   third wave unchanged (S02).
3. **Report study-class and code-class landings as two classes, parsed from the subject prefix.**
   Evidence: 17 of 19 rows are studies (6,688 lines, no test) with median age 3h26m06s; the 2
   code/rule rows aged 14-29 min — 9.5x (F4/F8). Action: split the existing wave report by the
   prefix already in every subject (`SL-GOAL` vs `SL-C`/`SL-A`); zero new tool, and no pooled
   rate can hide the study backlog again.
4. **Refill on the LANDED event, not the census probe.** Evidence: filed 445 s after LANDED but
   67 s after the 17:21:00Z probe; the seat's lineage is 53/90/67 s after probe (F6). Action: the
   supervisor already sees the LANDED event; compute the seat's next filing from that event, and
   measure LANDED->filed and filed-minus-probe at each freeze until both approach runner-pickup
   time.
5. **Age a row against its filing cohort, not the wave median.** Evidence: the 14:3x cohort ages
   9,442-9,471 s while the 13:47 cohort ages 12,362-12,403 s; my row is 2,895 s below the pooled
   study median purely from filing time (F4/F7). Action: report median age per filing cohort in
   the wave table (the batch table already carries filing instants), so a later cohort is not
   misread as a faster seat.
6. **Label study-of-study depth on the board and count it as evidence, never as shipped gain.**
   Evidence: four consecutive git18 links each audit the previous landing at 2-3.4 h per link,
   while this wave shipped 2 code/rule rows of 19 (F8/E12). Action: parse the audited row id from
   a study's title/ASKS and print chain depth in the wave report; count gain under C14 (ships that
   beat live on unseen weeks), never as a land-rate number.

**Winner: lesson 1 first — make the land gate reject a CHECK block that carries no literal
output.** First executable step: add a red-first test in `tests/` that feeds `superleader/
land_gate.py` a row whose CHECK block uses the audited payload's phrasings ("carried below",
"expected exit 0", "see the RESULT line") and asserts the gate refuses; then make the gate parse
each named check for a command plus a number/exit and refuse on absence. It is the only lesson
that stops a wrong claim rather than measuring one after the fact, and the wave's own payload is
its failing fixture. Lessons 2-3 make the gain and the readiness leg visible; lessons 4-6 keep
refill, cohort aging and recursion honest.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill17 brief, cited at the 2026-12-12T17:21:00Z probe and never re-measured: one
READY row still awaits a lander verdict (git1); 7 BURST rows are mirror-404 claimed (mirrors
arrived 17:15:29-33Z, recovery pending) — if a claimed row shows the same, wait for BRIEF-MIRROR
or a leader slice rather than rebuilding the brief; 7 HELP7-released rows are todo-unclaimed with
pickup pending ~3 h — evidence only; scoped landed >=901 (cycle206). None of these is this row's
work and none is re-counted here.

## Risks

- Hub instants (E6, `done_at`, probe, other-open-rows, scoped landed) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 197 s flip and the 445 s refill move
  together, while filed->squash (git + decode) is unaffected.
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits that proxy.
- Claim/SEEN/READY-at are NIC; READY->LANDED is a bound (197-9,471 s), and any point value would
  be invented. The self-quoted READY shas `39fc29cce40a`/`39fc29c1d0a1` are a claim (P), not
  verified objects.
- `git fsck --no-reflogs --unreachable` being empty bounds only unreachable *commits* in this
  clone; it does not prove the builder branch never existed — absence is lifecycle, not error.
- The study-cohort statistics use the 15 of 17 study rows whose `done_at` is relayed; git5 and
  git29 are excluded, never interpolated.
- The lander-rewritten regime means the builder's commit, tests run and READY second are not
  recoverable from this clone; a future hub export that publishes them supersedes the NIC cells,
  not the M cells.
- The audited payload's own CHECK block is quoted as evidence of a defect; it is not trusted as
  measured output, and no number from it is reused here.
- The pre-existing harness edit to `opencode.json` (model/MCP config, no secret literal, present
  at freeze) is not this row's work and is excluded from the commit; the wave191 and wave174
  payloads carry the same scope note.

## FILES

studies/git18-wave206-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave206-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave206-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by this
  row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave206-landing-1212.md`
  -> **33**, exit 0 (>= 5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave206-landing-1212.md`
  -> exit 0, no STALE line (`dated=11 oldest=2026-12-09 reference=2026-12-12`).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 158.34s
  (0:02:38)**, exit 0 (checker sub-agent re-run, 2026-12-12).
- `git status --porcelain`: ` M opencode.json` (pre-existing harness edit, left unstaged) and
  `?? studies/git18-wave206-landing-1212.md` (this row's only added file).

## READY

READY: branch `burst/t_2612121722071f9350`; tip sha of the commit that adds only
`studies/git18-wave206-landing-1212.md` (the supervisor push records it; the lander rewrites it
on landing). The brief CHECK, freshness tool and full-suite outputs above go on the row note with
the READY, per Done-when 3.
