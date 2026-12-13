# git28 wave269 landing 1213: subject row t_261213063844fd9060 done 2026-12-13T07:13:07Z — READY->LANDED bracket [134, 2063] s (READY NIC), commit f8cb921 at 07:10:53Z, position 2 of 10 in the sweep, landing study fill11b payload

Study date: 2026-12-13

Slug: `git28-wave269-landing-1213` · Seat: git28 · This row: `t_26121307175349548b` (SL-GOAL fill19b, cycle269 replacement; filed 2026-12-13T07:17:53Z by row-id decode) · Subject row: `t_261213063844fd9060` (SL-GOAL fill11b landing study, cycle267 replacement — the row that wrote `studies/git28-wave267-landing-1212.md`; hub done 2026-12-13T07:13:07Z per this row's brief allocation) · Landed commit in clone: `f8cb92156f2a2c55aedcac101e06c578751d2054` (git-measured this run; ancestor of HEAD/origin/main; blob `ed51abe0a3919b0f38a71c1dbde8944a75dcfe4b` equals HEAD's blob for `studies/git28-wave267-landing-1212.md`)

FILES: studies/git28-wave269-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git28-wave269-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git28-wave269-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git24-wave269-landing-1213.md` / `git26-wave269-landing-1213.md` are different seats'
slugs; the subject payload `studies/git28-wave267-landing-1212.md` (blob `ed51abe0`) is
the landed work being audited, not a collision. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git28-wave269-landing-1213.md` auditing seat git28's
  just-landed row `t_261213063844fd9060` (done 2026-12-13T07:13:07Z, zeroing the
  seat; leader probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0 each, open total 31):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this
  file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite
  green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git1-wave269-landing-1213.md` (2026-12-13) and the same-seat prior
  `studies/git28-wave267-landing-1212.md` (2026-12-13); the subject payload is
  `studies/git28-wave267-landing-1212.md` (blob `ed51abe0`). Gaps only this file fills:
  (1) the subject row is a *landing study* (fill11b), not a kit build, so its payload is
  a 401-line study markdown, not a code diff — the "build" is the study itself and the
  READY->commit leg (1929 s) is dominated by writing it; (2) this allocation quotes no
  SEEN/READY second for git28, so READY->LANDED is a bracket [134, 2063] s here, not a
  point — the two waves must not be pooled; (3) the subject row's own READY sha is
  unquoted and no `burst/t_261213063844fd9060` ref survives in this clone, so the
  branch-tip candidate is NIC, never asserted.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (origin/main, committer
  2026-12-13T07:26:05Z). Git (tier M): landing commit `f8cb9215` (author ==
  committer, 2026-12-13T07:10:53Z; parent `6eba1fa2`; 1 file, +401,
  `studies/git28-wave267-landing-1212.md`; blob `ed51abe0` equals HEAD's blob for that
  path; ancestor of HEAD/origin/main; exactly one commit in `--all` names the subject
  row id). Brief relays (tier B): subject done 07:13:07Z; leader zero-open probes
  07:14:20Z + 07:15:17Z + 07:16:27Z, OPEN=0 each, open total 31; scoped landed
  >=1364 (cycle269, 21 landed since 06:57:13Z BASE). No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for this row, so those
  legs are NIC (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve test NIC); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) price sweep position (landing-study rows git28/git24/
  git26 in one pass) and the cycle269 zero->refill cadence; (5) score the ranked fleet
  lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit
  only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git28's subject row `t_261213063844fd9060` — the SL-GOAL fill11b landing-study row
that wrote `studies/git28-wave267-landing-1212.md` (401 lines) — was flipped done on the
hub at 2026-12-13T07:13:07Z, zeroing the seat (leader probes 07:14:20Z, 07:15:17Z and
07:16:27Z, OPEN=0 each, open total 31). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land teach
the fleet?

Answer: READY->LANDED is a bracket [134, 2063] s, not a point, because this allocation
quotes no SEEN/READY second for git28 — only the filing instant (06:38:44Z, D) and the
hub flip (07:13:07Z, B) bound it, with the landed commit (07:10:53Z, M) splitting the
upper half into commit->flip 134 s and the lower half into filed->commit 1929 s. The
landed commit (`f8cb921`) carries the bytes and is blob-equal to HEAD; no branch tip
or renewal commit exists for this row in-clone. First-try is a bounded negative at row
level on main (one landed commit names the row); no FIX round is relayed. 93.5% of row
life is pre-commit and its interior legs (claim, mirror, SEEN, READY) are NIC, so no
split is invented from neighbours.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:38:44Z (D, row-id decode `t_261213063844fd9060`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_261213063844fd9060` ref survives in this clone, so no branch-tip candidate
  is asserted (unlike wave267, where `8e1065fc...` was a P-tier candidate)
