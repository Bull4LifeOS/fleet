# git26 wave281 landing 1213: subject row t_261213091924da6d14 done ~2026-12-13T09:43-09:44Z — READY->LANDED bracket [116, 1476] s, commit fd663db at 09:41:04Z, position 10 of 16 in the pass, landing study fill19d payload 341 lines

Study date: 2026-12-13

Slug: `git26-wave281-landing-1213` · Seat: git26 · This row: `t_2612130954236dd8ac` (SL-GOAL fill19e, cycle281 replacement; filed 2026-12-13T09:54:23Z by row-id decode) · Subject row: `t_261213091924da6d14` (SL-GOAL landing study fill19d [landing]; hub done in the 09:43-09:44Z wave per this row's brief allocation) · Landed commit in clone: `fd663db0aecc3802c81e4fedd0edc36d1e6fe827` (git-measured this run; ancestor of HEAD/origin/main; blob `ae515727` equals HEAD's blob for `studies/git26-wave279b-landing-1213.md`)

FILES: studies/git26-wave281-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git26-wave281-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git26-wave281-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git26-wave279b-landing-1213.md` is the subject payload being audited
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

- **ASKS:** One new file `studies/git26-wave281-landing-1213.md` auditing seat git26's
  just-landed row `t_261213091924da6d14` (landed in the 09:43-09:44Z wave, zeroing the
  seat; leader probe 09:48Z OPEN=0 each, open total 26): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources + ranked fleet lesson (first = do first). Done-when: stand-down
  measured; evidence table with row ids + timestamps + LANDED sha; only this file
  committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite
  green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git50-wave279-landing-1213.md` (2026-12-13) and the latest same-seat cut
  `studies/git26-wave279b-landing-1213.md` (2026-12-13). Gaps only this file fills:
  (1) this allocation quotes no SEEN/READY second or sha for git26, so READY->LANDED
  is a bracket here, not a point — the two waves must not be pooled; (2) the subject
  row is a landing study (fill19d) whose landed diff is a 341-line study file, so the
  "first-try" reading is a single-commit land with no FIX note; (3) no burst branch
  survives for this row, so there is no branch-tip candidate for the READY sha at all.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (origin/main, committer
  2026-12-13T09:55:43Z). Git (tier M): landing commit `fd663db` (author ==
  committer, 2026-12-13T09:41:04Z; parent `216b788`; 1 file, +341, 0 deleted,
  `studies/git26-wave279b-landing-1213.md`; blob `ae515727` equals HEAD's blob for that
  path; ancestor of HEAD/origin/main; exactly one commit in `--all` names the subject
  row id; no `burst/t_261213091924da6d14` ref survives, so no renewal commit and no
  branch-tip candidate). Brief relays (tier B): subject done in the 09:43-09:44Z wave;
  leader zero-open probe 09:48Z, OPEN=0 each, open total 26; scoped landed >=? (cycle280
  BASE) context from the prior wave. No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN
  or READY second/sha is quoted for this row, so those legs are NIC (ordering only).
  Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve test NIC); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) price sweep position (16 commits, 09:40:36Z-09:41:19Z)
  and the cycle281 zero->refill cadence; (5) score the ranked fleet lessons;
  (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only
  this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git26's subject row `t_261213091924da6d14` — the SL-GOAL row that landed the
landing study `studies/git26-wave279b-landing-1213.md` (fill19d) — was flipped done on
the hub in the 09:43-09:44Z wave, zeroing the seat (leader probe 09:48Z, OPEN=0 each,
open total 26). What is its note chain, what is its READY->LANDED latency, was it
first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [116, 1476] s, not a point, because this allocation
quotes no SEEN/READY second for git26 — only the filing instant (09:19:24Z, D) and the
hub flip window (09:43-09:44Z, B) bound it, with the landed commit (09:41:04Z, M)
splitting the upper half into commit->flip 116-176 s and the lower half into
filed->commit 1300 s. The landed commit (`fd663db`) carries the bytes and is blob-equal
to HEAD; no burst branch or renewal commit survives, so there is no candidate for the
READY sha at all. First-try is a bounded negative at row level on main (one landed
commit names the row); no FIX note is quoted in the chain. 1300 s of row life is
pre-done and its interior legs (claim, mirror, SEEN, READY) are NIC, so no split is
invented from neighbours. The lander took this row 10th in a sixteen-commit pass
spanning 43 s, with a 116-176 s flip leg that is 8-12% of row age.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:19:24Z (D, row-id decode `t_261213091924da6d14`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); no
  `burst/t_261213091924da6d14` ref survives in this clone, so there is no branch-tip
  candidate for the READY sha
- Renewal commit on branch: none — no burst branch survives for this row; no commit
  other than `fd663db` names the subject row id in `--all`
- Landed commit `fd663db`: 2026-12-13T09:41:04Z (M, committer 2026-12-13T04:41:04-05:00,
  parent `216b788`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:43-09:44Z (B, minute-precision wave
  window; no per-row second relayed)
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0 each, open total 26 (B)
- This study row filed: 2026-12-13T09:54:23Z (D, row-id decode `t_2612130954236dd8ac`)
- Sweep pass: 16 commits, 2026-12-13T09:40:36Z-09:41:19Z (M); this row 10th at 09:41:04Z
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (origin/main,
  committer 2026-12-13T04:55:43-05:00); wall freeze by `date -u` = 2026-12-13T09:58:00Z
  (measured this session before the commit)
- Scoped landed: the brief relays "23 landed since 09:27 (cycle280 BASE)" (B); no per-seat
  scoped number beyond that

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:19:24Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git26 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC | No `burst/t_261213091924da6d14` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `fd663db` (09:41:04Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Renewal commit on branch (same blob) | none — no burst branch survives; `git log --all --grep=t_261213091924da6d14` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `fd663db` (09:41:04Z) as the only commit naming the row | A renewal commit that was pruned before this clone's fetch would be invisible here |
| E7 | Landed commit = pushed tip | `fd663db0aecc3802c81e4fedd0edc36d1e6fe827`, committer 2026-12-13T09:41:04Z, parent `216b788`, author == committer, 1 file +341 -0, `studies/git26-wave279b-landing-1213.md`, ancestor of HEAD and of origin/main, blob `ae515727` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T09:43-09:44Z (B, minute window) | B | Flip window; filed->done [1416, 1476] s (D); commit->flip [116, 176] s (D) | The per-row second; the sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `fd663db`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213091924da6d14` = exactly 1 commit (`fd663db` on main/HEAD); no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the payload is a single 341-line study file | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here; no branch survives to check |
| E10 | Sweep neighbours in the same pass | `216b788` (git44, 09:41:00Z) -> `fd663db` (git26, 09:41:04Z) -> `6bbf0f9` (git23, 09:41:07Z); pass first `1f8a07b` (git45, 09:40:36Z), pass last `fdf552f` (git30, 09:41:19Z) | M | One lander pass landed sixteen rows in a consecutive parent chain: commits span 43 s, this row 10th in commit order | The hub flip order for the other fifteen (only the wave window is quoted); any per-seat speed (only this row's filing instant is known) |
| E11 | Zero-open probe + refill | probe 09:48Z OPEN=0, open total 26; this row filed 09:54:23Z | B + D | Seat zeroed; probe is minute-precision (09:48Z) and stable (OPEN=0); refill filed 09:54:23Z, ~383 s after the probe minute | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier; exact probe second is not quoted |
| E12 | Wave281 rule-1 adoption check | Subject payload is a landing study (fill19d), 341 lines, single file; this allocation quotes no claim/mirror/SEEN/READY seconds and no LANDED sha | B + A | Partial adoption: the landed commit, blob and done window are carried for git26; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 09:19:24Z -> 09:41:04Z | **1300** |
| landed commit -> hub LANDED (lower) | 09:41:04Z -> 09:43:00Z | **116** |
| landed commit -> hub LANDED (upper) | 09:41:04Z -> 09:44:00Z | **176** |
| filed -> hub LANDED (lower) | 09:19:24Z -> 09:43:00Z | **1416** |
| filed -> hub LANDED (upper) | 09:19:24Z -> 09:44:00Z | **1476** |
| READY -> LANDED (bracket) | (09:19:24Z, 09:41:04Z] -> 09:43-09:44Z | **[116, 1476]** |
| READY -> landed commit (bracket) | (09:19:24Z, 09:41:04Z] -> 09:41:04Z | **[0, 1300]** |
| sweep: git44 commit -> git26 commit | 09:41:00Z -> 09:41:04Z | **4** |
| sweep: git26 commit -> git23 commit | 09:41:04Z -> 09:41:07Z | **3** |
| sweep: git45 commit -> git26 commit | 09:40:36Z -> 09:41:04Z | **28** |
| pass span: first -> last commit | 09:40:36Z -> 09:41:19Z | **43** |
| hub LANDED (09:44) -> probe (minute) | 09:44:00Z -> 09:48Z | **~240** |
| probe (minute) -> this row filed | 09:48Z -> 09:54:23Z | **~383** |
| hub LANDED (09:44) -> this row filed | 09:44:00Z -> 09:54:23Z | **623** |

filed->commit is 1300 / 1476 = 88.1% of filed->LANDED (upper); commit->flip is 116-176 s.
READY is unquoted, so the 1476 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". No branch survives, so there is no branch-tip candidate to
collapse the bracket.

## Findings

1. **PASS-EQUIV holds for the landed squash: `fd663db` blob == HEAD blob for
   `studies/git26-wave279b-landing-1213.md` (`ae515727` both sides) and `fd663db`
   is an ancestor of HEAD/origin/main.** One commit on main names the subject row;
   what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [116, 1476] s, not a point — and wave279b's point
   discipline must not be borrowed for it.** This allocation quotes no SEEN/READY
   second for git26; wave279b quoted one (06:15:58Z) and got a point. Quoting one form
   for both waves, or borrowing wave279b's SEEN+READY for this row, would invent a
   number. The grade travels with the allocation line, not with the wave (E5, E8).
   Worse, no burst branch survives here, so there is not even a branch-tip candidate
   to narrow the bracket.

3. **No renewal commit exists for this row: `git log --all --grep=t_261213091924da6d14`
   returns exactly one commit, and no `burst/t_261213091924da6d14` ref survives.** Unlike
   a subject that carried a renewal commit with identical bytes on the burst branch,
   this row's single commit is both the only and the landed one. The lander took
   `fd663db` (09:41:04Z) with no sibling to compare. This is a measured instance of
   a row whose branch was pruned or never persisted, so the readiness half cannot be
   re-derived from git at all (E6, E7).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213091924da6d14`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit, or a retry inside a pruned branch, would
   be invisible here (E9).

5. **88.1% of row life is pre-commit and still unstamped in its interior.** filed->commit
   1300 s against commit->flip 116-176 s. Inside it sit claim (NIC, E2), mirror recovery
   (NIC, E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because
   `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation
   relays no claim/mirror/SEEN/READY second (E12).

6. **The lander landed this row 10th in a sixteen-commit pass spanning 43 s.**
   Parent chain `216b788` (git44, 09:41:00Z) -> `fd663db` (git26, 09:41:04Z) ->
   `6bbf0f9` (git23, 09:41:07Z); commits span 43 s. In a sweep, second-level lag
   differences measure pass position, not builder or lander speed (E10). git24's fill19c
   row (`b06ae75`, position 17) landed at 09:55:37Z, 14.5 min of flip lag after this
   row's commit.

7. **Zero->refill measured again, with a probe->filing leg of ~383 s.** Flip window
   09:43-09:44Z -> probe OPEN=0 at 09:48Z (~240 s) -> this fill19e row filed at
   09:54:23Z (~383 s after the probe minute, 623 s after the flip). The probe is
   minute-precision here, so the leg is a lower bound; a growing probe->filing leg is a
   queue alarm even when landings look instant (E11).

8. **The subject row is a landing study, not a kit build or a planner.** It landed a
   341-line study file (`studies/git26-wave279b-landing-1213.md`) in a single commit;
   the diff is +341 -0, one file. Its "build" is a study, and the freshness window
   applies to the study's own dated sources, not to the audited row's content (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last three waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for git26 (E5); the prior wave's git1 subject relays none either; wave267 quoted one that validates (05:58:41Z) and wave249 measured 0 of 20 honest. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on a non-resolving sha, green on `fd663db`. This wave adds a new failure mode: a row with no surviving branch has no candidate at all, so the test must assert "quoted sha resolves" and treat absence of a quote as a separate, reportable state rather than as a pass. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git26 (E12); the prior wave's git1 subject adopted none; wave267 adopted only the READY leg. 88.1% of row life is pre-commit (F5); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 1300 s vs 116-176 s (F2); on the prior wave's git1 subject 578 s vs 144 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. Where no branch survives, say so and widen the bracket honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Sixteen commits in 43 s, this row 10th in commit order (E10). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probe at 09:48Z (minute-precision), refill filed 09:54:23Z, ~383 s after the probe minute (E11); the probe is minute-precision here so the leg is a lower bound. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after four measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing or
never quoted; only the resolve+tree+row check makes the chain falsifiable in CI instead
of in studies. This wave adds a new failure mode to lesson 1's scope: a row with no
surviving branch has no candidate at all, so the test must assert "quoted sha resolves"
and treat absence of a quote as a separate, reportable state rather than as a pass.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done window and probe minute and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the bracket and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (1300 s,
  1476 s, 623 s) inherits that grade.
- No burst branch survives, so there is no candidate for the READY sha and no way to
  pin the kept tip; the bracket cannot be narrowed from git.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from a single minute-precision probe); no
  absolute board count is claimed.
- The subject row's content is a study file, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's
  own dated sources (S11).
- The pre-existing `opencode.json` modification is harness-written environment config
  outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19e brief allocation: git26 subject `t_261213091924da6d14` done in the 09:43-09:44Z wave; probe 09:48Z OPEN=0, open total 26; other open rows (burst fully recovered: 23 landed since 09:27 cycle280 BASE; 7 READY at 09:23 now landed; 18 BURST 404 mirror-pending at 09:23, 10+ now converted; git8 SL-PLAN landed 08:58:52Z) | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `fd663db0aecc3802c81e4fedd0edc36d1e6fe827` and sweep neighbours `216b788` (git44) .. `fdf552f` (git30); `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git26-wave279b-landing-1213.md` (blob `ae515727`) — the landed 341-line study (fill19d) | 2026-12-13 | tool (0d) | E7, E12, F8 |
| S4 | Sibling `studies/git26-wave279b-landing-1213.md` — same seat, prior wave, SEEN+READY point discipline and sweep-FIFO method | 2026-12-13 | tool (0d) | F2, lesson 2-3 |
| S5 | Sibling `studies/git50-wave279-landing-1213.md` — same wave family, bracket-vs-point discipline and renewal-commit candidate | 2026-12-13 | tool (0d) | F2, F3, lesson 1-3 |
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

studies/git26-wave281-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave281-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git26-wave281-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213091924da6d14 --oneline` (1 line: `fd663db` on main/HEAD); `git rev-parse fd663db:studies/git26-wave279b-landing-1213.md` == `git rev-parse HEAD:studies/git26-wave279b-landing-1213.md` (both `ae515727...`); `git merge-base --is-ancestor fd663db HEAD` (exit 0); `git merge-base --is-ancestor fd663db origin/main` (exit 0); `git for-each-ref | grep 261213091924` (empty — no burst branch survives)

## CHECK output (measured, not claimed; freeze `date -u` see below, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave281-landing-1213.md
35
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git26-wave281-landing-1213.md
# exit 0

$ git log --all --grep=t_261213091924da6d14 --oneline
fd663db SL-GOAL study git26-wave279b-landing-1213 [fill19d] (burst agent git26, row t_261213091924da6d14)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse fd663db:studies/git26-wave279b-landing-1213.md ; git rev-parse HEAD:studies/git26-wave279b-landing-1213.md
ae51572711daf699ed2db22c72fab348d81040f2
ae51572711daf699ed2db22c72fab348d81040f2
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor fd663db HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 68.91s (0:01:08)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130954236dd8ac` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `fd663db0aecc3802c81e4fedd0edc36d1e6fe827` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside
this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git26-wave281-landing-1213.md (new — this file only)
