# git6 wave293 landing 1213: auditing my own SL-C row t_2612131131359014d6 (RESTART-MIDTURN rule 17 re-verification) — filed 11:31:35Z, landed commit `c9a9870` 12:26:08Z, hub done 12:28:57Z, READY->LANDED bracket [169, 3442] s (95.1% pre-commit), no READY sha quoted (NIC), 4th of 7 in the 12:25:51-12:26:22Z fill19n sweep, first-try at row level (one landed commit)

Study date: 2026-12-13

Slug: `git6-wave293-landing-1213` · Seat: git6 · This row: `t_261213123912a4d426` (SL-GOAL fill19n, cycle293 replacements; filed 2026-12-13T12:39:12Z by row-id decode) · Subject row: `t_2612131131359014d6` (SL-C c-restart-midturn; landing study; hub done 2026-12-13T12:28:57Z per this row's brief allocation) · Landed commit in clone: `c9a9870b5e0327aa453a273be34f604b585d549e` (git-measured this run; ancestor of HEAD/origin/main; blob `89ec0fc2` equals HEAD's blob for `skills/superleader/references/loop.md`) · Payload landed by the subject row: the STUDY note inside `skills/superleader/references/loop.md` (replacing the previous row's note `t_261213093127b48182`'s note, 4 insertions / 4 deletions; rule 17, its marker, its Why line and its checklist line byte-identical) · Pin test: `tests/test_exam_restart_midturn_loop.py` (5 passed)

FILES: studies/git6-wave293-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git6-wave293-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git6-wave293-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git29-wave279b-landing-1213.md:23`
and `studies/git6-wave279b-landing-1213.md`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git6-wave293-landing-1213.md` auditing seat
  git6's just-landed row `t_2612131131359014d6` (done 2026-12-13T12:28:57Z,
  zeroing the seat): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Done-when: stand-down measured; evidence table with row ids
  + timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  bracket discipline, sweep-position pricing and scored ranked lessons come from
  the sibling fill19d studies `studies/git6-wave279b-landing-1213.md` and
  `studies/git29-wave279b-landing-1213.md` (2026-12-13) and this seat's own
  prior cuts. Gaps only this file fills: (1) the subject row is an SL-C content
  row, not a study row, and its landed commit changed only the STUDY note in
  `skills/superleader/references/loop.md` (4 insertions / 4 deletions), so the
  "build" is a note renewal on an already-landed rule (P4 precedent,
  `tests/test_reference_conflicts_1210.py:189,192`); (2) no READY sha candidate
  is quoted anywhere for this row (no in-clone candidate, no hub tool), so the
  bracket cannot be collapsed and stays [169, 3442] s — a second, independent
  observation of the "no quoted READY sha" case; (3) the row is the 4th of 7 in
  a 31 s sweep, and the sweep interleaves three different fill cohorts (fill19f
  SL-F, fill19i, fill19g) on one parent chain, so "the fill19n batch" is not a
  contiguous git range by cohort.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (origin/main same; branch
  `burst/t_261213123912a4d426`). Git (tier M): landed commit `c9a9870`
  (author == committer, 2026-12-13T12:26:08Z; parent `b261191`, 1 file, +4/-4,
  `skills/superleader/references/loop.md`; blob `89ec0fc2` equals HEAD's blob for
  that path; ancestor of HEAD and of origin/main; exactly one commit in `--all`
  names the subject row; row's branch `burst/t_2612131131359014d6` pruned,
  `git rev-parse` exit 128). Brief relays (tier B): subject done 12:28:57Z.
  No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or hub READY second is
  quoted for this row, so those legs are NIC (ordering only). Intervals derived
  with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  the full 12:25:51-12:26:22Z sweep window (resolve, parent chain, diff, blob
  equality, single-commit negative for FIX on main, branch-prune negative,
  pin-test replay); (3) decode both row ids and compute every leg with stdlib
  `datetime`; (4) price sweep position (4th of 7, +17 s after the first) and
  the commit->done cadence; (5) score the ranked fleet lessons; (6) run the
  brief CHECK, the freshness tool and the full suite; (7) commit only this file
  by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->LANDED as a labelled bracket split into its two legs; ranked conclusion
  first = do first; only this file added; full suite green.

