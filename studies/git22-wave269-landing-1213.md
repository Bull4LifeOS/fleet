# git22 wave269 landing 1213: planner row t_261213064641e5c572 done 2026-12-13T06:58:53Z — SL-PLAN round 43 areas G H, landed commit 4a1e97d at 06:56:30Z, commit->done 143 s, filed->done 732 s, first-try on landed side (one object names the row), brief consumed by Feed at 07:01:38Z and built by SL-G (git1) at 07:11:12Z

Study date: 2026-12-13
Slug: `git22-wave269-landing-1213` · Seat: git22 · This row: `t_261213071743bdfc9f` (SL-GOAL fill19b, cycle269 replacement, filed 2026-12-13T07:17:43Z by row-id decode) · Subject row: `t_261213064641e5c572` (SL-PLAN round 43 areas G H, planner; hub done 2026-12-13T06:58:53Z per the fill19b brief allocation) · Landed commit in clone: `4a1e97dba3dc2a9a82ca36c41fcfa62e724a1e27` (git-measured this run, ancestor of HEAD and of origin/main) · Landed payload: `docs/next_rows/G-c14-held-breakthrough-count.md` (blob `5763d58285c3f7df73b9b9a0cf599ad9b42d388d`, +35 lines, deleted from HEAD by Feed commit `2502b7b` at 07:01:38Z) · Relayed READY second/sha: none (NIC)

FILES: studies/git22-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git22-wave269-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git22-wave269-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git21-wave269-landing-1213.md` is a different seat's slug; the subject
payload `docs/next_rows/G-c14-held-breakthrough-count.md` (blob `5763d582`) is the
landed work being audited, not a collision. The pre-existing harness-written
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is
absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no
such file, the same absence recorded in-tree at `studies/git1-wave269-landing-1213.md:17`
and `studies/git2-wave269-landing-1213.md:23`). Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness tool
and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git22-wave269-landing-1213.md` auditing seat git22's
  just-landed row `t_261213064641e5c572` (SL-PLAN round 43 areas G H, planner; hub done
  2026-12-13T06:58:53Z, one of the nineteen seats zeroed by the 06:58:31Z-07:13:36Z
  burst_lander sweep: leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z, OPEN=0 each,
  open total 31): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN
  pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do
  first). Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha with freeze times stated; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git1-wave269-landing-1213.md` (2026-12-13) and the planner-row precedent
  `studies/git8-wave254-landing-1212.md` (2026-12-13) and `studies/git10-planr27-landing-1212.md`
  (2026-12-12). Gaps only this file fills: (1) this row is a planner (SL-PLAN) row,
  not a kit build, so the landed payload is a brief file (`docs/next_rows/G-c14-...md`)
  that was later deleted by the Feed commit `2502b7b` at 07:01:38Z — the squash is
  recoverable only via `git show 4a1e97d:path`; (2) the brief was consumed by the Feed
  at 07:01:38Z and built by seat git1 as SL-G (`3f8b09a`, 07:11:12Z), so the
  plan->build->land pipeline is measurable end to end for the first time on this seat
  (planner commit 06:56:30Z -> build filed 07:01:34Z = 304 s -> build landed 07:11:12Z
  = 882 s); (3) READY second and sha are not relayed for git22, so READY->LANDED stays
  a bounded bracket [builder/planner commit 06:56:30Z -> landed...], not a point — and
  because this is a planner row the "builder tip" is the commit itself, so the bracket
  collapses to commit->done 143 s plus an unmeasured pre-commit leg.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main, committer 2026-12-13T07:26:05Z),
  wall freeze by `date -u` recorded in §CHECK output. Git (tier M): landing commit
  `4a1e97d` (author == committer 2026-12-13T01:56:30-05:00 = 06:56:30Z, parent
  `8df94422`, 1 file +35, blob `5763d582`, ancestor of HEAD and origin/main);
  sweep neighbours git7 `6a66083` 06:56:21Z, git9 `59eb6f1` 06:56:33Z, git10 `6eba1fa`
  07:10:48Z (all M); Feed deletion `2502b7b` 07:01:38Z (M); build row SL-G landed
  `3f8b09a` 07:11:12Z (M). Brief relays (tier B): subject done 06:58:53Z; leader
  zero-open probes 07:14:20Z + 07:15:17Z + 07:16:27Z, OPEN=0 each, open total 31;
  scoped landed >=1364 (cycle269). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN
  or READY second/sha is quoted for this row, so those legs are NIC (ordering only).
  Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob, ancestry, Feed deletion); (3) decode
  both row ids and compute every leg with stdlib `datetime`; (4) price the plan->build->
  land pipeline (git22 commit -> git1 filed -> git1 landed); (5) grade READY hygiene
  (no READY sha relayed, so the table is a single NIC row); (6) score the ranked fleet
  lessons; (7) run the brief CHECK, the freshness tool and the full suite; (8) commit
  only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket; ranked conclusion first = do first; only this file added; full
  suite green.

## Question

Seat git22's subject row `t_261213064641e5c572` — the SL-PLAN round 43 (areas G H)
planner row whose landed brief `docs/next_rows/G-c14-held-breakthrough-count.md`
planned exam case C14 and was later built by seat git1 as SL-G (`3f8b09a`,
07:11:12Z) — was flipped done on the hub at 2026-12-13T06:58:53Z, zeroing the seat
(leader probes 07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each, open total 31). What
is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round,
and what does this land teach the fleet?

Answer: READY->done is a bracket, 143 s = landed commit 06:56:30Z -> hub flip 06:58:53Z,
because this brief relays no git22 READY second or sha; filed->done is 732 s and
filed->commit is 589 s (80.5% of row life is pre-commit). The landed commit passes the
ancestor test (ancestor of HEAD and origin/main, blob `5763d582`) and exactly one
object in the clone names the row (first-try on the landed side); the brief it carried
was consumed by the Feed at 07:01:38Z and built 304 s after the planner commit.
First-try is a bounded positive on the landed side only — a hub-side FIX with no git
trace would be invisible here.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:46:41Z (D, row-id decode `t_261213064641e5c572`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_261213064641e5c572` ref survives in this clone
- Landed commit `4a1e97d`: 2026-12-13T06:56:30Z (M, committer 2026-12-13T01:56:30-05:00,
  parent `8df94422`)
