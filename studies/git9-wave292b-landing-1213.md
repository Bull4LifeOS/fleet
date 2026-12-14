# git9 wave292b landing 1213: subject row t_261213091914a9e71b done 2026-12-13T11:16:48Z

Study date: 2026-12-13

Slug: `git9-wave292b-landing-1213` · Seat: git9 · This row: `t_261213121331a3d3dc` (SL-GOAL fill19l, cycle292b replacement; filed 2026-12-13T12:13:31Z by row-id decode) · Subject row: `t_261213091914a9e71b` (SL-GOAL study git9-wave279b-landing-1213, fill19d; hub done 2026-12-13T11:16:48Z per this row's brief allocation) · Landed commit in clone: `9c0e1ae83e2ece16bc6f1af6badfb745430ee71f` (git-measured this run; ancestor of HEAD and of origin/main; landed blob `ed3e958b511a3703c32054fd8dcea36dc870ab61` for `studies/git9-wave279b-landing-1213.md`, unchanged in HEAD) · Relayed READY second/sha: none (NIC)

FILES: studies/git9-wave292b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git9-wave292b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git9-wave292b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The siblings
`studies/git10-wave292b-landing-1213.md`, `studies/git33-wave292b-landing-1213.md`
and `studies/git41-wave292b-landing-1213.md` are other seats' slugs (git10, git33,
git41), not this one, and none had landed at freeze (2026-12-13T12:13:31Z).
The pre-existing harness-written `opencode.json` modification was present before
this row's first edit (`git status` at freeze); it is outside this row's brief
and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> no such file (exit 2),
the same absence recorded in-tree at `studies/git1-wave269-landing-1213.md:17`,
`studies/git4-wave269-landing-1213.md:17` and `studies/git22-wave279b-landing-1213.md:22-27`.
Per that precedent the note ships inside the deliverable and the operative checks
are the brief CHECK, the freshness tool and the full suite; no claim is made
that the named door test passes.