## Question

Seat git6's subject row `t_2612131131359014d6` — the SL-C c-restart-midturn row
that re-verified rule 17 in `skills/superleader/references/loop.md` — was flipped
done on the hub at 2026-12-13T12:28:57Z, zeroing the seat. What is its note
chain, what is its READY->LANDED latency, was it first-try or a FIX round, and
what does this land teach the fleet?

Answer: READY->LANDED is a bracket [169, 3442] s, not a point and not a
collapsible bracket, because no READY sha candidate is quoted anywhere for this
row (no in-clone candidate, no hub tool, no allocation relay) — the only legs
measured are the filing instant (11:31:35Z, D) and the landed commit
(12:26:08Z, M) and the hub flip (12:28:57Z, B), with the landed commit
splitting the upper half into commit->flip 169 s and the lower half into
filed->commit 3273 s. First-try is a bounded negative at row level on main (one
landed commit names the row). The row's "build" is a 4/4 note renewal on an
already-landed rule, so the lander's commit->flip leg (169 s) is the only
lander-speed signal and the 95.1% pre-commit share prices how long the builder's
note renewal took, not lander speed. The ranked lesson first = do first is a
correction, not a repeat: an SL-C row whose payload is a note renewal must not
be read as "the rule changed" — the rule, marker, Why line and checklist line
are byte-identical across seven landings and the pin test (5 passed) is the
evidence, not the commit diff.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T11:31:35Z (D, row-id decode
  `t_2612131131359014d6`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form
  `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds and no sha quoted for this row (B/NIC;
  allocation quotes none; no in-clone candidate; no hub tool). The landed commit
  `c9a9870` (12:26:08Z) is the upper bound for READY.
- Landed commit `c9a9870b5e0327aa453a273be34f604b585d549e`:
  2026-12-13T12:26:08Z (M, committer 2026-12-13T07:26:08-05:00, parent
  measured this run)
- Subject hub LANDED note / `done_at`: 2026-12-13T12:28:57Z (B)
- This study row filed: 2026-12-13T12:39:12Z (D, row-id decode
  `t_261213123912a4d426`)
- Sweep batch in the same pass: 7 commits 12:25:51Z-12:26:22Z on one
  consecutive chain; subject `c9a9870` is 4th, +17 s after the first
  (`044df38`, git2, SL-F) and +5 s after the 3rd (`b261191`, git28, fill19i)
  (M)
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (origin/main
  same; wall freeze by `date -u` see §CHECK output)
- Payload's own freeze: the landed commit's study note records the pin test
  `tests/test_exam_restart_midturn_loop.py` 5 passed in 0.06 s and the full
  suite green at 5094 passed, 4 skipped, 312 xfailed in 92.00 s (A, inside the
  landed blob)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T11:31:35Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git6 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC; code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds and no sha quoted for this row | B/NIC | Ordering only; the landed commit `c9a9870` (12:26:08Z) is the upper bound for READY | Any READY instant, builder tip sha/bytes, or collapsing bound; whether the builder used any particular sha at READY |
| E6 | Builder commits before READY | none quoted; the landed commit is the only commit naming the row | M (single commit) + NIC (pre-landing commits) | Bounded negative at row level on main: one landed commit names the row | Pre-landing commit seconds or diffs; whether the builder's bytes matched the landed bytes |
| E7 | Landed commit = pushed tip | `c9a9870b5e0327aa453a273be34f604b585d549e`, committer 2026-12-13T12:26:08Z, parent `b261191`, author == committer, 1 file +4/-4, ancestor of HEAD and of origin/main, blob `89ec0fc2` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes (NIC, E6) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T12:28:57Z | B | Flip instant; filed->done 3442 s (D); commit->flip 169 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone commit carrying the change is `c9a9870`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612131131359014d6` = exactly 1 commit (`c9a9870` on main/HEAD); no FIX note relayed for this row | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep position in the 12:25:51-12:26:22Z fill19n batch | 7 commits on one consecutive chain (git2 SL-F `044df38` 12:25:51Z -> git25 fill19i `c22ee3e` 12:25:54Z -> git28 fill19i `b261191` 12:26:03Z -> git6 SL-C `c9a9870` 12:26:08Z -> git21 fill19i `9bf334b` 12:26:13Z -> git29 fill19g `925602e` 12:26:18Z -> git26 fill19g `ef888a7` 12:26:22Z); subject 4th, +17 s after the first, +5 s after the 3rd | M | Lander pass position; second-level lag differences measure pass offset, not builder or lander speed | The hub flip order for the other commits in the batch (only git6's done second is quoted in this allocation) |
| E11 | Branch pruned by landing | `git rev-parse burst/t_2612131131359014d6` -> fatal, exit 128 | M | The row's branch tip is gone; no post-READY tip to adopt as READY | Whether the builder's pre-landing bytes matched the landed bytes |
| E12 | Pin test at landing | `tests/test_exam_restart_midturn_loop.py`: 5 passed in 0.06 s (per the landed note) | A (quoted) + M (re-run this run: 5 passed in 0.13 s) | The rule 17 wording, marker, Why line and checklist line satisfy the pin test at landing and now | Whether a different wording would also pass; whether the rule itself is the right rule (out of scope) |
| E13 | Rule 17 content stability | Rule 17, marker, Why line and checklist line byte-identical across seven landings (`8cce8dc`, `e86303c`, `029d793`, `4b5d5ae`, `081d929`, `8e7094f`, `3c230d1`) per the landed note; last content change to those four lines was `ace45ac` | A (quoted) + M (verified this run: rule 17 at line 56, marker at 55, Why at 57, checklist at 109; numbers sequential 1-17) | The row changed only the STUDY note, not the rule; the pin test's evidence is the wording, not this commit's diff | Whether an earlier landing changed the rule in a way the pin test would not catch (out of scope) |
| E14 | Wave240 rule-1 adoption check | This allocation quotes no claim/mirror/SEEN/hub-READY second and no LANDED sha for git6; the landed commit, blob and done second are carried | B + A | Partial adoption: the landed commit, blob and done second are carried for git6; claim/mirror/SEEN/hub-READY/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 11:31:35Z -> 12:26:08Z | **3273** |
| landed commit -> hub LANDED | 12:26:08Z -> 12:28:57Z | **169** |
| filed -> LANDED (total) | 11:31:35Z -> 12:28:57Z | **3442** (3273 + 169, identity closes) |
| READY -> LANDED (bracket) | (11:31:35Z, 12:26:08Z] -> 12:28:57Z | **[169, 3442]** |
| READY -> landed commit (bracket) | (11:31:35Z, 12:26:08Z] -> 12:26:08Z | **[0, 3273]** |
| sweep: git2 (first) -> git6 commit | 12:25:51Z -> 12:26:08Z | **17** |
| sweep: git28 (3rd) -> git6 commit | 12:26:03Z -> 12:26:08Z | **5** |
| sweep: git6 -> git21 (5th) | 12:26:08Z -> 12:26:13Z | **5** |
| sweep span (7 fill19n commits) | 12:25:51Z -> 12:26:22Z | **31** |
| LANDED -> this row filed | 12:28:57Z -> 12:39:12Z | **615** |

filed->commit is 3273 / 3442 = 95.1% of filed->LANDED; commit->flip is 169 /
3442 = 4.9%. READY is unquoted for this row (E5), so the 3442 s cannot be
split into claim/mirror/SEEN/READY legs; the only honest decomposition is the
two measured halves above, never pooled into one "READY-to-LANDED wait". No
READY sha candidate exists to collapse the bracket (unlike the wave279b rows,
which carried one candidate that failed tree+row checks); here there is no
candidate at all, so the bracket stays [169, 3442] s from in-clone evidence.

## Findings

1. **PASS-EQUIV holds for the landed squash: `c9a9870` blob == HEAD blob for
   `skills/superleader/references/loop.md` (`89ec0fc2` both sides) and `c9a9870`
   is an ancestor of HEAD/origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E7, E8). The row's content
   change is +4/-4 on the STUDY note only; rule 17, its marker, its Why line
   and its checklist line are untouched by this commit.

2. **READY->LANDED is a bracket here [169, 3442] s, and there is no candidate
   sha to collapse it.** This allocation quotes no hub SEEN/READY second and no
   READY sha for git6 (E5, E14); no in-clone candidate resolves; the row's
   branch was pruned (E11). The bracket is reported as a bracket, never as a
   pooled point or a borrowed point from another wave (lesson 3).

3. **95.1% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 3273 s against commit->flip 169 s. Inside it sit claim (NIC,
   E2), mirror recovery (NIC, E3), SEEN (NIC, E4), READY (NIC, E5), build and
   pytest — none separable in this clone, because `notes_of` drops the event
   `at` (`burst/supervisor.py:102-106`) and this allocation relays no
   claim/mirror/SEEN/hub-READY second (E14). On this seat's own rows the
   pre-commit share was 96.6% on the wave279b row; here 95.1%.

4. **The subject row is an SL-C content row, not a study row, and its "build"
   is a 4/4 note renewal on an already-landed rule.** The commit changed only
   the STUDY note in `loop.md` (4 insertions / 4 deletions); rule 17 (line 56),
   its marker (line 55), its Why line (line 57) and its checklist line (line 109)
   are byte-identical across seven landings (E13). The pin test
   `tests/test_exam_restart_midturn_loop.py` passes (5 passed) and is the
   evidence for the rule, not this commit's diff. The "previous attempt on this
   row added a planner brief outside the brief's FILES" line in the note records
   a prior over-reach that this attempt corrected (S03 discipline).

5. **First-try is a bounded negative at row level on main.** Exactly one commit
   on main/HEAD names `t_2612131131359014d6`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:110`). A hub-side FIX note with no new commit
   would be invisible here (F5).

6. **The lander landed this row 4th in a seven-commit fill19n batch spanning
   31 s, on one consecutive parent chain.** Commits `044df38` (git2, SL-F,
   12:25:51Z) -> `c22ee3e` (git25, fill19i) -> `b261191` (git28, fill19i) ->
   `c9a9870` (git6, SL-C, 12:26:08Z) -> `9bf334b` (git21, fill19i) ->
   `925602e` (git29, fill19g) -> `ef888a7` (git26, fill19g); subject is +17 s
   after the first and +5 s after the 3rd. The batch interleaves three different
   fill cohorts (SL-F, fill19i, fill19g) on one parent chain, so "the fill19n
   batch" is not a contiguous git range by cohort — a seat's seconds-level lag
   in a sweep is its pass offset until proven otherwise (lesson 4).

7. **The commit->done leg is 169 s, the lander-speed signal for this row.**
   Unlike the wave279b rows whose commit->flip legs were 237 s (git6) and
   similar, here 169 s. In a sweep, this leg measures lander pass position plus
   flip drain, not builder speed (F6). The 95.1% pre-commit share prices the
   builder's note-renewal work.

8. **Wave240 rule 1 is still only partially adopted for git6.** This is the
   sixth straight cycle git6's own row carries no claim/mirror/SEEN/hub-READY
   second and no LANDED sha (E14); the landed commit, blob and done second are
   carried, and 95.1% of row life is pre-commit and cannot be split without those
   seconds. The note's own record (5 passed pin test, 5094 passed suite) is
   A-tier and re-measured green this run (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), never users or a
release for its own sake; **M** = measurable for the next similar wave;
**D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — an SL-C row whose payload is a note renewal must not be read as "the rule changed": the rule, marker, Why line and checklist line are byte-identical across seven landings and the pin test (5 passed) is the evidence, not the commit diff.** This row's commit is 4 insertions / 4 deletions, all in the STUDY note; rule 17 (line 56), marker (55), Why (57), checklist (109) are unchanged (E13). A reviewer scanning only the diff would conclude "nothing changed" and reject a legitimate landing, or worse, re-edit the rule and break the pin test. First testable step: for any SL-C row whose landed diff touches only a STUDY note, assert the pin test still passes and the rule lines are byte-identical to the parent; fail the landing only if the pin test fails, never on "diff is too small". | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the hub-READY/claim/mirror/LANDED-sha legs for git6 (E14). 95.1% of row life is pre-commit (F3); without those seconds it cannot be split, and lesson 1's check has no hub-side input to test. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->LANDED as a bracket when READY is unquoted, and split it at the landed commit: here [169, 3442] s with 169 s commit->flip vs 3273 s filed->commit (F2).** Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point or a borrowed point from another wave. This is the second git6 row in a row with no quoted READY sha, so the bracket, not a point, is the honest report. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the chain interleave before any per-seat lag comparison.** Seven fill19n commits in 31 s, this row 4th in commit order (E10), with three different fill cohorts (SL-F, fill19i, fill19g) interleaved on one parent chain — "the fill19n batch" is not a contiguous git range by cohort. A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track commit->done as the lander-speed signal, and its sweep position.** 169 s here (E8, E10) against 237 s on the wave279b git6 row; the leg measures lander pass + flip drain, not builder speed, and must be read against sweep position, not in isolation. | 3 | 4 | 5 | 5 | 4 | **21** |
| 6 (REJECTED) | **Quote READY->LANDED (3442 s) as "the wait" or a seat-speed signal for git6.** READY is unquoted for this row (E5) and the row is a note renewal: filed->commit is 3273 s and bundles claim, mirror, build and pytest, and the commit->flip is only 169 s. The number prices backlog position and pre-commit work, not seat speed; quoting it as a point invites exactly the reading F2/F3 refute. | 3 | 3 | 5 | 2 | 2 | **13** |

**Winner: lesson 1 first — an SL-C note-renewal row must be judged on its pin
test, not on its diff size.** Relaying hub seconds (lesson 2) is the zero-code
half and is the prerequisite that gives any check a green input; both ship
together, check after relay. Lesson 6 is rejected: its 3442 s invites exactly
the seat-speed reading F2/F3 refute.

## Risks

- The done second and open total are brief-relayed (B-tier). If the relay names
  a different row's second, the 3442 s total and the 169 s commit->done leg
  inherit that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (3273 s, 3442 s, 615 s) inherits that grade.
- No READY sha candidate exists for this row (E5): none quoted, none in-clone,
  branch pruned (E11). The bracket cannot be collapsed below [169, 3442] s
  from in-clone evidence.
- The 3273 s filed->commit leg bundles claim, mirror recovery, build and
  pytest; the split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible
  in-clone (F5).
- Open counts are B-tier; no absolute board count is claimed. No scoped landed
  count is quoted for cycle293 in this allocation.
- The row's content is a note renewal, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to this
  study's own dated sources (S11).
- The 169 s commit->done lag inherits any uniform skew between the git and hub
  clocks.
- Lesson 1's correction depends on the note-renewal reading being structural, not
  accidental, for this row. It is stated by the note itself (E13) and matches
  the seven-landing chain, but one row is one observation; the check should
  sample more SL-C rows before it makes the rule mandatory.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19n brief allocation: git6 subject `t_2612131131359014d6` done 12:28:57Z; other open rows (20 BURST-404 mirror-pending, 7 landings since 12:18 cycle292 BASE, 0 blocked git) | 2026-12-13 | data (0d) | E8, E10, E14 |
| S2 | Landed commit `c9a9870b5e0327aa453a273be34f604b585d549e` and sweep neighbours `044df38` (git2) ... `ef888a7` (git26); `git show`/`cat-file`/blob replay this run at HEAD `85043774` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, E11, F1, F6 |
| S3 | Subject payload `skills/superleader/references/loop.md` (blob `89ec0fc2`) — the landed SL-C row's STUDY note renewal, +4/-4; rule 17 (line 56), marker (55), Why (57), checklist (109); pin test 5 passed in 0.06 s; suite green 5094 passed, 4 skipped, 312 xfailed in 92.00 s | 2026-12-13 | tool (0d) | E5, E6, E12, E13, F4 |
| S4 | Sibling `studies/git6-wave279b-landing-1213.md` — the fill19d study of the same seat's wave279b row: bracket discipline, HEAD-stamp pattern, sweep-position pricing and the same absent study-door note | 2026-12-13 | tool (0d) | STUDY note, F2, lesson 1-3 |
| S5 | Sibling `studies/git29-wave279b-landing-1213.md` — the fill19d study of the same sweep for seat git29: bracket discipline, HEAD-stamp pattern, sweep-position pricing | 2026-12-13 | tool (0d) | STUDY note, F2, lesson 1-3 |
| S6 | `tests/test_exam_restart_midturn_loop.py` — the pin test for rule 17 (marker directly above rule, wait for open turn, restart only after close, never cut a working turn, no exam/private source, one checklist line, sequential 1-17); last commit `2026-12-10` | 2026-12-10 | tool (3d) | E12, E13, F4, lesson 1 |
| S7 | `tests/test_reference_conflicts_1210.py` — P4 already-landed-row precedent (lines 189, 192); last commit `2026-12-10` | 2026-12-10 | tool (3d) | E13, F4, BEST |
| S8 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit `2026-12-12` | 2026-12-12 | tool (1d) | E2-E5 tiering, F3, Risks |
| S9 | `superleader/land_gate.py` `decide()` at line 110 — newest READY decides, FIX after it holds, READY sha prefix-match; last commit `2026-12-09` | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit `2026-12-11` | 2026-12-11 | method (2d) | E1, E14, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit `2026-12-10` | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per the
brief.

## FILES

studies/git6-wave293-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave293-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git6-wave293-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612131131359014d6 --oneline` (1 line: `c9a9870` on main/HEAD); `git rev-parse c9a9870:skills/superleader/references/loop.md` == `git rev-parse HEAD:skills/superleader/references/loop.md` (both `89ec0fc2`); `git merge-base --is-ancestor c9a9870 HEAD` (exit 0); same against `origin/main` (exit 0); `git cat-file -t c9a9870` (commit); `git rev-parse burst/t_2612131131359014d6` (exit 128, expected — pruned); pin test `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` (5 passed); sweep chain `044df38 -> c22ee3e -> b261191 -> c9a9870 -> 9bf334b -> 925602e -> ef888a7` (each `^` measured)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-14T04:45:34Z, builder run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave293-landing-1213.md
30

$ python3 tools/study_freshness_check.py studies/git6-wave293-landing-1213.md
studies/git6-wave293-landing-1213.md: dated=20 oldest=2026-12-09 reference=2026-12-13
# exit 0, no STALE line

$ git log --all --grep=t_2612131131359014d6 --oneline
c9a9870 SL-C c-restart-midturn: wait for an open turn to close before restarting a seat (burst agent git6, row t_2612131131359014d6)

$ git rev-parse c9a9870b5e0327aa453a273be34f604b585d549e:skills/superleader/references/loop.md ; git rev-parse HEAD:skills/superleader/references/loop.md
89ec0fc2a482337d38c6c5fd9c79ff3ba94b8453
89ec0fc2a482337d38c6c5fd9c79ff3ba94b8453

$ git merge-base --is-ancestor c9a9870b5e0327aa453a273be34f604b585d549e HEAD ; echo exit=$? ; git merge-base --is-ancestor c9a9870b5e0327aa453a273be34f604b585d549e origin/main ; echo exit=$?
exit=0
exit=0

$ git rev-parse burst/t_2612131131359014d6 ; echo exit=$?
fatal: ambiguous argument 'burst/t_2612131131359014d6': unknown revision or path not in the working tree.
exit=128

$ python3 -m pytest -q tests/test_exam_restart_midturn_loop.py
5 passed in 0.13s

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 113.70s (0:01:53)
```

## READY

READY: branch `burst/t_261213123912a4d426` @ `85043774f992d791be604dd5b67044fc5c8bef9a`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git6-wave269-landing-1213.md` READY stanza and E6). The sha above is
this row's freeze-HEAD stamp, not a row tip, and is labelled as such per
lesson 1. Subject landed sha `c9a9870b5e0327aa453a273be34f604b585d549e`
(git-measured, ancestor of HEAD and of origin/main, blob-equal). No READY sha
candidate exists for the subject row (none quoted, none in-clone, branch
pruned). The pre-existing `opencode.json` modification (present before this
row's first edit) is harness-written environment config outside this row's
brief; it is not staged — commit by explicit `studies/` path only.