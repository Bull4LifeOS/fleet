# git7 wave269 landing 1213: subject row t_261213064640e7275f done 2026-12-13T06:58:48Z — READY->LANDED bracket [147, 728] s (no SEEN/READY second relayed), commit 6a66083 at 06:56:21Z, early sub-wave (6 of 9), planner (SL-PLAN round 43 areas I), payload consumed by Feed 2502b7b at 07:01:38Z

Study date: 2026-12-13

Slug: `git7-wave269-landing-1213` · Seat: git7 · This row: `t_2612130717377b8107` (SL-GOAL fill19b, cycle269 replacement; filed 2026-12-13T07:17:37Z by row-id decode) · Subject row: `t_261213064640e7275f` (SL-PLAN round 43, areas I; hub done 2026-12-13T06:58:48Z per this row's brief allocation) · Landed commit in clone: `6a6608387e18dcc03da95d6a7cd235b690812811` (git-measured this run; ancestor of HEAD and of origin/main; blobs `224d8968` and `4a35e6ca` for the two briefs, both deleted by Feed `2502b7b6` at 2026-12-13T07:01:38Z) · READY sha: none relayed in this allocation, none in payload (E5)

FILES: studies/git7-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git7-wave269-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git7-wave269-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git1-wave269-landing-1213.md` and `studies/git2-wave269-landing-1213.md`
are different seats' slugs; the subject payload `docs/next_rows/I-s03-unready-brief.md`
and `docs/next_rows/I-s07-repeated-fault-check.md` (blobs `224d8968` / `4a35e6ca`)
are the landed work being audited, not a collision. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is outside
this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded
in-tree at `studies/git1-wave246-landing-1212.md:17` and `studies/git10-wave266-landing-1212.md:37`.
Per that precedent the note ships inside the deliverable and the operative checks are the brief
CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git7-wave269-landing-1213.md` auditing seat git7's
  just-landed row `t_261213064640e7275f` (done 2026-12-13T06:58:48Z, zeroing the
  seat; leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0 each, open total 31):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this
  file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite
  green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, bracket (not
  point) reporting for unrelayed READY legs, payload-deletion naming and scored ranked
  lessons come from this seat's own `studies/git7-wave249-landing-1212.md` (2026-12-13)
  and the latest cut `studies/git1-wave269-landing-1213.md` (2026-12-13). Gaps only
  this file fills: (1) this row is a planner, not a kit build or a study, and its
  landed payload is two briefs (`docs/next_rows/I-s03-...`, `I-s07-...`) that a Feed
  commit consumed 170 s after the flip — so PASS-EQUIV at HEAD is N/A and the
  deletion must be named, not read as a lost landing; (2) this allocation relays no
  SEEN/READY second or sha for git7, so READY->LANDED is a bracket [147, 728] s, and
  the planner seats regress to a bracket every wave because their payloads carry no
  READY stanza; (3) the subject sits in the early sub-wave (done 06:58:48Z, 6 of 9),
  whose commit->flip lag (147 s) is close to the late sub-wave's (git1 144 s), so the
  two sub-waves share one lag shape even though their done times are 14 min apart.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main, committer
  2026-12-13T03:11:14-05:00). Git (tier M): landing commit `6a66083` (author ==
  committer = B4L Fleet, 2026-12-13T01:56:21-05:00 = 06:56:21Z; parent `d6a66c3`;
  2 files, +74, `docs/next_rows/I-s03-unready-brief.md` and
  `docs/next_rows/I-s07-repeated-fault-check.md`; blobs `224d8968` / `4a35e6ca`;
  ancestor of HEAD and origin/main; exactly one commit in `--all` names the subject
  row id; no renewal commit, no `burst/t_261213064640e7275f` ref survives in this
  clone; payload deleted by Feed `2502b7b6` at 2026-12-13T07:01:38Z, 4 files,
  149 deletions). Brief relays (tier B): subject done 06:58:48Z; leader zero-open
  probes 07:14:20Z + 07:15:17Z + 07:16:27Z, OPEN=0 each, open total 31; scoped
  landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows
  (SL-PLAN round 43 areas A/B on git8, BRIEF-MIRROR/BURST-404 in flight). No
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for
  this row, so those legs are NIC (ordering only). Intervals derived with stdlib
  `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve,
  parent chain, diff, blob equality at commit, ancestor, single-commit negative for
  FIX on main, payload deletion by Feed); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) place the subject in the early sub-wave and the
  sweep's probe->refill cadence; (5) score the ranked fleet lessons; (6) run the
  brief CHECK, the freshness tool and the full suite; (7) commit only this file by
  explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED
  as a labelled bracket split into its two legs; ranked conclusion first = do first;
  only this file added; full suite green.

## Question

Seat git7's subject row `t_261213064640e7275f` — the SL-PLAN round 43 row (areas I)
that landed the two briefs `docs/next_rows/I-s03-unready-brief.md` and
`docs/next_rows/I-s07-repeated-fault-check.md` — was flipped done on the hub at
2026-12-13T06:58:48Z, zeroing the seat (leader probes 07:14:20Z, 07:15:17Z and
07:16:27Z, OPEN=0 each, open total 31). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land
teach the fleet?

Answer: READY->LANDED is a bracket [147, 728] s, not a point, because this allocation
quotes no SEEN/READY second or sha for git7 — only the filing instant (06:46:40Z, D)
and the hub flip (06:58:48Z, B) bound it, with the landed commit (06:56:21Z, M)
splitting the upper half into commit->flip 147 s and the lower half into filed->commit
581 s. The landed commit (`6a66083`) carries the two briefs and is blob-equal to
itself at commit time; both briefs were consumed into board rows and deleted by Feed
`2502b7b6` at 07:01:38Z (170 s after the flip), so PASS-EQUIV at HEAD is N/A and
the deletion must be named, not read as a lost landing. First-try is a bounded
negative at row level on main (one landed commit names the row). The subject sits in
the early sub-wave (done 06:58:48Z, 6 of 9), whose commit->flip lag (147 s) is 3 s
longer than the late sub-wave's (git1 144 s). 79.8% of row life is pre-commit and
its interior legs (claim, mirror, SEEN, READY) are NIC, so no split is invented from
neighbours.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:46:40Z (D, row-id decode `t_261213064640e7275f`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); the landed
  commit `6a66083` (06:56:21Z) is the upper bound for READY; the payload carries no
  READY stanza (planner briefs have a STUDY note header, not a READY line), so there
  is no sha to resolve or refute
- Landed commit `6a66083`: 2026-12-13T06:56:21Z (M, committer 2026-12-13T01:56:21-05:00,
  parent `d6a66c3`)
- Payload consumption (Feed `2502b7b6`): 2026-12-13T07:01:38Z (M, committer
  2026-12-13T02:01:38-05:00), 4 files, 149 deletions, 170 s after the subject flip
- Subject hub LANDED note / `done_at`: 2026-12-13T06:58:48Z (B)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each,
  open total 31 (B)
- Early sub-wave done window: 2026-12-13T06:58:31Z-06:58:56Z (9 seats, B); this row
  6th of 9 (B)
- This study row filed: 2026-12-13T07:17:37Z (D, row-id decode `t_2612130717377b8107`)
- Sweep: immediate commit neighbours `d6a66c3` (git1 SL-A, 06:56:19Z) and the next
  commit 4 s later (06:56:25Z) (M, commit-time context only, not asserted as same
  sweep subjects)
- This worktree HEAD: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main,
  committer 2026-12-13T03:11:14-05:00); wall freeze by `date -u` 2026-12-13T08:40:55Z
- Scoped landed: >=1364 (cycle269, 21 landed since 06:57:13Z BASE) (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:46:40Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py` definitions) | Filing instant; the filed->done leg below; lower bound of the READY bracket | When git7 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC + M (code form) | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so a SEEN existed inside the E5 bracket if the normal path ran | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC + M (payload form) | The bracket [filed, commit] is the only honest READY location; planner briefs carry a STUDY note header, not a READY line, so there is no sha to resolve or refute; `superleader/ready_note.py:48-65` is the code form when a sha is present | Any READY->LANDED point; a builder-tip sha; branch==landed-head equality — there is no sha in this chain to check, so nothing to refute either |
| E6 | Landed commit = pushed tip | `6a6608387e18dcc03da95d6a7cd235b690812811`, committer 2026-12-13T06:56:21Z, parent `d6a66c3`, author == committer = B4L Fleet, 2 files +74 (`docs/next_rows/I-s03-unready-brief.md`, `docs/next_rows/I-s07-repeated-fault-check.md`), ancestor of HEAD and of origin/main, blobs `224d8968` / `4a35e6ca` at commit | M | The content main carried at landing; position input for the lag; PASS-EQUIV is N/A at HEAD because Feed `2502b7b6` (07:01:38Z) consumed the payload as a lifecycle step (see F2) | The push second itself; the builder's pre-rebase bytes; any builder-side commit split |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T06:58:48Z | B | Flip instant; filed->done 728 s (D); commit->flip 147 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the files is `6a66083`, E6) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_261213064640e7275f` = exactly 1 commit (`6a66083` on main/HEAD); no `burst/t_261213064640e7275f` ref survives in this clone; brief relays no FIX for this row | M (bounded negative) | First-try consistency in clone: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E9 | Early sub-wave position | done 06:58:48Z, 6 of 9 seats whose flips fall in 06:58:31Z-06:58:56Z (git25 06:58:31, git23 06:58:34, git21 06:58:36, git27 06:58:38, git30 06:58:42, git7 06:58:48, git29 06:58:51, git22 06:58:53, git9 06:58:56); the other 10 seats flip 07:13:03Z-07:13:36Z | B | Relative position inside the sweep's early sub-wave; the two sub-waves are 14 min apart in flip time | The absolute board count; whether the early sub-wave was a separate lander pass or the same pass with a 14-min drain gap |
| E10 | Payload consumption | Feed `2502b7b62a0c2eff5625c458c4aabcfd20745275`, committer 2026-12-13T07:01:38Z, 4 files, 149 deletions (the two I-briefs of this row plus `C-restart-midturn-wait-for-open-turn.md` and `G-c14-held-breakthrough-count.md`), ancestor of HEAD | M | The two briefs were consumed into board rows as a lifecycle step, 170 s after the subject flip; their absence at HEAD is expected, not a lost landing | Which board rows the briefs became; whether the consumption was automatic or manual |
| E11 | Zero->recover context | probes 07:14:20Z + 07:15:17Z + 07:16:27Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 07:17:37Z (D) | B + D | Replacement-driven refill: the study row was filed 1129 s after the subject's own flip, 70 s after probe 3 | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |
| E12 | Wave240 rule-1 adoption check | Subject payload is a planner (two briefs), not a kit build; this allocation quotes no claim/mirror/SEEN/READY-sha/LANDED-sha legs | B + A | Partial adoption: the landed commit, blob and done second are carried for git7; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1, E6, E7; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:46:40Z -> 06:56:21Z | **581** |
| landed commit -> hub LANDED | 06:56:21Z -> 06:58:48Z | **147** |
| filed -> LANDED (total) | 06:46:40Z -> 06:58:48Z | **728** (581 + 147, identity closes) |
| READY -> LANDED (bracket) | (06:46:40Z, 06:56:21Z] -> 06:58:48Z | **[147, 728]** |
| READY -> landed commit (bracket) | (06:46:40Z, 06:56:21Z] -> 06:56:21Z | **[0, 581]** |
| LANDED -> payload consumption | 06:58:48Z -> 07:01:38Z | **170** |
| payload consumption -> probe 1 | 07:01:38Z -> 07:14:20Z | **762** |
| LANDED -> probe 1 / probe 2 / probe 3 | 06:58:48Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **932 / 989 / 1059** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 07:14:20Z -> 07:15:17Z / 07:15:17Z -> 07:16:27Z | **57 / 70** |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:37Z | **70** |
| LANDED -> this row filed | 06:58:48Z -> 07:17:37Z | **1129** |
| early sub-wave span | 06:58:31Z -> 06:58:56Z | **25** |