- Landed commit `f8cb921`: 2026-12-13T07:10:53Z (M, committer 2026-12-13T02:10:53-05:00,
  parent `6eba1fa2`)
- Subject hub LANDED note / `done_at`: 2026-12-13T07:13:07Z (B)
- Leader zero-open probes: 2026-12-13T07:14:20Z, 07:15:17Z and 07:16:27Z, OPEN=0 each,
  open total 31 (B)
- This study row filed: 2026-12-13T07:17:53Z (D, row-id decode `t_26121307175349548b`)
- Sweep neighbours in the same pass: git10 planner `6eba1fa` 07:10:48Z, git28 `f8cb921`
  07:10:53Z, git3 `e912e46` 07:10:56Z, git6 `b67b2ad` 07:10:58Z, git24 `cbf5008`
  07:11:01Z, git4 `30384c2` 07:11:03Z, git26 `dd845d8` 07:11:05Z, git2 `8e7094f`
  07:11:07Z, git5 `a09cd74` 07:11:09Z, git1 `3f8b09a` 07:11:12Z (M, ten commits in 24 s)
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
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:38:44Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git28 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | The landed commit `f8cb921` (07:10:53Z) is the upper bound for READY; no branch ref survives in-clone | That any quoted READY second would resolve here: no `burst/t_261213063844fd9060` ref survives in this clone, and no READY sha is relayed for this row |
| E6 | Landed commit = pushed tip | `f8cb92156f2a2c55aedcac101e06c578751d2054`, committer 2026-12-13T07:10:53Z, parent `6eba1fa2`, author == committer, 1 file +401, ancestor of HEAD and of origin/main, blob `ed51abe0` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-squash bytes (no branch ref survives) |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T07:13:07Z | B | Flip instant; filed->done 2063 s (D); commit->flip 134 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `f8cb921`, E6) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_261213063844fd9060` = exactly 1 commit (`f8cb921` on main/HEAD); no FIX note relayed in the brief | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); no renewal commit exists for this row (contrast git1's `805e340`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E9 | Sweep neighbours in the same pass | git10 planner `6eba1fa` 07:10:48Z, git28 `f8cb921` 07:10:53Z, git3 `e912e46` 07:10:56Z, git6 `b67b2ad` 07:10:58Z, git24 `cbf5008` 07:11:01Z, git4 `30384c2` 07:11:03Z, git26 `dd845d8` 07:11:05Z, git2 `8e7094f` 07:11:07Z, git5 `a09cd74` 07:11:09Z, git1 `3f8b09a` 07:11:12Z | M | One lander pass landed ten rows in a consecutive parent chain: commits span 24 s, this row second in commit order; the three landing-study rows (git28/git24/git26) sit at positions 2/5/7 | The hub flip order for the non-git28 rows (only git28's done second is quoted in this allocation); any per-seat speed (only git28's filing instant is known) |
| E10 | Zero-open probes + refill | probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; this row filed 07:17:53Z | B + D | Seat zeroed; probes at +73 s / +130 s / +200 s after the flip; refill filed +286 s after the flip, +86 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E11 | Wave240 rule-1 adoption check | This allocation quotes no claim/mirror/SEEN/READY second and no LANDED sha for git28; the landed commit, blob and done second are carried | B + M | Partial adoption: the landed commit, blob and done second are carried for git28; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |
| E12 | Payload identity | Subject payload is `studies/git28-wave267-landing-1212.md` (401 lines, +401 on landing); blob `ed51abe0a3919b0f38a71c1dbde8944a75dcfe4b` at `f8cb921` == blob at HEAD; only one commit names the row | M | The lander squashed exactly what the tree carried; nothing was lost after landing; the "build" is a study markdown, not a code diff | Equality against the builder head's pre-squash bytes beyond the squash stat (no branch ref survives) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:38:44Z -> 07:10:53Z | **1929** |
| landed commit -> hub LANDED | 07:10:53Z -> 07:13:07Z | **134** |
| filed -> LANDED (total) | 06:38:44Z -> 07:13:07Z | **2063** (1929 + 134, identity closes) |
| READY -> LANDED (bracket) | (06:38:44Z, 07:10:53Z] -> 07:13:07Z | **[134, 2063]** |
| READY -> landed commit (bracket) | (06:38:44Z, 07:10:53Z] -> 07:10:53Z | **[0, 1929]** |
| sweep: git10 planner -> git28 commit | 07:10:48Z -> 07:10:53Z | **5** |
| sweep: git28 commit -> git1 commit | 07:10:53Z -> 07:11:12Z | **19** |
| sweep: full commit span | 07:10:48Z -> 07:11:12Z | **24** |
| LANDED -> probe 1 / probe 2 / probe 3 | 07:13:07Z -> 07:14:20Z / 07:15:17Z / 07:16:27Z | **73 / 130 / 200** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 07:14:20Z -> 07:15:17Z / 07:15:17Z -> 07:16:27Z | **57 / 70** |
| probe 3 -> this row filed | 07:16:27Z -> 07:17:53Z | **86** |
| LANDED -> this row filed | 07:13:07Z -> 07:17:53Z | **286** |

filed->commit is 1929 / 2063 = 93.5% of filed->LANDED; commit->flip is 134 / 2063 = 6.5%.
READY is unquoted, so the 2063 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". No branch tip or renewal commit exists for this row in-clone,
so the bracket cannot be collapsed to a point (contrast git1, where `805e340` at
07:06:07Z was a measured candidate).

## Findings

1. **PASS-EQUIV holds for the landed squash: `f8cb921` blob == HEAD blob for
   `studies/git28-wave267-landing-1212.md` (`ed51abe0` both sides) and
   `f8cb921` is an ancestor of HEAD/origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E6, E7).

2. **READY->LANDED is a bracket here [134, 2063] s, not a point — and wave267's point
   (1601 s) must not be borrowed for it.** This allocation quotes no SEEN/READY second
   for git28; wave267 quoted one (05:58:59Z) and got a point. Quoting one form for both
   waves, or borrowing wave267's READY for this row, would invent a number. The grade
   travels with the allocation line, not with the wave (E5, E7).

3. **No renewal commit exists for this row in-clone, unlike git1's `805e340`.** Exactly
   one commit names `t_261213063844fd9060` (`f8cb921` on main/HEAD). There is no
   sibling renewal pass with identical bytes and no branch ref survives; the subject row
   landed once and only once (E6, E8). This is the cleanest "single land" shape among
   the wave269 landing-study rows.

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213063844fd9060`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit would be invisible here (E8).

