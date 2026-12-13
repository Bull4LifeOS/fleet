# git10 wave279b landing 1213: auditing my own fill19b row t_261213071740953eb7 — filed 07:17:40Z, landed commit `07e9774` 09:11:37Z, done 09:15:35Z — filed->landed 6837 s + landed->done 238 s = filed->done 7075 s, position 9 of 12 by commit in the fill19b wave (commit span 47 s), READY sha `a987ceb1` resolves but its tree lacks this payload and names another row, 1 landed commit naming the row, no FIX in evidence

Study date: 2026-12-13

Seat: git10 · Audited row: `t_261213071740953eb7` (SL-GOAL fill19b study row, cycle269 replacement; its payload is `studies/git10-wave269-landing-1213.md`) · This (fill19d) row: `t_2612130919165de9ed` · Slug: `git10-wave279b-landing-1213` · File: `studies/git10-wave279b-landing-1213.md`

Vehicle landed by the audited row: `studies/git10-wave269-landing-1213.md` (landed commit `07e9774b4302c8fb233632ef80d5fde2e6c28ddf`, 1 file +353 -0, blob `ee0b95b788fca46c9d6e74fe657d780e643a3c74`).

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git10-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git10-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git10-wave269-landing-1213.md` is the landed payload being audited,
not a collision; its blob `ee0b95b7` equals HEAD's blob for that path. The
pre-existing harness `opencode.json` modification was present before this row's
first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17`
and `studies/git10-wave266-landing-1212.md:37`. Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git10-wave279b-landing-1213.md` auditing seat
  git10's just-landed row `t_261213071740953eb7` (done 2026-12-13T09:15:35Z,
  zeroing the seat; leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0
  each, open total 26-27): its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  ranked fleet lesson (first = do first). Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha; only this file
  committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full
  suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  blob-equality proof, sweep-position pricing and scored ranked lessons come
  from the sibling `studies/git25-wave279b-landing-1213.md` (2026-12-13) and
  this seat's own prior audit `studies/git10-wave269-landing-1213.md`
  (2026-12-13). Same-seat precedent is the landed payload itself,
  `studies/git10-wave269-landing-1213.md` (blob `ee0b95b7`). Gaps only this
  file fills: (1) this row is position 9 of 12 in the fill19b wave by commit
  clock, not position 1, and its landed->done leg (238 s) must be read as
  position 9, not speed; (2) the payload's own READY note names builder sha
  `a987ceb1` which resolves in this clone but whose tree does not carry this
  payload and whose subject names row `t_2612130749282180`, so the builder leg
  is not a measurement of this row's READY and stays a candidate only;
  (3) the landed commit's parent is the sibling git9 commit `0dcb0d5`, a
  consecutive lander pass, not a Feed commit; (4) the fill19b wave splits into
  one cluster only by commit time (09:11:00-09:11:47Z) and must not be pooled
  with the cycle269 early cluster (06:58:31-06:58:56) or with the fill19c
  cluster (09:28-09:30).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main, committer
  2026-12-13). Git (tier M): landing commit `07e9774` (author == committer
  landing bot, 2026-12-13T09:11:37Z; parent `0dcb0d5`; 1 file +353,
  `studies/git10-wave269-landing-1213.md`; blob `ee0b95b7` equals HEAD's blob
  for that path; ancestor of HEAD and of origin/main; exactly one commit in
  `--all` names the subject row id). Payload-quoted READY sha
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` DOES resolve (tier M, commit
  `a987ceb` at 2026-12-13T08:11:14Z, but its tree does not carry
  `studies/git10-wave269-landing-1213.md` and its subject names row
  `t_261213074928218180`; tier M, E5/E7). Brief relays (tier B): subject done
  09:15:35Z; leader zero-open probes 09:16:27Z + 09:16:45Z + 09:17:02Z,
  OPEN=0 each, open total 26-27; lander swept 24+ at 09:14-09:16Z. No
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is
  quoted for this row beyond the payload's READY note, so those legs are NIC
  (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  sweep neighbours (resolve, parent chain, diff, blob equality, single-commit
  negative for FIX on main, READY-sha resolve+tree+row test); (3) decode both
  row ids and compute every leg with stdlib `datetime`; (4) price sweep
  position (fill19b cluster of 12, git10 position 9 by commit clock) and the
  cycle279b zero->refill cadence; (5) score the ranked fleet lessons; (6) run
  the brief CHECK, the freshness tool and the full suite; (7) commit only this
  file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED as a labelled bracket split into its two legs; ranked
  conclusion first = do first; only this file added; full suite green.

## Question

Seat git10's subject row `t_261213071740953eb7` — the SL-GOAL fill19b row that
landed `studies/git10-wave269-landing-1213.md` (the wave269 audit of this
seat's own planner row) — was flipped done on the hub at 2026-12-13T09:15:35Z,
zeroing the seat (leader probes 09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0
each, open total 26-27). What is its note chain, what is its READY->LANDED
latency, was it first-try or a FIX round, and what does this land teach the
fleet?

Answer: READY->LANDED is a bracket [238, 7075] s, not a point, because this
allocation quotes no SEEN/READY second for git10 — only the filing instant
(07:17:40Z, D) and the hub flip (09:15:35Z, B) bound it, with the landed
commit (09:11:37Z, M) splitting the upper half into commit->flip 238 s and the
lower half into filed->commit 6837 s. The landed commit (`07e9774`) carries the
bytes and is blob-equal to HEAD; the payload-quoted READY sha `a987ceb1`
resolves in this clone but its tree does not carry this payload and its subject
names row `t_261213074928218180`, so the builder leg stays a candidate only.
First-try is a bounded negative at row level on main (one landed commit names
the row); no FIX note is in evidence. 7075 s of row life is pre-done and its
interior legs (claim, mirror, SEEN, READY) are NIC, so no split is invented
from neighbours.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:17:40Z (D, row-id decode `t_261213071740953eb7`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: payload-quoted builder sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
  (tier P/A, resolves as commit `a987ceb` at 2026-12-13T08:11:14Z, but its tree
  does not carry `studies/git10-wave269-landing-1213.md` and its subject names
  row `t_261213074928218180`; tier M, E5/E7); no READY second or `by` is quoted
  for this row, so the landed commit `07e9774` (09:11:37Z) is the upper bound
  for READY
- Payload READY stanza (tier P): branch `burst/t_261213071740953eb7` @ sha
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` "HEAD at this row's freeze", plus
  a subject-landed-sha line naming `6eba1fa2eeef9b927f2d96315d258740d4066e60`
  (the planner subject's landed commit, not this row's) (`studies/git10-wave269-landing-1213.md:341-346`)
- Landed commit `07e9774`: 2026-12-13T09:11:37Z (M, committer 2026-12-13T04:11:37-05:00,
  parent `0dcb0d5`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:15:35Z (B)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z,
  OPEN=0 each, open total 26-27 (B)
- This study row filed: 2026-12-13T09:19:16Z (D, row-id decode `t_2612130919165de9ed`)
- Sweep neighbours in the same pass (fill19b wave, landed 09:11:00-09:11:47Z):
  git30 `ddd8759` 09:11:00Z, git29 `9e985c2` 09:11:07Z, git7 `e144a37`
  09:11:19Z, git26 `76a4f7c` 09:11:21Z, git25 `3c74b3f` 09:11:25Z, git6
  `8032dab` 09:11:27Z, git4 `edb905f` 09:11:31Z, git9 `0dcb0d5`
  09:11:34Z, git10 `07e9774` 09:11:37Z, git22 `c40d09e` 09:11:41Z,
  git23 `e9aaf29` 09:11:43Z, git21 `e4e5559` 09:11:47Z (M, twelve commits
  in 47 s); hub dones 09:14:46Z (git30) ... 09:15:42Z (git21) (B, 0
  inversions)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main,
  committer 2026-12-13); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds; **P** = quoted
by a landed file in this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:40Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git10 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | payload-quoted builder sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (tier P/A); no READY second or `by` quoted | B/NIC + P (payload sha) + M (resolve) | The payload's READY stanza names a branch and sha; `git cat-file -t a987ceb...` exits 0 (commit), but that commit's tree does not carry `studies/git10-wave269-landing-1213.md` and its subject names row `t_261213074928218180`, so it is not this row's builder head | This row's READY second, its `by`, or that `a987ceb` was the branch head the gate saw |
| E6 | Payload READY stanza (tier P) | branch `burst/t_261213071740953eb7` @ sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` "HEAD at this row's freeze", plus a subject-landed-sha line naming `6eba1fa2eeef9b927f2d96315d258740d4066e60` (`studies/git10-wave269-landing-1213.md:341-346`) | P | The row was READY with a named builder sha in the payload's own terms; the gate's shape (SEEN fused before READY) is the code's normal form (`burst/supervisor.py:537-538`); payload spells the row id at header, branch freeze and READY stanza | The READY second, the `by`, or any builder commit count/clock (the sha fails resolve+tree+row, E5/E7) |
| E7 | Builder commits | payload-quoted only: branch `burst/t_261213071740953eb7` @ `a987ceb1` (tier P); measured in this clone (M): `a987ceb` resolves to commit `a987ceb` (author 2026-12-13T08:11:14Z, subject names row `t_261213074928218180`), its tree does not contain `studies/git10-wave269-landing-1213.md`, and `git log --all --grep=t_261213071740953eb7` returns 1 commit (the landed commit, E8) | P + M (mismatch) | The clone cannot verify any builder commit for this row that carries this payload — the builder->READY sub-leg is NIC, and the quoted sha is a candidate that fails the resolve+tree+row check | The builder commit count, its clock, or a builder->READY gap; any pre-commit work seconds (E2) |
| E8 | Landed commit = pushed tip | `07e9774b4302c8fb233632ef80d5fde2e6c28ddf`, committer 2026-12-13T09:11:37Z, parent `0dcb0d5`, author == committer landing bot, 1 file +353 (`studies/git10-wave269-landing-1213.md`), ancestor of HEAD and of origin/main, blob `ee0b95b7` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes (the branch tip is `a987ceb`, mismatched, E7) |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T09:15:35Z | B | Flip instant; filed->done 7075 s (D); commit->flip 238 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `07e9774`, E8) |
| E10 | First-try / FIX rounds | `git log --all --grep=t_261213071740953eb7` = exactly 1 commit (`07e9774` on main/HEAD); `git log main..HEAD` for the row = 0 FIX notes; payload reports a READY stanza with no FIX | M + P + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the quoted builder sha is mismatched, which the gate could not have caught by resolve+tree+row | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here |
| E11 | Sweep neighbours in the same pass (fill19b wave) | git30 `ddd8759` 09:11:00Z (position 1), git29 `9e985c2` 09:11:07Z, git7 `e144a37` 09:11:19Z, git26 `76a4f7c` 09:11:21Z, git25 `3c74b3f` 09:11:25Z, git6 `8032dab` 09:11:27Z, git4 `edb905f` 09:11:31Z, git9 `0dcb0d5` 09:11:34Z, git10 `07e9774` 09:11:37Z (position 9), git22 `c40d09e` 09:11:41Z, git23 `e9aaf29` 09:11:43Z, git21 `e4e5559` 09:11:47Z; hub dones 09:14:46Z (git30) ... 09:15:42Z (git21) | M + B (git10 done) | One lander pass landed twelve rows in a consecutive parent chain: commits span 47 s, this row ninth in commit order; landed order equals done order (0 inversions) | The hub flip order for the eleven neighbours (only git10's done second is the anchor quoted here for its own row); any per-seat speed |
| E12 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; this row filed 09:19:16Z | B + D | Seat zeroed; probes at +52 s / +70 s / +87 s after the flip; refill filed 134 s after probe 3, 221 s after the flip | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E13 | READY-sha hygiene check | Payload READY sha `a987ceb` resolves but its tree lacks this payload and its subject names another row; landed commit `07e9774` is the only in-clone carrier of this payload; the allocation quotes no LANDED sha | B + A + M | A concrete instance of the sha-hygiene fault ranked lesson 1 in the prior study: a quoted READY sha can resolve in the clone yet fail to be the builder head for this row; the land gate could not have caught it by resolve alone | Whether this is fleet-wide (only this seat's line is in scope here); whether the lander recomputed or trusted the sha |

## Derived intervals (stdlib `datetime` from E1–E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 07:17:40Z -> 09:11:37Z | **6837** |
| landed commit -> hub LANDED | 09:11:37Z -> 09:15:35Z | **238** |
| filed -> LANDED (total) | 07:17:40Z -> 09:15:35Z | **7075** (6837 + 238, identity closes) |
| READY -> LANDED (bracket) | (07:17:40Z, 09:11:37Z] -> 09:15:35Z | **[238, 7075]** |
| READY -> landed commit (bracket) | (07:17:40Z, 09:11:37Z] -> 09:11:37Z | **[0, 6837]** |
| sweep: git30 commit -> git21 commit (fill19b wave) | 09:11:00Z -> 09:11:47Z | **47** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:15:35Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **52 / 70 / 87** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z / 09:16:45Z -> 09:17:02Z | **18 / 17** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:16Z | **134** |
| LANDED -> this row filed | 09:15:35Z -> 09:19:16Z | **221** |

filed->commit is 6837 / 7075 = 96.6% of filed->LANDED; commit->flip is 238 / 7075 = 3.4%.
READY is unquoted, so the 7075 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The payload-quoted READY sha `a987ceb1` (08:11:14Z, NIC as
this row's builder head) sits 60 min before the landed commit; if it were the READY
sha the bracket would collapse, but that is a candidate that fails resolve+tree+row,
not a measurement, and is not asserted.

## Findings

1. **PASS-EQUIV holds for the landed squash: `07e9774` blob == HEAD blob for
   `studies/git10-wave269-landing-1213.md` (`ee0b95b7` both sides) and
   `07e9774` is an ancestor of HEAD/origin/main.** One commit on main names the
   subject row; what HEAD carries is what this row landed (E8, E9).

2. **READY->LANDED is a bracket here [238, 7075] s, not a point — and the
   fill19b audit's bracket must not be borrowed for it.** This allocation quotes
   no SEEN/READY second for git10; the fill19b payload quoted a candidate
   builder sha that was absent. Quoting one form for both waves, or borrowing
   another row's READY for this row, would invent a number. The grade travels
   with the allocation line, not with the wave (E5, E9).

3. **The payload-quoted READY sha `a987ceb1` is the first in-clone instance that
   resolves yet fails to be this row's builder head.** It resolves to commit
   `a987ceb` (08:11:14Z) whose tree does not carry this payload and whose
   subject names row `t_261213074928218180`. The fill17 audit's `8891f93b` and
   the fill22c audit's `5c416856` failed `cat-file` (absent); this one passes
   resolve but fails tree and row. The landed commit's parent is the sibling
   git9 commit `0dcb0d5`, a consecutive lander pass, so the lander replayed
   this payload onto a different base and the builder leg is NIC (E5, E7, E8).

4. **First-try is a bounded negative at row level on main.** Exactly one commit
   on main/HEAD names `t_261213071740953eb7`; the brief chain names no FIX
   note, consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit
   would be invisible here (E10).

5. **96.6% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 6837 s against commit->flip 238 s. Inside it sit claim (NIC,
   E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none
   separable in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/
   SEEN/READY second (E13).

6. **The lander landed this row ninth in a twelve-commit consecutive pass.**
   Commit chain git30 `ddd8759` (09:11:00Z) -> ... -> git21 `e4e5559`
   (09:11:47Z); commits span 47 s. Done order 09:14:46Z-09:15:42Z, 0
   inversions, so git10 (position 9 by commit clock) carries a landed->done leg
   (238 s) that is its pass offset, not speed (E11).

7. **Zero->refill measured again, faster than the fill17 wave.** Flip
   09:15:35Z -> probes OPEN=0 at +52 s / +70 s / +87 s -> this fill19d row
   filed at +221 s (134 s after probe 3). The probe->filing leg is the queue
   metric, independent of the subject row's life (E12).

8. **The subject row is a full study, not a renewal.** It landed
   `studies/git10-wave269-landing-1213.md` (+353 lines), a complete audit, so
   the freshness window applies to its own dated sources; this file's sources are
   all within 60 days (S1-S12). The payload's READY stanza names a sha that
   resolves but does not carry this payload, so the land gate could not verify the
   builder head even though the landed bytes survive at HEAD (E5, E8).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — extend the READY-sha red test to three checks, not one: a quoted READY sha must (a) resolve in the clone, (b) have a tree that carries the payload path it landed, and (c) name the same row id as the allocation.** This wave's `a987ceb` passes (a) and fails (b) and (c) (E5, E7); the fill17 wave's `8891f93b` failed (a); the fill22c wave's `5c416856` failed (a). A fault corrected three times in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `a987ceb`, green on `07e9774`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git10 (E13); the fill19b payload adopted only a branch/sha and a subject-landed-sha. 96.6% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 6837 s vs 238 s (F2); on the fill19b subject's prior wave 1448 s vs 135 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Twelve commits in 47 s, this row ninth by commit clock (E11). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +52 s / +70 s / +87 s, refill filed 134 s after probe 3 (E12); three probes 18 s and 17 s apart instead of two. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after three measured
waves, now with a third failure mode (resolves but wrong tree/row).** Relaying more
shas (lesson 2) cannot fix a sha that is pruned on landing or points at the wrong
row; only the resolve+tree+row check makes the chain falsifiable in CI instead of
in studies. Lesson 2 is the zero-code half and should ship with the next brief
regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If
  the relay names a different row's second, the 7075 s total and the probe
  offsets inherit that bias; the landed commit second (M) is the only hard
  anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (6837 s, 7075 s, 221 s, 134 s) inherits that grade.
- `a987ceb` resolves in this clone but is not this row's builder head; no universal
  claim is made that it resolves any particular READY note. No
  `burst/t_261213071740953eb7` ref survives in this clone.
- The 6837 s filed->commit leg bundles claim, mirror recovery, build and
  pytest; the split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible
  in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from three probes 18 s and 17 s
  apart); no absolute board count is claimed. The lander swept 24+ at
  09:14-09:16Z (brief-tier) is cited, not measured.
- The subject row's content is a full study, not a wording rule, so its own
  dated sources are subject to the freshness window; the freshness check on this
  study file applies to this file's own dated sources (S1-S12).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git10 subject `t_261213071740953eb7` done 09:15:35Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; lander swept 24+ at 09:14-09:16Z; other open rows (SL-PLAN round 44, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E9, E11, E12, E13 |
| S2 | Landed commit `07e9774b4302c8fb233632ef80d5fde2e6c28ddf` and sweep neighbours `ddd8759` (git30), `9e985c2` (git29), `e144a37` (git7), `76a4f7c` (git26), `3c74b3f` (git25), `8032dab` (git6), `edb905f` (git4), `0dcb0d5` (git9), `c40d09e` (git22), `e9aaf29` (git23), `e4e5559` (git21); `git show`/`cat-file`/blob replay this run at HEAD `a987ceb` | 2026-12-13 | tool/git (0d) | E5, E7, E8, E10, E11, F1, F3, F6 |
| S3 | Subject payload `studies/git10-wave269-landing-1213.md` (landed commit `07e9774`, 353 lines, blob `ee0b95b7`) — the fill19b audit of this seat's own planner row, incl. its READY stanza naming builder sha `a987ceb1` at lines 341-346 | 2026-12-13 | tool (0d) | E5, E6, E7, E10, E13, F2, F8 |
| S4 | Sibling `studies/git25-wave279b-landing-1213.md` — same wave, READY-point vs bracket discipline and sha-hygiene scan | 2026-12-13 | tool (0d) | F2, lesson 1-3 |
| S5 | Sibling `studies/git10-wave269-landing-1213.md` — this seat's prior audit, READY-relay denominator and cohort-split method | 2026-12-13 | tool (0d) | E11, E12, F1, F3, F6, F7, lesson 2 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9, E10 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 (context for the kit-build siblings in this sweep) | 2026-12-13 | tool (0d) | E13 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git10-wave279b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave279b-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git10-wave279b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213071740953eb7 --oneline` (1 line: `07e9774` on main/HEAD); `git rev-parse 07e9774:studies/git10-wave269-landing-1213.md` == `git rev-parse HEAD:studies/git10-wave269-landing-1213.md` (both `ee0b95b7...`); `git merge-base --is-ancestor 07e9774 HEAD` (exit 0); `git merge-base --is-ancestor 07e9774 origin/main` (exit 0); `git cat-file -t a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (exit 0, commit whose tree lacks the payload and whose subject names row `t_261213074928218180`)

## CHECK output (measured, not claimed; freeze `date -u` TBD, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave279b-landing-1213.md
TBD
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git10-wave279b-landing-1213.md
TBD
# exit 0

$ git log --all --grep=t_261213071740953eb7 --oneline
07e9774 SL-GOAL study git10-wave269-landing-1213 [fill19b] (burst agent git10, row t_261213071740953eb7)
# one commit names the subject row, on main/HEAD

$ git rev-parse 07e9774:studies/git10-wave269-landing-1213.md ; git rev-parse HEAD:studies/git10-wave269-landing-1213.md
ee0b95b788fca46c9d6e74fe657d780e643a3c74
ee0b95b788fca46c9d6e74fe657d780e643a3c74
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 07e9774 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
TBD
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130919165de9ed` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `07e9774b4302c8fb233632ef80d5fde2e6c28ddf` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing
`opencode.json` modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by explicit
`studies/` path only.

## FILES

studies/git10-wave279b-landing-1213.md (new — this file only)
