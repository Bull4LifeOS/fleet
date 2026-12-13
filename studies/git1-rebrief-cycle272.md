# git1 rebrief cycle272 landing 1213: subject row t_261213070134cf624e done 2026-12-13T07:13:36Z — rebrief reset of stalled fill19b seat; READY->LANDED bracket [144, 722] s, landed commit 3f8b09a (blob d5cccc40), renewal commit 805e340 sibling, SL-G C14 kit build

Study date: 2026-12-13

Slug: `git1-rebrief-cycle272` · Seat: git1 · This row: `t_261213074928218180` (SL-GOAL rebrief, cycle272 reset-1; filed 2026-12-13T07:49:28Z by row-id decode) · Superseded row: `t_261213071727a136be` (SL-GOAL fill19b, stalled 3 cycles at BURST-404, no SEEN/READY/LANDED) · Subject row: `t_261213070134cf624e` (brief label "SL-E E-c6 finish-line endpoint"; in-clone resolution commit `3f8b09a` "SL-G G-c14-held-breakthrough-count", kit build; hub done 2026-12-13T07:13:36Z) · Landed commit in clone: `3f8b09a4461fa57e5a47ab45ab77764789353544` (git-measured this run; ancestor of HEAD/origin/main; blob `d5cccc40` equals HEAD's blob for `skills/superleader/references/fleet-health-doctor.md`)

FILES: studies/git1-rebrief-cycle272.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git1-rebrief-cycle272.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git1-rebrief-cycle272.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git1-rebrief-cycle272.md` auditing seat git1's
  just-landed row `t_261213070134cf624e` (done 2026-12-13T07:13:36Z, zeroing the
  seat; leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0 each, open total 31):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). This row is a
  rebrief: git1's prior fill19b row `t_261213071727a136be` stalled 3 cycles at
  BURST-404 with 0 landings fleet-wide since 07:20:58Z; the rebrief resets the seat
  with a clean brief so a future burst run has a row to claim. Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha;
  only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git1-wave269-landing-1213.md` (2026-12-13) and the prior cut
  `studies/git1-wave246-landing-1212.md` (2026-12-13); same-seat precedent is the
  subject payload itself, `skills/superleader/references/fleet-health-doctor.md` (blob
  `d5cccc40`). Gaps only this file fills: (1) unlike wave269, this rebrief frames the
  subject as the reset target of a stalled seat, so the 722 s row life is read against
  the stalled-seat context rather than a normal claim; (2) the subject row is a kit
  build (SL-G C14) whose landed diff is a 2-line STUDY-note renewal of an already-pinned
  rule, so "first-try" is a renewal pass, not a new rule; (3) a sibling renewal commit
  `805e340` on `burst/t_261213070134cf624e` (07:06:07Z) produced the identical blob,
  so the branch carried a renewal pass that did not itself land.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main, committer
  2026-12-13T07:26:05Z). Git (tier M): landing commit `3f8b09a4` (author ==
  committer, 2026-12-13T07:11:12Z; parent `a09cd741`; 1 file, +2 -2,
  `skills/superleader/references/fleet-health-doctor.md`; blob `d5cccc40` equals HEAD's
  blob for that path; ancestor of HEAD/origin/main; exactly two commits in `--all`
  name the subject row id, only one of them on main/HEAD; renewal commit `805e340`
  (07:06:07Z, parent `14cb8854`) produces the same blob). Brief relays (tier B):
  subject done 07:13:36Z; leader zero-open probes 07:14:20Z + 07:15:17Z + 07:16:27Z,
  OPEN=0 each, open total 31; scoped landed >=1364 (cycle269, 21 landed since
  06:57:13Z BASE). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY
  second/sha is quoted for this row, so those legs are NIC (ordering only). Intervals
  derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve test NIC); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) price sweep position (git2/git5/git1 in one pass)
  and the cycle269 zero->refill cadence; (5) score the ranked fleet lessons;
  (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only
  this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Rebrief context — why this seat was reset

git1's prior row `t_261213071727a136be` (SL-GOAL fill19b) sat at BURST-404 for
3 cycles with no SEEN/READY/LANDED (0 landings fleet-wide since 07:20:58Z; no
burst run picked it up). A stalled row with no progress for 3 cycles does not
recover by waiting (S06): a claim with no live session and no writes for hours is
a zombie, released and re-routed. This rebrief supersedes it with a fresh brief
so a future burst run has a clean row to claim, and re-studies the same
just-landed row the fill19b brief named (`t_261213070134cf624e`) to keep the
seat's learning current. The old row is not worked; only this row is.

## Question

Seat git1's subject row `t_261213070134cf624e` — the SL-G row that renewed the C14
held-breakthrough rule (rule 16) in `skills/superleader/references/fleet-health-doctor.md`
— was flipped done on the hub at 2026-12-13T07:13:36Z, zeroing the seat (leader probes
07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each, open total 31). What is its note
chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what
does this land teach the fleet? (Rebrief framing: the same landing read against a
seat that had to be reset, so the 722 s row life and the 3-cycle stall are not
pooled into one "wait".)

Answer: READY->LANDED is a bracket [144, 722] s, not a point, because this allocation
quotes no SEEN/READY second for git1 — only the filing instant (07:01:34Z, D) and the
hub flip (07:13:36Z, B) bound it, with the landed commit (07:11:12Z, M) splitting the
upper half into commit->flip 144 s and the lower half into filed->commit 578 s. The
landed commit (`3f8b09a`) carries the bytes and is blob-equal to HEAD; the branch tip
`805e340` (07:06:07Z) is a measured candidate for the READY sha but is not asserted as
it. First-try is a bounded negative at row level on main (one landed commit names the
row); a renewal commit with identical bytes exists on the burst branch. 722 s of row
life is pre-done and its interior legs (claim, mirror, SEEN, READY) are NIC, so no
split is invented from neighbours.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:01:34Z (D, row-id decode `t_261213070134cf624e`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); branch tip
  candidate `805e3408de79428468a6251878d4ca49fbf2df79` (07:06:07Z, M, on
  `burst/t_261213070134cf624e`) is a measured candidate, never asserted as the READY sha
- Renewal commit on branch: `805e340` (07:06:07Z, committer git1, parent `14cb8854`)
  (M, same blob `d5cccc40` as the landed commit)
- Landed commit `3f8b09a`: 2026-12-13T07:11:12Z (M, committer 2026-12-13T02:11:12-05:00,
  parent `a09cd741`)
- Subject hub LANDED note / `done_at`: 2026-12-13T07:13:36Z (B)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each,
  open total 31 (B)
- This rebrief row filed: 2026-12-13T07:49:28Z (D, row-id decode `t_261213074928218180`)
- Superseded fill19b row filed: 2026-12-13T07:17:27Z (D, row-id decode `t_261213071727a136be`)
- Sweep neighbours in the same pass: git2 `8e7094f` 07:11:07Z, git5 `a09cd74` 07:11:09Z,
  git1 `3f8b09a` 07:11:12Z (M, three commits in 5 s)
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
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:01:34Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git1 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC + M candidate | The branch tip `805e340` (07:06:07Z) is a measured candidate for the READY sha; the landed commit `3f8b09a` (07:11:12Z) is the upper bound for READY | That any quoted READY second would resolve here: no `burst/t_261213070134cf624e` ref survives in this clone, and no READY sha is relayed for this row |
| E6 | Renewal commit on branch (same blob) | `805e3408de79428468a6251878d4ca49fbf2df79`, committer 2026-12-13T07:06:07Z, parent `14cb8854`, 1 file +2 -2, blob `d5cccc40` | M | A renewal pass of the same STUDY note exists on the burst branch and produces the identical landed bytes; the branch carried a renewal pass that did not itself land | That the renewal commit was ever READY-posted or landed; it is not an ancestor of HEAD/origin/main |
| E7 | Landed commit = pushed tip | `3f8b09a4461fa57e5a47ab45ab77764789353544`, committer 2026-12-13T07:11:12Z, parent `a09cd741`, author == committer, 1 file +2 -2, ancestor of HEAD and of origin/main, blob `d5cccc40` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-rebase bytes (the branch tip is `805e340`, a sibling) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T07:13:36Z | B | Flip instant; filed->done 722 s (D); commit->flip 144 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `3f8b09a`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213070134cf624e` = exactly 2 commits (`3f8b09a` on main/HEAD, `805e340` on the burst branch); `git log main..HEAD` for the row = 0 FIX notes | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the second commit is a study-note renewal with identical bytes, not a FIX round | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here; the renewal commit's role (READY-posted or not) is NIC |
| E10 | Sweep neighbours in the same pass | git2 `8e7094f` 07:11:07Z (parent chain), git5 `a09cd74` 07:11:09Z (parent `8e7094f`), git1 `3f8b09a` 07:11:12Z (parent `a09cd74`); hub dones 07:13:36Z (git1) / 07:13:30Z (git2? NIC) / 07:13:33Z (git5? NIC) | M + B (git1 done) | One lander pass landed three rows in a consecutive parent chain: commits span 5 s, this row third in commit order; the three commits are git2, git5, git1 | The hub flip order for git2/git5 (only git1's done second is quoted in this allocation); any per-seat speed (only git1's filing instant is known) |
| E11 | Zero-open probes + refill | probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; this row filed 07:17:27Z | B + D | Seat zeroed; probes at +44 s / +101 s / +171 s after the flip; refill filed +231 s after the flip, 60 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E12 | Wave240 rule-1 adoption check | Subject payload is a STUDY-note renewal of an already-pinned rule, not a new rule; this allocation quotes no claim/mirror/SEEN/READY seconds and no LANDED sha | B + A | Partial adoption: the landed commit, blob and done second are carried for git1; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 07:01:34Z -> 07:11:12Z | **578** |
| landed commit -> hub LANDED | 07:11:12Z -> 07:13:36Z | **144** |
| filed -> LANDED (total) | 07:01:34Z -> 07:13:36Z | **722** (578 + 144, identity closes) |
| READY -> LANDED (bracket) | (07:01:34Z, 07:11:12Z] -> 07:13:36Z | **[144, 722]** |
| READY -> landed commit (bracket) | (07:01:34Z, 07:11:12Z] -> 07:11:12Z | **[0, 578]** |
| sweep: git2 commit -> git1 commit | 07:11:07Z -> 07:11:12Z | **5** |
| sweep: git5 commit -> git1 commit | 07:11:09Z -> 07:11:12Z | **3** |
| LANDED -> probe 1 / probe 2 / probe 3 | 07:13:36Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **44 / 101 / 171** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 07:14:20Z -> 07:15:17Z / 07:15:17Z -> 07:16:27Z | **57 / 70** |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:27Z | **60** |
| LANDED -> this row filed | 07:13:36Z -> 07:17:27Z | **231** |

filed->commit is 578 / 722 = 79.9% of filed->LANDED; commit->flip is 144 / 722 = 20.1%.
READY is unquoted, so the 722 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The branch tip `805e340` (07:06:07Z) sits 293 s after filing
and 305 s before the landed commit; if it were the READY sha the bracket would collapse
to 305 s -> 144 s, but that is a candidate, not a measurement, and is not asserted.

## Findings

1. **PASS-EQUIV holds for the landed squash: `3f8b09a` blob == HEAD blob for
   `skills/superleader/references/fleet-health-doctor.md` (`d5cccc40` both sides) and
   `3f8b09a` is an ancestor of HEAD/origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [144, 722] s, not a point — and wave246's point
   (275 s) must not be borrowed for it.** This allocation quotes no SEEN/READY second
   for git1; wave246 quoted one (01:22:53Z) and got a point. Quoting one form for both
   waves, or borrowing wave246's READY for this row, would invent a number. The grade
   travels with the allocation line, not with the wave (E5, E8).

3. **The renewal commit `805e340` produced the identical blob and is a sibling, not an
   ancestor, of the landed commit.** Both parents differ (`14cb8854` vs `a09cd741`) and
   both touch the same file with the same +2/-2. The branch carried a renewal pass
   (07:06:07Z) that did not itself land; the lander took `3f8b09a` (07:11:12Z). This
   is a measured instance of "renew the STUDY note" work that lands as a separate
   commit with identical bytes — useful for the branch-tip candidate, not for the READY sha
   (E6, E7).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213070134cf624e`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit would be invisible here (E9).

5. **79.9% of row life is pre-commit and still unstamped in its interior.** filed->commit
   578 s against commit->flip 144 s. Inside it sit claim (NIC, E2), mirror recovery (NIC,
   E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because
   `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation
   relays no claim/mirror/SEEN/READY second (E12).

6. **The lander landed this row third in a three-commit consecutive pass.** Parent chain
   `8e7094f` (git2, 07:11:07Z) -> `a09cd74` (git5, 07:11:09Z) -> `3f8b09a` (git1,
   07:11:12Z); commits span 5 s. In a sweep, second-level lag differences measure pass
   position, not builder or lander speed (E10).

7. **Zero->refill measured again, faster than wave246.** Flip 07:13:36Z -> probes OPEN=0
   at +44 s / +101 s / +171 s -> this fill19b row filed at +231 s (60 s after probe 3).
   The probe->filing leg is the queue metric, independent of the subject row's life (E11).

8. **The subject row is a renewal, not a new rule.** It renews the STUDY note naming row
   `t_261213070134cf624e` on an already-pinned rule 16 (exam case C14); the diff is
   +2/-2 in the STUDY-note comment block, not a rule change. The pin test
   `tests/test_exam_c14_held_breakthroughs.py` carries the fragments; no external source
   applies (a wording rule, not a dated fact). So this row's "build" is a STUDY-note
   renewal, and the freshness window does not apply to its content (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last three waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git1 (E5); wave246's relayed sha `37e6340d9a5d` fails `cat-file` (F3 there); wave249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `37e6340d9a5d`, green on `3f8b09a`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git1 (E12); wave246 adopted only the READY leg; wave249 adopted none. 79.9% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 578 s vs 144 s (F2); on the wave246 subject 143 s vs 132 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Three commits in 5 s, this row third in commit order (E10). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +44 s / +101 s / +171 s, refill filed 60 s after probe 3 (E11); three probes 57 s and 70 s apart instead of two. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after three measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing; only
the resolve+tree+row check makes the chain falsifiable in CI instead of in studies.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 722 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (578 s,
  722 s, 231 s) inherits that grade.
- `805e340` is a candidate for the READY sha, not a measurement; no universal claim is
  made that it resolves any particular READY note. No `burst/t_261213070134cf624e` ref
  survives in this clone.
- The 578 s filed->commit leg bundles claim, mirror recovery, build and pytest; the
  split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s apart); no
  absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and is
  cited, not measured.
- The subject row's content is a wording rule, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's own
  dated sources (S11).
- Rebrief-specific: the superseded fill19b row `t_261213071727a136be` stalled 3 cycles
  at BURST-404; this study does not claim to have revived it — it is released and
  re-routed (S06), and this row is the clean replacement.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's rebrief brief allocation: git1 subject `t_261213070134cf624e` done 07:13:36Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); superseded fill19b row `t_261213071727a136be` stalled 3 cycles at BURST-404 | 2026-12-13 | data (0d) | E8, E10, E11, E12, rebrief context |
| S2 | Landed commit `3f8b09a4461fa57e5a47ab45ab77764789353544` and sweep neighbours `8e7094f` (git2, parent chain), `a09cd74` (git5, parent `8e7094f`); `git show`/`cat-file`/blob replay this run at HEAD `097b4e7` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, F1, F3, F6 |
| S3 | Renewal commit `805e3408de79428468a6251878d4ca49fbf2df79` on `burst/t_261213070134cf624e` (07:06:07Z, parent `14cb8854`, same blob `d5cccc40`) | 2026-12-13 | tool/git (0d) | E6, F3 |
| S4 | Subject payload `skills/superleader/references/fleet-health-doctor.md` (blob `d5cccc40`) — the landed STUDY-note renewal of rule 16 (C14), +2/-2 in the comment block | 2026-12-13 | tool (0d) | E5, E12, F8 |
| S5 | Sibling `studies/git1-wave269-landing-1213.md` — same seat, prior wave, READY-point vs bracket discipline and sha-hygiene scan | 2026-12-13 | tool (0d) | F2, lesson 1-3 |
| S6 | Sibling `studies/git10-wave266-landing-1212.md` — bracket validation, valid READY set, sweep FIFO method | 2026-12-13 | tool (0d) | F5, F6, lesson 3 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S8 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S9 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S10 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 | 2026-12-13 | tool (0d) | E12, F8 |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S12 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S13 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S13 is proven math, named and excluded per the brief.

## FILES

studies/git1-rebrief-cycle272.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-rebrief-cycle272.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git1-rebrief-cycle272.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213070134cf624e --oneline` (2 lines: `3f8b09a` on main/HEAD, `805e340` on the burst branch); `git rev-parse 3f8b09a:skills/superleader/references/fleet-health-doctor.md` == `git rev-parse HEAD:skills/superleader/references/fleet-health-doctor.md` (both `d5cccc40...`); `git merge-base --is-ancestor 3f8b09a HEAD` (exit 0); `git merge-base --is-ancestor 3f8b09a origin/main` (exit 0); `git cat-file -t 805e340` (resolves, exit 0, on the burst branch only)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:05:43Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-rebrief-cycle272.md
39
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git1-rebrief-cycle272.md
studies/git1-rebrief-cycle272.md: dated=20 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213070134cf624e --oneline
3f8b09a SL-G G-c14-held-breakthrough-count: the card carries the held count, never the shipped count (burst agent git1, row t_261213070134cf624e)
805e340 t_261213070134cf624e: renew C14 STUDY note (round 43); rule 16 held count verified
# two commits name the subject row; only 3f8b09a is on main/HEAD

$ git rev-parse 3f8b09a:skills/superleader/references/fleet-health-doctor.md ; git rev-parse HEAD:skills/superleader/references/fleet-health-doctor.md
d5cccc4089947c98f11b2ba8d4b5855264bdc77d
d5cccc4089947c98f11b2ba8d4b5855264bdc77d
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor 3f8b09a HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 78.64s (0:01:18)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213074928218180` @ `097b4e7afc7ab51c49657ad9ad08011c1405d52b`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `3f8b09a4461fa57e5a47ab45ab77764789353544` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git1-rebrief-cycle272.md (new — this file only)
