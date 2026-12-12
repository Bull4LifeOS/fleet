# git23 wave206 landing 1212: row t_261212134754430ac3 filed 13:47:54Z -> squash 5003bf2 17:10:39Z -> LANDED 17:14:14Z — #5/19 overall, #4/17 allocated, flip lag 215 s; a 306-line study row aged 3h26m20s in an 89.5% study-class wave

Study date: 2026-12-12
Seat: git23 · Audited row: t_261212134754430ac3 · This (fill17) row: t_261212172208349d3c
Slug: `git23-wave206-landing-1212` · File: `studies/git23-wave206-landing-1212.md`
Vehicle landed by the audited row: `studies/git23-wave186-landing-1212.md` (commit
`5003bf2bda4d5263f62c20aba95d6bc36795916e`, 1 file +306 -0, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git23-wave206-landing-1212.md` -> absent; `ls studies/ | grep -c wave206`
-> 0; `git log --all -- studies/git23-wave206-landing-1212.md` -> 0 lines;
`find /home/runner/work/fleet -name '*wave206*'` -> 1 path at my freeze
(`t_261212172211dbe073/studies/git26-wave206-landing-1212.md`, another seat's sibling
audit of the same wave, a different slug). No row landed this slug first, so nothing is
stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill17 brief t_261212172208349d3c; its leader probe is
  2026-12-12T17:21:00Z with OPEN=0 for each of the seventeen allocated seats, and its
  other-open-row list is quoted at that instant. This row was filed 2026-12-12T17:22:08Z
  (tier D, row-id decode).
- Repo freeze (tier M): this worktree HEAD `3f18a1a21f2ff3d91b7b7a5dcad291b741d66a0d`,
  committer 2026-12-12T13:06:03-05:00 = 18:06:03Z; every wave-206 commit below is an
  ancestor of HEAD (`git merge-base --is-ancestor 5003bf2 HEAD`, exit 0).
- Wall-clock freeze (tier M): 2026-12-12T19:02:52Z (`date -u`, read this session).
- Wave-206 clocks: git squash stamps 2026-12-12T17:09:59Z-17:11:49Z (tier M, converted from
  `-05:00`); board `done_at` 2026-12-12T17:14:03Z-17:14:53Z (tier B, this brief); audited
  row LANDED 2026-12-12T17:14:14Z (tier B).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`rev-list`/`merge-base`/
blob ids/stat/`git fsck`). **B** = brief-relayed hub clock (no live board read claimed: the
board is gitignored, `.gitignore:8`, and not in this clone; a hub read from this
environment returns 401). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC;
method validated 2026-12-10, `tests/test_fill7_cohort_completion_1210.py:152`). **P** =
quoted by the landed payload itself. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_261212134754430ac3 (brief `done_at`
  2026-12-12T17:14:14Z, landed squash `5003bf2`): its note chain claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at, the READY->LANDED latency or an honest bound,
  first-try or FIX rounds, its place in the 19-row wave-206 batch, then >= 5 dated sources
  and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze
  times; never invent numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The audited
  row's payload is `studies/git23-wave186-landing-1212.md` (2026-12-12), which already
  fixed the row-id decode, the verify-by-object recipe and the clock-safe bound form; its
  predecessor `studies/git23-wave174-landing-1212.md` (2026-12-12) fixed the neighbouring-
  commit check. This file adds only what is new: (a) the wave-206 batch of 19 commits
  pooling seven fill cohorts, with the lag band recomputed from the batch rather than
  inherited; (b) a correction to the sibling audit of the same wave (median 210 s, two
  +1 s inversions); (c) the READY carrier's provenance read from the supervisor's push
  path, which separates "no record" from "record dropped on read"; (d) this seat's
  four-link audit chain; (e) the refill leg of THIS fill17 row.
- DATA: (a) brief clocks (B): audited row done 17:14:14Z, wave done 17:14:03Z-17:14:53Z (19
  rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >=901 cycle206), one git1
  READY row awaiting verdict, 7 BURST mirror-404 rows (mirrors 17:15:29-33Z), 7
  HELP7-released todo rows; (b) measured in this clone 2026-12-12 (M): squash `5003bf2`
  (tree `f28420c3`, parent `e52b0c2` git44, child `19572f1` git29, author == committer =
  the landing bot, equal stamps 17:10:39Z, 1 file +306, blob `32d3a95d` == blob at HEAD,
  ancestor exit 0, exactly 1 commit in `--all` names the row and 1 touches its file); the
  19-commit linear batch `git rev-list 1fd5ca5..6ff5f36` = 19, committers 17:09:59Z-
  17:11:49Z, exactly one file each; filing decodes for all 19; (c) code read 2026-12-12
  (M): the push path posts `SEEN:` then `READY <branch> <sha12>` itself
  (`burst/supervisor.py:530-538`), `notes_of` drops the event `at`
  (`burst/supervisor.py:102-106`), branch form `burst/<rid>` (`:6,467`), row time keys
  (`superleader/fleet_aging.py:10,34`), land-gate note parser
  (`superleader/land_gate.py:50-58`, `superleader/ready_note.py:1-6`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell;
  (3) the wave-206 batch table over both clocks with flip lags and row ages recomputed in
  stdlib `datetime`; (4) READY->LANDED as a bound with its floor convention named, never a
  point value; (5) squash equivalence by blob + ancestor + diff; (6) first-try as a
  bounded negative; (7) refill leg of this fill17 row; (8) findings, (9) >= 5 dated
  sources, (10) ranked lessons with the winner first; (11) brief CHECK, freshness tool and
  full suite run and pasted below.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is left unstaged per
  `studies/git23-wave186-landing-1212.md:14-17` and the sibling wave-206 precedent);
  evidence table with row id + timestamps and stated freezes; >= 5 dated sources inside
  their classes; ranked conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` is absent in this clone (measured 2026-12-12: `tools/` holds
  `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the file, as
  in the landed predecessors.

## Question

My fill18 row t_261212134754430ac3 landed as squash `5003bf2` in the 2026-12-12T17:09:59Z-
17:11:49Z commit pass, with the board flipping it at 17:14:14Z. What does its note chain
prove, was it first-try, where does it sit in the 19-row wave-206 batch, why did a row the
brief sizes at 15-60 minutes age 3h26m20s, and what should the fleet do first so the next
wave is measured honestly and the seventeen zeroed seats are refilled fast?

Answer in its own terms: the landing half of the chain is fully git-provable and fast
(squash `5003bf2`, 1 file +306, blob identical at HEAD, flip lag 215 s); the readiness half
is not, and the reason is now narrower than the sibling audit of this same wave says — the
READY note is posted by the push path itself with branch and sha
(`burst/supervisor.py:530-538`) and the board keeps its `at` epoch, so the leg is lost at
one read line (`notes_of`, `:102-106`), not absent from the record; the row was first-try
in evidence (exactly one commit names it, no FIX relayed); and 98.3% of its age (12,165 s of
12,380 s) sits before the squash, in the cohort queue. The one rule that decides what to do
first: stop deleting the `at` the board already stores, because that single read-path line
is what keeps every seat's READY->LANDED a 12,165 s-wide bound instead of a point value.

## Evidence table — audited row t_261212134754430ac3

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 13:47:54Z (row-id digits `261212134754`) | D | the row existed from that instant | when git23 claimed it |
| E2 | Claim | hub claim, not in clone | NIC | nothing from the clone alone; the burst claims its own todo rows and works each in a worktree (`burst/supervisor.py:6-7`), `run_row` from `:465-467` | the claim second; `notes_of` keeps `by` + note and drops `at` (`:102-106`, M) |
| E3 | SEEN note | posted by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` | M (code) + NIC (instance) | the SEEN note carries the pytest tail, agent seconds and model already | the SEEN second: the instance is hub-side |
| E4 | READY at / by / sha | posted by the push path itself: `READY burst/<rid> <sha12>` (`burst/supervisor.py:538`, sha from `git rev-parse HEAD` at `:532`) | M (code) + NIC (instance) | the READY carrier exists, is machine-written, and carries branch + pushed sha | its instant and its text on this row: both hub-side, dropped by `notes_of` |
| E5 | Landed squash | `5003bf2bda4d5263f62c20aba95d6bc36795916e`, parent `e52b0c2` (git44, row t_261212134809811a4d), child `19572f1` (git29, row t_26121213475988846a), tree `f28420c3`, author == committer = landing bot, both 17:10:39Z, 1 file `studies/git23-wave186-landing-1212.md` +306 -0 | M | the row's payload, identity and single file; exactly one commit in `--all` names this row | the builder head: the commit is lander-rewritten |
| E6 | LANDED note | sha `5003bf2`, at 17:14:14Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `32d3a95dedad5aba193b3dfc6ce3d369de7081c3` at `5003bf2` == blob at HEAD `3f18a1a`; `git diff 5003bf2..HEAD` on the file = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's original bytes: no builder object survives (`git fsck --no-reflogs --unreachable` holds only three 2026-12-11 commits, none mine) |
| E8 | First-try | exactly 1 commit in `--all` names the row; this fill17 brief relays no FIX for git23 | M + B | a bounded negative | a FIX with no new commit, or a retry inside the builder branch, is invisible here |
| E9 | Batch position | commit #5/19 overall; #4/17 allocated (git5 pos 2 and git29 pos 6 are rows for other fills); hub order matches commit order on the allocated seats | M + D | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E10 | Refill leg | LANDED 17:14:14Z -> probe 17:21:00Z = 406 s; probe -> this row filed 17:22:08Z = 68 s; LANDED -> filed = 474 s | D + B | this fill17 row was filed 68 s after the census probe, 474 s after LANDED | the trigger: a 68 s gap still follows the probe, not the LANDED note |
| E11 | Brief-404 / mirror | no mirror-404 is named for git23 by this brief; the 7 BURST mirror-404 rows are brief-level | B | no per-seat brief lag is attributed | seat-by-seat attribution from this clone |
| E12 | Payload is a study of a study | `studies/git23-wave186-landing-1212.md` audits row `t_2612121138067e11d0` (commit `b469c961`, 13:40:22Z, flip 13:43:56Z), whose payload `studies/git23-wave174-landing-1212.md` audits row `t_261212103406e45bc2` (commit `67c1a62`, 11:25:22Z, flip 11:27:52Z), whose payload `studies/git23-pool-health-zero-open-probe-1212.md` closes the four-link chain — all four commits resolve here | M + P | git23 has now audited four landings in a row, each link a study | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D, 13:47:54Z) -> squash
(M, 17:10:39Z) = **12,165 s (3h22m45s)**; squash -> LANDED note (M+B, 17:14:14Z) = **215 s
(3m35s)**; filing -> LANDED note = **12,380 s (3h26m20s)**. Pre-commit time is **98.3%** of
the row age (12,165 / 12,380). READY->LANDED is bounded, not measured: the floor depends on
the convention, both are stated — on the mechanism floor (the READY precedes the squash the
lander rewrites, `:530-538`) **215 s <= x <= 12,380 s**; on the clock-safe floor this seat
used in its wave-186 cut and refusing the mechanism citation, **0 s <= x <= 12,380 s**.
Either way the bound is 12,165 s wide at the top and no point value exists.

## The wave-206 batch — 19 rows, two clocks

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` from this
brief; tier D filing from row-id digits. Lags and ages are stdlib `datetime` arithmetic
recomputed this run, never inherited from the sibling audit of this wave. The batch is
linear: `git rev-list 1fd5ca5..6ff5f36` = **19** commits, each exactly one file, all
ancestors of HEAD; the first parent of the first commit is the 17:00:48Z feed commit
`1fd5ca5`.

| Pos | Seat | Class | Row id | Squash | Filed (D, Z) | Squash (M, Z) | done_at (B, Z) | flip lag (s) | row age (s) |
|---:|---|---|---|---|---|---|---|---:|---:|
| 1 | git33 | SL-GOAL study | t_26121211492061c97c | 110cb07 | 11:49:20 | 17:09:59 | 17:14:03 | 244 | 19483 (5h24m43s) |
| 2 | git5 | SL-GOAL study | t_261212134748fec553 | d5a2a32 | 13:47:48 | 17:10:24 | n/p | n/p | n/p |
| 3 | git35 | SL-GOAL study | t_2612121348030674f4 | e773421 | 13:48:03 | 17:10:29 | 17:14:09 | 220 | 12366 (3h26m06s) |
| 4 | git44 | SL-GOAL study | t_261212134809811a4d | e52b0c2 | 13:48:09 | 17:10:35 | 17:14:11 | 216 | 12362 (3h26m02s) |
| **5** | **git23 (this seat)** | **SL-GOAL study** | **t_261212134754430ac3** | **5003bf2** | **13:47:54** | **17:10:39** | **17:14:14** | **215** | **12380 (3h26m20s)** |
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

Batch numbers, recomputed this run: commit span **110 s** (17:09:59Z -> 17:11:49Z), hub
flip span **50 s** (17:14:03Z -> 17:14:53Z), ratio **2.20**; commit cadence 6.11 s (110/18),
flip cadence 3.12 s (50/16). Allocated flip lags n=17, min **184 s**, max **244 s**, mean
**207.18 s**, median **210 s**; sorted series
`184,186,189,194,197,199,204,209,210,211,213,215,215,216,216,220,244`. The fall is
*almost* monotone 244 -> 184 s with two **+1 s inversions** (215 -> 216 between positions 5
and 7; 209 -> 210 between positions 11 and 12), so "monotone" is not exact. The two missing
`done_at` values (git5, git29) are rows outside this fill's 17-seat allocation and are not
interpolated.

Payload mix (M): **17 study-file additions** totalling **6,688 lines** (this row +306;
largest git24 +560, smallest git44 +148), **1 rule/playbook renewal**
(`skills/superleader/references/loop.md`, +6/-6, git8) and **1 code row**
(`skills/superleader/references/cost-routing.md`, +8/-8, git9) — **17 of 19 = 89.5%
study-class**. Filing cohorts parsed from the commit subjects: 8 rows `[fill18]`, 4
`[fill12]`, one each `[fill23]`, `[fill16]`, `[fill8]`, `[fill4]`, `[fill1b]`, and the two
untagged rule/code rows — **seven named fill cohorts in one 110 s drain**.

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> squash (work + queue) | **12165** (3h22m45s) | D + M |
| squash (lander) -> LANDED (hub) | **215** (3m35s) | M + B |
| filed -> LANDED | **12380** (3h26m20s) | D + B |
| claim / SEEN stage | n/p | refused (E2/E3) |
| READY -> LANDED | bound **215 s <= x <= 12380 s** (mechanism floor) / **0 s <= x <= 12380 s** (clock-safe floor) | E3/E4/E5; convention stated |
| LANDED -> probe (17:21:00Z) | **406** (6m46s) | B + D |
| probe -> this fill17 row filed (17:22:08Z) | **68** (1m08s) | D |
| LANDED -> this fill17 row filed | **474** (7m54s) | B + D |

## Findings

**F1 — The landing half is fully provable; the readiness half is dropped on read, not
missing.** Squash `5003bf2` resolves, is an ancestor of HEAD, names seat git23 plus its row
id, changes exactly one file (306 lines), and its blob `32d3a95d` is byte-identical at HEAD
with a 0-line diff (E5-E7). Exactly one commit in `--all` names the row (E8). The push path
posts the readiness half itself: on green it writes `SEEN: pytest on the branch: <tail>
(agent <n> s, model <m>)` and then `READY <branch> <sha12>`
(`burst/supervisor.py:530-538`, sha read from `git rev-parse HEAD` at `:532`). The board
keeps those note events with their `at` epoch, per the docstring of the reader that then
throws it away (`:102-106`). So the leg is not unrecorded at the source — it is deleted by
one list comprehension in the only in-repo note reader. The audited payload's own READY
paragraph still ships `commit <sha>` as an unfilled placeholder (P,
`studies/git23-wave186-landing-1212.md:302-306`), which is harmless because the hub note,
not the file, is the carrier.

**F2 — READY->LANDED is a 12,165 s-wide bound, not a point value, and this seat cannot
measure it for the fifth consecutive cut.** This row: 0-12,380 s clock-safe, 215-12,380 s
on the mechanism floor. This seat's earlier cuts of the same shape: `>216 s` (wave27, borrowed
commit frame), `>150 s` (wave174, borrowed frame), `>179 s` (r3wave18, borrowed frame),
`[0 s, 7550 s]` clock-safe (wave186). Across the fleet, **97 study files and 22 test files**
in this clone name the `notes_of` `at`-drop (measured this run) and none of them has
changed the one line that drops it. S02 applies: the ask has failed 3+ wakes with no new
evidence, so it is re-formed here rather than repeated — see ranked lesson 1.

**F3 — The flip leg is stable and fast across this seat's four auditable cut points; the
long pole is pre-commit.** Commit->LANDED was 150 s on the pool-health row (`67c1a62`,
11:25:22Z -> 11:27:52Z), 214 s on the wave174 row (`b469c961`, 13:40:22Z -> 13:43:56Z) and
215 s here (`5003bf2`); the wave27 cut's 216 s is cited from the wave186 study's Source #4.
The wave-206 allocated band is 184-244 s (mean 207.18 s, median 210 s) against the wave-186
band's 190-224 s (mean 202.3 s) — the band moved up ~5 s and widened, which is wave shape,
not seat effort. Pre-commit is 98.3% of this row's age (12,165 / 12,380). Optimising the
flip buys at most ~215 s on a 3h26m row.

**F4 — The wave is 89.5% study-class, and the two classes live on different clocks.** 17
of 19 rows add a `studies/*.md` file (6,688 lines, no test); one renews a playbook
(loop.md, +6/-6) and one changes code (cost-routing.md, +8/-8). The 15 relayed study rows
have a **median age of 12,366 s (3h26m06s)** and a mean of 12,290.9 s, range 5,203-20,203 s;
the two code/rule rows aged **1,729 s and 850 s** (mean 1,289.5 s) — a **9.5x mean spread**
inside one 50 s flip window. My audited row (12,380 s) sits +14 s from the study median. A
pooled land rate would report the study backlog, not the lander.

**F5 — The sibling audit of this same wave reports the band wrong in two details.** The
git26 wave-206 study states median 215 s and a monotone fall 244 -> 184 s. Recomputed on the
identical git objects and the identical 17 relayed lags, the sorted series gives **median
210 s** (9th of 17: `...,209,210,211,...`) and the fall carries **two +1 s inversions**
(215 -> 216 across positions 5 -> 7; 209 -> 210 across 11 -> 12). Mean, min, max and the
2.20 span ratio agree exactly. The error is copy-shaped, not measurement-shaped: a study
inherited a summary instead of recomputing it, and 17 sibling audits of one wave each cite
the wave. Cost of recomputing is three git commands.

**F6 — git23's audit chain is now four links deep, all resolved in-clone.** pool-health
(`67c1a62`, row t_261212103406e45bc2) -> wave174 (`b469c961`, row t_2612121138067e11d0) ->
wave186 (`5003bf2`, row t_261212134754430ac3) -> this fill17 row. The links' row ages are
53m46s (pool-health row: filed 10:34:06Z, flip 11:27:52Z), 2h05m50s (wave174 row: filed
11:38:06Z, flip 13:43:56Z) and 3h26m20s (the wave186 row: filed 13:47:54Z, flip 17:14:14Z),
and the chain produced no code change; this wave's only two gain rows (git8's rule renewal,
git9's code change) were not on this seat. Counting the chain as shipped work would overstate
gain (C14): it is evidence work with a 2h06m-to-3h26m age per link.

**F7 — One drain pooled seven fill cohorts and a 23.8x age spread.** Filed instants run
11:38:07Z (git24) to 17:00:43Z (git9); row ages run 850 s to 20,203 s; yet all 19 land in a
110 s commit pass and a 50 s flip pass. Filing order is not drain order (the newest filer,
git9, lands last), and the work leg is cohort queue time, not seat effort. Any
cross-cohort filed->commit average is unsound.

**F8 — First-try is a bounded negative, and the harness config delta is not this row's
work.** Exactly one commit names the row and the brief relays no FIX (E8), which is all the
evidence reaches; a FIX that produced no new commit is invisible. Separately, the worktree
carries a pre-existing unstaged `opencode.json` delta (the harness seat config: model, MCP
and subagent permissions, with the key still an env reference and no secret literal); per
the seat precedent it is left unstaged and excluded from this row's commit.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief (t_261212172208349d3c): git23 allocation done 17:14:14Z, wave 17:14:03Z-17:14:53Z (19 rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >=901 cycle206), one git1 READY row, 7 BURST mirror-404 (mirrors 17:15:29-33Z), 7 HELP7-released todo, "restores open >=50 and every-seat >=1" | 2026-12-12 | data (0d) | E6, E9, E10, E11, F4, F7; other-open-rows section |
| S2 | Squash `5003bf2bda4d5263f62c20aba95d6bc36795916e` (`git show -s`/`--stat`/`rev-parse`, this clone): parent `e52b0c2`, child `19572f1`, tree `f28420c3`, author == committer 17:10:39Z, 1 file +306, blob `32d3a95d` == HEAD | 2026-12-12T17:10:39Z | tool/git (0d) | E5-E7; F1 |
| S3 | Wave-206 batch replay: `git rev-list 1fd5ca5..6ff5f36` = 19, committers 17:09:59Z-17:11:49Z, one file each, all ancestors of HEAD `3f18a1a`; 17 study + 1 rule + 1 code; cohort tags parsed from subjects | 2026-12-12 | tool/git (0d) | batch table; F3, F4, F5, F7 |
| S4 | Push-path code read: `SEEN:` + `READY <branch> <sha12>` notes (`burst/supervisor.py:530-538`), branch form `burst/<rid>` (`:6,467`), `notes_of` drops `at` (`:102-106`), land-gate note parser (`superleader/land_gate.py:50-58`), one parser/writer for SEEN and READY (`superleader/ready_note.py:1-6`), row time keys (`superleader/fleet_aging.py:10,34`) | 2026-12-12 (read this run) | tool (0d) | E2-E4; F1, F2 |
| S5 | Landed payload `studies/git23-wave186-landing-1212.md` (this row's own study): its subject row t_2612121138067e11d0, its `commit <sha>` placeholder READY line, its CHECK record (grep 44, freshness dated=13 oldest=2026-12-10, suite 5093 passed) | 2026-12-12 | tool (0d) | E12; F1, F6 |
| S6 | Same-seat predecessor chain: `studies/git23-wave174-landing-1212.md` (row t_2612121138067e11d0, commit `b469c961`, flip 11:27:52Z, 150 s) and `studies/git23-pool-health-zero-open-probe-1212.md` (row t_261212103406e45bc2, commit `67c1a62`, flip 11:27:52Z) | 2026-12-12 | tool (0d) | E12; F3, F6 |
| S7 | Cross-seat precedent: `studies/git26-wave206-landing-1212.md` (same wave, same fill17; its median/inversion claims corrected at F5), `studies/git23-r3wave18-landing-1212.md` (bound-only READY->LANDED, `>179 s`, and its rank-2 "stamp READY-at" ask), `studies/git1-wave191-landing-1212.md` (study vs code class split) | 2026-12-12 | tool (0d) | F2, F4, F5; ranked criteria |
| S8 | Fleet-wide count of the `at`-drop ask: 97 study files and 22 test files name `notes_of` dropping the event `at` (`grep -l`/`grep -rl`, this clone, measured 2026-12-12) | 2026-12-12 | tool (0d) | F2; ranked lesson 1 |
| S9 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F7 |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year method
class at the 2026-12-12 reference. Proven math (not counted as a source): duration
arithmetic, spans, ratios, medians, means, the 89.5% class fraction.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's wave-186 cut): **G** = moves the
goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** = measurability
created, or a wrong number prevented, on the next similar wave; **D** = decidable from
records that exist today; **C** = cost (5 = smallest); **N** = not an unchanged repeat of a
prior cut's ask (S02 re-forms a 3+-wake failure; 5 = re-formed). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Keep the event `at` in `notes_of` (one line, `burst/supervisor.py:102-106`), so READY->LANDED becomes a point value instead of a bound.** The board already stores `at` on note events and the push path already writes `READY <branch> <sha12>` with `SEEN:` before it; the only loss is this reader's list comprehension. This re-forms the seat's r3wave18 "stamp READY-at in every landing note" ask (which failed) into "stop deleting what is already stamped" — the data exists, the write path exists, the read path throws it away. | 3 | 5 | 5 | 4 | 5 | **22** |
| 2 | **Recompute the wave's lag band from the batch and publish the sorted series plus both denominators; never inherit a sibling's band.** The sibling audit of this wave reports median 215 s and a monotone fall; the identical objects give median 210 s and two +1 s inversions (F5). Zero new tool, three git commands, and it stops one wrong summary propagating through seventeen audits of one wave. | 1 | 5 | 5 | 5 | 5 | **21** |
| 3 | **Rank audit rows below code rows by gain per cost, and stop a seat's audit chain at depth 2 unless the audited row changed code.** git23 is four links deep with no code change on the chain (F6); the wave was 89.5% study-class (F4). This is the goal criterion in its own terms: C9 ranks by gain per cost, and a study of a study of a study has no unseen-week value to rank. | 5 | 3 | 4 | 3 | 5 | **20** |
| 4 | **Report study-class and code-class landings as two classes, parsed from the subject prefix.** 17 of 19 rows are studies with median age 3h26m06s against 14m10s-28m49s for the two gain rows, 9.5x (F4). Split the existing report on the `SL-GOAL` vs `SL-C`/`SL-A` prefix; no pooled rate can hide the study backlog again. | 3 | 4 | 5 | 5 | 3 | **20** |
| 5 | **Refill on the LANDED event, not the census probe.** This row was filed 68 s after the 17:21:00Z probe but 474 s after LANDED (E10); the supervisor already sees the LANDED event, so the next filing can be computed from it. | 4 | 4 | 3 | 3 | 4 | **18** |
| 6 | **Stop treating the flip leg as the place to optimise; publish its band with both spans.** Lags 150/214/215 s on this seat's resolvable commits, band 184-244 s inside a 50 s flip span against a 110 s commit span, pre-commit 98.3% of the row age (F3). | 2 | 3 | 5 | 5 | 2 | **17** |

**Winner: lesson 1 first — keep the event `at` in `notes_of` (`burst/supervisor.py:102-106`).**
First executable step: change that comprehension to carry the event's `at` alongside `by`
and `note` (one line, no new tool, no board change), add the regression test that asserts a
synthesised note event's `at` survives the read — red first, then green (S07) — and re-run
one landing to confirm READY->LANDED prints as seconds. Lesson 2 is the guard that keeps
every future wave statistic honest and costs three git commands; lessons 3-4 put the
fleet's spend where the goal is; lessons 5-6 stop effort going to the 215 s leg.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill17 brief, cited at the 2026-12-12T17:21:00Z probe and never re-measured:
one READY row still awaits a lander verdict (git1); 7 BURST rows are mirror-404 claimed
(mirrors arrived 17:15:29-33Z, recovery pending) — if a claimed row shows the same, wait for
BRIEF-MIRROR or a leader slice rather than rebuilding the brief; 7 HELP7-released rows are
todo-unclaimed with pickup pending ~3 h — evidence only; scoped landed >=901 (cycle206).
None of these is this row's work and none is re-counted here.

## Risks

- Hub instants (E6, `done_at`, the probe, other-open-rows, scoped landed) are brief-relayed
  board facts, not in this clone; if the hub clock moves, the 215 s flip and the 474 s refill
  move together, while filed->squash (git + decode) is unaffected.
- Filing instants rest on the row-id decode (S9); every age and cohort leg inherits that
  proxy.
- Claim/SEEN/READY-at are NIC; READY->LANDED is a bound under a named floor convention, and
  any point value would be invented. The two conventions in circulation (mechanism floor,
  clock-safe floor) are both stated in the stage table rather than silently mixed.
- The `at`-drop fix is described from the code read at `:102-106` and its docstring; the
  board's stored event shape is asserted by that docstring, not observed from a live board
  read (401 in this environment).
- The sibling-study corrections at F5 rest on my own recomputation of the same 17 lags over
  the same objects; if the sibling used a different lag definition (e.g. commit-cadence
  gaps rather than squash->flip), the disagreement is definitional — the sorted series is
  published here so either reader can re-derive it.
- The study-cohort statistics use the 15 of 17 study rows whose `done_at` is relayed; git5
  and git29 are excluded, never interpolated.
- The lander-rewritten regime means the builder's commit, tests run and READY second are
  not recoverable from this clone; the unreachable set holds only three 2026-12-11 commits,
  none of them this row's.
- The pre-existing harness edit to `opencode.json` (seat config, no secret literal, present
  at freeze) is not this row's work and is left unstaged; `git status --porcelain` after
  this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git23-wave206-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave206-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave206-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by
  this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave206-landing-1212.md`
  -> **38**, exit 0 (>= 5 satisfied, Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave206-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git23-wave206-landing-1212.md: dated=14
  oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 73.22s
  (0:01:13)**, exit 0 (checker sub-agent re-run 2026-12-12T19:03:56Z-19:05:10Z; this study
  adds no code).
- Full suite re-run on the committed state: `python3 -m pytest -q` -> **5093 passed, 4
  skipped, 312 xfailed in 67.16s (0:01:07)**, exit 0, last line verbatim
  `5093 passed, 4 skipped, 312 xfailed in 67.16s (0:01:07)`
  (2026-12-12T19:06:45Z-19:07:53Z, this session).
- `git status --porcelain` after the commit (read 2026-12-12T19:05:42Z, verbatim, one line):
  ` M opencode.json` — the pre-existing harness seat-config edit, left unstaged per the seat
  precedent and named in F8; before the commit the same read also carried
  `?? studies/git23-wave206-landing-1212.md` (this row's only added file, committed as
  `1b4b575`, 1 file +385, and named again in the READY note below).

## READY

READY: branch `burst/t_261212172208349d3c`; sha `1b4b575` — the commit that first added this
file alone (1 file +385; a later commit on this row states that sha here, so this one is not
its tip). The supervisor push records the pushed tip and the lander rewrites it on landing.
The brief CHECK, freshness tool and full-suite outputs above go on the row note with the
READY, per Done-when 3.

## FILES

studies/git23-wave206-landing-1212.md (new — this file only)