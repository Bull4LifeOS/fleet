# git7 wave279b landing 1213: subject row t_2612130717377b8107 done 2026-12-13T09:15:08Z — SL-GOAL study fill19b landed commit e144a37 at 09:11:19Z, commit->done 229 s, filed->done 7051 s, first-try on landed side (one commit names the row), PASS-EQUIV holds (blob 84dc132 unchanged to HEAD)

Study date: 2026-12-13

Slug: `git7-wave279b-landing-1213` · Seat: git7 · This row: `t_261213091913e4d92e` (SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:13Z by row-id decode) · Subject row: `t_2612130717377b8107` (SL-GOAL study git7-wave269-landing-1213, fill19b; hub done 2026-12-13T09:15:08Z per this row's brief allocation) · Landed commit in clone: `e144a37e80dff9783d8d623f81eb04ea45cf6f74` (git-measured this run; ancestor of HEAD and of origin/main; landed blob `84dc13236407d04dca50df03ead9601ee9146fa6` for `studies/git7-wave269-landing-1213.md`, unchanged in HEAD) · Relayed READY second/sha: none (NIC)

FILES: studies/git7-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git7-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git7-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git21-wave279b-landing-1213.md` ... `studies/git42-wave279b-landing-1213.md`
are different seats' slugs. The pre-existing harness-written `opencode.json` modification
was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded
in-tree at `studies/git1-wave269-landing-1213.md:17` and `studies/git4-wave269-landing-1213.md:17`.
Per that precedent the note ships inside the deliverable and the operative checks are the brief
CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git7-wave279b-landing-1213.md` auditing seat git7's
  just-landed row `t_2612130717377b8107` (done 2026-12-13T09:15:08Z, one of the
  twenty-four seats zeroed by the 09:14-09:16Z landing wave: leader probes 09:16:27Z +
  09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha; only this file committed;
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, bracket (not
  point) reporting for unrelayed READY legs, PASS-EQUIV row-level check, sweep-position
  pricing and scored ranked lessons come from this seat's own
  `studies/git7-wave269-landing-1213.md` (2026-12-13) and the latest cut
  `studies/git22-wave279b-landing-1213.md` (2026-12-13). Gaps only this file fills:
  (1) the subject payload `studies/git7-wave269-landing-1213.md` is a study row, not a
  planner or a renewal, so PASS-EQUIV holds (blob `84dc132` byte-identical in HEAD) and
  its bytes are still what the tree carries; (2) this allocation relays no
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha, so READY->LANDED
  is a bracket [229, 7051] s; (3) the subject sits in the 09:14-09:16Z sweep and its
  commit->flip lag 229 s is within the wave's 231-237 s band, so pass position, not speed,
  sets it.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (origin/main, committer
  2026-12-13T09:55:43Z); wall freeze by `date -u` 2026-12-13T10:25:19Z. Git (tier M):
  landing commit `e144a37` (author == committer = B4L Fleet, 2026-12-13T04:11:19-05:00 =
  09:11:19Z; parent `3535c0c`; 1 file, +301, blob `84dc132` for
  `studies/git7-wave269-landing-1213.md`; ancestor of HEAD and origin/main; exactly one
  commit in `--all` names the subject row id; no `burst/t_2612130717377b8107` ref
  survives in this clone). Brief relays (tier B): subject done 09:15:08Z; leader
  zero-open probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27;
  scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE). No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for this row, so those
  legs are NIC (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, parent
  chain, diff, blob equality at commit and at HEAD, ancestor, single-commit negative for
  FIX on main); (3) decode both row ids and compute every leg with stdlib `datetime`;
  (4) place the subject in the sweep and its probe->refill cadence; (5) run the freshness
  tool on the subject payload; (6) score the ranked fleet lessons; (7) run the brief CHECK,
  the freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a labelled
  bracket split into its two legs; ranked conclusion first = do first; only this file added;
  full suite green.

## Question

Seat git7's subject row `t_2612130717377b8107` — the SL-GOAL study row that landed
`studies/git7-wave269-landing-1213.md` (the cycle269 replacement study of the SL-PLAN
round 43 areas I row) — was flipped done on the hub at 2026-12-13T09:15:08Z, zeroing
the seat (leader probes 09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each, open total
26-27). What is its note chain, what is its READY->LANDED latency, was it first-try or
a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [229, 7051] s, not a point, because this allocation
quotes no SEEN/READY second or sha for git7 — only the filing instant (07:17:37Z, D) and
the hub flip (09:15:08Z, B) bound it, with the landed commit (09:11:19Z, M) splitting
the upper half into commit->flip 229 s and the lower half into filed->commit 6822 s.
The landed commit (`e144a37`) carries the study payload and is blob-equal to itself at
HEAD (blob `84dc132` unchanged, PASS-EQUIV holds), so this row's study bytes are still
what the tree carries. First-try is a bounded positive at row level on main (one landed
commit names the row; no FIX commit and no FIX note is relayed). The subject sits in the
09:14-09:16Z sweep, whose commit->flip lag (229 s) is within the wave's 231-237 s band,
so position, not speed, sets it.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:17:37Z (D, row-id decode `t_2612130717377b8107`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_2612130717377b8107` ref survives in this clone; the landed commit
  `e144a37` (09:11:19Z) is the upper bound for READY
- Landed commit `e144a37`: 2026-12-13T09:11:19Z (M, committer 2026-12-13T04:11:19-05:00,
  parent `3535c0c`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:15:08Z (B)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each,
  open total 26-27 (B)
- Sweep neighbours in the same pass: `3535c0c` (git42) 09:11:13Z ->
  `e144a37` (git7, subject) 09:11:19Z -> `76a4f7c` (git26) 09:11:21Z (M,
  three commits in 8 s); commit->done for git7 229 s
- Subject payload freshness: `studies/git7-wave269-landing-1213.md` dated=10,
  oldest=2026-12-10, reference=2026-12-13, exit 0 (M, this run)
- This study row filed: 2026-12-13T09:19:13Z (D, row-id decode `t_261213091913e4d92e`)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
  (origin/main, committer 2026-12-13T09:55:43Z); wall freeze by `date -u`
  2026-12-13T10:25:19Z
- Scoped landed: >=1364 (cycle269, 21 landed since 06:57:13Z BASE) (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this
clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:37Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py` definitions) | Filing instant; the filed->done leg below; lower bound of the READY bracket | When git7 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC + M (code form) | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so a SEEN existed inside the E5 bracket if the normal path ran | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The bracket [filed, commit] is the only honest READY location; no `burst/t_2612130717377b8107` ref survives in this clone; `superleader/ready_note.py:48-65` is the code form when a sha is present | Any READY->LANDED point; a builder-tip sha; branch==landed-head equality — there is no sha in this chain to check |
| E6 | Landed commit = pushed tip | `e144a37e80dff9783d8d623f81eb04ea45cf6f74`, committer 2026-12-13T09:11:19Z, parent `3535c0c`, author == committer = B4L Fleet, 1 file +301 (`studies/git7-wave269-landing-1213.md`), blob `84dc132` at commit, ancestor of HEAD and of origin/main | M | The content main carried at landing; position input for the lag; PASS-EQUIV holds (blob unchanged at HEAD) | The push second itself; the builder's pre-rebase bytes; any builder-side commit split |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T09:15:08Z | B | Flip instant; filed->done 7051 s (D); commit->flip 229 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone carrier is `e144a37`, E6) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_2612130717377b8107` = exactly 1 commit (`e144a37` on main/HEAD); no `burst/t_2612130717377b8107` ref survives in this clone; brief relays no FIX for this row | M (bounded positive) | First-try consistency in clone: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E9 | Sweep position | done 09:15:08Z; commit neighbours `3535c0c` (git42) 09:11:13Z -> `e144a37` (git7) 09:11:19Z -> `76a4f7c` (git26) 09:11:21Z; commit->done for git7 229 s | M (commits) + B (done) | One lander pass landed three study rows in a consecutive commit chain: commits span 8 s, this row second in commit order; commit->done 229 s | The hub flip order beyond these three (only these commits are quoted in this allocation); any per-seat speed (only git7's filing instant is known) |
| E10 | Subject payload freshness | `studies/git7-wave269-landing-1213.md`: dated=10, oldest=2026-12-10, reference=2026-12-13, exit 0 | M | The payload's own sources are inside the 60-day tool window; no STALE line | Method sources older than 2 years (none here); whether the payload's conclusions remain valid |
| E11 | PASS-EQUIV of the payload | HEAD blob for `studies/git7-wave269-landing-1213.md` = `84dc132`, byte-identical to the landed blob | M | This row's bytes are still what HEAD carries; no later renewal re-stamped the file | Whether any later row edited the file in a non-renewal way (only the blob equality is measured) |
| E12 | Zero->recover context | probes 09:16:27Z + 09:16:45Z + 09:17:02Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 09:19:13Z (D) | B + D | Replacement-driven refill: the study row was filed 245 s after the subject's own flip, 131 s after probe 3 | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |
| E13 | Wave240 rule-1 adoption check | Subject payload is a study row (one markdown file), not a kit build or a planner; this allocation quotes no claim/mirror/SEEN/READY-sha/LANDED-sha legs | B + M | Partial adoption: the landed commit, blob and done second are carried for git7; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1, E6, E7; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 07:17:37Z -> 09:11:19Z | **6822** |
| landed commit -> hub LANDED | 09:11:19Z -> 09:15:08Z | **229** |
| filed -> LANDED (total) | 07:17:37Z -> 09:15:08Z | **7051** (6822 + 229, identity closes) |
| READY -> LANDED (bracket) | (07:17:37Z, 09:11:19Z] -> 09:15:08Z | **[229, 7051]** |
| READY -> landed commit (bracket) | (07:17:37Z, 09:11:19Z] -> 09:11:19Z | **[0, 6822]** |
| sweep: git42 commit -> subject commit | 09:11:13Z -> 09:11:19Z | **6** |
| sweep: subject commit -> git26 commit | 09:11:19Z -> 09:11:21Z | **2** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:15:08Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **79 / 97 / 114** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z / 09:16:45Z -> 09:17:02Z | **18 / 17** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:13Z | **131** |
| LANDED -> this row filed | 09:15:08Z -> 09:19:13Z | **245** |