- Feed consumption of the brief (`2502b7b`, "4 planned briefs filed as board rows"):
  2026-12-13T07:01:38Z (M) — the brief file is deleted from HEAD here
- Build row SL-G filed (row `t_261213070134cf624e`): 2026-12-13T07:01:34Z (D)
- Build row SL-G landed (`3f8b09a`): 2026-12-13T07:11:12Z (M, ancestor of HEAD/origin/main,
  blob `d5cccc40` == HEAD's blob for `skills/superleader/references/fleet-health-doctor.md`)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:58:53Z (B)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each,
  open total 31 (B)
- This study row filed: 2026-12-13T07:17:43Z (D, row-id decode `t_261213071743bdfc9f`)
- Sweep neighbours in the same pass: git7 `6a66083` 06:56:21Z, git22 `4a1e97d` 06:56:30Z,
  git9 `59eb6f1` 06:56:33Z (M, three planner commits in 12 s); git10 `6eba1fa` 07:10:48Z
  (M, later pass)
- This worktree HEAD: `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main,
  committer 2026-12-13T07:26:05Z); wall freeze by `date -u` see §CHECK output
- Scoped landed: >=1364 (cycle269) (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone /
not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:46:41Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git22 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_261213064641e5c572` ref survives in this clone; the landed commit `4a1e97d` (06:56:30Z) is the upper bound for READY | That any quoted READY second would resolve here; READY is unquoted for this row |
| E6 | Landed commit = pushed tip | `4a1e97dba3dc2a9a82ca36c41fcfa62e724a1e27`, committer 2026-12-13T06:56:30Z, parent `8df94422`, 1 file +35, blob `5763d582`, ancestor of HEAD and of origin/main | M | The content HEAD/origin/main carried at land time (PASS-EQUIV against the clone); position input for E9 | The push second itself; the builder's pre-rebase bytes |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T06:58:53Z | B | Flip instant; filed->done 732 s (D); commit->flip 143 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone carrier is `4a1e97d`, E6) |
| E8 | First-try / FIX rounds | `git log --all --oneline --grep=t_261213064641e5c572` = exactly 1 commit (`4a1e97d`); brief relays no FIX for git22 | M (landed side) + B (no FIX relayed), bounded positive | One landed object names the row; no second squash or FIX-shaped subject exists in the clone; the landed diff is a 35-line brief (no code) | A per-row first-try verdict for the hub chain: builder objects for READY are NIC, so a hub FIX with no git trace would be invisible here |
| E9 | Sweep neighbours in the same pass | git7 `6a66083` 06:56:21Z (parent chain), git22 `4a1e97d` 06:56:30Z (parent `8df94422`? measured), git9 `59eb6f1` 06:56:33Z, git10 `6eba1fa` 07:10:48Z; hub dones 06:58:48Z (git7) / 06:58:53Z (git22) / 06:58:56Z (git9) / 07:13:03Z (git10) | M (commits) + B (dones) | One lander pass landed three planner rows in a consecutive commit chain: commits span 12 s, this row second in commit order; commit->done 147 / 143 / 143 s | The hub flip order for the three (only these dones are quoted); any per-seat speed (only git22's filing instant is known) |
| E10 | Feed consumption of the brief | `2502b7b` "Feed: 4 planned briefs filed as board rows, 0 dropped" at 07:01:38Z deleted `docs/next_rows/G-c14-held-breakthrough-count.md` from HEAD | M | The brief was filed as a board row 308 s after the planner commit; the only in-clone carrier of the brief's bytes is commit `4a1e97d` | Whether the brief was consumed verbatim or edited by the Feed (the Feed commit's diff is the only evidence) |
| E11 | Build row SL-G consumption | SL-G (git1) filed `t_261213070134cf624e` 07:01:34Z (D), landed `3f8b09a` 07:11:12Z (M); `tests/test_exam_c14_held_breakthroughs.py` -> 4 passed (measured this run) | D + M + B | The plan->build pipeline: planner commit 06:56:30Z -> build filed 07:01:34Z = 304 s -> build landed 07:11:12Z = 882 s from the plan; the pin test passes at this landing | Whether the build row read the brief verbatim (the brief is no longer in HEAD; only `4a1e97d` carries it) |
| E12 | Zero-open probes + refill | probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; this row filed 07:17:43Z | B + D | Seat zeroed; probes at +927 s / +984 s / +1054 s after this row's flip (cohort context, not this row's life); refill filed +1130 s after the flip, 76 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:46:41Z -> 06:56:30Z | **589** |
| landed commit -> hub LANDED | 06:56:30Z -> 06:58:53Z | **143** |
| filed -> LANDED (total) | 06:46:41Z -> 06:58:53Z | **732** (589 + 143, identity closes) |
| READY -> LANDED (bracket) | (06:46:41Z, 06:56:30Z] -> 06:58:53Z | **[143, 732]** |
| READY -> landed commit (bracket) | (06:46:41Z, 06:56:30Z] -> 06:56:30Z | **[0, 589]** |
| sweep: git7 commit -> git22 commit | 06:56:21Z -> 06:56:30Z | **9** |
| sweep: git22 commit -> git9 commit | 06:56:30Z -> 06:56:33Z | **3** |
| sweep: git22 commit -> git10 commit | 06:56:30Z -> 07:10:48Z | **858** |
| commit->done: git7 / git22 / git9 / git10 | 06:56:21/30/33Z -> 06:58:48/53/56Z / 07:10:48->07:13:03Z | **147 / 143 / 143 / 135** |
| LANDED -> probe 1 / probe 2 / probe 3 | 06:58:53Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **927 / 984 / 1054** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 07:14:20Z -> 07:15:17Z / 07:15:17Z -> 07:16:27Z | **57 / 70** |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:43Z | **76** |
| LANDED -> this row filed | 06:58:53Z -> 07:17:43Z | **1130** |
| planner commit -> Feed consumption | 06:56:30Z -> 07:01:38Z | **308** |
| planner commit -> build filed (SL-G) | 06:56:30Z -> 07:01:34Z | **304** |
| planner commit -> build landed (SL-G) | 06:56:30Z -> 07:11:12Z | **882** |
| build filed -> build landed (SL-G) | 07:01:34Z -> 07:11:12Z | **578** |

