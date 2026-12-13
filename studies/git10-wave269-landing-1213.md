# git10 wave269 landing 1213: subject row t_261213064640195097 done 2026-12-13T07:13:03Z — READY->LANDED bracket [135, 1583] s (READY NIC), commit 6eba1fa at 07:10:48Z, position 1 of 10 in the sweep, planner row SL-PLAN round 43 areas E F, output consumed by Feed aeb8aec at 07:16:54Z

Study date: 2026-12-13

Slug: `git10-wave269-landing-1213` · Seat: git10 · This row: `t_261213071740953eb7` (SL-GOAL fill19b, cycle269 replacement; filed 2026-12-13T07:17:40Z by row-id decode) · Subject row: `t_261213064640195097` (SL-PLAN round 43 areas E F, planner; hub done 2026-12-13T07:13:03Z per this row's brief allocation) · Landed commit in clone: `6eba1fa2eeef9b927f2d96315d258740d4066e60` (git-measured this run; ancestor of HEAD/origin/main; adds two brief files that Feed commit `aeb8aec` deletes at 07:16:54Z, so no PASS-EQUIV on those paths)

FILES: studies/git10-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git10-wave269-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git10-wave269-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject payload is the planner's
two brief files (`docs/next_rows/E-c6-finish-line-endpoint.md`, blob `8e56643`;
`docs/next_rows/F-c13-one-goal-one-source.md`, blob `0b18e34`), which were filed as board
rows by Feed commit `aeb8aec` at 07:16:54Z and are not in HEAD's tree — that consumption
is expected for a planner row, not a collision. The pre-existing harness `opencode.json`
modification was present before this row's first edit; it is outside this row's brief and
is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git10-wave269-landing-1213.md` auditing seat git10's
  just-landed row `t_261213064640195097` (done 2026-12-13T07:13:03Z, zeroing the
  seat; leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0 each, open total 31):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha with
  READY->LANDED as a labelled bracket split into its two legs; ranked conclusion first =
  do first; only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`
  >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, sweep-position
  pricing, probe->refill cadence and scored ranked lessons come from the sibling
  `studies/git1-wave269-landing-1213.md` (2026-12-13). Same-seat precedent is the
  planner's own output: two brief files under `docs/next_rows/` (blobs `8e56643` and
  `0b18e34`) that Feed commit `aeb8aec` (07:16:54Z) consumes into board rows. Gaps
  only this file fills: (1) unlike the kit-build subjects, this row's landed files are
  deleted by the Feed step, so PASS-EQUIV on those paths does not hold — that is
  expected for a planner and must be reported as consumption, not as a missing file;
  (2) this allocation quotes no claim/mirror/SEEN/READY second or sha for git10, so
  READY->LANDED is a bracket [135, 1583] s, never a point or a pooled wait;
  (3) the subject is the first commit in the 07:10:48-07:11:12 sweep pass (position 1
  of 10, span 24 s), so its second-level lag is pass offset, not builder speed.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main, committer
  2026-12-13T07:40:00Z-class; wall freeze by `date -u` see §CHECK output). Git (tier M):
  landing commit `6eba1fa2` (author == committer, 2026-12-13T07:10:48Z; parent
  `2502b7b6`; 2 files, +30 lines, `docs/next_rows/E-c6-finish-line-endpoint.md` blob
  `8e56643`, `docs/next_rows/F-c13-one-goal-one-source.md` blob `0b18e34`; ancestor of
  HEAD and of origin/main; no `burst/t_261213064640195097` ref survives; no renewal
  commit; Feed commit `aeb8aec` at 07:16:54Z deletes both files). Brief relays (tier B):
  subject done 07:13:03Z; leader zero-open probes 07:14:20Z + 07:15:17Z + 07:16:27Z,
  OPEN=0 each, open total 31; scoped landed >=1364 (cycle269, 21 landed since
  06:57:13Z BASE). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY
  second/sha is quoted for this row, so those legs are NIC (ordering only). Intervals
  derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent, diff, blob hashes, ancestor test, Feed consumption,
  single-commit negative for FIX/renewal on main); (3) decode both row ids and compute
  every leg with stdlib `datetime`; (4) price sweep position (planner first in the
  07:10:48-07:11:12 pass) and the cycle269 zero->refill cadence; (5) score the ranked
  fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite;
  (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git10's subject row `t_261213064640195097` — the SL-PLAN round 43 row that planned
the next 20 rows for areas E F, producing two brief files
(`docs/next_rows/E-c6-finish-line-endpoint.md`, `docs/next_rows/F-c13-one-goal-one-source.md`)
— was flipped done on the hub at 2026-12-13T07:13:03Z, zeroing the seat (leader probes
07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each, open total 31). What is its note
chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what
does this land teach the fleet?

Answer: READY->LANDED is a bracket [135, 1583] s, not a point, because this allocation
quotes no SEEN/READY second for git10 — only the filing instant (06:46:40Z, D) and the
hub flip (07:13:03Z, B) bound it, with the landed commit (07:10:48Z, M) splitting the
upper half into commit->flip 135 s and the lower half into filed->commit 1448 s. The
landed commit (`6eba1fa`) carries the bytes and is an ancestor of HEAD/origin/main;
its two brief files are consumed by Feed commit `aeb8aec` at 07:16:54Z, so no
PASS-EQUIV on those paths (expected for a planner). First-try is a bounded negative at
row level on main (one landed commit names the row, no FIX commit visible). 1583 s of
row life is pre-done and its interior legs (claim, mirror, SEEN, READY) are NIC, so no
split is invented from neighbours.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:46:40Z (D, row-id decode `t_261213064640195097`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_261213064640195097` ref survives in this clone, so there is no branch-tip
  candidate for the READY sha here (unlike the kit-build subjects that keep a burst ref)
- Landed commit `6eba1fa`: 2026-12-13T07:10:48Z (M, committer 2026-12-13T02:10:48-05:00,
  parent `2502b7b6`, 2 files +30 lines, blobs `8e56643` and `0b18e34`)
- Feed consumption `aeb8aec`: 2026-12-13T07:16:54Z (M, deletes both brief files after
  filing them as board rows, 0 dropped)
- Subject hub LANDED note / `done_at`: 2026-12-13T07:13:03Z (B)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each,
  open total 31 (B)
- This study row filed: 2026-12-13T07:17:40Z (D, row-id decode `t_261213071740953eb7`)
- Sweep neighbours in the same pass: planner `6eba1fa` 07:10:48Z (position 1 of 10),
  git28 study `f8cb921` 07:10:53Z, git3 E-c6 build `e912e46` 07:10:56Z, git6 I-s07
  `b67b2ad` 07:10:58Z, git24 study `cbf5008` 07:11:01Z, git4 F-c13 build `30384c2`
  07:11:03Z, git26 study `dd845d8` 07:11:05Z, git2 C-restart `8e7094f` 07:11:07Z,
  git5 I-s03 `a09cd74` 07:11:09Z, git1 G-c14 `3f8b09a` 07:11:12Z (M, ten commits in 24 s)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main,
  committer 2026-12-13); wall freeze by `date -u` see §CHECK output
- Scoped landed: >=1364 (cycle269, 21 landed since 06:57:13Z BASE) (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:46:40Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git10 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The landed commit `6eba1fa` (07:10:48Z) is the upper bound for READY; no branch ref survives, so there is no candidate sha to assert | That any quoted READY second would resolve here: no `burst/t_261213064640195097` ref survives in this clone, and no READY sha is relayed for this row |
| E6 | Landed commit = pushed tip | `6eba1fa2eeef9b927f2d96315d258740d4066e60`, committer 2026-12-13T07:10:48Z, parent `2502b7b6`, author == committer, 2 files +30 lines, blobs `8e56643` and `0b18e34`, ancestor of HEAD and of origin/main | M | The content this row landed; the commit second; position input for E9 | PASS-EQUIV on the landed paths: both brief files are deleted by Feed commit `aeb8aec` at 07:16:54Z, so neither path exists in HEAD's tree — expected for a planner, not a failure |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T07:13:03Z | B | Flip instant; filed->done 1583 s (D); commit->flip 135 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone commit naming the row is `6eba1fa`, E6) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_261213064640195097` = exactly 1 commit (`6eba1fa` on main/HEAD); no FIX commit, no renewal commit, no branch ref | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the planner's two briefs were consumed, not reworked | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E9 | Sweep neighbours in the same pass | planner `6eba1fa` 07:10:48Z (position 1), git28 `f8cb921` 07:10:53Z, git3 `e912e46` 07:10:56Z, git6 `b67b2ad` 07:10:58Z, git24 `cbf5008` 07:11:01Z, git4 `30384c2` 07:11:03Z, git26 `dd845d8` 07:11:05Z, git2 `8e7094f` 07:11:07Z, git5 `a09cd74` 07:11:09Z, git1 `3f8b09a` 07:11:12Z | M | One lander pass landed ten rows in a consecutive commit chain: commits span 24 s, this planner row first in commit order; position is measured from commit seconds | The hub flip order for the other nine (only this row's done second is quoted in this allocation); any per-seat speed (only this row's filing instant is known) |
| E10 | Feed consumption of the planner output | Feed commit `aeb8aec` at 07:16:54Z deletes both brief files and reports "2 planned briefs filed as board rows, 0 dropped"; 231 s after the planner's flip | M + B | The planner's two briefs were filed as board rows (E-c6 and F-c13 areas) with zero drops; the brief files' lifetime in-tree is 6 min 6 s (07:10:48Z -> 07:16:54Z) | The new row ids or which seats pick them up (out of scope; the feed commit names counts only) |
| E11 | Zero-open probes + refill | probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; this row filed 07:17:40Z | B + D | Seat zeroed; probes at +77 s / +134 s / +204 s after the flip; refill filed +277 s after the flip, 73 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E12 | Wave240 rule-1 adoption check | Subject is a planner row: its landed commit, commit second and done second are carried; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not; the landed paths are consumed, not retained | B + A | Partial adoption: the commit second and done second are carried for git10; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not; the consumed-paths fact (E6, E10) is newly reported here | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:46:40Z -> 07:10:48Z | **1448** |
| landed commit -> hub LANDED | 07:10:48Z -> 07:13:03Z | **135** |
| filed -> LANDED (total) | 06:46:40Z -> 07:13:03Z | **1583** (1448 + 135, identity closes) |
| READY -> LANDED (bracket) | (06:46:40Z, 07:10:48Z] -> 07:13:03Z | **[135, 1583]** |
| READY -> landed commit (bracket) | (06:46:40Z, 07:10:48Z] -> 07:10:48Z | **[0, 1448]** |
| sweep: planner commit -> git1 commit | 07:10:48Z -> 07:11:12Z | **24** |
| sweep: planner commit -> git3 commit | 07:10:48Z -> 07:10:56Z | **8** |
| LANDED -> probe 1 / probe 2 / probe 3 | 07:13:03Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **77 / 134 / 204** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 07:14:20Z -> 07:15:17Z / 07:15:17Z -> 07:16:27Z | **57 / 70** |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:40Z | **73** |
| LANDED -> this row filed | 07:13:03Z -> 07:17:40Z | **277** |
| landed commit -> Feed consumption | 07:10:48Z -> 07:16:54Z | **366** |
| flip -> Feed consumption | 07:13:03Z -> 07:16:54Z | **231** |

filed->commit is 1448 / 1583 = 91.5% of filed->LANDED; commit->flip is 135 / 1583 = 8.5%.
READY is unquoted, so the 1583 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The two brief files lived in-tree for 366 s before the Feed
step consumed them; that lifetime is a planner-specific metric, not a builder speed.
No branch ref survives for this row, so there is no candidate sha to collapse the
bracket with (unlike the kit-build subjects, where a burst-branch tip sits inside it).

## Findings

1. **The landed commit is an ancestor of HEAD/origin/main, but its paths are not in
   HEAD — and that is the expected planner shape, not a missing file.** `6eba1fa`
   added `docs/next_rows/E-c6-finish-line-endpoint.md` (blob `8e56643`) and
   `docs/next_rows/F-c13-one-goal-one-source.md` (blob `0b18e34`); Feed commit
   `aeb8aec` (07:16:54Z) deletes both after filing them as board rows (0 dropped).
   So `git rev-parse HEAD:<path>` fails for both, while `git merge-base --is-ancestor
   6eba1fa HEAD` exits 0. A kit-build subject's PASS-EQUIV (landed blob == HEAD blob
   for the path) does not apply to a planner; the honest check here is ancestorship
   plus the Feed commit's deletion diff (E6, E10).

2. **READY->LANDED is a bracket here [135, 1583] s, not a point — and no neighbour's
   point may be borrowed.** This allocation quotes no SEEN/READY second for git10;
   the kit-build subjects that quoted one (e.g. wave246) got a point. Quoting one
   form for both kinds of row, or borrowing a neighbour's READY for this row, would
   invent a number. The grade travels with the allocation line, not with the wave
   (E5, E7).

3. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213064640195097`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit
   would be invisible here; no renewal commit exists either (E8).

4. **91.5% of row life is pre-commit and still unstamped in its interior.** filed->commit
   1448 s against commit->flip 135 s. Inside it sit claim (NIC, E2), mirror recovery
   (NIC, E3), SEEN (NIC, E4), planning and the two brief writes — none separable in
   this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`)
   and this allocation relays no claim/mirror/SEEN/READY second (E12).