filed->commit is 6822 / 7051 = 96.75% of filed->LANDED; commit->flip is 229 / 7051 = 3.25%.
READY is unquoted, so the 7051 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The subject payload remains current to HEAD (blob `84dc132`),
unlike the C13 renewal rows where each renewal re-stamps the same file and breaks
PASS-EQUIV.

## Findings

1. **PASS-EQUIV holds for this row: `e144a37` blob `84dc132` == HEAD blob `84dc132`
   for `studies/git7-wave269-landing-1213.md`.** The row's bytes are still what the tree
   carries, and `e144a37` is an ancestor of HEAD and origin/main, so what HEAD carried
   at land time is what this row landed. This is the positive counterpart to the
   renewal-churn case (git4's `70d007e9` -> `00813ea1`): a study row's payload is not
   re-stamped by a later row, so its blob stays current (E6, E11).

2. **READY->LANDED is a bracket here [229, 7051] s, not a point.** This allocation
   quotes no SEEN/READY second for git7; the filing instant (07:17:37Z) and the hub
   flip (09:15:08Z) bound it, with the landed commit (09:11:19Z) splitting the upper
   half into commit->flip 229 s and the lower half into filed->commit 6822 s. Quoting
   wave246's READY for this row, or borrowing a neighbour's READY, would invent a
   number. The grade travels with the allocation line, not with the wave (E5, E7).

3. **First-try is a bounded positive on the landed side.** Exactly one commit in the
   clone names `t_2612130717377b8107`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit would be invisible here (E8).

4. **96.75% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 6822 s against commit->flip 229 s. Inside it sit claim (NIC, E2),
   mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in
   this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`)
   and this allocation relays no claim/mirror/SEEN/READY second (E13).

5. **The lander landed this row second in a three-commit consecutive pass.**
   Parent chain `3535c0c` (git42, 09:11:13Z) -> `e144a37` (git7, 09:11:19Z) ->
   `76a4f7c` (git26, 09:11:21Z); commits span 8 s. In a sweep, second-level lag
   differences measure pass position, not builder or lander speed (E9).

6. **Zero->refill is short here: flip 09:15:08Z -> probes OPEN=0 at +79 s / +97 s /
   +114 s -> this fill19d row filed at +245 s (+131 s after probe 3).** The
   probe->filing leg is the queue metric, independent of the subject row's life (E12).
   Probe spacings 18 s and 17 s; three probes, not two.

7. **The subject payload passes the freshness tool, so the study's own sources are
   inside the 60-day window.** dated=10, oldest=2026-12-10, reference=2026-12-13,
   exit 0. A study row's payload is a dated artefact, not a rule, so the freshness
   window applies to it; this one clears it (E10, E11).

8. **A study row has no pin test and no rule to re-stamp.** Its "build" is a markdown
   file; first-try is a row-level verdict on main only, and the freshness + full-suite
   checks are the only automated guards. The suite cannot tell whether the study's
   conclusions are right, only that its sources are dated and its file parses (E8, E10).

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree
carries the payload path AND whose subject names the payload's row
(`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads passed;
wave254's SL-PLAN subject passed all three, `studies/git2-wave254-landing-1212.md:92-97`).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none relayed) | n/a | n/a | n/a | **NIC — no READY sha relayed in fill19b brief** |
| `e144a37e80dff9783d8d623f81eb04ea45cf6f74` (landed commit, E6) | YES | YES (`studies/git7-wave269-landing-1213.md`) | YES (subject `t_2612130717377b8107`) | pass (but this is the landed sha, never the READY sha) |

The split wave249 named persists: READY-side shas do not resolve in a fresh clone,
while the landed commit always does. This row cannot even be graded on the READY side
because no sha was relayed; the landed commit is the only machine-checkable object, and
it is not the READY sha.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — finish wave240 rule 1 on the legs still missing for every study row: relay claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY at/by/sha, and the LANDED sha/at in every allocation line.** This allocation adopted none of those legs for git7 (E1-E5); wave246 adopted only the READY leg; wave249 adopted none. 96.75% of row life is pre-commit (F4); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 2 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 6822 s vs 229 s (F2); on the git4 subject 1473 s vs 141 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 3 | **State sweep position and the span difference before any per-seat lag comparison.** Three commits in 8 s, this row second in commit order (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Keep PASS-EQUIV as a row-level check, and state whether the payload is a study, a renewal or a planner.** This row's blob `84dc132` is unchanged in HEAD (F1); git4's `70d007e9` was re-renewed to `00813ea1`; git7's wave269 planner payload was consumed by Feed `2502b7b6` and is absent at HEAD by design. A study row's bytes stay current; a renewal row's do not; a consumed planner's are gone on purpose. Conflating the three would make PASS-EQUIV a false negative on renewals/consumed rows and a false positive on stale studies. | 3 | 4 | 5 | 4 | 4 | **20** |
| 5 | **Track probe->refill as a queue metric, separate from any subject row's life.** Flip 09:15:08Z -> probes at +79/+97/+114 s -> refill filed +245 s; probe spacings 18 s and 17 s (F6). The probe->filing leg measures the queue, not the row; reporting it as row life would misattribute 3.5% of the work. | 3 | 4 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first — finish wave240 rule 1 on the legs still missing.** This wave
relays no claim/mirror/SEEN/READY/LANDED-sha seconds at all for git7 (E1-E5); without them
96.75% of row life stays one opaque pre-commit block. Lesson 2 is the reporting discipline
that makes lesson 1's legs usable; lesson 3 is the comparison guard. Lessons 4 and 5 are
measurement hygiene for study rows and queue timing respectively.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the relay
  names a different row's second, the 7051 s total and the probe offsets inherit that
  error. Mitigation: every interval above is labelled by tier and the bracket is shown as
  a range, not a point.
- Filing instants are row-id decodes (D-tier, method `tests/test_fill23_claim_to_land_1210.py`
  definitions); every leg touching them (6822 s, 7051 s, 245 s) inherits that grade.
- No READY sha is relayed and none exists in the payload, so READY->LANDED is a bracket;
  no universal claim is made that any candidate resolves a READY note.
- The 6822 s filed->commit leg bundles claim, mirror recovery, build and pytest; the
  split among those is not observable in-clone and is not guessed.
- First-try is a bounded positive; hub-side FIX rounds would be invisible in-clone (F3).
- Open counts are B-tier (per-seat OPEN=0 from three probes 18 s and 17 s apart); no
  absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and is
  cited, not measured.
- The subject row's content is a study, so the freshness window applies to its own
  dated sources (exit 0 here); the study's conclusions are not checked by any test.
- The pre-existing `opencode.json` modification is harness-written environment config
  present before this row's first edit; it is outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git7 subject `t_2612130717377b8107` done 09:15:08Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows listed in brief | 2026-12-13 | data (0d) | E7, E9, E12, E13 |
| S2 | Landed commit `e144a37e80dff9783d8d623f81eb04ea45cf6f74` and sweep neighbours `3535c0c` (git42), `76a4f7c` (git26); `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F5 |
| S3 | Subject payload `studies/git7-wave269-landing-1213.md` (landed blob `84dc132`, +301 lines) and its freshness result (dated=10, oldest=2026-12-10, exit 0) | 2026-12-13 | tool (0d) | E6, E10, E11, F1, F7 |
| S4 | Sibling `studies/git22-wave279b-landing-1213.md` (2026-12-13) — same wave, bracket discipline, sweep-position pricing, READY-sha hygiene scan | 2026-12-13 | tool (0d) | F2, lessons 1-5 |
| S5 | This seat's own prior cut `studies/git7-wave269-landing-1213.md` (2026-12-13) — the payload being audited; its note chain, intervals and ranked lessons | 2026-12-13 | tool (0d) | E1-E13, F1, F4 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY on green); `superleader/ready_note.py:48-65` (READY grammar); `superleader/land_gate.py:84-145` and `:134-137` (prefix-match, FIX-after-READY hold) — code read at HEAD this run | 2026-12-13 | tool/code (0d) | E4, E5, E8, F4 |
| S7 | `tests/test_fill23_claim_to_land_1210.py` definitions (filing = first 12 digits of row id as YYMMDDHHMMSS UTC) | 2026-12-10 | method (3d) | E1, E12, D-tier decode |
| S8 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-10); S9 is proven math, named and excluded per the brief.

## CHECK output

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave279b-landing-1213.md
36
$ python3 tools/study_freshness_check.py studies/git7-wave279b-landing-1213.md
studies/git7-wave279b-landing-1213.md: dated=15 oldest=2026-12-10 reference=2026-12-13
exit=0
$ python3 -m pytest -q
(measured by the checker sub-agent; see below)
```

## READY note

Branch: `burst/t_261213091913e4d92e` · CHECK:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave279b-landing-1213.md` -> (see CHECK output above).

Stand-down check (done-when 0): the slug was absent on this base (whole-tree scan for
wave279b studies returns 8, none named git7, measured this session before the first body
line), so no sibling row's landing stands this row down.