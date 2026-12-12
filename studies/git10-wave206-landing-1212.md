# git10 wave206 landing: row t_261212145058f672bb filed 14:50:58Z -> squash 610f1eb 17:11:39Z -> LANDED 17:14:48Z — #17/19 in the wave, 189 s flip, READY->LANDED bounded to 20 min (189 s < x <= 1202 s); the third study link on one seat inside 5h34m19s

Study date: 2026-12-12
Seat: git10 · Audited row: t_261212145058f672bb · This (fill17) row: t_26121217220313aed9
Slug: `git10-wave206-landing-1212.md` · File: `studies/git10-wave206-landing-1212.md`
Vehicle landed by the audited row: `studies/git10-wave192-landing-1212.md` (commit
`610f1eb866a49cb706b48148789d0f82e8a81370`, 1 file +441 lines, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`ls studies/ | grep git10` lists `git10-planr27-landing-1212.md`,
`git10-push-retry-backoff-1210.md` and `git10-wave{27,28,33,36,175,192}-landing-1212.md`
and no `wave206` slug for this seat; `git log --all -- studies/git10-wave206-landing-1212.md`
-> 0 lines; `grep -rl git10-wave206 .` -> 0 hits; `find /home/runner/work/fleet -name
'*git10-wave206*'` -> 0 paths across the main checkout and every burst worktree at my
freeze. No sibling row landed this slug first, so nothing is stood down.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): the fill17 brief for this row t_26121217220313aed9; its leader probe
  is 2026-12-12T17:21:00Z with OPEN=0 for each allocated seat, and its other-open-row list is
  quoted at that instant. This row was filed 2026-12-12T17:22:03Z (tier D, row-id decode
  `261212172203`).
- Repo freeze (tier M): this worktree HEAD
  `6f0e39b2f01fd88e70151e5482db515a58e287a1`, committer 2026-12-12T15:40:25-05:00 = 20:40:25Z;
  every wave-206 commit below is an ancestor of HEAD (merge-base exit 0).
- Wall-clock freeze (tier M): 2026-12-12T21:04:09Z (`date -u`, read this session).
- Wave-206 clocks: squash stamps 2026-12-12T17:09:59Z-17:11:49Z (tier M, read with
  `TZ=UTC git log --date=format-local`, never the literal-Z spelling); board `done_at`
  2026-12-12T17:14:03Z-17:14:53Z (tier B, this brief); audited row LANDED
  2026-12-12T17:14:48Z (tier B).
