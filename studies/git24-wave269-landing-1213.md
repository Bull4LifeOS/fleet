# git24 wave269 landing 1213: subject row t_261213063841a17e73 done 2026-12-13T07:13:21Z — READY->LANDED bracket [140, 2080] s (READY NIC), commit cbf5008 at 07:11:01Z, position 5 of 10 in the pass, branch tip absent (no renewal commit), landing study fill11b payload 480 lines

Study date: 2026-12-13

Slug: `git24-wave269-landing-1213` · Seat: git24 · This row: `t_261213071747ba6c37` (SL-GOAL fill19b, cycle269 replacement; filed 2026-12-13T07:17:47Z by row-id decode) · Subject row: `t_261213063841a17e73` (SL-GOAL landing study fill11b [landing]; hub done 2026-12-13T07:13:21Z per this row's brief allocation) · Landed commit in clone: `cbf50084c0ee47f1afccdfdc81a63b5e9fcdf4c6` (git-measured this run; ancestor of HEAD/origin/main; blob `c6cb3057` equals HEAD's blob for `studies/git24-wave267-landing-1212.md`)

FILES: studies/git24-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git24-wave269-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git24-wave269-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git24-wave267-landing-1212.md` is the subject payload being audited
(landed by the subject row), not a collision on this slug. The pre-existing
harness `opencode.json` modification was present before this row's first edit;
it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git24-wave269-landing-1213.md` auditing seat git24's
  just-landed row `t_261213063841a17e73` (done 2026-12-13T07:13:21Z, zeroing the
  seat; leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0 each, open total 31):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this
  file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite
  green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git1-wave269-landing-1213.md` (2026-12-13) and the latest cut
  `studies/git24-wave267-landing-1212.md` (2026-12-13); same-seat precedent is the
  subject payload itself, `studies/git24-wave267-landing-1212.md` (blob `c6cb3057`).
  Gaps only this file fills: (1) unlike wave267, this allocation quotes no SEEN/READY
  second or sha for git24, so READY->LANDED is a bracket here, not a point — the two
  waves must not be pooled; (2) the subject row is a landing study (fill11b) whose
  landed diff is a 480-line study file, so the "first-try" reading is a single-commit
  land with no FIX note; (3) unlike git1's wave269 subject, no renewal commit with
  identical bytes survives on a burst branch — only one commit in `--all` names this row,
  and no `burst/t_261213063841a17e73` ref exists, so there is no branch-tip candidate
  for the READY sha at all.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main, committer
  2026-12-13T07:26:05Z). Git (tier M): landing commit `cbf5008` (author ==
  committer, 2026-12-13T07:11:01Z; parent `b67b2ad`; 1 file, +480, 0 deleted,
  `studies/git24-wave267-landing-1212.md`; blob `c6cb3057` equals HEAD's blob for that
  path; ancestor of HEAD/origin/main; exactly one commit in `--all` names the subject
  row id; no `burst/t_261213063841a17e73` ref survives, so no renewal commit and no
  branch-tip candidate). Brief relays (tier B): subject done 07:13:21Z; leader zero-open
  probes 07:14:20Z + 07:15:17Z + 07:16:27Z, OPEN=0 each, open total 31; scoped landed
  >=1364 (cycle269, 21 landed since 06:57:13Z BASE). No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for this row, so those
  legs are NIC (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve test NIC); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) price sweep position (10 commits, 07:10:48Z-07:11:12Z)
  and the cycle269 zero->refill cadence; (5) score the ranked fleet lessons;
  (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only
  this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git24's subject row `t_261213063841a17e73` — the SL-GOAL row that landed the
landing study `studies/git24-wave267-landing-1212.md` (fill11b) — was flipped done on
the hub at 2026-12-13T07:13:21Z, zeroing the seat (leader probes 07:14:20Z, 07:15:17Z
and 07:16:27Z, OPEN=0 each, open total 31). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land teach
the fleet?

Answer: READY->LANDED is a bracket [140, 2080] s, not a point, because this allocation
quotes no SEEN/READY second for git24 — only the filing instant (06:38:41Z, D) and the
hub flip (07:13:21Z, B) bound it, with the landed commit (07:11:01Z, M) splitting the
upper half into commit->flip 140 s and the lower half into filed->commit 1940 s. The
landed commit (`cbf5008`) carries the bytes and is blob-equal to HEAD; no burst branch
or renewal commit survives, so there is no candidate for the READY sha at all (the
branch-tip candidate that git1's subject carried does not exist here). First-try is a
bounded negative at row level on main (one landed commit names the row); no FIX note is
quoted in the chain. 2080 s of row life is pre-done and its interior legs (claim,
mirror, SEEN, READY) are NIC, so no split is invented from neighbours. The lander took
this row fifth in a ten-commit pass spanning 24 s, with a 140 s flip leg that is 6.7%
of row age.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:38:41Z (D, row-id decode `t_261213063841a17e73`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_261213063841a17e73` ref survives in this clone, so there is no branch-tip
  candidate for the READY sha (unlike git1's subject, which carried `805e340`)
- Renewal commit on branch: none — no burst branch survives for this row; no commit
  other than `cbf5008` names the subject row id in `--all`
- Landed commit `cbf5008`: 2026-12-13T07:11:01Z (M, committer 2026-12-13T02:11:01-05:00,
  parent `b67b2ad1`)
- Subject hub LANDED note / `done_at`: 2026-12-13T07:13:21Z (B)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each,
  open total 31 (B)
- This study row filed: 2026-12-13T07:17:47Z (D, row-id decode `t_261213071747ba6c37`)
- Sweep pass: 10 commits, 2026-12-13T07:10:48Z-07:11:12Z (M); this row 5th at 07:11:01Z
- This worktree HEAD: `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main,
  committer 2026-12-13T07:26:05Z); wall freeze by `date -u` see §CHECK output
- Scoped landed: >=1364 (cycle269, 21 landed since 06:57:13Z BASE) (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:38:41Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git24 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_261213063841a17e73` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `cbf5008` (07:11:01Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Renewal commit on branch (same blob) | none — no burst branch survives; `git log --all --grep=t_261213063841a17e73` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `cbf5008` (07:11:01Z) as the only commit naming the row | A renewal commit that was pruned before this clone's fetch would be invisible here |
| E7 | Landed commit = pushed tip | `cbf50084c0ee47f1afccdfdc81a63b5e9fcdf4c6`, committer 2026-12-13T07:11:01Z, parent `b67b2ad1`, author == committer, 1 file +480 -0, `studies/git24-wave267-landing-1212.md`, ancestor of HEAD and of origin/main, blob `c6cb3057` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T07:13:21Z | B | Flip instant; filed->done 2080 s (D); commit->flip 140 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `cbf5008`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213063841a17e73` = exactly 1 commit (`cbf5008` on main/HEAD); no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the payload is a single 480-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here; no branch survives to check |
| E10 | Sweep neighbours in the same pass | `6eba1fa` (git10, 07:10:48Z) -> `f8cb921` (git28, 07:10:53Z) -> `e912e46` (git3, 07:10:56Z) -> `b67b2ad` (git6, 07:10:58Z) -> `cbf5008` (git24, 07:11:01Z) -> `30384c2` (git4, 07:11:03Z) -> `dd845d8` (git26, 07:11:05Z) -> `8e7094f` (git2, 07:11:07Z) -> `a09cd74` (git5, 07:11:09Z) -> `3f8b09a` (git1, 07:11:12Z); hub dones 07:13:21Z (git24) and 07:13:36Z (git1) quoted | M + B (git24 and git1 done) | One lander pass landed ten rows in a consecutive parent chain: commits span 24 s, this row fifth in commit order; the two quoted done seconds agree with commit order | The hub flip order for the other eight (only git24's and git1's done seconds are quoted in this allocation); any per-seat speed (only git24's filing instant is known) |
| E11 | Zero-open probes + refill | probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; this row filed 07:17:47Z | B + D | Seat zeroed; probes at +59 s / +116 s / +186 s after the flip; refill filed +266 s after the flip, 80 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E12 | Wave240 rule-1 adoption check | Subject payload is a landing study (fill11b), 480 lines, single file; this allocation quotes no claim/mirror/SEEN/READY seconds and no LANDED sha | B + A | Partial adoption: the landed commit, blob and done second are carried for git24; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:38:41Z -> 07:11:01Z | **1940** |
| landed commit -> hub LANDED | 07:11:01Z -> 07:13:21Z | **140** |
| filed -> LANDED (total) | 06:38:41Z -> 07:13:21Z | **2080** (1940 + 140, identity closes) |
| READY -> LANDED (bracket) | (06:38:41Z, 07:11:01Z] -> 07:13:21Z | **[140, 2080]** |
| READY -> landed commit (bracket) | (06:38:41Z, 07:11:01Z] -> 07:11:01Z | **[0, 1940]** |
| sweep: git10 commit -> git24 commit | 07:10:48Z -> 07:11:01Z | **13** |
| sweep: git6 commit -> git24 commit | 07:10:58Z -> 07:11:01Z | **3** |
| sweep: git24 commit -> git1 commit | 07:11:01Z -> 07:11:12Z | **11** |
| pass span: first -> last commit | 07:10:48Z -> 07:11:12Z | **24** |
| LANDED -> probe 1 / probe 2 / probe 3 | 07:13:21Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **59 / 116 / 186** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 07:14:20Z -> 07:15:17Z / 07:15:17Z -> 07:16:27Z | **57 / 70** |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:47Z | **80** |
| LANDED -> this row filed | 07:13:21Z -> 07:17:47Z | **266** |

filed->commit is 1940 / 2080 = 93.3% of filed->LANDED; commit->flip is 140 / 2080 = 6.7%.
READY is unquoted, so the 2080 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to
collapse the bracket (unlike git1's subject, where `805e340` at 07:06:07Z would have
collapsed it to 305 s -> 140 s but is only a candidate, not a measurement).

## Findings

1. **PASS-EQUIV holds for the landed squash: `cbf5008` blob == HEAD blob for
   `studies/git24-wave267-landing-1212.md` (`c6cb3057` both sides) and `cbf5008`
   is an ancestor of HEAD/origin/main.** One commit on main names the subject row;
   what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [140, 2080] s, not a point — and wave267's point
   (1799 s, SEEN+READY 05:58:41Z) must not be borrowed for it.** This allocation quotes
   no SEEN/READY second for git24; wave267 quoted one (05:58:41Z) and got a point.
   Quoting one form for both waves, or borrowing wave267's SEEN+READY for this row,
   would invent a number. The grade travels with the allocation line, not with the wave
   (E5, E8). Worse, no burst branch survives here, so there is not even a branch-tip
   candidate to narrow the bracket — the gap between "no READY second" and "no branch
   to pin a candidate" is new relative to git1's subject.

3. **No renewal commit exists for this row: `git log --all --grep=t_261213063841a17e73`
   returns exactly one commit, and no `burst/t_261213063841a17e73` ref survives.** Unlike
   git1's subject, which carried a renewal commit `805e340` (07:06:07Z) with identical
   bytes on the burst branch, this row's single commit is both the only and the landed
   one. The lander took `cbf5008` (07:11:01Z) with no sibling to compare. This is a
   measured instance of a row whose branch was pruned or never persisted, so the
   readiness half cannot be re-derived from git at all (E6, E7).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213063841a17e73`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be
   invisible here (E9).

5. **93.3% of row life is pre-commit and still unstamped in its interior.** filed->commit
   1940 s against commit->flip 140 s. Inside it sit claim (NIC, E2), mirror recovery (NIC,
   E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because
   `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation
   relays no claim/mirror/SEEN/READY second (E12).

6. **The lander landed this row fifth in a ten-commit pass spanning 24 s.** Parent chain
   `6eba1fa` (git10, 07:10:48Z) -> ... -> `cbf5008` (git24, 07:11:01Z) -> ... ->
   `3f8b09a` (git1, 07:11:12Z); commits span 24 s. In a sweep, second-level lag
   differences measure pass position, not builder or lander speed (E10).

7. **Zero->refill measured again, with a slightly longer probe->filing leg.** Flip
   07:13:21Z -> probes OPEN=0 at +59 s / +116 s / +186 s -> this fill19b row filed at
   +266 s (80 s after probe 3). The probe->filing leg is the queue metric, independent
   of the subject row's life (E11).

8. **The subject row is a landing study, not a kit build or a planner.** It landed a
   480-line study file (`studies/git24-wave267-landing-1212.md`) in a single commit; the
   diff is +480 -0, one file. Its "build" is a study, and the freshness window applies
   to the study's own dated sources, not to the audited row's content (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last three waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git24 (E5); wave269's git1 subject relays none either; wave267 quoted one that validates (05:58:41Z) and wave249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on a non-resolving sha, green on `cbf5008`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git24 (E12); wave269's git1 subject adopted none; wave267 adopted only the READY leg. 93.3% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 1940 s vs 140 s (F2); on git1's subject 578 s vs 144 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. Where no branch survives, say so and widen the bracket honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Ten commits in 24 s, this row fifth in commit order (E10). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +59 s / +116 s / +186 s, refill filed 80 s after probe 3 (E11); three probes 57 s and 70 s apart instead of two. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after three measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing or
never quoted; only the resolve+tree+row check makes the chain falsifiable in CI instead
of in studies. This wave adds a new failure mode to lesson 1's scope: a row with no
surviving branch has no candidate at all, so the test must assert "quoted sha resolves"
and treat absence of a quote as a separate, reportable state rather than as a pass.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 2080 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (1940 s,
  2080 s, 266 s) inherits that grade.
- No burst branch survives, so there is no candidate for the READY sha and no way to
  pin the kept tip; the bracket cannot be narrowed from git. A future clone that
  retains `burst/` refs would change this (unlike git1's subject, where `805e340`
  survived as a candidate).
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s apart); no
  absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and is
  cited, not measured.
- The subject row's content is a study file, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's own
  dated sources (S11).
- The pre-existing `opencode.json` modification is harness-written environment config
  outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git24 subject `t_261213063841a17e73` done 07:13:21Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows (SL-PLAN round 43, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `cbf50084c0ee47f1afccdfdc81a63b5e9fcdf4c6` and sweep neighbours `6eba1fa` (git10) .. `3f8b09a` (git1); `git show`/`cat-file`/blob replay this run at HEAD `097b4e7` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git24-wave267-landing-1212.md` (blob `c6cb3057`) — the landed 480-line study (fill11b) | 2026-12-13 | tool (0d) | E7, E12, F8 |
| S4 | Sibling `studies/git24-wave267-landing-1212.md` — same seat, prior wave, SEEN+READY point discipline and sweep-FIFO method | 2026-12-13 | tool (0d) | F2, lesson 2-3 |
| S5 | Sibling `studies/git1-wave269-landing-1213.md` — same wave, bracket-vs-point discipline and renewal-commit candidate | 2026-12-13 | tool (0d) | F2, F3, lesson 1-3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 (cross-check for the kit-build sibling, not this row) | 2026-12-13 | tool (0d) | E12 scope |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git24-wave269-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave269-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213063841a17e73 --oneline` (1 line: `cbf5008` on main/HEAD); `git rev-parse cbf5008:studies/git24-wave267-landing-1212.md` == `git rev-parse HEAD:studies/git24-wave267-landing-1212.md` (both `c6cb3057...`); `git merge-base --is-ancestor cbf5008 HEAD` (exit 0); `git merge-base --is-ancestor cbf5008 origin/main` (exit 0); `git for-each-ref | grep 261213063841` (empty — no burst branch survives)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:42:08Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave269-landing-1213.md
37
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git24-wave269-landing-1213.md
studies/git24-wave269-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213063841a17e73 --oneline
cbf5008 SL-GOAL study git24-wave267-landing-1212 [fill11b] (burst agent git24, row t_261213063841a17e73)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse cbf5008:studies/git24-wave267-landing-1212.md ; git rev-parse HEAD:studies/git24-wave267-landing-1212.md
c6cb305723288439974932ced3823b9530e39e1e
c6cb305723288439974932ced3823b9530e39e1e
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor cbf5008 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 113.52s (0:01:53)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213071747ba6c37` @ `097b4e7afc7ab51c49657ad9ad08011c1405d52b`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `cbf50084c0ee47f1afccdfdc81a63b5e9fcdf4c6` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git24-wave269-landing-1213.md (new — this file only)