5. **The planner was first in a ten-commit sweep spanning 24 s.** Parent chain runs
   `6eba1fa` (planner, 07:10:48Z) -> `f8cb921` (git28 study, +5 s) -> `e912e46`
   (git3 build, +8 s) -> ... -> `3f8b09a` (git1 build, +24 s). In a sweep,
   second-level lag differences measure pass position, not builder or lander speed
   (E9).

6. **Zero->refill measured again, with a short probe->filing leg.** Flip 07:13:03Z ->
   probes OPEN=0 at +77 s / +134 s / +204 s -> this fill19b row filed at +277 s
   (73 s after probe 3). The probe->filing leg is the queue metric, independent of
   the planner's life (E11).

7. **A planner row has no branch ref and no candidate READY sha.** Unlike the
   kit-build subjects, where a `burst/<row>` tip sits inside the bracket and could be
   asserted as the READY sha only as a candidate, this row leaves no surviving ref at
   all (`git for-each-ref` for `t_261213064640195097` is empty). So the bracket
   cannot even be narrowed by a candidate; it stays [135, 1583] s (E5).

8. **The Feed step is a measured, dated consumption with zero drops.** `aeb8aec`
   (07:16:54Z) files the two briefs as board rows and deletes them in 366 s after
   the planner commit, 231 s after the flip, with 0 dropped. That is the planner's
   downstream contract: output enters the board, not the tree (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last three waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git10 (E5); wave246's relayed sha `37e6340d9a5d` fails `cat-file` (F3 there); wave249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `37e6340d9a5d`, green on `3f8b09a`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git10 (E12); wave246 adopted only the READY leg; wave249 adopted none. 91.5% of row life is pre-commit (F4); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 1448 s vs 135 s (F2); on the wave246 subject 143 s vs 132 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Ten commits in 24 s, this planner row first in commit order (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **For planner rows, report the Feed-consumption leg (commit -> Feed delete) alongside the flip, and stop calling the missing paths a failure.** Here 366 s from commit to consumption, 0 dropped (F8). A planner's landed files are expected to leave the tree; the honest check is ancestorship + the Feed diff, not blob equality with HEAD (F1). This prevents false "missing file" alarms on planner rows. | 4 | 4 | 5 | 5 | 4 | **22** |
| 6 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +77 s / +134 s / +204 s, refill filed 73 s after probe 3 (E11); three probes 57 s and 70 s apart instead of two. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after three measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing; only
the resolve+tree+row check makes the chain falsifiable in CI instead of in studies.
Lesson 2 is the zero-code half and should ship with the next brief regardless. Lesson 5
is new to this wave: planner rows need their own PASS-EQUIV definition (ancestorship +
Feed diff) instead of the kit-build one (blob equality with HEAD).

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 1583 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (1448 s,
  1583 s, 277 s, 73 s) inherits that grade.
- No branch ref survives for this row, so there is no candidate sha for the READY note;
  the bracket [135, 1583] s cannot be narrowed by a candidate and is not narrowed
  (F7).
- The 1448 s filed->commit leg bundles claim, mirror recovery, build (planning + two
  brief writes) and pytest; the split among those is not observable in-clone and is not
  guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F3).
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s apart); no
  absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and is
  cited, not measured.