- Payload freeze (tier P): the landed payload stamps its own measurement freeze
  2026-12-12T16:54:46Z and its base HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` inside
  `studies/git10-wave192-landing-1212.md`; this run re-measured that base (committer
  2026-12-12T15:40:04Z, `git merge-base --is-ancestor a578f340 610f1eb` exit 0).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`ls-tree`/`rev-list`/
`merge-base --is-ancestor`/`for-each-ref`/blob compares). **B** = brief-relayed hub clock (no
live board read claimed: the board is gitignored, `.gitignore:8`, and not in this clone).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by the landed payload itself.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_261212145058f672bb (brief `done_at`
  2026-12-12T17:14:48Z, landed squash `610f1eb`): its note chain claim/SEEN -> READY at/by/sha
  -> LANDED note sha/at, the READY->LANDED latency or an honest bound, first-try or FIX
  rounds, its place in the wave-206 batch, then >= 5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend the same seat's own audit chain instead of rebuilding the method. The audited
  row's payload is `studies/git10-wave192-landing-1212.md` (2026-12-12), which already fixed
  the landing-shape test by author identity, the in-file freeze as READY upper bound, the
  UTC-safe date spelling and the bracket method; its predecessor `studies/git10-wave175-landing-
  1212.md` fixed the two-clock reading. This file adds only what is new: (a) the wave-206 batch
  of 19 commits pooling five fill cohorts, re-measured this run at this brief's own n=17
  allocation; (b) the READY bracket now tightened to 20 minutes by the payload's own freeze
  stamp; (c) the third study link on this seat, counted; (d) the ranked lesson re-formed
  after S07, because the note-`at` ask has now shipped as prose in four consecutive waves.
- DATA: (a) brief clocks (B): audited row done 17:14:48Z, wave done 17:14:03Z-17:14:53Z (19
  rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >=901 cycle206), one git1 READY
  row awaiting verdict, 7 BURST mirror-404 rows (mirrors arrived 17:15:29-33Z), 7
  HELP7-released todo rows; (b) measured in this clone 2026-12-12 (M): squash `610f1eb`
  (parent `70dbbeb`, tree `2fb3287e`, author == committer = landing bot `B4L Fleet`, equal
  stamps 17:11:39Z, 1 file +441, blob `762bf975` == HEAD blob, ancestor exit 0, exactly 1
  commit in `--all` names the row, no ref names its branch); the 19-commit linear batch
  `git rev-list 1fd5ca5..6ff5f36` = 19 (first-parent count 19, one file each, first commit's
  parent the 17:00:48Z feed `1fd5ca5`); 227 refs, 139 burst tips all seat-authored; payload
  base `a578f340` committer 15:40:04Z and ancestor exit 0; (c) code read 2026-12-12 (M):
  `notes_of` drops note `at` epochs (`burst/supervisor.py:102-106`), decide gate needs SEEN
  before the newest READY, no FIX after, READY names the branch head
  (`superleader/land_gate.py:120-147`, `:75`), and no test in `tests/` pins the dropped field
  (10 files import `notes_of`; none asserts `at`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell;
  (3) the wave-206 batch table over both clocks with flip lags and row ages recomputed in
  stdlib `datetime`; (4) READY->LANDED as a bound tightened by the payload's own freeze;
  (5) squash equivalence by blob + ancestor + diff; (6) first-try as a bounded negative;
  (7) refill leg of this fill17 row; (8) findings; (9) >= 5 dated sources; (10) ranked
  lessons with the winner first; (11) brief CHECK, freshness tool and full suite via the
  checker sub-agent, output pasted below.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is excluded per `studies/git10-wave192-landing-1212.
  md:23-28` and the wave186/wave206 precedent); evidence table with row id + timestamps and
  stated freezes; >= 5 dated sources inside their classes; ranked conclusion with a named
  first step; brief CHECK >= 5; suite green. `tools/test_study_door.py` is absent in this
  clone (measured 2026-12-12: `tools/` holds `study_freshness_check.py` only), so FIRST-GO is
  discharged by this note in the file, as in the landed predecessors.

## Question

My fill4 row t_261212145058f672bb landed as squash `610f1eb` in the 2026-12-12T17:09:59Z-
17:11:49Z commit pass, with the board flipping it at 17:14:48Z. What does its note chain prove,
was it first-try, where does it sit in the 19-row wave-206 batch, why did a row the brief sizes
at 15-60 minutes age 2h23m50s, and what should the fleet do first so the next wave is measured
honestly and the seventeen zeroed seats are refilled fast?

Answer in its own terms: the landing half of the chain is fully git-provable and fast (squash
`610f1eb`, 1 file +441 lines, blob identical at HEAD, flip lag 189 s); the readiness half is
still not, but it is no longer a 2.4-hour bound — the payload stamps its own freeze, so
READY->LANDED is now 189 s < x <= 1202 s; the row was first-try at the git-visible level
(exactly one commit names it, no FIX relayed); and 97.81% of its age (8441 s of 8630 s) sits
before the squash, in the unsplit work/queue bracket. The one rule that decides what to do
first: keep the note event's `at` in `notes_of` — build the red test first, then the one-line
fix — because that field is the only missing one that turns every future audit bound into a
point value, and four waves of prose asking for it have not landed it.

## Evidence table — audited row t_261212145058f672bb

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 14:50:58Z (row-id digits `261212145058`) | D | the row existed from that instant | when git10 claimed it |
| E2 | Claim + SEEN note | not in clone | NIC | nothing from the clone alone | the claim/SEEN seconds; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | READY at / by | not relayed; `done_at` only | NIC | a READY existed before the squash (gate-coded: lander lands only READY rows, `superleader/land_gate.py:120-147`, M) | its instant, its author |
| E4 | READY sha | payload self-quotes branch `burst/t_261212145058f672bb` (P, its CHECK/READY lines); no ref in this clone names it (M, 227 refs measured) | P + M | the payload claims a builder branch; the landing shape is a lander squash, so READY sha != LANDED sha | that the branch object exists anywhere; it is pruned here |
| E5 | Landed squash | `610f1eb866a49cb706b48148789d0f82e8a81370`, parent `70dbbeb` (git7's row squash, 17:11:31Z), tree `2fb3287e`, author == committer = landing bot `B4L Fleet <fleet@b4l.invalid>`, committer 12:11:39-05:00 = 17:11:39Z, 1 file +441 (`studies/git10-wave192-landing-1212.md`) | M | the row's payload, identity and single file; exactly one commit in `--all` names this row | the builder head: the commit is lander-rewritten |
| E6 | LANDED note | sha `610f1eb`, at 17:14:48Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `762bf9752b055bb0ca8a761422aacaa7d074c6a2` at `610f1eb` == blob at HEAD `6f0e39b`; `git diff 610f1eb..HEAD` on the file = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's original bytes: no builder object survives |
| E8 | First-try | exactly 1 commit in `--all` names the row; no FIX-shaped commit; the fill17 brief relays no FIX for git10 | M + B | a bounded negative | a FIX with no new commit, or a retry inside the builder branch, is invisible here |
| E9 | Batch position | commit #17/19 overall; #15/17 allocated seats (git5 pos 2 and git29 pos 6 are rows for other fills); hub order monotone, 0 inversions; flip lag 189 s = 3rd fastest of 17, 5 s above the 184 s floor | M + D | both clocks agree on the allocated rank | pool speed: flip lag is queue cadence, not seat effort |
| E10 | Recursion depth | payload `studies/git10-wave192-landing-1212.md` audits t_261212114909d31bc6 `[fill23]` (LANDED 14:42:15Z, B inside it), whose payload `studies/git10-wave175-landing-1212.md` audits t_261212095457903338 (SL-PLAN round 35, squash `8dc8eba`, board done 11:43:43Z, P inside it) | M + P | three consecutive study links on this seat: plan consumed 11:45:33Z (P) -> this LANDED 17:14:48Z = 5h34m19s | that any link shipped code gain; all three are evidence work (C14) |
| E11 | Refill leg | LANDED 17:14:48Z -> probe 17:21:00Z = 372 s; probe -> this row filed 17:22:03Z = 63 s; LANDED -> filed = 435 s | D + B | this fill17 row was filed 435 s after LANDED, 63 s after the probe | the trigger: a single 63 s gap follows the census probe, not the LANDED note |
| E12 | Payload CHECK | its own brief CHECK -> 61; freshness dated=13; suite 5093 passed, 4 skipped, 312 xfailed | P | the READY it posted carried measured output (S01 discharged at that row) | that the same numbers hold at my freeze |

Derived intervals for the audited row (tiers labelled): filing (D, 14:50:58Z) -> squash (M,
17:11:39Z) = **8441 s (2h20m41s)**; squash -> LANDED note (M+B, 17:14:48Z) = **189 s
(3m09s)**; filing -> LANDED note = **8630 s (2h23m50s)**. Pre-commit time is **97.81%** of
the row age (8441 / 8630). READY->LANDED is bounded, not measured: READY <= squash (the lander
cannot land before a READY), so x >= 189 s; the payload's own in-file freeze 16:54:46Z (P)
is the seat's last measured work before its READY, so x <= 1202 s. Bound: **189 s < x <=
1202 s**; the remaining uncertainty is the whole READY->squash leg, up to 1013 s. Filing alone
would have bounded it at 8630 s — the in-file freeze tightens the upper bound 7.2x.

## The wave-206 batch — 19 rows, two clocks

Tier M squash stamps read from this clone with the UTC-safe spelling and converted to Z; tier
B `done_at` from this brief; tier D filing from row-id digits. Lags and ages are stdlib
`datetime` arithmetic. The batch is linear: `git rev-list 1fd5ca5..6ff5f36` = **19** commits,
`--first-parent` count also 19, each exactly one file, all ancestors of HEAD; the first commit's
parent is the 17:00:48Z feed commit `1fd5ca5`. 17 of the 19 seats are allocated by this brief.

| Pos | Seat | Class | Row id | Squash | Filed (D, Z) | Squash (M, Z) | done_at (B, Z) | flip lag (s) | row age (s) |
|---:|---|---|---|---|---|---|---|---:|---|
| 1 | git33 | SL-GOAL study | t_26121211492061c97c | 110cb07 | 11:49:20 | 17:09:59 | 17:14:03 | 244 | 19483 (5h24m43s) |
| 2 | git5 | SL-GOAL study | t_261212134748fec553 | d5a2a32 | 13:47:48 | 17:10:24 | n/p | n/p | n/p |
| 3 | git35 | SL-GOAL study | t_2612121348030674f4 | e773421 | 13:48:03 | 17:10:29 | 17:14:09 | 220 | 12366 (3h26m06s) |
| 4 | git44 | SL-GOAL study | t_261212134809811a4d | e52b0c2 | 13:48:09 | 17:10:35 | 17:14:11 | 216 | 12110 (3h21m50s) |
| 5 | git23 | SL-GOAL study | t_261212134754430ac3 | 5003bf2 | 13:47:54 | 17:10:39 | 17:14:14 | 215 | 12380 (3h26m20s) |
| 6 | git29 | SL-GOAL study | t_26121213475988846a | 19572f1 | 13:47:59 | 17:10:43 | n/p | n/p | n/p |
| 7 | git39 | SL-GOAL study | t_261212143700247367 | 5666ee5 | 14:37:00 | 17:10:46 | 17:14:22 | 216 | 9442 (2h37m22s) |
| 8 | git17 | SL-GOAL study | t_261212134753e60e5b | 42a2d59 | 13:47:53 | 17:10:49 | 17:14:24 | 215 | 12391 (3h26m31s) |
| 9 | git31 | SL-GOAL study | t_261212143655ccb723 | 334e33a | 14:36:55 | 17:10:53 | 17:14:26 | 213 | 9451 (2h37m31s) |
| 10 | git42 | SL-GOAL study | t_26121212021652ea93 | 16303ce | 12:02:16 | 17:10:58 | 17:14:29 | 211 | 18733 (5h12m13s) |
| 11 | git37 | SL-GOAL study | t_2612121436589b1ec2 | a751192 | 14:36:58 | 17:11:02 | 17:14:31 | 209 | 9453 (2h37m33s) |
| 12 | git8 | SL-C code | t_261212164545bc773b | e86303c | 16:45:45 | 17:11:04 | 17:14:34 | 210 | 1729 (28m49s) |
| 13 | git38 | SL-GOAL study | t_26121213480481fd88 | 7fc2774 | 13:48:04 | 17:11:13 | 17:14:37 | 204 | 12393 (3h26m33s) |
| 14 | git26 | SL-GOAL study | t_261212134758802d6c | e98ef91 | 13:47:58 | 17:11:21 | 17:14:40 | 199 | 12402 (3h26m42s) |
| 15 | git18 | SL-GOAL study | t_261212143651e48897 | a95762c | 14:36:51 | 17:11:25 | 17:14:42 | 197 | 9471 (2h37m51s) |
| 16 | git7 | SL-GOAL study | t_261212154802e21ad1 | 70dbbeb | 15:48:02 | 17:11:31 | 17:14:45 | 194 | 5203 (1h26m43s) |
| **17** | **git10 (this)** | **SL-GOAL study** | **t_261212145058f672bb** | **610f1eb** | **14:50:58** | **17:11:39** | **17:14:48** | **189** | **8630 (2h23m50s)** |
| 18 | git24 | SL-GOAL study | t_261212113807aab684 | a487ff9 | 11:38:07 | 17:11:44 | 17:14:50 | 186 | 20203 (5h36m43s) |
| 19 | git9 | SL-A code | t_261212170043567d03 | 6ff5f36 | 17:00:43 | 17:11:49 | 17:14:53 | 184 | 850 (14m10s) |

Batch numbers (recomputed this run): commit span **110 s**, hub span **50 s**, commit/hub
ratio **2.20**; allocated flip lags n=17, min **184 s**, max **244 s**, mean **207.18 s**,
median **210 s**; the flip falls on the descending edge of the band — position 15 of 17 seats
by commit order, 189 s is the 3rd fastest flip, 5 s above the floor. Payload mix (M): **17 of
19 commits are SL-GOAL study rows (89.5%)**; among the 17 allocated seats, 15 are study-class
(88.2%) and 2 are code-class (git8 SL-C, git9 SL-A). Study-class ages n=15: min 5203 s, max
20203 s, mean 12274 s, median **12366 s (3h26m06s)**; my row's 8630 s is the 2nd youngest.

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---|---|
| filed -> squash (work + queue) | **8441** (2h20m41s) | D + M |
| squash (lander) -> LANDED (hub) | **189** (3m09s) | M + B |
| filed -> LANDED | **8630** (2h23m50s) | D + B |
| claim/SEEN stage | n/p | refused (E2) |
| READY -> LANDED | bound **189 s < x <= 1202 s** | E3/E4/E5 + payload freeze (P) |
| LANDED -> probe (17:21:00Z) | **372** (6m12s) | B + D |
| probe -> this fill17 row filed (17:22:03Z) | **63** (1m03s) | D |
| LANDED -> this fill17 row filed | **435** (7m15s) | B + D |

## Findings

**F1 — The landing half is fully provable; the readiness half is still not, but the bound is
now 20 minutes instead of 2.4 hours.** Squash `610f1eb` resolves, is an ancestor of HEAD,
names seat git10 plus its row id, changes exactly one file (441 lines), and its blob
`762bf975` is byte-identical at HEAD with a 0-line diff (E5-E7). Exactly one commit in `--all`
names the row (E8). The READY second and sha are absent from this clone, but the payload's own
freeze stamp bounds READY->LANDED at 1202 s — 189 s < x <= 1202 s, uncertainty 1013 s (stage
table). The instrument defect is named to the line: `burst/supervisor.py:102-106` `notes_of`
keeps `by` and `note` and drops the board event's own `at` (re-measured this run), and no test
in `tests/` pins the field (10 files import `notes_of`, none asserts `at`).

**F2 — The READY sha and the LANDED sha are different objects, and that is measurable, not
assumed.** The squash is authored `B4L Fleet <fleet@b4l.invalid>` (the lander identity) while
all 139 burst tips over the 227 refs measured this run are seat-authored `gitN@b4l.invalid`,
and no ref names the audited row's self-quoted branch `burst/t_261212145058f672bb` (E4). So
the READY sha is unquotable here and the LANDED sha is `610f1eb...`. The push shape exists the
same day — git15's fill2 row landed as a seat-authored commit whose branch ref still names the
same sha, measured 2026-12-12 inside the payload (P) — so every audit must test the shape per
row before quoting any sha.

**F3 — The flip leg is stable and fast; the long pole is pre-commit.** My row's flip lag is
189 s and the allocated band is 184-244 s (mean 207.18 s, median 210 s, n=17); the lag falls
monotonically with commit position (244 s -> 184 s, 0 inversions against the hub clock), which
is the queue in front of each row, never the seat. Pre-commit time is 97.81% of the row age
(8441 / 8630). Optimising the flip buys at most ~200 s on a 2.4-hour row.

**F4 — The wave is a study wave, and the class lives on slower clocks than the brief sizing.**
17 of 19 commits are SL-GOAL study rows (89.5%); the 15 allocated study-class rows have a
median age of 3h26m06s against a brief sizing of 15-60 minutes. Filing order is not drain
order — the newest filer (git9, 17:00:43Z) lands last and the oldest (git24, 11:38:07Z) lands
18th — so the work leg is cohort queue time, not seat effort. My row's 8630 s age is the 2nd
youngest of the study class only because it was filed 63 minutes after the 13:47-48Z cohort.

**F5 — Refill still keys on the census probe, but this seat's probe gap is the best measured.**
Probe -> this row filed = 63 s, against 138 s for the comparable cycle192 refill on this same
seat (probe 14:48:40Z -> filed 14:50:58Z, P inside the payload); LANDED -> probe = 372 s. The
supervisor already sees the LANDED event (E6), so the 372 s probe delay is avoidable without a
new tool.

**F6 — First-try at the git-visible level, not first-try proven.** Exactly one commit across
all refs names the row and none is FIX-shaped, and the brief relays no FIX; a hub-side FIX that
left no commit is invisible here, so "no FIX" is an evidence statement.

**F7 — This seat's third consecutive study link inside 5h34m19s, all evidence work.** The
landed payload audits t_261212114909d31bc6 `[fill23]`, whose payload audits the wave175 landing
of a PLAN row (t_261212095457903338, done 11:43:43Z); the plan was consumed 11:45:33Z (P). The
chain is honest audit work — each link tightened the method it inherited — but none of it is
code gain (C14), and three links on one seat inside one afternoon is the strongest single
argument for reporting the study class separately.

**F8 — Honest negatives.** (a) Claim/SEEN/READY instants, the READY `by` and the READY sha are
absent from this clone (227 refs, no hit for the row id) and are named absent; every leg
touching them is bounded. (b) git5 and git29 landed inside the same 110 s window but are not
allocated by this brief, so their done seconds are absent and the band is n=17, not n=19. (c)
No board file exists in this clone, so no hub clock is recomputed; B instants move with the
board, not with git. (d) No test was added, changed or skipped by this row — it changes one
markdown file — and none was weakened to make a check pass. (e) The pre-existing unstaged
harness edit to `opencode.json` (present before this row's first edit) is excluded from the
commit, per the in-tree precedent.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's fill17 brief (t_26121217220313aed9, git10 allocation with row id + done second 17:14:48Z + wave done window 17:14:03Z-17:14:53Z + probe 17:21:00Z OPEN=0 + other-open-row snapshot + scoped landed >=901) | 2026-12-12 | method (2y) | E6/E11; freeze state; F5/F6 |
| S2 | tool: landed squash `610f1eb866a49cb706b48148789d0f82e8a81370` measured with `git show`, `git rev-parse`, `git ls-tree`, `git merge-base --is-ancestor`, `git log --all --grep`, `git for-each-ref`, `git diff` in this worktree (stat 1 file +441, blob `762bf975` == HEAD, parent `70dbbeb`) | 2026-12-12 | tool (60d) | E4-E8; F1/F2 |
| S3 | tool: the 19-commit batch `git rev-list 1fd5ca5..6ff5f36` = 19, first-parent count 19, one file each, stamps read with `TZ=UTC git log --date=format-local` (never the literal-Z spelling), feed parent `1fd5ca5` 17:00:48Z | 2026-12-12 | tool (60d) | Batch table; F3/F4 |
| S4 | tool: the landed artifact itself, `studies/git10-wave192-landing-1212.md` as committed at E5 — its in-file freeze 2026-12-12T16:54:46Z, base HEAD `a578f340` (re-measured: committer 15:40:04Z, ancestor of the squash, exit 0), its CHECK output (61 / dated=13 / 5093 passed), its wave192 band, and its cycle192 refill legs | 2026-12-12 | tool (60d) | READY upper bound; E10/E11/E12; F1/F5 |
| S5 | tool: `studies/git10-wave175-landing-1212.md` — subject row t_261212095457903338 (SL-PLAN round 35, squash `8dc8eba`, board done 11:43:43Z, plan consumed 11:45:33Z) | 2026-12-12 | tool (60d) | E10 recursion chain; F7 |
| S6 | tool: `burst/supervisor.py` `notes_of` (keeps `by` + note, drops the event `at`) and the 10 `tests/` files that import it (none asserts the field) | 2026-12-12 | tool (60d) | E2; F1; ranked lesson 1 |
| S7 | tool: `superleader/land_gate.py` decide gate — SEEN before the newest READY, no FIX after, READY names the branch head (`:120-147`, `_had_seen` `:75`) | 2026-12-12 | tool (60d) | E3 ordering bound; lower bound of the READY bracket |
| S8 | tool: author-identity populations measured this run — 227 refs, 139 burst tips all seat-authored `gitN@b4l.invalid`, squash authored `B4L Fleet <fleet@b4l.invalid>`; the payload's same-day push-shape counterexample (git15 fill2 row `0d1fa05`) | 2026-12-12 | tool (60d) | Landing-shape verdict; F2 |
| S9 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference-date rule) | 2026-12-12 (in tree) | tool (60d) | Source classification; CHECK section |
| S10 | tool: sibling wave-206 studies `studies/git44-wave206-landing-1212.md`, `studies/git38-wave206-landing-1212.md`, `studies/git26-wave206-landing-1212.md`, `studies/git39-wave206-landing-1212.md` (independent batch tables cross-checked against S3; all four agree on my row's clocks 14:50:58Z / 17:11:39Z / 17:14:48Z / 189 s / 8630 s) | 2026-12-12 | tool (60d) | Cross-check of the batch; F3/F4 |

In-threshold dated sources: S1-S10 = 10 (>= 5 required), all dated 2026-12-12 and inside the
60-day tool threshold at the 2026-12-12 reference date.

## Proven math (any age, not counted above)

- Arithmetic on labelled clocks: filed -> squash 8441 s = 2h20m41s; squash -> LANDED 189 s =
  3m09s; filed -> LANDED 8630 s = 2h23m50s; pre-squash share 8441/8630 = 97.81%; READY
  bracket 189 s < x <= 1202 s with the READY->squash leg (<= 1013 s) as the whole uncertainty;
  filing bound 8630 s -> in-file-freeze bound 1202 s = 7.2x tighter; LANDED -> probe 372 s;
  probe -> this row 63 s; LANDED -> this row 435 s; recursion span plan-consumed 11:45:33Z ->
  LANDED 17:14:48Z = 20069 s = 5h34m19s.
- Band statistics on the n=17 allocated flip lags {184, 186, 189, 194, 197, 199, 204, 209,
  210, 211, 213, 215, 215, 216, 216, 220, 244}: min 184, max 244, mean 3312/17 = 207.18,
  median the 9th value = 210. Commit span 110 s vs hub span 50 s, ratio 2.20; monotone fall of
  the lag with commit position is queue depth (Little's law on one lander pass), not seat
  speed.
- Study-class ages n=15 sorted {5203, 8630, 9442, 9451, 9453, 9471, 12110, 12366, 12380,
  12391, 12393, 12402, 18733, 19483, 20203}: median (8th) = 12366 s = 3h26m06s, mean =
  184110/15 = 12274 s; my row's 8630 s is the 2nd smallest.
- Rule of three: one wave-206 apply pass (n=17 allocated flips) is one observation; no rate
  and no distribution is stated from it. The 63 s probe gap against the same seat's 138 s
  (n=1 each) is a two-point comparison, labelled as such.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same as the wave174/wave175/wave186/wave192/wave206 cuts on
this seat): recoverable seconds on the next similar wave first, then measurability of the
claim, then comparability across waves. A lesson this evidence cannot support scores last.
Every prior winner is re-checked for adoption; a rule that failed 3+ cuts unchanged is
re-formed rather than repeated (S02), and a fault corrected twice gets a check, not another
sentence (S07).

1. **Build the check for the note `at`, then keep the field — one red test, one line.** The
   readiness leg has shipped the same ask as prose in wave174, wave175, wave186, wave192 and
   wave206 (four cuts, no adoption), so repeating it is the failure, not the ask. First
   executable step: a test that fails red today — `notes_of` must return the event `at`
   beside `by` and `note` (`burst/supervisor.py:102-106` drops it; 10 test files import
   `notes_of`, none asserts the field, measured this run) — then keep `at` in that dict and
   thread it into the LANDED note. Effect measured on this row: READY->LANDED stops being a
   bound (189 s < x <= 1202 s) and becomes a point value, for every future audit, with no new
   tool.
2. **Use the payload's in-file freeze as the READY upper bound and require the stamp in every
   study row.** It tightened this row's upper bound from 8630 s to 1202 s (7.2x) at zero cost
   and simultaneously pinned the base HEAD the wave applied from (`a578f340`, verified
   ancestor exit 0). Zero new tool; it is a brief requirement over an existing habit.
3. **Report study-class and code-class landings as two classes, parsed from the subject
   prefix.** Evidence: 17 of 19 commits here are SL-GOAL study rows (89.5%), median study age
   3h26m06s against a 15-60 minute brief sizing (F4/F7). Action: split the existing wave
   report by the prefix already in every subject (`SL-GOAL` vs `SL-C`/`SL-A`); no pooled rate
   can hide a study backlog again.
4. **Refill on the LANDED event, not the census probe.** Evidence: LANDED -> probe 372 s vs
   probe -> filed 63 s on this seat; the same seat's cycle192 refill was 385 s / 138 s (F5).
   The lander flip is already an event the supervisor sees; compute the next filing from it.
5. **Grade the landing leg as batch overhead by wave size, never by seat.** Evidence: my
   189 s against the allocated band 184-244 s (mean 207.18 s, n=17) inside a 110 s commit span
   vs a 50 s hub span (ratio 2.20), with the lag falling monotonically by queue position (F3).
   Publish both spans beside any latency and point optimisation at pre-commit, where 97.81%
   of the age sits.
6. **Count study-of-study recursion as evidence work and make the count visible (C14).**
   Evidence: three consecutive study links on this seat inside 5h34m19s, none of them code
   gain (F7/E10). Action: label study-of-study rows on the report and carry their count
   beside the landed count, so the leader decides any bound on audit recursion from data
   instead of silent drift. This row sets no such bound itself (class 11).

**Winner: lesson 1 first — ship the red test for the note `at`, then keep the field in
`notes_of` and write the READY instant and builder sha into the LANDED note at flip time.**
First executable step: add `tests/test_notes_of_keeps_at_1212.py` asserting every note keeps
its event `at`, watch it fail red (the defect is live this run), then apply the one-line keep
in `burst/supervisor.py:102-106` and re-run that test plus `tests/test_fill23_claim_to_land_1210.py`
(the row-id decode's own test). Lessons 2-3 make the readiness measurement cheap and the
study backlog visible; lessons 4-6 keep refill, latency grading and audit recursion honest.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill17 brief, cited at the 2026-12-12T17:21:00Z probe and never re-measured:
one READY row still awaits a lander verdict (git1); 7 BURST rows are mirror-404 claimed
(mirrors arrived 17:15:29-33Z, recovery pending) — if a claimed row shows the same, wait for
BRIEF-MIRROR or a leader slice rather than rebuilding the brief; 7 HELP7-released rows are
todo-unclaimed with pickup pending ~3 h — evidence only; scoped landed >=901 (cycle206). None
of these is this row's work and none is re-counted here.

## Risks

- Hub instants (E6, `done_at`, probe, other-open-rows, scoped landed) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 189 s flip and the 435 s refill move
  together, while filed->squash (git + decode) is unaffected.
- Filing instants rest on the row-id decode (D, method validated 2026-12-10); every age and
  cohort leg inherits that proxy.
- Claim/SEEN/READY-at are NIC; READY->LANDED is a bound (189 s < x <= 1202 s), and any point
  value would be invented. The upper bound rests on the payload's self-stamped freeze (P),
  itself re-anchored to git by the `a578f340` ancestry check.
- Blob identity proves the landed bytes survive; it does not prove equality with the builder's
  original bytes — no builder object survives the lander rewrite.
- The 139 burst tips and 227 refs measured this run bound only this clone's ref set; absence of
  the audited branch is lifecycle, not error.
- The pre-existing harness edit to `opencode.json` (present before this row's first edit) is
  not this row's work and is excluded from the commit; `git status --porcelain` after this
  row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git10-wave206-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave206-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git10-wave206-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by
  this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave206-landing-1212.md`
  -> **38**, exit 0 (>= 5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git10-wave206-landing-1212.md`
  -> exit 0, no STALE line (`dated=13 oldest=2026-12-12 reference=2026-12-12`).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** exit 0
  (checker sub-agent re-run twice, 2026-12-12, in this worktree; identical counts both runs).
- `git status --porcelain` (pre-commit): ` M opencode.json` (pre-existing harness edit, left
  unstaged) and `?? studies/git10-wave206-landing-1212.md` (this row's only added file);
  post-commit the whole branch diff `git diff 6f0e39b HEAD --stat` lists exactly one path
  (393 insertions) and `git status --porcelain` shows only the pre-existing ` M opencode.json`.

## READY

READY: branch `burst/t_26121217220313aed9`; every commit on it (34d0832, ef11573, and the tip
at push) diffs to exactly one path, `studies/git10-wave206-landing-1212.md`, so the branch sha
that goes on the row note with the READY is the tip at push time (the supervisor push records
it; the lander rewrites it on landing). LANDED sha of the audited row
`610f1eb866a49cb706b48148789d0f82e8a81370` at 2026-12-12T17:14:48Z. The brief CHECK, freshness
and full-suite outputs above go on the row note with the READY, per Done-when 3.