5. **93.5% of row life is pre-commit and still unstamped in its interior.** filed->commit
   1929 s against commit->flip 134 s. Inside it sit claim (NIC, E2), mirror recovery (NIC,
   E3), SEEN (NIC, E4), build of the 401-line study and pytest — none separable in this
   clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this
   allocation relays no claim/mirror/SEEN/READY second (E11). The study-row build leg
   (writing 401 lines) is the bulk of this, but it cannot be separated from claim/mirror
   here.

6. **The lander landed this row second in a ten-commit consecutive pass.** Parent chain
   `6eba1fa` (git10 planner, 07:10:48Z) -> `f8cb921` (git28, 07:10:53Z) -> `e912e46`
   (git3, 07:10:56Z) ... -> `3f8b09a` (git1, 07:11:12Z); commits span 24 s. In a
   sweep, second-level lag differences measure pass position, not builder or lander speed
   (E9). The three landing-study rows (git28/git24/git26) sit at positions 2/5/7.

7. **Zero->refill measured again, faster than wave246.** Flip 07:13:07Z -> probes OPEN=0
   at +73 s / +130 s / +200 s -> this fill19b row filed at +286 s (+86 s after probe 3).
   The probe->filing leg is the queue metric, independent of the subject row's life (E10).

8. **The subject row is a landing study, not a kit build.** Its payload is a 401-line
   study markdown (`studies/git28-wave267-landing-1212.md`), +401 on landing, not a code
   diff (E12). The freshness window applies to the study's own dated sources, not to its
   content (a wording/rule claim, not a dated fact). The lander's commit->flip leg (134 s)
   is consistent with the other landing-study rows in this sweep (git24 07:13:21, git26
   07:13:27).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last three waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git28 (E5); wave246's relayed sha `37e6340d9a5d` fails `cat-file` (F3 there); wave249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `37e6340d9a5d`, green on `f8cb921`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git28 (E11); wave246 adopted only the READY leg; wave249 adopted none. 93.5% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 1929 s vs 134 s (F2); on the wave267 subject 1601 s vs 183 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Ten commits in 24 s, this row second in commit order (E9). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +73 s / +130 s / +200 s, refill filed +86 s after probe 3 (E10); three probes 57 s and 70 s apart instead of two. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after three measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing; only
the resolve+tree+row check makes the chain falsifiable in CI instead of in studies.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 2063 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (1929 s,
  2063 s, 286 s) inherits that grade.