- The planner's two brief files are not in HEAD (consumed by Feed); a reader who
  expects kit-build-style blob equality will read them as missing. That is the intended
  planner lifecycle, stated here (F1, F8).
- The subject row's content is planner output (briefs), not a wording rule, so the
  freshness window applies to this study's own dated sources (S1-S12) only (S11).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git10 subject `t_261213064640195097` done 07:13:03Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows (SL-PLAN round 43, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E7, E9, E11, E12 |
| S2 | Landed commit `6eba1fa2eeef9b927f2d96315d258740d4066e60` and sweep neighbours `f8cb921`, `e912e46`, `b67b2ad`, `cbf5008`, `30384c2`, `dd845d8`, `8e7094f`, `a09cd74`, `3f8b09a`; `git show`/`cat-file`/blob replay this run at HEAD `a987ceb` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F3, F5 |
| S3 | Feed commit `aeb8aec5309a6183148fcce8bd9e8fa2b0eefd77` (07:16:54Z, deletes both brief files, 0 dropped) | 2026-12-13 | tool/git (0d) | E6, E10, F1, F8 |
| S4 | Subject payload briefs `docs/next_rows/E-c6-finish-line-endpoint.md` (blob `8e56643`) and `docs/next_rows/F-c13-one-goal-one-source.md` (blob `0b18e34`) — planner output, +30 lines total, areas E F | 2026-12-13 | tool (0d) | E6, E10, F8 |
| S5 | Sibling `studies/git1-wave269-landing-1213.md` — same wave, READY-point vs bracket discipline, sha-hygiene scan, sweep pricing | 2026-12-13 | tool (0d) | F2, F3, lessons 1-4 |
| S6 | Sibling `studies/git2-wave269-landing-1213.md` — same wave, kit-build subject, bracket validation | 2026-12-13 | tool (0d) | F5, F6 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F4, Risks |
| S8 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S9 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git10-wave269-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave269-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git10-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213064640195097 --oneline` (1 line: `6eba1fa`); `git merge-base --is-ancestor 6eba1fa HEAD` (exit 0); `git merge-base --is-ancestor 6eba1fa origin/main` (exit 0); `git cat-file -t 6eba1fa` (commit); `git rev-parse 6eba1fa:docs/next_rows/E-c6-finish-line-endpoint.md` == `8e56643...`; `git show --stat aeb8aec` (deletes both brief files, 0 dropped); `git for-each-ref | grep t_261213064640195097` (empty)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:51:43Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave269-landing-1213.md
36
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git10-wave269-landing-1213.md
studies/git10-wave269-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213064640195097 --oneline
6eba1fa SL-PLAN round 43 (areas E F): plan the next 20 rows (burst agent git10, row t_261213064640195097)
# one commit names the subject row; only 6eba1fa is on main/HEAD

$ git merge-base --is-ancestor 6eba1fa HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git rev-parse 6eba1fa:docs/next_rows/E-c6-finish-line-endpoint.md ; git rev-parse 6eba1fa:docs/next_rows/F-c13-one-goal-one-source.md
8e56643a8b59ffe6f3ecfacbdcac6e09a3eae439
0b18e34bfc6cbf7b82bb0a6e8af35c4d729dbf4f
# planner blobs (consumed by Feed; not in HEAD)

$ git for-each-ref | grep -c t_261213064640195097
0
# no surviving branch ref for this row (F7)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 148.57s (0:02:28)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213071740953eb7` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `6eba1fa2eeef9b927f2d96315d258740d4066e60` (git-measured, ancestor of
HEAD and of origin/main; consumed by Feed `aeb8aec` at 07:16:54Z). The pre-existing
`opencode.json` modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by explicit
`studies/` path only.

## FILES

studies/git10-wave269-landing-1213.md (new — this file only)