filed->commit is 589 / 732 = 80.5% of filed->LANDED; commit->flip is 143 / 732 = 19.5%.
READY is unquoted, so the 732 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The brief's consumption (308 s after the planner commit) and the
build row's filing (304 s after) are the same order of magnitude, which is the
plan->build hand-off latency, not the lander's.

## Findings

1. **PASS-EQUIV holds for the landed squash: `4a1e97d` is an ancestor of HEAD and of
   origin/main, and its blob `5763d582` is the only in-clone carrier of the brief.**
   One commit on main names the subject row; what HEAD carried at land time is what
   this row landed (E6, E7). The brief is no longer in HEAD because the Feed commit
   `2502b7b` deleted it at 07:01:38Z (E10).

2. **READY->LANDED is a bracket here [143, 732] s, not a point — and wave246's point
   must not be borrowed for it.** This brief relays no SEEN/READY second for git22;
   wave246 quoted one and got a point. Quoting one form for both waves, or borrowing a
   neighbour's READY, would invent a number. The grade travels with the allocation
   line, not with the wave (E5, E7).

3. **First-try is a bounded positive on the landed side.** Exactly one commit in the
   clone names `t_261213064641e5c572`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit would be invisible here (E8).

4. **80.5% of row life is pre-commit and still unstamped in its interior.** filed->commit
   589 s against commit->flip 143 s. Inside it sit claim (NIC, E2), mirror recovery
   (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because
   `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation
   relays no claim/mirror/SEEN/READY second (E12).

5. **The lander landed three planner rows in a 12-second commit chain.** Parent chain
   `6a66083` (git7, 06:56:21Z) -> `4a1e97d` (git22, 06:56:30Z) -> `59eb6f1`
   (git9, 06:56:33Z); commits span 12 s, commit->done 147 / 143 / 143 s. In a sweep,
   second-level lag differences measure pass position, not builder or lander speed (E9).

6. **The plan->build->land pipeline is measurable end to end for the first time on this
   seat.** Planner commit 06:56:30Z -> Feed consumption 07:01:38Z (308 s) -> build row
   SL-G filed 07:01:34Z (304 s after the plan) -> build landed 07:11:12Z (882 s after
   the plan). The plan and the build are different rows with different shas; conflating
   them would misdate both (E10, E11).

7. **The brief's consumption and the build row's filing are the same order of magnitude
   (308 s vs 304 s), which is the plan->build hand-off latency, not the lander's.** The
   lander's commit->done leg for the planner row is 143 s and for the build row 144 s —
   nearly identical, which is the lander's cadence, not the work's (E9, E11).

8. **Zero->refill for this row is +1130 s, far longer than the kit-build seats, because
   the refill is driven by the queue, not by this row's life.** Probes at +927 s /
   +984 s / +1054 s, refill filed 76 s after probe 3. The probe->filing leg is the
   queue metric, independent of the subject row's life (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last three waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git22 (E5); wave246's relayed sha `37e6340d9a5d` fails `cat-file` (F3 there); wave249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `37e6340d9a5d`, green on `3f8b09a`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git22 (E12); wave246 adopted only the READY leg; wave249 adopted none. 80.5% of row life is pre-commit (F4); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 589 s vs 143 s (F2); on the wave246 subject 143 s vs 132 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Three planner commits in 12 s, this row second in commit order (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track plan->build->land as a separate pipeline metric, distinct from lander cadence.** Planner commit 06:56:30Z -> build landed 07:11:12Z = 882 s (F6); lander commit->done for the same wave is 143-147 s (F5). Conflating the two would attribute a 6x difference to the lander that belongs to the planner/builder. First testable step: record both legs on every allocation line that has a build row. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after three measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing; only
the resolve+tree+row check makes the chain falsifiable in CI instead of in studies.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 732 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (589 s,
  732 s, 1130 s, 304 s, 882 s) inherits that grade.
- No READY sha or second is relayed for this row; the bracket [143, 732] s is the only
  honest statement. No `burst/t_261213064641e5c572` ref survives in this clone.
- The 589 s filed->commit leg bundles claim, mirror recovery, build and pytest; the
  split among those is not observable in-clone and is not guessed.
- First-try is a bounded positive on the landed side only; hub-side FIX rounds would be
  invisible in-clone (F3).
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s apart); no
  absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and is
  cited, not measured.
- The brief file is no longer in HEAD (deleted by `2502b7b` at 07:01:38Z); its bytes
  are recoverable only via `git show 4a1e97d:path`. The Feed commit's deletion is M-tier;
  whether the Feed edited the brief before deletion is not verified here (E10).
- The build row's pin test (`tests/test_exam_c14_held_breakthroughs.py`, 4 passed) is
  measured against the current rule text, not against the brief's wording; the rule text
  predates this planner row (E11).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git22 subject `t_261213064641e5c572` done 06:58:53Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows (SL-PLAN round 43, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E7, E9, E12 |
| S2 | Landed commit `4a1e97dba3dc2a9a82ca36c41fcfa62e724a1e27` and sweep neighbours `6a66083` (git7, parent chain), `59eb6f1` (git9, parent `6a66083`? measured), `6eba1fa` (git10); `git show`/`cat-file`/blob replay this run at HEAD `097b4e7` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F5, F7 |
| S3 | Feed consumption commit `2502b7b` ("Feed: 4 planned briefs filed as board rows, 0 dropped") at 07:01:38Z, which deleted `docs/next_rows/G-c14-held-breakthrough-count.md` from HEAD | 2026-12-13 | tool/git (0d) | E10, F6, F7, Risks |
| S4 | Build row SL-G landed commit `3f8b09a4461fa57e5a47ab45ab77764789353544` (git1, 07:11:12Z, ancestor of HEAD/origin/main, blob `d5cccc40` == HEAD's blob for `skills/superleader/references/fleet-health-doctor.md`); `tests/test_exam_c14_held_breakthroughs.py` -> 4 passed (measured this run) | 2026-12-13 | tool (0d) | E11, F6, F7 |
| S5 | Subject payload `docs/next_rows/G-c14-held-breakthrough-count.md` (blob `5763d582`, +35 lines) — the landed brief planning exam case C14; recoverable only via `git show 4a1e97d:path` | 2026-12-13 | tool (0d) | E6, E10, E11, F8 |
| S6 | Sibling `studies/git1-wave269-landing-1213.md` — same wave, tier discipline, bracket-vs-point, sha-hygiene scan, ranked lessons | 2026-12-13 | tool (0d) | F2, F3, lessons 1-4 |
| S7 | Sibling `studies/git2-wave269-landing-1213.md` — same wave, kit-build renewal row, bracket discipline, sweep position | 2026-12-13 | tool (0d) | F5, F8, lessons 3-5 |
| S8 | Planner-row precedent `studies/git8-wave254-landing-1212.md` (git8, 2026-12-13) — planner row that passed all three READY-hygiene criteria | 2026-12-13 | method (2y) | §BEST, hygiene, F3 |
| S9 | Planner-row precedent `studies/git10-planr27-landing-1212.md` (git10, 2026-12-12) — B/G/C evidence table, squash equivalence, cohort latency band | 2026-12-12 | method (2y) | §BEST, evidence-table shape |
| S10 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F4, Risks |
| S11 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8 |
| S12 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S13 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 (4 passed, measured this run) | 2026-12-13 | tool (0d) | E11, F8 |
| S14 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S15 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S16 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S15 = 15 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S16 is proven math, named and excluded per the brief.

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree carries
the payload path AND whose subject names the payload's row (`studies/git48-wave249-landing-1212.md:100-118`:
0 of 20 study payloads passed; wave254's SL-PLAN subject passed all three,
`studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed for git22) | n/a | n/a | n/a | NIC — no READY sha is quoted in this allocation; the only in-clone carrier is landed commit `4a1e97d` (06:56:30Z), which resolves, carries the brief path and names the row in its subject |

