# git22 wave279b landing 1213: subject row t_261213071743bdfc9f done 2026-12-13T09:15:38Z — SL-GOAL study fill19b (cycle269 replacement) landed commit c40d09e at 09:11:41Z, commit->done 237 s, filed->done 7075 s, first-try on landed side (one commit names the row), PASS-EQUIV holds (blob 3aad509 unchanged to HEAD)

Study date: 2026-12-13

Slug: `git22-wave279b-landing-1213` · Seat: git22 · This row: `t_26121309191901ac7c` (SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:19Z by row-id decode) · Subject row: `t_261213071743bdfc9f` (SL-GOAL study git22-wave269-landing-1213, fill19b; hub done 2026-12-13T09:15:38Z per this row's brief allocation) · Landed commit in clone: `c40d09ed93e7c74def51e67d61354f41b6919c26` (git-measured this run; ancestor of HEAD and of origin/main; landed blob `3aad509e195405d5bafe5e5440ed7853580882c9` for `studies/git22-wave269-landing-1213.md`, unchanged in HEAD) · Relayed READY second/sha: none (NIC)

FILES: studies/git22-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git22-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git22-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git21-wave279b-landing-1213.md` (when it lands) is a different
seat's slug. The pre-existing harness-written `opencode.json` modification was
present before this row's first edit; it is outside this row's brief and is not
staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> no such file (exit 2),
the same absence recorded in-tree at `studies/git1-wave269-landing-1213.md:17`
and `studies/git4-wave269-landing-1213.md:17`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git22-wave279b-landing-1213.md` auditing seat
  git22's just-landed row `t_261213071743bdfc9f` (done 2026-12-13T09:15:38Z,
  one of the twenty-four seats zeroed by the 09:14-09:16Z landing wave: leader
  probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Done-when: stand-down measured; evidence table with row
  ids + timestamps + LANDED sha with freeze times stated; only this file
  committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full
  suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  bracket labelling, sweep-position pricing and scored ranked lessons come from
  the sibling `studies/git4-wave269-landing-1213.md` (2026-12-13) and
  `studies/git22-wave269-landing-1213.md` (2026-12-13); the subject payload
  here is the previous wave's study file `studies/git22-wave269-landing-1213.md`
  (blob `3aad509`, +352 lines). Gaps only this file fills: (1) this subject is
  itself a SL-GOAL study row, not a kit build or a renewal, so there is no pin
  test and no rule to re-stamp — the payload is a markdown study and its
  first-try verdict is row-level only; (2) unlike the renewal rows, PASS-EQUIV
  holds here (blob `3aad509` is byte-identical in HEAD), so this row's bytes are
  still what the tree carries; (3) 96.6% of row life (6838 / 7075 s) sits
  before the landed commit, so the pre-commit interior dominates; (4) the subject
  file itself passes the freshness tool (dated=27, oldest 2026-12-08, reference
  2026-12-13), so the payload's own sources are inside the 60-day window.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `54a964446865cf0a7ba4823a8cdfa460013de2ac` (origin/main, committer
  2026-12-13T09:31:32Z); wall freeze by `date -u` 2026-12-13T09:39:52Z. Git
  (tier M): landing commit `c40d09e` (author == committer,
  2026-12-13T09:11:41Z, parent `07e9774`; 1 file, +352, blob `3aad509`;
  ancestor of HEAD and origin/main; exactly one commit in `--all` names the
  subject row id); sweep neighbours `07e9774` (git10) 09:11:37Z and `e9aaf29`
  (git23) 09:11:43Z (M). Brief relays (tier B): subject done 09:15:38Z;
  leader zero-open probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each,
  open total 26-27; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z
  BASE). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY
  second/sha is quoted for this row, so those legs are NIC (ordering only).
  Intervals derived with stdlib `datetime`.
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

Seat git22's subject row `t_261213071743bdfc9f` — the SL-GOAL study row that
landed `studies/git22-wave269-landing-1213.md` (the cycle269 replacement study
of the SL-PLAN round 43 areas G H planner row) — was flipped done on the hub at
2026-12-13T09:15:38Z, zeroing the seat (leader probes 09:16:27Z, 09:16:45Z and
09:17:02Z, OPEN=0 each, open total 26-27). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land
teach the fleet?