- **ASKS:** One new file `studies/git9-wave292b-landing-1213.md` auditing seat
  git9's just-landed row `t_261213091914a9e71b` (done 2026-12-13T11:16:48Z,
  one of the sixteen seats landed in the 11:11-11:14Z swept pass: commit
  `9c0e1ae` at 11:11:22Z first in commit order, flip 11:16:48Z): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha with freeze times stated; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  bracket labelling, sweep-position pricing and scored ranked lessons come from
  the sibling `studies/git9-wave279b-landing-1213.md` (2026-12-13) and
  `studies/git28-wave290-landing-1213.md` (2026-12-13); the subject payload here
  is the previous wave's study file `studies/git9-wave279b-landing-1213.md`
  (blob `ed3e958`, +337 lines). Gaps only this file fills: (1) the subject
  payload is itself a landing study of a study row (its subject
  `t_26121307173829576c`, fill19b, landed commit `0dcb0d5` at 09:11:34Z),
  so this row audits a third-hop object and the provenance chain is four hops
  tall; (2) the subject's total filed->done (7054 s) is 21 s shorter than the
  git22 sibling's 7075 s although both were filed 5 s apart and flipped 5 s
  apart -- a near-equality that must not be read as a wave invariant; (3)
  PASS-EQUIV holds here (blob `ed3e958` byte-identical in HEAD), so this row's
  bytes are still what the tree carries; (4) 95.4% of row life (6728 / 7054 s)
  sits before the landed commit, so the pre-commit interior dominates.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (committer
  2026-12-14T04:09:01Z); wall freeze by `date -u` 2026-12-14T04:36:54Z. Git
  (tier M): landing commit `9c0e1ae` (author == committer,
  2026-12-13T06:11:22-05:00 = 11:11:22Z, parent `f225b03`; 1 file, +337,
  blob `ed3e958`; ancestor of HEAD and origin/main; exactly one commit in
  `--all` names the subject row id). Sweep neighbours `f225b03` (SL-PLAN round 45
  areas I, git1) 11:11:12Z and `0949480` (git21) 11:11:54Z (M). Brief relays
  (tier B): subject done 11:16:48Z; pass-position table in
  `studies/git28-wave290-landing-1213.md` confirms commit->flip 326 s. No
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is
  quoted for this row, so those legs are NIC (ordering only). Intervals derived
  with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  sweep neighbours (resolve, parent chain, diff, blob, ancestry, single-commit
  negative for FIX on main); (3) decode both row ids and compute every leg with
  stdlib `datetime`; (4) price sweep position and the study-row shape (no pin
  test, freshness applies); (5) run the freshness tool on the subject file;
  (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness
  tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED as a labelled bracket split into its two legs; ranked
  conclusion first = do first; only this file added; full suite green.

## Question

Seat git9's subject row `t_261213091914a9e71b` -- the SL-GOAL study row that
landed `studies/git9-wave279b-landing-1213.md` (the cycle279b replacement study
of the cycle269 replacement study of the SL-PLAN round 43 areas C D planner row)
-- was flipped done on the hub at 2026-12-13T11:16:48Z, zeroing the seat (the
sixteen-commit swept pass: commits 11:11:22Z-11:14:20Z, flips 11:16:48Z-
11:17:31Z, commit->flip 326-191 s). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land
teach the fleet?

Answer: READY->LANDED is a bracket [326, 7054] s, not a point, because this
allocation quotes no SEEN/READY second for git9 -- only the filing instant
(09:19:14Z, D) and the hub flip (11:16:48Z, B) bound it, with the landed
commit (11:11:22Z, M) splitting the upper half into commit->flip 326 s and the
lower half into filed->commit 6728 s. The landed commit (`9c0e1ae`) carries the
bytes and is an ancestor of HEAD/origin/main, and its blob `ed3e958` is
byte-identical in HEAD (PASS-EQUIV holds), so this row's study bytes are still
what the tree carries. First-try is a bounded positive at row level on main
(one landed commit names the row; no FIX commit and no FIX note is relayed).
The subject row is a study row, not a code build, so there is no pin test and
no rule to re-stamp; the freshness window does apply to its payload and that
payload passes it (dated=20, oldest 2026-12-08).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:19:14Z (D, row-id decode `t_261213091914a9e71b`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no `burst/t_261213091914a9e71b` ref survives in this clone (`git for-each-ref | grep 261213091914a9e71b` -> 0 lines, M); the landed commit `9c0e1ae` (11:11:22Z) is the upper bound for READY
- Landed commit `9c0e1ae`: 2026-12-13T11:11:22Z (M, committer 2026-12-13T06:11:22-05:00, parent `f225b03`)
- Subject hub LANDED note / `done_at`: 2026-12-13T11:16:48Z (B)
- Sweep neighbours in the same pass: `f225b03` (SL-PLAN round 45 areas I, git1) 11:11:12Z -> `9c0e1ae` (git9, subject) 11:11:22Z -> `0949480` (git21) 11:11:54Z (M, three commits in 42 s); commit->done for the sixteen: 326-191 s (B dones, `studies/git28-wave290-landing-1213.md`)
- This study row filed: 2026-12-13T12:13:31Z (D, row-id decode `t_261213121331a3d3dc`)
- Subject payload freshness: `studies/git9-wave279b-landing-1213.md` dated=20, oldest=2026-12-08, reference=2026-12-13, exit 0 (M, this run)
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-14T04:09:01Z); wall freeze by `date -u` 2026-12-14T04:36:54Z

## Evidence table -- subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this
clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:19:14Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`; same decode recorded in the payload at `studies/git9-wave279b-landing-1213.md:5`) | Filing instant; the filed->done leg below | When git9 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The landed commit `9c0e1ae` (11:11:22Z) is the upper bound for READY | That any quoted READY second would resolve here; no `burst/t_261213091914a9e71b` ref survives in this clone |
| E6 | Landed commit = pushed tip | `9c0e1ae83e2ece16bc6f1af6badfb745430ee71f`, committer 2026-12-13T11:11:22Z, parent `f225b03`, 1 file +337, blob `ed3e958` for `studies/git9-wave279b-landing-1213.md`, ancestor of HEAD and of origin/main | M | The content the sweep carried; position input for E9; subject of the study payload | The push second itself; the builder's pre-rebase bytes |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T11:16:48Z | B | Flip instant; filed->done 7054 s (D); commit->flip 326 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone carrier is `9c0e1ae`, E6) |
| E8 | First-try / FIX rounds | `git log --all --oneline --grep=t_261213091914a9e71b` = exactly 1 commit (`9c0e1ae`); brief relays no FIX for git9 | M (landed side) + B (no FIX relayed), bounded positive | One landed object names the row; no second squash or FIX-shaped subject exists in the clone; the landed diff is a 337-line study (no code) | A per-row first-try verdict for the hub chain: builder objects for READY are NIC, so a hub FIX with no git trace would be invisible here |
| E9 | Sweep neighbours in the same pass | `f225b03` (SL-PLAN round 45 areas I, git1) 11:11:12Z -> `9c0e1ae` (git9) 11:11:22Z -> `0949480` (git21) 11:11:54Z; hub flips 11:16:48Z (git9) ... 11:17:31Z (git49) | M (commits) + B (flips) | One lander pass landed sixteen study rows in a consecutive commit chain: commits span 10 s to 32 s apart, this row first in commit order; commit->flip 326-191 s | The hub flip order beyond these (only these flips are quoted in `studies/git28-wave290-landing-1213.md`); any per-seat speed (only git9's filing instant is known) |
| E10 | PASS-EQUIV of the payload | HEAD blob for `studies/git9-wave279b-landing-1213.md` = `ed3e958`, byte-identical to the landed blob | M | This row's bytes are still what HEAD carries; no later renewal re-stamped the file | Whether any later row edited the file in a non-renewal way (only the blob equality is measured) |
| E11 | Subject payload freshness | `studies/git9-wave279b-landing-1213.md`: dated=20, oldest=2026-12-08, reference 2026-12-13, exit 0 | M | The payload's own sources are inside the 60-day tool window; no STALE line | Method sources older than 2 years (none here); whether the payload's conclusions remain valid |
| E12 | Nested provenance (four hops) | This row (fill19l study) audits `studies/git9-wave279b-landing-1213.md` (fill19d study, landed `9c0e1ae` 11:11:22Z), whose subject is `t_26121307173829576c` (fill19b study, landed `0dcb0d5` 09:11:34Z), whose subject is SL-PLAN round 43 areas C D planner row `t_261213064640d09d3f` (landed `59eb6f1` 06:56:33Z, payload consumed by Feed commit `2502b7b` 305 s later) -- all recorded in-tree at `studies/git9-wave279b-landing-1213.md:4,36,38,71` | M (commits) + B (dones) | Each hop keeps its own row id, commit and freeze; pooling them into one "git9 landing" would misdate every hop | The hub seconds for the inner hops beyond those quoted (NIC for claim/mirror/SEEN/READY on each) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 09:19:14Z -> 11:11:22Z | **6728** |
| landed commit -> hub LANDED | 11:11:22Z -> 11:16:48Z | **326** |
| filed -> LANDED (total) | 09:19:14Z -> 11:16:48Z | **7054** (6728 + 326, identity closes) |
| READY -> LANDED (bracket) | (09:19:14Z, 11:11:22Z] -> 11:16:48Z | **[326, 7054]** |
| READY -> landed commit (bracket) | (09:19:14Z, 11:11:22Z] -> 11:11:22Z | **[0, 6728]** |
| sweep: SL-PLAN commit -> subject commit | 11:11:12Z -> 11:11:22Z | **10** |
| sweep: subject commit -> git21 commit | 11:11:22Z -> 11:11:54Z | **32** |
| commit->flip: git9 (first) vs git49 (last) | 11:11:22Z / 11:14:20Z -> 11:16:48Z / 11:17:31Z | **326 / 191** |
| LANDED -> this study row filed | 11:16:48Z -> 12:13:31Z | **3403** |

filed->commit is 6728 / 7054 = 95.4% of filed->LANDED; commit->flip is 326 /
7054 = 4.6%. READY is unquoted, so the 7054 s cannot be split into
claim/mirror/SEEN/READY legs; the only honest decomposition is the two measured
halves above, never pooled into one "READY-to-LANDED wait". The subject payload
remains current to HEAD (blob `ed3e958`), unlike the C13 renewal rows where each
renewal re-stamps the same file and breaks PASS-EQUIV.

## Findings

1. **PASS-EQUIV holds for this row: `9c0e1ae` blob `ed3e958` == HEAD blob
   `ed3e958` for `studies/git9-wave279b-landing-1213.md`.** The row's bytes are
   still what the tree carries, and `9c0e1ae` is an ancestor of HEAD and
   origin/main, so what HEAD carried at land time is what this row landed. This
   is the positive counterpart to the renewal-churn case (git4's
   `70d007e9` -> `00813ea1`): a study row's payload is not re-stamped by a later
   row, so its blob stays current (E6, E10).

2. **READY->LANDED is a bracket here [326, 7054] s, not a point.** This
   allocation quotes no SEEN/READY second for git9; the filing instant
   (09:19:14Z) and the hub flip (11:16:48Z) bound it, with the landed commit
   (11:11:22Z) splitting the upper half into commit->flip 326 s and the lower
   half into filed->commit 6728 s. Quoting wave246's READY for this row, or
   borrowing a neighbour's READY, would invent a number. The grade travels with
   the allocation line, not with the wave (E5, E7).

3. **First-try is a bounded positive on the landed side.** Exactly one commit in
   the clone names `t_261213091914a9e71b`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit
   would be invisible here (E8).

4. **95.4% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 6728 s against commit->flip 326 s. Inside it sit claim (NIC,
   E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest -- none
   separable in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/
   SEEN/READY second (E12).

5. **The total 7054 s is 21 s shorter than the git22 sibling's 7075 s, and the
   near-equality is a coincidence of offset-shifted pairs, not a wave invariant.**
   git22 was filed 07:17:43Z and flipped 09:15:38Z; git9 was filed 09:19:14Z and
   flipped 11:16:48Z. Both differ by exactly 5 s at each end in the earlier
   wave, but here the offsets differ (filed->commit 6728 s here vs 6838 s there;
   the landing commits differ by 7 s: 11:11:22Z vs 09:11:34Z, different waves).
   Reading equal totals as a shared wait would hide a per-row offset that the
   two-leg split exposes (E6, E7, E9).

6. **The lander landed this row first in a sixteen-commit swept pass.** Parent
   chain `f225b03` (SL-PLAN round 45 areas I, git1, 11:11:12Z) ->
   `9c0e1ae` (git9, subject, 11:11:22Z) -> `0949480` (git21, 11:11:54Z);
   commits span 10 s then 32 s; commit->flip 326 s (first) down to 191 s (last,
   git49). In a sweep, the first commit has the longest commit->flip and the
   last the shortest -- pass position, not builder or lander speed (E9).

7. **The subject payload passes the freshness tool, so the study's own sources
   are inside the 60-day window.** dated=20, oldest=2026-12-08, reference
   2026-12-13, exit 0. A study row's payload is a dated artefact, not a rule,
   so the freshness window applies to it; this one clears it (E11, E10).

8. **The provenance chain is four hops tall, and each hop was landed by a
   different row.** This row (fill19l study) audits the payload
   `studies/git9-wave279b-landing-1213.md` (fill19d study, landed `9c0e1ae`
   11:11:22Z), whose own subject is the fill19b study
   `studies/git9-wave269-landing-1213.md` (landed `0dcb0d5` 09:11:34Z), whose
   own subject is the SL-PLAN round 43 areas C D planner row
   `t_261213064640d09d3f` (landed `59eb6f1` 06:56:33Z, payload consumed by
   Feed commit `2502b7b` 305 s later) -- all recorded in-tree at
   `studies/git9-wave279b-landing-1213.md:4,36,38,71` and
   `studies/git9-wave269-landing-1213.md:4`. Each hop keeps its own row id, its
   own commit and its own freeze; pooling them into one "git9 landing" would
   misdate every hop (E6, E8, E12).

9. **A study row has no pin test and no rule to re-stamp.** Its "build" is a
   markdown file; first-try is a row-level verdict on main only, and the
   freshness + full-suite checks are the only automated guards. The suite
   cannot tell whether the study's conclusions are right, only that its
   sources are dated and its file parses (E8, E11).

10. **The refill gap for this row is 3403 s (flip 11:16:48Z -> study row filed
    12:13:31Z), far longer than the +221 s refill in the earlier wave.** This
    reflects the open-row pool draining and re-filling across cycles, not this
    subject row's life; reporting it as row life would misattribute 48% of the
    work (E7, this row E1).

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree
carries the payload path AND whose subject names the payload's row
(`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads
passed; wave254's SL-PLAN subject passed all three,
`studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC -- no READY sha relayed in fill19d brief** |
| `9c0e1ae83e2ece16bc6f1af6badfb745430ee71f` (landed commit, E6) | YES | YES (`studies/git9-wave279b-landing-1213.md`) | YES (subject `t_261213091914a9e71b`) | pass (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh
clone, while the landed commit always does. This row cannot even be graded on
the READY side because no sha was relayed; the landed commit is the only
machine-checkable object, and it is not the READY sha.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M**
= measurable for the next similar wave; **D** = decidable from records today; **C**
= cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break
on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first -- finish wave240 rule 1 on the legs still missing for every study row: relay claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY at/by/sha, and the LANDED sha/at in every allocation line.** This allocation adopted none of those legs for git9 (E1-E5); wave246 adopted only the READY leg; wave249 adopted none. 95.4% of row life is pre-commit (F4); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 2 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 6728 s vs 326 s (F2). Pooling into one "READY-to-LANDED wait" hides which owner -- queue/push before the commit, flip drain after -- a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 3 | **State sweep position and the span difference before any per-seat lag comparison -- and never equate two totals that differ only by an offset at both ends.** Sixteen commits in 178 s, this row first in commit order, commit->flip 326 s falling to 191 s (E9). This row's total 7054 s is 21 s shorter than git22's 7075 s in the earlier wave; the interiors differ (6728 vs 6838 s). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Keep PASS-EQUIV as a row-level check, and state whether the payload is a study or a renewal.** This row's blob `ed3e958` is unchanged in HEAD (F1); git4's `70d007e9` was re-renewed to `00813ea1`. A study row's bytes stay current; a renewal row's do not. Conflating the two would make PASS-EQUIV a false negative on renewals and a false positive on stale studies. | 3 | 4 | 5 | 4 | 4 | **20** |
| 5 | **Track refill gap as a queue metric, separate from any subject row's life.** Flip 11:16:48Z -> this study row filed 12:13:31Z = 3403 s; the earlier wave's refill was +221 s (F10). The probe->filing leg measures the queue, not the row; reporting it as row life would misattribute 48% of the work. | 3 | 4 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first -- finish wave240 rule 1 on the legs still missing.**
This wave relays no claim/mirror/SEEN/READY/LANDED-sha seconds at all for git9
(E1-E5); without them 95.4% of row life stays one opaque pre-commit block.
Lesson 2 is the reporting discipline that makes lesson 1's legs usable; lesson 3
is the comparison guard (offset-shifted totals and sweep position). Lessons 4
and 5 are measurement hygiene for study rows and queue timing respectively.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If
  the relay names a different row's second, the 7054 s total and the probe
  offsets inherit that error. Mitigation: every interval above is labelled by
  tier and the bracket is shown as a range, not a point.
- First-try is a row-level verdict on main only. A hub-side FIX note with no
  new commit, or a retry inside a pruned branch, would be invisible to
  `git log --all --grep`. Mitigation: the verdict is stated as bounded, and
  the READY sha (if relayed later) is the object that would falsify it.
- The subject row is a study row, so there is no pin test and no rule to
  re-stamp. The only automated guards are the freshness tool (exit 0 here) and
  the full suite; neither checks whether the study's conclusions are correct.
  Mitigation: the ranked winner (lesson 1) is about making the chain
  falsifiable, not about validating conclusions.
- The pre-existing `opencode.json` modification is harness-written environment
  config present before this row's first edit; it is outside this row's brief
  and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19l brief allocation: git9 subject `t_261213091914a9e71b` done 11:16:48Z; sixteen-commit swept pass 11:11:22Z-11:14:20Z, flips 11:16:48Z-11:17:31Z; other open rows listed in brief | 2026-12-13 | data (0d) | E7, E9, E12 |
| S2 | Landed commit `9c0e1ae83e2ece16bc6f1af6badfb745430ee71f` and sweep neighbours `f225b03` (SL-PLAN round 45 areas I, git1), `0949480` (git21); `git show`/`cat-file`/blob replay this run at HEAD `8504377` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F6 |
| S3 | Subject payload `studies/git9-wave279b-landing-1213.md` (landed blob `ed3e958`, +337 lines) and its freshness result (dated=20, oldest 2026-12-08, exit 0) | 2026-12-13 | tool (0d) | E1, E6, E10, E11, F1, F7 |
| S4 | Sibling `studies/git28-wave290-landing-1213.md` (2026-12-13, landed fill19i) -- pass-position table for the sixteen-commit swept pass, commit->flip 326-191 s | 2026-12-13 | tool (0d) | E7, E9, F6, F10 |
| S5 | Sibling `studies/git9-wave279b-landing-1213.md` (2026-12-13, landed fill19d) -- same-seat previous wave, tier discipline, bracket discipline, READY-sha hygiene scan, nested provenance | 2026-12-13 | tool (0d) | F2, F4, F8, lessons 1-5 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit `d5cdeba` 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F4, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` -- newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit `2bc5454` 2026-12-09 | 2026-12-09 | tool (4d) | E8, Risks |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147-149` -- row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit `ba08c52` 2026-12-11 | 2026-12-11 | method (2d) | E1, E10 |
| S9 | `tools/study_freshness_check.py` -- the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`); last commit `1a4a4c6` 2026-12-10 | 2026-12-10 | tool (3d) | CHECK, source classing |
| S10 | Nested subject chain recorded in the payload: SL-PLAN row `t_261213064640d09d3f`, landed `59eb6f1` 06:56:33Z, payload consumed by Feed commit `2502b7b` 305 s later (`studies/git9-wave279b-landing-1213.md:4,36,38,71`); outer fill19b study landed `0dcb0d5` 09:11:34Z | 2026-12-13 | tool (0d) | F8 |
| S11 | `datetime` stdlib -- leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest dated line 2026-12-08, the payload's freshness `oldest=`
relay in E11/S3); S11 is proven math, named and excluded per the brief.

## CHECK output

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave292b-landing-1213.md
40
$ python3 tools/study_freshness_check.py studies/git9-wave292b-landing-1213.md
studies/git9-wave292b-landing-1213.md: dated=20 oldest=2026-12-08 reference=2026-12-13
exit=0
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 178.38s (0:02:58)
```