filed->commit is 581 / 728 = 79.8% of filed->LANDED; commit->flip is 147 / 728 = 20.2%.
READY is unquoted, so the 728 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The early sub-wave's 25 s flip span against a 42 s commit
span (06:55:53Z-06:56:35Z for the nine early subjects' commits) prices position,
not speed.

## Findings

1. **PASS-EQUIV is N/A at HEAD by design, not by fault: the two briefs were consumed
   into board rows by Feed `2502b7b6` (07:01:38Z), 170 s after the flip.** Both blobs
   (`224d8968`, `4a35e6ca`) resolve at the landed commit and are ancestors of HEAD
   through the lander; their absence at HEAD is the documented lifecycle step (Feed
   deletes consumed briefs). A future audit must not read their absence as a lost
   landing or a blob mismatch (E6, E10). This is the same shape as wave249's
   `G-c14-held-breakthrough-count.md` deletion, but 170 s instead of 5 s after the flip.

2. **READY->LANDED is a bracket here [147, 728] s, not a point — and it regresses to
   a bracket for planner seats every wave.** This allocation quotes no SEEN/READY
   second for git7; wave269's kit-build subjects (git1) also quote none, but git2's
   allocation quotes none too. The planner seats are worse off than the kit-build seats:
   their payloads carry no READY stanza at all (a STUDY-note header plus brief body),
   so even a future relay of a sha would have no in-blob READY line to resolve against.
   Quoting one form for both classes, or borrowing another seat's READY, would invent
   a number. The grade travels with the allocation line, not with the wave (E5, E7).

3. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213064640e7275f`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit would be invisible here (E8).

4. **79.8% of row life is pre-commit and still unstamped in its interior.** filed->commit
   581 s against commit->flip 147 s. Inside it sit claim (NIC, E2), mirror recovery
   (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because
   `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation
   relays no claim/mirror/SEEN/READY second (E12).

5. **The sweep split into two sub-waves 14 min apart, and the early sub-wave's lag is
   3 s longer, not shorter.** Early sub-wave flips 06:58:31Z-06:58:56Z (9 seats),
   late sub-wave 07:13:03Z-07:13:36Z (10 seats); git7's commit->flip is 147 s against
   git1's 144 s. The 3 s difference is pass position inside a 5 s commit cluster, not
   seat speed. A seat's seconds-level lag in a sweep is its pass offset until proven
   otherwise (E9).

6. **The lander consumed this row's payload 170 s after the flip, not 5 s.** Wave249
   consumed its payload 5 s after the flip; this wave 170 s. Both are lifecycle steps,
   but the 34x spread means "payload present at HEAD" cannot be used as a proxy for
   "landed recently" without checking the Feed commit that consumed it (E10).

7. **Zero->refill measured again, with a 70 s probe-3->filing leg.** Flip 06:58:48Z ->
   probes OPEN=0 at +932 s / +989 s / +1059 s -> this fill19b row filed at +1129 s
   (70 s after probe 3). The probe->filing leg is the queue metric, independent of
   the subject row's life; the 70 s is the same order as wave269's git1 (60 s) (E11).

8. **The subject row is a planner, and its briefs are the exam cases S03 and S07.**
   The two briefs (`I-s03-unready-brief.md`, `I-s07-repeated-fault-check.md`) are
   exam-case briefs under area I; the landed commit is planning output, not a code
   change. So this row's "build" is two briefs, and the freshness window does not
   apply to its content (a planning artefact, not a dated fact). The brief CHECK on
   this study file still applies to the study's own dated sources (S11).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the LANDED sha (and its at-second) in every allocation line, not only the done second.** This wave relays no LANDED sha for any of the 19 seats (E7); for git7 the only in-clone anchor is the commit `6a66083`, and the hub LANDED note's sha is relayed as none. Without it, PASS-EQUIV cannot be checked, and a payload consumed by Feed leaves no blob to compare against. Zero code, available on the next brief. First testable step: assert every allocation line carries a `LANDED sha` field; red on this wave's 19 lines, green once the field is present. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Name payload-consuming Feed commits as a lifecycle step in the study, not as a lost landing.** Feed `2502b7b6` consumed this row's two briefs 170 s after the flip (E10); wave249's Feed consumed its brief 5 s after. Both are expected. A study that reads "file absent at HEAD" as a fault is wrong; the check is `git log --all --diff-filter=D -- <path>` naming the consuming commit and its second. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Split the sweep's sub-waves in the report and price position before speed.** Done times split 06:58:31Z-06:58:56Z (9 seats) and 07:13:03Z-07:13:36Z (10 seats); git7's commit->flip is 147 s against git1's 144 s, a 3 s pass offset inside a 5 s commit cluster, not a speed difference (F5). | 3 | 5 | 5 | 5 | 3 | **21** |
| 4 | **Give planner seats a READY stanza or a relayed sha, or accept the bracket as permanent.** Planner payloads carry no READY line, so all three planner seats (git7, git9, git10, git22) regress to a bracket every wave; kit-build seats at least have a STUDY-note renewal that can carry one. Either relay the sha or stop expecting a point for planners. | 4 | 4 | 4 | 4 | 4 | **20** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +932 s / +989 s / +1059 s, refill filed 70 s after probe 3 (E11); three probes 57 s and 70 s apart instead of two. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first — relay the LANDED sha in every allocation line.** Relaying more
seconds (lesson 4's planner bracket) cannot fix a sha that is pruned on landing; only
carrying the sha on the allocation line makes the chain falsifiable in CI instead of in
studies. Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 728 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py` definitions); every leg touching them
  (581 s, 728 s, 1129 s) inherits that grade.
- No READY sha is relayed and none exists in the payload, so READY->LANDED is a
  bracket; no universal claim is made that any candidate resolves a READY note.
- The 581 s filed->commit leg bundles claim, mirror recovery, build and pytest; the
  split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F3).
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s apart); no
  absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and
  is cited, not measured.
- The subject row's content is two planning briefs, not dated facts, so no freshness
  window applies to it; the freshness check on this study file still applies to the
  study's own dated sources (S11).
- The two briefs are absent at HEAD by design (Feed consumption); their absence is
  not a fault and must not be re-reported as one.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git7 subject `t_261213064640e7275f` done 06:58:48Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows (SL-PLAN round 43 areas A/B on git8, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E7, E9, E11, E12 |
| S2 | Landed commit `6a6608387e18dcc03da95d6a7cd235b690812811` and parent `d6a66c399d3c0af64ac206ac602161d40ececd81`; `git show`/`cat-file`/blob replay this run at HEAD `a987ceb` | 2026-12-13 | tool/git (0d) | E5, E6, E8, F1, F2, F3, F4 |
| S3 | Feed consumption commit `2502b7b62a0c2eff5625c458c4aabcfd20745275` (4 files, 149 deletions, committer 2026-12-13T07:01:38Z), ancestor of HEAD | 2026-12-13 | tool/git (0d) | E10, F2, F6 |
| S4 | This seat's own prior cut `studies/git7-wave249-landing-1212.md` (2026-12-13) and the latest cut `studies/git1-wave269-landing-1213.md` (2026-12-13): tier discipline, freeze-times block, bracket reporting, payload-deletion naming, scored ranked lessons | 2026-12-13 | method (0d) | BEST, F1, F2, F6 |
| S5 | `burst/supervisor.py:102-106` (notes_of drops event `at`), `burst/supervisor.py:537-538` (SEEN then READY on green), `superleader/ready_note.py:48-65` (READY grammar), `superleader/land_gate.py:84-145` and `:134-137` (prefix-match, FIX-after-READY hold) — code read at HEAD this run | 2026-12-13 | tool/code (0d) | E4, E5, E8, F4 |
| S6 | `tests/test_fill23_claim_to_land_1210.py` definitions (filing = first 12 digits of row id as YYMMDDHHMMSS UTC) | 2026-12-10 | method (3d) | E1, E11, D-tier decode |
| S7 | Brief's other open rows: SL-PLAN round 43 areas A/B claimed by git8 since 06:46:42Z (in flight, not SEEN/READY); SL-* kit build rows from prior plan rounds in flight on git8/12/32/33/34/35/37/41/42/44/47; scoped landed >=1364 (cycle269) | 2026-12-13 | data (0d) | KEEP / scoping |

## READY note

Branch: `burst/t_2612130717377b8107` · HEAD sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` · CHECK:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave269-landing-1213.md` -> (see CHECK output below).

CHECK output (run 2026-12-13 this run, after the write):

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave269-landing-1213.md
35
$ python3 tools/study_freshness_check.py studies/git7-wave269-landing-1213.md
studies/git7-wave269-landing-1213.md: dated=10 oldest=2026-12-10 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 141.59s
```