Answer: READY->LANDED is a bracket [237, 7075] s, not a point, because this
allocation quotes no SEEN/READY second for git22 — only the filing instant
(07:17:43Z, D) and the hub flip (09:15:38Z, B) bound it, with the landed
commit (09:11:41Z, M) splitting the upper half into commit->flip 237 s and the
lower half into filed->commit 6838 s. The landed commit (`c40d09e`) carries the
bytes and is an ancestor of HEAD/origin/main, and its blob `3aad509` is
byte-identical in HEAD (PASS-EQUIV holds), so this row's study bytes are still
what the tree carries. First-try is a bounded positive at row level on main (one
landed commit names the row; no FIX commit and no FIX note is relayed). The
subject row is a study row, not a code build, so there is no pin test and no
rule to re-stamp; the freshness window does apply to its payload and that
payload passes it (dated=27, oldest 2026-12-08).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:17:43Z (D, row-id decode `t_261213071743bdfc9f`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form
  `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_261213071743bdfc9f` ref survives in this clone; the landed commit
  `c40d09e` (09:11:41Z) is the upper bound for READY
- Landed commit `c40d09e`: 2026-12-13T09:11:41Z (M, committer
  2026-12-13T04:11:41-05:00, parent `07e9774`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:15:38Z (B)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z,
  OPEN=0 each, open total 26-27 (B)
- This study row filed: 2026-12-13T09:19:19Z (D, row-id decode
  `t_26121309191901ac7c`)
- Sweep neighbours in the same pass: `07e9774` (git10) 09:11:37Z ->
  `c40d09e` (git22, subject) 09:11:41Z -> `e9aaf29` (git23) 09:11:43Z (M,
  three commits in 6 s); commit->done for the three: 238 / 237 / 237 s
  (git10 done 09:15:35Z, git22 done 09:15:38Z, git23 done 09:15:40Z)
- This worktree HEAD: `54a964446865cf0a7ba4823a8cdfa460013de2ac`
  (origin/main, committer 2026-12-13T09:31:32Z); wall freeze by `date -u`
  2026-12-13T09:39:52Z
- Scoped landed: >=1364 (cycle269, 21 landed since 06:57:13Z BASE) (B)
- Subject payload freshness: `studies/git22-wave269-landing-1213.md` dated=27,
  oldest=2026-12-08, reference=2026-12-13, exit 0 (M, this run)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this
clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:43Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git22 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The landed commit `c40d09e` (09:11:41Z) is the upper bound for READY | That any quoted READY second would resolve here; no `burst/t_261213071743bdfc9f` ref survives in this clone |
| E6 | Landed commit = pushed tip | `c40d09ed93e7c74def51e67d61354f41b6919c26`, committer 2026-12-13T09:11:41Z, parent `07e9774`, 1 file +352, blob `3aad509` for `studies/git22-wave269-landing-1213.md`, ancestor of HEAD and of origin/main | M | The content the sweep carried; position input for E9; subject of the study payload | The push second itself; the builder's pre-rebase bytes |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T09:15:38Z | B | Flip instant; filed->done 7075 s (D); commit->flip 237 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone carrier is `c40d09e`, E6) |
| E8 | First-try / FIX rounds | `git log --all --oneline --grep=t_261213071743bdfc9f` = exactly 1 commit (`c40d09e`); brief relays no FIX for git22 | M (landed side) + B (no FIX relayed), bounded positive | One landed object names the row; no second squash or FIX-shaped subject exists in the clone; the landed diff is a 352-line study (no code) | A per-row first-try verdict for the hub chain: builder objects for READY are NIC, so a hub FIX with no git trace would be invisible here |
| E9 | Sweep neighbours in the same pass | `07e9774` (git10) 09:11:37Z -> `c40d09e` (git22) 09:11:41Z -> `e9aaf29` (git23) 09:11:43Z; hub dones 09:15:35Z (git10) / 09:15:38Z (git22) / 09:15:40Z (git23) | M (commits) + B (dones) | One lander pass landed three study rows in a consecutive commit chain: commits span 6 s, this row second in commit order; commit->done 238 / 237 / 237 s | The hub flip order beyond these three (only these dones are quoted in this allocation); any per-seat speed (only git22's filing instant is known) |
| E10 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27; this row filed 09:19:19Z | B + D | Seat zeroed; probes at +49 s / +67 s / +84 s after this row's flip (cohort context, not this row's life); refill filed +221 s after the flip, +137 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E11 | PASS-EQUIV of the payload | HEAD blob for `studies/git22-wave269-landing-1213.md` = `3aad509`, byte-identical to the landed blob | M | This row's bytes are still what HEAD carries; no later renewal re-stamped the file | Whether any later row edited the file in a non-renewal way (only the blob equality is measured) |
| E12 | Subject payload freshness | `studies/git22-wave269-landing-1213.md`: dated=27, oldest 2026-12-08, reference 2026-12-13, exit 0 | M | The payload's own sources are inside the 60-day tool window; no STALE line | Method sources older than 2 years (none here); whether the payload's conclusions remain valid |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 07:17:43Z -> 09:11:41Z | **6838** |
| landed commit -> hub LANDED | 09:11:41Z -> 09:15:38Z | **237** |
| filed -> LANDED (total) | 07:17:43Z -> 09:15:38Z | **7075** (6838 + 237, identity closes) |
| READY -> LANDED (bracket) | (07:17:43Z, 09:11:41Z] -> 09:15:38Z | **[237, 7075]** |
| READY -> landed commit (bracket) | (07:17:43Z, 09:11:41Z] -> 09:11:41Z | **[0, 6838]** |
| sweep: git10 commit -> subject commit | 09:11:37Z -> 09:11:41Z | **4** |
| sweep: subject commit -> git23 commit | 09:11:41Z -> 09:11:43Z | **2** |
| commit->done: git10 / git22 / git23 | 09:11:37/41/43Z -> 09:15:35/38/40Z | **238 / 237 / 237** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:15:38Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **49 / 67 / 84** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z / 09:16:45Z -> 09:17:02Z | **18 / 17** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:19Z | **137** |
| LANDED -> this row filed | 09:15:38Z -> 09:19:19Z | **221** |

filed->commit is 6838 / 7075 = 96.6% of filed->LANDED; commit->flip is 237 / 7075 = 3.4%.
READY is unquoted, so the 7075 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The subject payload remains current to HEAD (blob
`3aad509`), unlike the C13 renewal rows where each renewal re-stamps the same
file and breaks PASS-EQUIV.

## Findings

1. **PASS-EQUIV holds for this row: `c40d09e` blob `3aad509` == HEAD blob `3aad509`
   for `studies/git22-wave269-landing-1213.md`.** The row's bytes are still what
   the tree carries, and `c40d09e` is an ancestor of HEAD and origin/main, so
   what HEAD carried at land time is what this row landed. This is the positive
   counterpart to the renewal-churn case (git4's `70d007e9` -> `00813ea1`):
   a study row's payload is not re-stamped by a later row, so its blob stays
   current (E6, E11).

2. **READY->LANDED is a bracket here [237, 7075] s, not a point.** This
   allocation quotes no SEEN/READY second for git22; the filing instant
   (07:17:43Z) and the hub flip (09:15:38Z) bound it, with the landed commit
   (09:11:41Z) splitting the upper half into commit->flip 237 s and the lower
   half into filed->commit 6838 s. Quoting wave246's READY for this row, or
   borrowing a neighbour's READY, would invent a number. The grade travels with
   the allocation line, not with the wave (E5, E7).

3. **First-try is a bounded positive on the landed side.** Exactly one commit in
   the clone names `t_261213071743bdfc9f`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit
   would be invisible here (E8).

4. **96.6% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 6838 s against commit->flip 237 s. Inside it sit claim (NIC,
   E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none
   separable in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no claim/mirror/
   SEEN/READY second (E12).

5. **The lander landed this row second in a three-commit consecutive pass.**
   Parent chain `07e9774` (git10, 09:11:37Z) -> `c40d09e` (git22, 09:11:41Z)
   -> `e9aaf29` (git23, 09:11:43Z); commits span 6 s, commit->done 238 / 237 /
   237 s. In a sweep, second-level lag differences measure pass position, not
   builder or lander speed (E9).

6. **Zero->refill is short here: flip 09:15:38Z -> probes OPEN=0 at +49 s /
   +67 s / +84 s -> this fill19d row filed at +221 s (+137 s after probe 3).**
   The probe->filing leg is the queue metric, independent of the subject row's
   life (E10). Probe spacings 18 s and 17 s; three probes, not two.

7. **The subject payload passes the freshness tool, so the study's own sources
   are inside the 60-day window.** dated=27, oldest 2026-12-08, reference
   2026-12-13, exit 0. A study row's payload is a dated artefact, not a rule,
   so the freshness window applies to it; this one clears it (E12, E11).

8. **A study row has no pin test and no rule to re-stamp.** Its "build" is a
   markdown file; first-try is a row-level verdict on main only, and the
   freshness + full-suite checks are the only automated guards. The suite cannot
   tell whether the study's conclusions are right, only that its sources are
   dated and its file parses (E8, E12).

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree
carries the payload path AND whose subject names the payload's row
(`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads
passed; wave254's SL-PLAN subject passed all three,
`studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in fill19b brief** |
| `c40d09ed93e7c74def51e67d61354f41b6919c26` (landed commit, E6) | YES | YES (`studies/git22-wave269-landing-1213.md`) | YES (subject `t_261213071743bdfc9f`) | pass (but this is the landed sha, never the READY sha) |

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
| 1 | **Do this first — finish wave240 rule 1 on the legs still missing for every study row: relay claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY at/by/sha, and the LANDED sha/at in every allocation line.** This allocation adopted none of those legs for git22 (E1-E5); wave246 adopted only the READY leg; wave249 adopted none. 96.6% of row life is pre-commit (F4); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 2 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 6838 s vs 237 s (F2); on the git4 subject 1473 s vs 141 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 3 | **State sweep position and the span difference before any per-seat lag comparison.** Three commits in 6 s, this row second in commit order (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Keep PASS-EQUIV as a row-level check, and state whether the payload is a study or a renewal.** This row's blob `3aad509` is unchanged in HEAD (F1); git4's `70d007e9` was re-renewed to `00813ea1`. A study row's bytes stay current; a renewal row's do not. Conflating the two would make PASS-EQUIV a false negative on renewals and a false positive on stale studies. | 3 | 4 | 5 | 4 | 4 | **20** |
| 5 | **Track probe->refill as a queue metric, separate from any subject row's life.** Flip 09:15:38Z -> probes at +49/+67/+84 s -> refill filed +221 s; probe spacings 18 s and 17 s (F6). The probe->filing leg measures the queue, not the row; reporting it as row life would misattribute 3% of the work. | 3 | 4 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first — finish wave240 rule 1 on the legs still missing.** This
wave relays no claim/mirror/SEEN/READY/LANDED-sha seconds at all for git22 (E1-E5);
without them 96.6% of row life stays one opaque pre-commit block. Lesson 2 is the
reporting discipline that makes lesson 1's legs usable; lesson 3 is the
comparison guard. Lessons 4 and 5 are measurement hygiene for study rows and
queue timing respectively.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If
  the relay names a different row's second, the 7075 s total and the probe
  offsets inherit that error. Mitigation: every interval above is labelled by
  tier and the bracket is shown as a range, not a point.
- First-try is a row-level verdict on main only. A hub-side FIX note with no
  new commit, or a retry inside a pruned branch, would be invisible to
  `git log --all --grep`. Mitigation: the verdict is stated as bounded, and
  the READY sha (if relayed later) is the object that would falsify it.
- The subject row is a study row, so there is no pin test and no rule to
  re-stamp. The only automated guards are the freshness tool (exit 0 here) and
  the full suite; neither checks whether the study's conclusions are correct.
  Mitigation: the ranked lesson's winner (lesson 1) is about making the chain
  falsifiable, not about validating conclusions.
- The pre-existing `opencode.json` modification is harness-written environment
  config present before this row's first edit; it is outside this row's brief
  and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git22 subject `t_261213071743bdfc9f` done 09:15:38Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows listed in brief | 2026-12-13 | data (0d) | E7, E9, E10, E12 |
| S2 | Landed commit `c40d09ed93e7c74def51e67d61354f41b6919c26` and sweep neighbours `07e9774` (git10), `e9aaf29` (git23); `git show`/`cat-file`/blob replay this run at HEAD `54a9644` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F5 |
| S3 | Subject payload `studies/git22-wave269-landing-1213.md` (landed blob `3aad509`, +352 lines) and its freshness result (dated=27, oldest 2026-12-08, exit 0) | 2026-12-13 | tool (0d) | E6, E11, E12, F1, F7 |
| S4 | Sibling `studies/git4-wave269-landing-1213.md` (2026-12-13) — same wave, bracket discipline, sweep-position pricing, READY-sha hygiene scan | 2026-12-13 | tool (0d) | F2, lessons 1-5 |
| S5 | Sibling `studies/git22-wave269-landing-1213.md` (2026-12-13) — the payload being audited; its note chain, intervals and ranked lessons | 2026-12-13 | tool (0d) | E1-E12, F1, F4 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12/2026-12-13 | 2026-12-12 | tool (1d) | E2-E5 tiering, F4, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E8, Risks |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11 |
| S9 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S10 is proven math, named and excluded per
the brief.

## CHECK output

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave279b-landing-1213.md
30
$ python3 tools/study_freshness_check.py studies/git22-wave279b-landing-1213.md
studies/git22-wave279b-landing-1213.md: dated=20 oldest=2026-12-08 reference=2026-12-13
exit=0
```