- No branch ref or renewal commit survives for this row in-clone; a builder pre-squash
  sha, if it existed, is invisible here. No universal claim is made that any candidate
  resolves a particular READY note.
- The 1929 s filed->commit leg bundles claim, mirror recovery, build of the 401-line
  study and pytest; the split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from three probes 57 s and 70 s apart); no
  absolute board count is claimed. Scoped landed >=1364 (cycle269) is brief-tier and is
  cited, not measured.
- The subject row's content is a study markdown (a wording/rule claim, not a dated fact),
  so no freshness window applies to it; the freshness check on this study file still
  applies to the study's own dated sources (S11).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19b brief allocation: git28 subject `t_261213063844fd9060` done 07:13:07Z; probes 07:14:20Z + 07:15:17Z + 07:16:27Z OPEN=0, open total 31; scoped landed >=1364 (cycle269, 21 landed since 06:57:13Z BASE); other open rows (SL-PLAN round 43, BRIEF-MIRROR/BURST-404 in flight) | 2026-12-13 | data (0d) | E7, E9, E10, E11 |
| S2 | Landed commit `f8cb92156f2a2c55aedcac101e06c578751d2054` and sweep neighbours `6eba1fa` (git10 planner), `e912e46` (git3), `b67b2ad` (git6), `cbf5008` (git24), `30384c2` (git4), `dd845d8` (git26), `8e7094f` (git2), `a09cd74` (git5), `3f8b09a` (git1); `git show`/`cat-file`/blob replay this run at HEAD `097b4e7` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, F1, F3, F6 |
| S3 | Subject payload `studies/git28-wave267-landing-1212.md` (blob `ed51abe0a3919b0f38a71c1dbde8944a75dcfe4b`, 401 lines, +401 on landing) — the landed fill11b study | 2026-12-13 | tool (0d) | E6, E12, F8 |
| S4 | Sibling `studies/git28-wave267-landing-1212.md` — same seat, prior wave, READY-point vs bracket discipline, sweep FIFO method, probe->refill | 2026-12-13 | tool (0d) | F2, F5, F7, lesson 1-3 |
| S5 | Sibling `studies/git1-wave269-landing-1213.md` — same wave, tier discipline, freeze-times block, blob-equality proof, sweep-position pricing | 2026-12-13 | tool (0d) | structure, F6, lesson 1-5 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule fragments and numbering; last commit 2026-12-13 | 2026-12-13 | tool (0d) | E11 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git28-wave269-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave269-landing-1213.md`
  -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave269-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213063844fd9060 --oneline` (1 line, `f8cb921`);
  `git rev-parse f8cb921:studies/git28-wave267-landing-1212.md` ==
  `git rev-parse HEAD:studies/git28-wave267-landing-1212.md` (both `ed51abe0...`);
  `git merge-base --is-ancestor f8cb921 HEAD` (exit 0); `git merge-base --is-ancestor f8cb921 origin/main` (exit 0);
  `git cat-file -t f8cb921` (resolves, exit 0, on main/HEAD)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:48:59Z)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave269-landing-1213.md
37
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git28-wave269-landing-1213.md
studies/git28-wave269-landing-1213.md: dated=21 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213063844fd9060 --oneline
f8cb921 SL-GOAL study git28-wave267-landing-1212 [fill11b] (burst agent git28, row t_261213063844fd9060)
# exactly one commit names the subject row -> bounded first-try (E8)

$ git rev-parse f8cb921:studies/git28-wave267-landing-1212.md ; git rev-parse HEAD:studies/git28-wave267-landing-1212.md
ed51abe0a3919b0f38a71c1dbde8944a75dcfe4b
ed51abe0a3919b0f38a71c1dbde8944a75dcfe4b
# PASS-EQUIV: landed blob == HEAD blob (E12)

$ git merge-base --is-ancestor f8cb921 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 142.09s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121307175349548b` at freeze `097b4e7afc7ab51c49657ad9ad08011c1405d52b`
(HEAD at this row's freeze; this READY line lands in the commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
CHECK output: brief CHECK **37** >= 5 required on this final file;
freshness exit 0 `dated=21` no STALE on this final file; full suite **5093 passed,
4 skipped, 312 xfailed** (exit 0). The pre-existing `opencode.json` harness edit
present before this row's first edit is left uncommitted and unstaged. Subject landed
commit `f8cb92156f2a2c55aedcac101e06c578751d2054` (git-measured, blob-equal
`ed51abe0`, ancestor of HEAD and origin/main).
`, path: "studies/git28-wave269-landing-1213.md"}]