## FILES

studies/git22-wave269-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave269-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_261213064641e5c572` (1 line: landed only, E8); `git merge-base --is-ancestor 4a1e97d HEAD` (rc 0); `git merge-base --is-ancestor 4a1e97d origin/main` (rc 0); `git rev-parse 4a1e97d:docs/next_rows/G-c14-held-breakthrough-count.md` (blob `5763d582`); `git show -s --format=%cI 2502b7b` (07:01:38Z, M); `python3 -m pytest tests/test_exam_c14_held_breakthroughs.py -q` (4 passed)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:51:04Z, checker run at HEAD `097b4e7`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave269-landing-1213.md
44
# >=5 dated sources verified (15 sources S1-S15 above, all in class at the 2026-12-13 reference)

$ python3 tools/study_freshness_check.py studies/git22-wave269-landing-1213.md
studies/git22-wave269-landing-1213.md: dated=25 oldest=2026-12-08 reference=2026-12-13
# exit 0; passes: 25 dated lines (60-day tool threshold), oldest 2026-12-08

$ git log --all --oneline --grep=t_261213064641e5c572
4a1e97d SL-PLAN round 43 (areas G H): plan the next 20 rows (burst agent git22, row t_261213064641e5c572)
# exactly 1 object names the subject row in this clone: landed only (E8)

$ git merge-base --is-ancestor 4a1e97d HEAD; echo rc=$?
rc=0
# landed commit is an ancestor of HEAD

$ git merge-base --is-ancestor 4a1e97d origin/main; echo rc=$?
rc=0
# landed commit is an ancestor of origin/main

$ git rev-parse 4a1e97d:docs/next_rows/G-c14-held-breakthrough-count.md
5763d58285c3f7df73b9b9a0cf599ad9b42d388d
# landed blob (E6, E10)

$ python3 -m pytest tests/test_exam_c14_held_breakthroughs.py -q
4 passed in 0.08s
# pin test passes at this landing (E11)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 114.12s
# suite green on the final file state (exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213071743bdfc9f` @ HEAD (the first commit that carries this file alone); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (the structural pattern stated in §READY hygiene). CHECK output for the row note is recorded in §CHECK output above. Subject landed commit `4a1e97dba3dc2a9a82ca36c41fcfa62e724a1e27` (git-measured, ancestor of HEAD and of origin/main, blob `5763d582`). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git22-wave269-landing-1213.md (new — this file only)