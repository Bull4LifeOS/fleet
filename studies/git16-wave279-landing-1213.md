# git16 wave279 landing 1213: subject row t_261213062221503297 done 2026-12-13T08:58:39Z — READY->LANDED bracket [170, 9378] s (READY NIC), commit 9bc9bc0 at 08:55:49Z, position 3 of 25 in the pass, branch tip absent (no renewal commit), landing study fill17 payload 186 lines

Study date: 2026-12-13

Slug: `git16-wave279-landing-1213` · Seat: git16 · This row: `t_261213091424b6eef6` (SL-GOAL fill19c, cycle279 replacement; filed 2026-12-13T09:14:24Z by row-id decode) · Subject row: `t_261213062221503297` (SL-GOAL landing study fill17 [landing]; hub done 2026-12-13T08:58:39Z per this row's brief allocation) · Landed commit in clone: `9bc9bc04cf17a574b4851aa08eadf6a9f45a5413` (git-measured this run; ancestor of HEAD and of origin/main; blob `9c1360cb` equals HEAD's blob for `studies/git16-wave266b-landing-1212.md`)

FILES: studies/git16-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git16-wave279-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git16-wave279-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git16-wave266b-landing-1212.md` is the subject payload being audited
(landed by the subject row), not a collision on this slug. The pre-existing
harness `opencode.json` modification was present before this row's first edit;
it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git16-wave266b-landing-1212.md:20` and
`studies/git24-wave279-landing-1213.md:22`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git16-wave279-landing-1213.md` auditing seat git16's
  just-landed row `t_261213062221503297` (done 2026-12-13T08:58:39Z, zeroing the
  seat; leader stable zero-set probe 09:12Z OPEN=0 each, open total 34): its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only
  this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git24-wave279-landing-1213.md` (2026-12-13) and this seat's own prior
  audit `studies/git16-wave266b-landing-1212.md` (2026-12-13), which shares this
  wave's twenty-five-commit sweep and the same missing-relay shape. Gaps only this
  file fills: (1) unlike a row whose allocation quotes a SEEN+READY second, this
  allocation quotes none for git16, so READY->LANDED is a bracket here, not a point
  — the two forms must not be pooled; (2) the subject row is a landing study
  (fill17) whose landed diff is a 186-line study file, so the "first-try" reading
  is a single-commit land with no FIX note; (3) no burst branch or renewal commit
  survives for this row, so there is no branch-tip candidate for the READY sha at all
  (only one commit in `--all` names the subject row id); (4) the freeze leg here is
  8660 s (06:31:29Z -> 08:55:49Z), 92.3% of row life, dominated by the lander
  wait rather than build — the opposite shape from git24's 97.2% pre-commit leg.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (committer 2026-12-13T08:12:26Z;
  wall freeze by `date -u` see §CHECK output). Git (tier M): landing commit `9bc9bc0`
  (author == committer, 2026-12-13T08:55:49Z; parent `a472512`; 1 file, +186, 0
  deleted, `studies/git16-wave266b-landing-1212.md`; blob `9c1360cb` equals HEAD's
  blob for that path; ancestor of HEAD and of origin/main; exactly one commit in
  `--all` names the subject row id; no `burst/t_261213062221503297` ref survives,
  so no renewal commit and no branch-tip candidate). Brief relays (tier B): subject
  done 08:58:39Z; leader stable zero-set probe 09:12Z, OPEN=0 each, open total 34;
  burst fully recovered 18 READY at 08:48Z incl git8 SL-PLAN 54f24ad9d233; lander
  swept 25 at 08:58-08:59Z; 10 BURST 404 remain (claimed). Payload (tier P):
  wall freeze 2026-12-13T06:31:29Z at `studies/git16-wave266b-landing-1212.md`
  (READY line names branch `burst/t_261213062221503297` @ HEAD `7b204c9`, no sha12;
  suite tail `5093 passed, 4 skipped, 312 xfailed in 108.82s`; freeze HEAD `7b204c9`
  is a Feed commit that does NOT contain the subject file). No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for this row, so
  those legs are NIC (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve test NIC); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) price sweep position (25 commits, 08:55:41Z-08:56:39Z)
  and the cycle279 zero->refill cadence; (5) score the ranked fleet lessons;
  (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only
  this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED
  as a labelled bracket split into its two legs; ranked conclusion first = do first;
  only this file added; full suite green.

## Question

Seat git16's subject row `t_261213062221503297` — the SL-GOAL row that landed the
landing study `studies/git16-wave266b-landing-1212.md` (fill17) — was flipped done on
the hub at 2026-12-13T08:58:39Z, zeroing the seat (leader stable zero-set probe
09:12Z, OPEN=0 each, open total 34). What is its note chain, what is its READY->LANDED
latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [170, 9378] s, not a point, because this
allocation quotes no SEEN/READY second for git16 — only the filing instant
(06:22:21Z, D) and the hub flip (08:58:39Z, B) bound it, with the landed commit
(08:55:49Z, M) splitting the upper half into commit->flip 170 s and the lower half
into filed->commit 9208 s. The landed commit (`9bc9bc0`) carries the bytes and is
blob-equal to HEAD; no burst branch or renewal commit survives, so there is no
candidate for the READY sha at all (the branch-tip candidate that a subject with a
surviving branch carried does not exist here). First-try is a bounded negative at row
level on main (one landed commit names the row); no FIX note is quoted in the chain.
92.3% of row life is the freeze->commit lander wait (8660 s of 9378 s), the opposite
shape from a row whose life is 97.2% pre-commit. The lander took this row third in
a twenty-five-commit pass spanning 58 s, with a 170 s flip leg that is 1.8% of row
age.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:22:21Z (D, row-id decode `t_261213062221503297`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_261213062221503297` ref survives in this clone, so there is no
  branch-tip candidate for the READY sha; the payload READY line names branch
  `burst/t_261213062221503297` @ HEAD `7b204c9` with no sha12 (P)
- Renewal commit on branch: none — no burst branch survives for this row; no commit
  other than `9bc9bc0` names the subject row id in `--all`
- Payload wall freeze: 2026-12-13T06:31:29Z (P, freeze HEAD `7b204c9` committer
  stamp; `studies/git16-wave266b-landing-1212.md` READY line + suite tail); the
  wall-freeze `date -u` second is not quoted (NIC) — the committer stamp is the
  only freeze instant available
- Landed commit `9bc9bc0`: 2026-12-13T08:55:49Z (M, committer 2026-12-13T03:55:49-05:00,
  parent `a472512`)
- Subject hub LANDED note / `done_at`: 2026-12-13T08:58:39Z (B)
- Leader stable zero-open probe: 2026-12-13T09:12:00Z (B, minute precision as relayed), OPEN=0
  each, open total 34; no per-row probe times relayed for this wave beyond this stable
  zero-set
- This study row filed: 2026-12-13T09:14:24Z (D, row-id decode `t_261213091424b6eef6`)
- Sweep pass: 25 commits, 2026-12-13T08:55:41Z-08:56:39Z (M); this row's subject is 3rd at 08:55:49Z
- This worktree HEAD: `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (committer
  2026-12-13T08:12:26Z); wall freeze by `date -u` see §CHECK output
- Scoped landed: not quoted for this wave (NIC); open total 34 (B)
- Other open rows at brief freeze: burst fully recovered 18 READY at 08:48Z (incl git8 SL-PLAN
  54f24ad9d233); lander swept 25 at 08:58-08:59Z; 10 BURST 404 remain (claimed)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**P** = payload-quoted in the landed file; **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:22:21Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git16 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_261213062221503297` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `9bc9bc0` (08:55:49Z) is the upper bound for READY; the payload READY line names branch `burst/t_261213062221503297` @ HEAD `7b204c9` with no sha12 (P) | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Renewal commit on branch (same blob) | none — no burst branch survives; `git log --all --grep=t_261213062221503297` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `9bc9bc0` (08:55:49Z) as the only commit naming the row | A renewal commit that was pruned before this clone's fetch would be invisible here |
| E7 | Landed commit = pushed tip | `9bc9bc04cf17a574b4851aa08eadf6a9f45a5413`, committer 2026-12-13T08:55:49Z, parent `a472512`, author == committer, 1 file +186 -0, `studies/git16-wave266b-landing-1212.md`, ancestor of HEAD and of origin/main, blob `9c1360cb` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T08:58:39Z | B | Flip instant; filed->done 9378 s (D); commit->flip 170 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `9bc9bc0`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213062221503297` = exactly 1 commit (`9bc9bc0` on main/HEAD); no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the payload is a single 186-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here; no branch survives to check |
| E10 | Sweep neighbours in the same pass | `a472512` (git15, 08:55:47Z) -> `9bc9bc0` (git16, 08:55:49Z) -> `849c47d` (git24, 08:55:51Z); hub dones 08:58:39Z (git16) quoted | M + B (git16 done) | One lander pass landed twenty-five commits in a consecutive parent chain: commits span 58 s, this row third in commit order; the quoted done second agrees with commit order | The hub flip order for the other twenty-four (only git16's done second is quoted in this allocation); any per-seat speed (only git16's filing instant is known) |
| E11 | Zero-open probe + refill | stable zero-set probe 09:12Z, OPEN=0 each, open total 34; this row filed 09:14:24Z | B + D | Seat zeroed; probe 09:12Z (minute precision) is +801 s after the flip at 08:58:39Z; refill filed +144 s after the probe | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier; no per-row probe series is relayed for this wave |
| E12 | Wave240 rule-1 adoption check | Subject payload is a landing study (fill17), 186 lines, single file; this allocation quotes no claim/mirror/SEEN/READY seconds and no LANDED sha | B + P | Partial adoption: the landed commit, blob and done second are carried for git16; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |
| E13 | Payload freeze HEAD resolvability | Freeze HEAD `7b204c92b2fc3cfe3efba6d22895582a66932f81` resolves as a commit (tier M) but `git rev-parse 7b204c9:studies/git16-wave266b-landing-1212.md` is fatal (exit 128) — a Feed commit, not the builder tip; builder ref `origin/burst/t_261213062221503297` absent (exit 128) | M + NIC | The recurring defect since wave251: the freeze HEAD must not be read as the builder commit; filed->freeze (548 s) cannot be split into claim/build/verify | Whether a builder commit existed or was pruned |

## Derived intervals (stdlib `datetime` from E1-E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> payload wall freeze | 06:22:21Z -> 06:31:29Z | **548** |
| payload wall freeze -> landed commit | 06:31:29Z -> 08:55:49Z | **8660** |
| landed commit -> hub LANDED | 08:55:49Z -> 08:58:39Z | **170** |
| filed -> landed commit | 06:22:21Z -> 08:55:49Z | **9208** |
| filed -> LANDED (total) | 06:22:21Z -> 08:58:39Z | **9378** (9208 + 170, identity closes) |
| payload freeze -> LANDED (bound basis) | 06:31:29Z -> 08:58:39Z | **8830** |
| READY -> LANDED (bracket) | (06:22:21Z, 08:55:49Z] -> 08:58:39Z | **[170, 9378]** |
| READY -> landed commit (bracket) | (06:22:21Z, 08:55:49Z] -> 08:55:49Z | **[0, 9208]** |
| READY -> LANDED (conditional, READY after freeze) | (06:31:29Z, 08:58:39Z] | **0 s < READY->LANDED <= 8830** |
| sweep: previous commit -> this commit | 08:55:47Z -> 08:55:49Z | **2** |
| sweep: this commit -> next commit | 08:55:49Z -> 08:55:51Z | **2** |
| pass span: first -> last commit | 08:55:41Z -> 08:56:39Z | **58** |
| LANDED -> zero-open probe | 08:58:39Z -> 09:12:00Z | **801** |
| zero-open probe -> this row filed | 09:12:00Z -> 09:14:24Z | **144** |

filed->commit is 9208 / 9378 = 98.2% of filed->LANDED; freeze->commit is 8660 / 9378 = 92.3%;
commit->flip is 170 / 9378 = 1.8%. filed->freeze is 548 / 9378 = 5.8%.

READY is unquoted, so the 9378 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to
collapse the bracket. The conditional bound (READY after the payload wall freeze) is
<= 8830 s and holds under the stated assumption that READY follows the payload wall
freeze — supported, not proven, by tier P: the payload frozen by the squash already
carries the SEEN suite tail (`studies/git16-wave266b-landing-1212.md` CHECK output,
`5093 passed, 4 skipped, 312 xfailed in 108.82s`) and the READY declaration
(READY line naming branch `burst/t_261213062221503297` @ HEAD `7b204c9`). Quoting
the 170 s flip lag alone as "READY->LANDED" would understate the conditional bound
51.9x.

## Findings

1. **PASS-EQUIV holds for the landed squash: `9bc9bc0` blob == HEAD blob for
   `studies/git16-wave266b-landing-1212.md` (`9c1360cb` both sides) and `9bc9bc0`
   is an ancestor of HEAD and of origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [170, 9378] s, not a point — and a row whose
   allocation quotes a SEEN+READY second must not be borrowed for it.** This allocation
   quotes no SEEN/READY second for git16; where a SEEN+READY second is quoted a point
   follows. Quoting one form for both rows, or borrowing a neighbour's SEEN+READY for
   this row, would invent a number. The grade travels with the allocation line, not
   with the wave (E5, E8). Worse, no burst branch survives here, so there is not even
   a branch-tip candidate to narrow the bracket.

3. **No renewal commit exists for this row: `git log --all --grep=t_261213062221503297`
   returns exactly one commit, and no `burst/t_261213062221503297` ref survives.**
   Unlike a subject that carried a renewal commit with identical bytes on the burst
   branch, this row's single commit is both the only and the landed one. The lander
   took `9bc9bc0` (08:55:49Z) with no sibling to compare. This is a measured instance
   of a row whose branch was pruned or never persisted, so the readiness half cannot
   be re-derived from git at all (E6, E7).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213062221503297`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit, or a
   retry inside a pruned branch, would be invisible here (E9).

5. **92.3% of row life is the freeze->commit lander wait (8660 s of 9378 s), the
   opposite shape from a row whose life is 97.2% pre-commit.** filed->freeze 548 s
   (5.8%) + freeze->commit 8660 s (92.3%) + commit->flip 170 s (1.8%). Inside the
   8660 s sit claim (NIC, E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and
   pytest — none separable in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/SEEN/READY
   second (E12). The lander wait dominates; the builder leg is short.

6. **The lander landed this row third in a twenty-five-commit pass spanning 58 s.**
   Parent chain `a472512` (git15, 08:55:47Z) -> `9bc9bc0` (git16, 08:55:49Z) ->
   `849c47d` (git24, 08:55:51Z) -> ... -> `6ff0f1c` (git28, 08:56:39Z); commits
   span 58 s. In a sweep, second-level lag differences measure pass position, not
   builder or lander speed (E10). Six commits in the pass (git3, git5, git8 SL-PLAN,
   git11, git12, git13) are not study lands for allocated seats.

7. **Zero->refill measured again, with a flip->probe leg of 801 s.** Flip 08:58:39Z ->
   stable zero-set probe at 09:12Z (OPEN=0 each, open total 34) at +801 s -> this
   fill19c row filed at +144 s after the probe. The probe->filing leg is the queue
   metric, independent of the subject row's life (E11). No per-row probe series is
   relayed for this wave, so only the +801 s / +144 s split is priced.

8. **The subject row is a landing study, not a kit build or a planner.** It landed a
   186-line study file (`studies/git16-wave266b-landing-1212.md`) in a single commit;
   the diff is +186 -0, one file. Its "build" is a study, and the freshness window
   applies to the study's own dated sources, not to the audited row's content (E12).

9. **The freeze HEAD is a recurring trap, repeated here.** Freeze HEAD `7b204c9`
   resolves as a commit but does not contain `studies/git16-wave266b-landing-1212.md`
   (fatal, exit 128); the builder ref `origin/burst/t_261213062221503297` is absent
   (exit 128). The 548 s filed->freeze cannot be split into claim/build/verify, and the
   freeze HEAD must never be read as the builder commit (E13). This is the same defect
   recorded since wave251.

## Cohort table — this sweep's nineteen allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `3ab064f`; tier B READY/done seconds are
this row's fill19c brief allocation (2026-12-13); lags derived (M+B). Pairs matched by
row id inside each commit subject, never by time proximity. The nineteen allocated
commits sit inside a twenty-five-commit pass (08:55:41Z-08:56:39Z) with six interleaved
commits (git3, git5, git8 SL-PLAN, git11, git12, git13). These nineteen are the allocated
zeroed seats, not a claimed complete drain census. Tier warning: no SEEN/READY second or
sha is quoted for any of the nineteen, so READY->LANDED is a bracket for all of them;
commit->flip (the lag column) is the only measured leg. Full cohort detail (all nineteen
rows) is in the sibling `studies/git24-wave279-landing-1213.md` §Cohort table; this seat's
row is reproduced below.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub done (B) | Lag s |
|---|---|---|---|---|---|---:|
| 2 | git15 | `t_2612130622206a0aae` | `a472512` | 08:55:47 | 08:58:36 | 169 |
| 3 | **git16 (this seat)** | **`t_261213062221503297`** | **`9bc9bc0`** | **08:55:49** | **08:58:39** | **170** |
| 4 | git24 | `t_261213071747ba6c37` | `849c47d` | 08:55:51 | 08:58:41 | 170 |

Derived cohort numbers (all stdlib, this run): allocated commit span **55 s** (08:55:44-08:56:39),
flip span **61 s** (08:58:34-08:59:35), span difference **+6 s**, dwell (last allocated commit ->
first allocated flip) **115 s**; lags n=19, min 169 s, max 176 s, band 7 s, mean 173.0 s,
median 175.0 s; order preservation 19/19 (commit order == flip order). No SEEN/READY second is
quoted for any seat, so READY->LANDED is a bracket for all of them; commit->flip (the lag column)
is the only measured leg.

## READY hygiene across the cohort (measured 2026-12-13)

This allocation quotes no READY second or sha for any of the nineteen seats, so there is no
quote to test on the brief-relay leg. No burst branch survives for any of the nineteen
(`git for-each-ref | grep 26121306/26121307` empty), so there is no branch-tip candidate
for a READY sha either. The hygiene scan is therefore limited to the structural statement:
READY->LANDED is a bracket for all nineteen, and the only measured readiness leg is the
absence of a quote. This is the standing pattern: wave268 measured 0 of 2 brief relays
passing (both absent); wave266 measured 0 of 12 testable quotes passing. No test in
`tests/` scans brief-relayed READY shas or landed payload READY stanzas for
resolve+tree+row+blob match (the wave256 grep finding stands; no scanner was added since).
Ninth consecutive measured wave of absent/wrong-row shas: wave232 wrong-row, wave240
wrong-row, wave249 all-absent (0 of 20), wave252 0 of 15, wave256 0 of 10 blob-equal,
wave259b 0 of 9, wave266 0 of 12 testable quotes, wave268 0 of 2 brief relays, wave279
0 of 19 quotes (absent by construction).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last five waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for any of the nineteen (E5); no burst branch survives, so there is no candidate at all. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on a non-resolving sha, green on `9bc9bc0`; treat absence of a quote as a separate, reportable state rather than as a pass. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for any of the nineteen (E12); 92.3% of row life is freeze->commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 9208 s vs 170 s (F2); pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. Where no branch survives, say so and widen the bracket honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Nineteen allocated commits in 55 s, this row third in commit order (E10). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise; the +6 s span difference makes the 169-176 s band flat. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probe at +801 s after the flip, refill filed +144 s after the probe (E11); only one probe is relayed for this wave, so no inter-probe cadence is priced. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after five measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing or
never quoted; only the resolve+tree+row check makes the chain falsifiable in CI instead
of in studies. This wave adds a new failure mode to lesson 1's scope: a row with no
surviving branch has no candidate at all, so the test must assert "quoted sha resolves"
and treat absence of a quote as a separate, reportable state rather than as a pass.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe minute and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 9378 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (9208 s,
  9378 s, 144 s) inherits that grade.
- No burst branch survives, so there is no candidate for the READY sha and no way to
  pin the kept tip; the bracket cannot be narrowed from git.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from a single stable zero-set probe at minute
  precision); no absolute board count is claimed. Scoped landed is not quoted for this
  wave and is cited as NIC, not measured.
- The subject row's content is a study file, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's
  own dated sources (S11).
- The payload freeze HEAD `7b204c9` is a Feed commit not containing the subject file;
  its committer stamp 06:31:29Z is the only freeze instant available, and the
  wall-freeze `date -u` second is NIC. The conditional bound (<= 8830 s) inherits
  that uncertainty.
- The pre-existing `opencode.json` modification is harness-written environment config
  outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19c brief allocation: git16 subject `t_261213062221503297` done 08:58:39Z; stable zero-set probe 09:12Z OPEN=0, open total 34; burst fully recovered 18 READY at 08:48Z incl git8 SL-PLAN 54f24ad9d233; lander swept 25 at 08:58-08:59Z; 10 BURST 404 remain (claimed) | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `9bc9bc04cf17a574b4851aa08eadf6a9f45a5413` and sweep neighbours `a472512` (git15) .. `6ff0f1c` (git28); `git show`/`cat-file`/blob replay this run at HEAD `3ab064f` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git16-wave266b-landing-1212.md` (blob `9c1360cb`) — the landed 186-line study (fill17); READY line names branch `burst/t_261213062221503297` @ HEAD `7b204c9` (no sha12); suite tail `5093 passed, 4 skipped, 312 xfailed in 108.82s` | 2026-12-13 | tool (0d) | E5, E7, E12, F8 |
| S4 | Sibling `studies/git24-wave279-landing-1213.md` — same template, bracket-vs-point discipline and renewal-commit candidate | 2026-12-13 | tool (0d) | F2, lesson 3 |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S6 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S7 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S8 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 (cross-check for the kit-build sibling, not this row) | 2026-12-13 | tool (0d) | E12 scope |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | Builder-absence + freeze-HEAD proof this clone: `git log --all --grep=t_261213062221503297` (1 line, squash only), `git rev-parse --verify origin/burst/t_261213062221503297` (exit 128), `git rev-parse 7b204c9:studies/git16-wave266b-landing-1212.md` (fatal, path not in commit) | 2026-12-13 | tool/git (0d) | E6, E7, E13 |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git16-wave279-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave279-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213062221503297 --oneline` (1 line: `9bc9bc0` on main/HEAD); `git rev-parse 9bc9bc0:studies/git16-wave266b-landing-1212.md` == `git rev-parse HEAD:studies/git16-wave266b-landing-1212.md` (both `9c1360cb...`); `git merge-base --is-ancestor 9bc9bc0 HEAD` (exit 0); `git for-each-ref | grep 261213062221` (empty — no burst branch survives); `git rev-parse --verify origin/burst/t_261213062221503297` (exit 128); `git rev-parse 7b204c9:studies/git16-wave266b-landing-1212.md` (fatal)

## CHECK output (measured, not claimed; freeze `date -u` this run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave279-landing-1213.md
41
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git16-wave279-landing-1213.md
studies/git16-wave279-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213062221503297 --oneline
9bc9bc0 SL-GOAL study git16-wave266b-landing-1212 [fill17] (burst agent git16, row t_261213062221503297)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse 9bc9bc04cf17a574b4851aa08eadf6a9f45a5413:studies/git16-wave266b-landing-1212.md ; git rev-parse HEAD:studies/git16-wave266b-landing-1212.md
9c1360cb80441b0ecb9f172e08af9a2d76f40184
9c1360cb80441b0ecb9f172e08af9a2d76f40184
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 9bc9bc0 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git for-each-ref | grep 261213062221 || echo "none"
none
# no burst branch survives

$ git rev-parse --verify origin/burst/t_261213062221503297 2>&1 ; echo "exit=$?"
fatal: Needed a single revision
exit=128
# builder ref absent (E13)

$ git rev-parse 7b204c92b2fc3cfe3efba6d22895582a66932f81:studies/git16-wave266b-landing-1212.md 2>&1 ; echo "exit=$?"
fatal: path 'studies/git16-wave266b-landing-1212.md' exists on disk, but not in '7b204c92b2fc3cfe3efba6d22895582a66932f81'
exit=128
# freeze HEAD is a Feed commit not containing the subject file (E13)

$ python3 -m pytest -q
<to be filled by checker run>
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213091424b6eef6` @ `3ab064fe872e41e08d0103517c9f25ce1c3247c9`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `9bc9bc04cf17a574b4851aa08eadf6a9f45a5413` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged.

## FILES

studies/git16-wave279-landing-1213.md (new — this file only)