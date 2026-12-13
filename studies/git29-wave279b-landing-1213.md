# git29 wave279b landing 1213: auditing my own fill19b row t_261213071754da153f (the wave269 study) — filed 07:17:54Z, landed commit `9e985c2` 09:11:07Z, done 09:14:53Z, READY sha candidate `a987ceb` fails tree+row -> READY->LANDED bracket [226, 7019] s (226 s commit->done / 6793 s filed->commit, 96.8% pre-commit), 2nd of 12 in the 09:11 fill19b batch, first-try in the bounded sense (1 landed commit names the row)

Study date: 2026-12-13

Slug: `git29-wave279b-landing-1213` · Seat: git29 · This row: `t_26121309192501bb09` (SL-GOAL fill19d, cycle279b replacements; filed 2026-12-13T09:19:25Z by row-id decode) · Subject row: `t_261213071754da153f` (SL-GOAL fill19b, cycle269 replacements; landing study; hub done 2026-12-13T09:14:53Z per this row's brief allocation) · Landed commit in clone: `9e985c249cf65f6b30460057be22d7870d9ea285` (git-measured this run; ancestor of HEAD/origin/main; blob `6fccba2e` equals HEAD's blob for `studies/git29-wave269-landing-1213.md`) · Payload landed by the subject row: `studies/git29-wave269-landing-1213.md` (the wave269 audit of the fill11b row `t_261213063846788246`) · READY sha candidate quoted in that payload's READY stanza: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (resolves, ancestor of HEAD, but its tree lacks the payload path and its subject names a different row — fails 2 of 3 checks)

FILES: studies/git29-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git29-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git29-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git1-wave279b-landing-1213.md` is a different seat's slug; the subject
payload `studies/git29-wave269-landing-1213.md` (blob `6fccba2e`) is the landed
work being audited, not a collision. The pre-existing harness `opencode.json`
modification was present before this row's first edit; it is outside this row's
brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git29-wave269-landing-1213.md:23`
and `studies/git29-wave267-landing-1212.md:39`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git29-wave279b-landing-1213.md` auditing seat
  git29's just-landed row `t_261213071754da153f` (done 2026-12-13T09:14:53Z,
  zeroing the seat; leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each,
  open total 26-27): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Done-when: stand-down measured; evidence table with row ids
  + timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  blob-equality proof, sweep-position pricing and scored ranked lessons come
  from the sibling `studies/git1-wave279b-landing-1213.md` (none exists yet for
  this wave, so the in-wave template is `studies/git29-wave269-landing-1213.md`,
  2026-12-13) and this seat's own prior cuts `studies/git29-wave269-landing-1213.md`
  (2026-12-13) and `studies/git29-wave267-landing-1212.md` (2026-12-13).
  Gaps only this file fills: (1) the subject row is itself the fill19b landing
  study, so the audit is meta-recursive one level deeper than wave269 — the payload
  audited is `studies/git29-wave269-landing-1213.md`, not a kit rule or a trading
  module; (2) a READY sha candidate `a987ceb` does exist in-clone for this row
  (quoted in the payload's READY stanza) but it fails 2 of 3 checks (tree lacks
  the payload path; subject names a different row), so the bracket is NOT
  collapsible and the candidate is recorded as a measured failure rather than
  adopted; (3) 96.8% of row life (6793/7019 s) is pre-commit, worse than
  wave269's 87.9%, so the "wait" is even more pre-commit here.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `54a964446865cf0a7ba4823a8cdfa460013de2ac` (origin/main, committer
  2026-12-13). Git (tier M): landing commit `9e985c2` (author == committer,
  2026-12-13T09:11:07Z; parent `ddd87594256f69dfaad585c1ea758ab2fdad55f0`,
  1 file, +347, `studies/git29-wave269-landing-1213.md`; blob `6fccba2e` equals
  HEAD's blob for that path; ancestor of HEAD/origin/main; exactly one commit in
  `--all` names the subject row id). Brief relays (tier B): subject done
  09:14:53Z; leader zero-open probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0
  each, open total 26-27; scoped landed not quoted for cycle279b. No
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second is quoted for
  this row, so those legs are NIC (ordering only). Intervals derived with stdlib
  `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  sweep neighbours (resolve, parent chain, diff, blob equality, single-commit
  negative for FIX on main, READY-sha resolve/tree/row test on `a987ceb`);
  (3) decode both row ids and compute every leg with stdlib `datetime`;
  (4) price sweep position (2nd of 12 in the 09:11 fill19b batch) and the
  cycle279b zero->refill cadence; (5) score the ranked fleet lessons;
  (6) run the brief CHECK, the freshness tool and the full suite;
  (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED as a labelled bracket split into its two legs and the
  measured (failed) READY candidate; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git29's subject row `t_261213071754da153f` — the SL-GOAL fill19b row that
landed the wave269 study (`studies/git29-wave269-landing-1213.md`) — was
flipped done on the hub at 2026-12-13T09:14:53Z, zeroing the seat (leader
probes 09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each, open total 26-27).
What is its note chain, what is its READY->LANDED latency, was it first-try or a
FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [226, 7019] s, not a point and not even a
candidate-collapsible bracket, because the only in-clone READY sha candidate
(`a987ceb`, quoted in the payload's READY stanza) fails 2 of 3 checks (tree
lacks the payload path; subject names a different row) and this allocation
quotes no SEEN/READY second — only the filing instant (07:17:54Z, D) and the
hub flip (09:14:53Z, B) bound it, with the landed commit (09:11:07Z, M)
splitting the upper half into commit->flip 226 s and the lower half into
filed->commit 6793 s. First-try is a bounded negative at row level on main
(one landed commit names the row). 96.8% of row life is pre-commit and its
interior legs (claim, mirror, SEEN, READY) are NIC, so no split is invented
from neighbours.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:17:54Z (D, row-id decode
  `t_261213071754da153f`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form
  `burst/supervisor.py:537-538`)
- READY note at/by/sha: candidate `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
  quoted in the payload's READY stanza (A-tier, from the landed blob), commit
  date 2026-12-13T08:11:14Z (M); resolves in-clone, is an ancestor of HEAD,
  but its tree does NOT carry `studies/git29-wave269-landing-1213.md` and its
  subject names a different row (`git1` rebrief `t_261213074928218180`), so it
  fails the resolve+tree+row test (2 of 3) and is NOT adopted as a collapsing
  bound. No hub READY second or LANDED sha is quoted for this row (B/NIC).
  The landed commit `9e985c2` (09:11:07Z) is the upper bound for READY.
- Landed commit `9e985c2`: 2026-12-13T09:11:07Z (M, committer
  2026-12-13T04:11:07-05:00, parent measured this run)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:14:53Z (B)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z,
  OPEN=0 each, open total 26-27 (B)
- This study row filed: 2026-12-13T09:19:25Z (D, row-id decode
  `t_26121309192501bb09`)
- Sweep batch in the same pass: 12 fill19b commits 09:11:00Z-09:11:47Z; git29
  `9e985c2` is 2nd, +7 s after the first (`ddd87594`, git30) (M)
- This worktree HEAD: `54a964446865cf0a7ba4823a8cdfa460013de2ac`
  (origin/main); wall freeze by `date -u` see §CHECK output
- Candidate READY commit `a987ceb`: 2026-12-13T08:11:14Z (M) — resolves,
  ancestor of HEAD, subject `SL-GOAL rebrief git1-cycle272-landing [rebrief1]`
  (row `t_261213074928218180`), tree lacks the payload path

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:54Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git29 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | candidate `a987ceb` (08:11:14Z) quoted in the payload's READY stanza; no hub READY second or LANDED sha quoted | A (sha) + M (resolve/ancestor) + NIC (hub seconds) | The landed payload names a READY sha for this row's branch, and that sha resolves and is an ancestor of HEAD; but it fails the tree check (no payload path) and the row check (subject names `git1` rebrief row `t_261213074928218180`), so it is a measured failure of the resolve+tree+row test, not a collapsing bound | Any READY instant or builder tip sha/bytes that would collapse the bracket; whether the builder actually used this sha at READY |
| E6 | Builder commits before READY | `studies/git29-wave269-landing-1213.md` READY stanza (line 334 of that file, 2026-12-13) names branch `burst/t_261213071754da153f` and sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (that note lands in the follow-up commit carrying the file, so the line and the sha are never the same object — the structural pattern stated, not hidden) | A (form) + M (sha resolve) + NIC (bytes on the builder's branch) | A builder commit existed before READY and was superseded by the landed commit; the READY sha it names is recorded and testable | Pre-landing commit seconds or diffs; whether the builder's bytes matched the landed bytes |
| E7 | Landed commit = pushed tip | `9e985c249cf65f6b30460057be22d7870d9ea285`, committer 2026-12-13T09:11:07Z, parent measured this run, author == committer, 1 file +347, ancestor of HEAD and of origin/main, blob `6fccba2e` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-rebase bytes (NIC, E6) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T09:14:53Z | B | Flip instant; filed->done 7019 s (D); commit->flip 226 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `9e985c2`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213071754da153f` = exactly 1 commit (`9e985c2` on main/HEAD); no FIX note relayed for this row | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep position in the 09:11 fill19b batch | 12 fill19b commits 09:11:00Z-09:11:47Z; git29 `9e985c2` 09:11:07Z is 2nd, +7 s after the first (`ddd87594`, git30) | M | Lander pass position; second-level lag differences measure pass offset, not builder or lander speed | The hub flip order for the other commits in the batch (only git29's done second is quoted in this allocation) |
| E11 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; this row filed 09:19:25Z | B + D | Seat zeroed; probes at +94 s / +112 s / +129 s after the flip; refill filed +272 s after the flip, 143 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E12 | Wave240 rule-1 adoption check | This allocation quotes no claim/mirror/SEEN/READY second and no LANDED sha for git29; the landed commit, blob and done second are carried; the READY sha is quoted only inside the payload's READY stanza | B + A | Partial adoption: the landed commit, blob and done second are carried for git29; the READY sha is present but fails 2 of 3 checks; claim/mirror/SEEN/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 07:17:54Z -> 09:11:07Z | **6793** |
| landed commit -> hub LANDED | 09:11:07Z -> 09:14:53Z | **226** |
| filed -> LANDED (total) | 07:17:54Z -> 09:14:53Z | **7019** (6793 + 226, identity closes) |
| READY -> LANDED (bracket) | (07:17:54Z, 09:11:07Z] -> 09:14:53Z | **[226, 7019]** |
| READY -> landed commit (bracket) | (07:17:54Z, 09:11:07Z] -> 09:11:07Z | **[0, 6793]** |
| Candidate READY -> LANDED (measured, NOT adopted) | 08:11:14Z -> 09:14:53Z | **3819** (fails tree+row checks; reported as evidence, not a bound) |
| Candidate READY -> landed commit | 08:11:14Z -> 09:11:07Z | **3593** |
| sweep: git30 (first) -> git29 commit | 09:11:00Z -> 09:11:07Z | **7** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:14:53Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **94 / 112 / 129** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z / 09:16:45Z -> 09:17:02Z | **18 / 17** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:25Z | **143** |
| LANDED -> this row filed | 09:14:53Z -> 09:19:25Z | **272** |

filed->commit is 6793 / 7019 = 96.8% of filed->LANDED; commit->flip is 226 / 7019 = 3.2%.
READY is unquoted, so the 7019 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The one in-clone candidate sha `a987ceb` (08:11:14Z) would
give 3819 s, inside the bracket, but it fails the tree and row checks, so it is
recorded as a measured failure (E5) and does NOT collapse the bracket. Unlike
git1's wave269 ([144, 722] s with a branch-tip candidate) and this seat's own
wave269 ([146, 1205] s with no candidate), this bracket has a candidate that
resolves but fails the other two checks — a strictly stronger disproof.

## Findings

1. **PASS-EQUIV holds for the landed squash: `9e985c2` blob == HEAD blob for
   `studies/git29-wave269-landing-1213.md` (`6fccba2e` both sides) and
   `9e985c2` is an ancestor of HEAD/origin/main.** One commit on main names the
   subject row; what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [226, 7019] s, and the candidate sha does
   NOT collapse it.** The only in-clone READY sha candidate (`a987ceb`, 08:11:14Z)
   resolves and is an ancestor of HEAD, but its tree lacks the payload path and
   its subject names a different row, so it fails 2 of 3 checks (E5). This
   allocation quotes no SEEN/READY second for git29. The bracket is strictly wider
   than this seat's wave269 ([146, 1205] s) because 96.8% of row life is
   pre-commit (F3).

3. **96.8% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 6793 s against commit->flip 226 s. Inside it sit claim (NIC,
   E2), mirror recovery (NIC, E3), SEEN (NIC, E4), READY (candidate fails, E5),
   build and pytest — none separable in this clone, because `notes_of` drops the
   event `at` (`burst/supervisor.py:102-106`) and this allocation relays no
   claim/mirror/SEEN/READY second (E12).

4. **The subject row is a landing study, not a kit rule or a trading module, so
   its "build" is the wave269 audit file (+347 lines, 1 file) and the
   freshness window does not apply to its content as a dated fact.** The payload
   is `studies/git29-wave269-landing-1213.md`, which itself audited the fill11b
   row `t_261213063846788246`; the study-of-a-study chain is now two levels
   deep, and the only dated anchor is the landed commit second (M) (E7, E8).

5. **First-try is a bounded negative at row level on main.** Exactly one commit
   on main/HEAD names `t_261213071754da153f`; the brief chain names no FIX
   note, consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:110`). A hub-side FIX note with no new commit
   would be invisible here (E9).

6. **The lander landed this row 2nd in a twelve-commit fill19b batch spanning
   47 s.** Commits `ddd87594` (git30, 09:11:00Z) -> `9e985c2` (git29,
   09:11:07Z) -> ... -> `e4e5559` (git21, 09:11:47Z); git29 is +7 s after
   the first. In a sweep, second-level lag differences measure pass position,
   not builder or lander speed (E10).

7. **Zero->refill measured again for cycle279b.** Flip 09:14:53Z -> probes
   OPEN=0 at +94 s / +112 s / +129 s -> this fill19d row filed at +272 s
   (143 s after probe 3). The probe->filing leg is the queue metric,
   independent of the subject row's life (E11). Probe cadence tightened to
   18 s + 17 s (vs 57 s + 70 s in cycle269).

8. **Wave240 rule 1 is still only partially adopted for git29, and the one
   READY sha that IS quoted fails the new resolve+tree+row test.** This is the
   fourth straight cycle git29's own row carries no claim/mirror/SEEN/READY
   second and no LANDED sha (E12); the landed commit, blob and done second are
   carried, and the READY sha `a987ceb` is quoted only inside the payload's
   READY stanza and fails 2 of 3 checks. 96.8% of row life is pre-commit and
   cannot be split without those seconds.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), never users or a
release for its own sake; **M** = measurable for the next similar wave;
**D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last four waves ranked but none built: scan every brief-relayed and payload-quoted READY sha and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave's candidate `a987ceb` resolves and is an ancestor of HEAD but fails the tree check (no payload path) and the row check (subject names `git1` rebrief row `t_261213074928218180`) — exactly the fault lesson 1 targets, now measured rather than asserted. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `a987ceb`, green on `9e985c2`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git29 (E12); wave269 git1 adopted only the landed commit/bpecified legs. 96.8% of row life is pre-commit (F3); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->LANDED as a bracket when READY is unquoted, and split it at the landed commit: here [226, 7019] s with 226 s commit->flip vs 6793 s filed->commit (F2).** Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point or a borrowed point from another wave. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Twelve fill19b commits in 47 s, this row 2nd in commit order (E10). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count and cadence.** Probes at +94 s / +112 s / +129 s, refill filed 143 s after probe 3 (E11); three probes 18 s and 17 s apart instead of two. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant; tightening cadence is itself a signal. | 3 | 4 | 5 | 5 | 4 | **21** |
| 6 (REJECTED) | **Quote READY->LANDED (7019 s) as "the wait" or a seat-speed signal for git29.** READY is effectively unquoted for this row (E5): filed->commit is 6793 s and bundles claim, mirror, build and pytest, and the commit->flip is only 226 s. The number prices backlog position and pre-commit work, not seat speed; quoting it as a point invites exactly the reading F2/F3 refute. | 3 | 3 | 5 | 2 | 2 | **13** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after four measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing
or that names a different row; only the resolve+tree+row check makes the chain
falsifiable in CI instead of in studies. Lesson 2 is the zero-code half and should
ship with the next brief regardless. Lesson 6 is rejected: its 7019 s invites exactly
the seat-speed reading F2/F3 refute.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 7019 s total and the probe offsets
  inherit that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (6793 s, 7019 s, 272 s, 143 s) inherits that grade.
- No READY sha candidate that survives all three checks exists for this row (E5):
  `a987ceb` resolves but fails tree and row; no `burst/t_261213071754da153f` ref
  survives in this clone. The bracket cannot be collapsed below [226, 7019] s
  from in-clone evidence.
- The 6793 s filed->commit leg bundles claim, mirror recovery, build and pytest;
  the split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible
  in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from three probes 18 s and 17 s
  apart); no absolute board count is claimed. No scoped landed count is quoted
  for cycle279b in this allocation.
- The subject row's content is a study file, not a dated fact, so no freshness
  window applies to it; the freshness check on this study file still applies to
  the study's own dated sources (S11).
- The 226 s commit->done lag inherits any uniform skew between the git and hub
  clocks.
- The candidate READY sha `a987ceb` is agent-stated inside the landed blob (A-tier);
  if the payload's READY stanza is stale relative to the actual hub READY note,
  the 3819 s candidate leg inherits that bias. The tree and row failures are
  measured (M) and are not affected.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git29 subject `t_261213071754da153f` done 09:14:53Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; other open rows (BURST fully recovered, 10 BURST 404 remain claimed) | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `9e985c249cf65f6b30460057be22d7870d9ea285` and sweep neighbours `ddd87594` (git30, first in batch) ... `e4e5559` (git21, last); `git show`/`cat-file`/blob replay this run at HEAD `54a9644` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git29-wave269-landing-1213.md` (blob `6fccba2e`) — the landed wave269 audit of the fill11b row, +347 lines; its READY stanza (line 334) names branch `burst/t_261213071754da153f` and sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` | 2026-12-13 | tool (0d) | E5, E6, E12, F4 |
| S4 | Sibling `studies/git29-wave269-landing-1213.md` — this seat's prior cut: bracket discipline, sha-hygiene scan and sweep-position pricing | 2026-12-13 | tool (0d) | F2, lesson 1-3 |
| S5 | Sibling `studies/git29-wave267-landing-1212.md` — this seat's earlier cut: stamp-valid point legs, cohort table, probe cadence and the straight cycles of READY-sha NIC | 2026-12-13 | tool (0d) | F2, F5, F8, lesson 2 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F3, Risks |
| S7 | `superleader/land_gate.py` `decide()` at line 110 — newest READY decides, FIX after it holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` and `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commits 2026-12-11 / 2026-12-13 | 2026-12-13 | method (2d) | E1, E11, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |
| S12 | Candidate READY commit `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` — resolves, ancestor of HEAD, subject `SL-GOAL rebrief git1-cycle272-landing [rebrief1]` (row `t_261213074928218180`), tree lacks `studies/git29-wave269-landing-1213.md`; `git cat-file -t`/`rev-parse`/`merge-base --is-ancestor` measured this run | 2026-12-13 | tool/git (0d) | E5, E6, F2, lesson 1 |

Dated tally: S1-S10, S12 = 12 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08); S11 is proven math, named and excluded per
the brief.

## FILES

studies/git29-wave279b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave279b-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git29-wave279b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213071754da153f --oneline` (1 line: `9e985c2` on main/HEAD); `git rev-parse 9e985c2:studies/git29-wave269-landing-1213.md` == `git rev-parse HEAD:studies/git29-wave269-landing-1213.md` (both `6fccba2e...`); `git merge-base --is-ancestor 9e985c2 HEAD` (exit 0); `git cat-file -t 9e985c2` (resolves, exit 0); no `burst/t_261213071754da153f` ref survives in this clone (exit 1 on rev-parse, expected); READY candidate `a987ceb`: `git cat-file -t` resolves (commit), `git merge-base --is-ancestor a987ceb HEAD` exit 0, `git rev-parse a987ceb:studies/git29-wave269-landing-1213.md` fails (path absent), `git show -s --format=%s a987ceb` names row `t_261213074928218180`

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T09:35:49Z, builder run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave279b-landing-1213.md
37
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git29-wave279b-landing-1213.md
studies/git29-wave279b-landing-1213.md: dated=20 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE line

$ git log --all --grep=t_261213071754da153f --oneline
9e985c2 SL-GOAL study git29-wave269-landing-1213 [fill19b] (burst agent git29, row t_261213071754da153f)

$ git rev-parse 9e985c2:studies/git29-wave269-landing-1213.md ; git rev-parse HEAD:studies/git29-wave269-landing-1213.md
6fccba2ebace925f539bceaa8535cc7e8fae5707
6fccba2ebace925f539bceaa8535cc7e8fae5707

$ git merge-base --is-ancestor 9e985c2 HEAD ; echo exit=$?
exit=0

$ git cat-file -t 9e985c2
commit

$ git rev-parse burst/t_261213071754da153f ; echo exit=$?
exit=128

$ git cat-file -t a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c ; git merge-base --is-ancestor a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c HEAD ; echo ancestor_exit=$?
commit
ancestor_exit=0

$ git rev-parse a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c:studies/git29-wave269-landing-1213.md ; echo exit=$?
exit=128

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 86.55s (0:01:26)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121309192501bb09` @ `54a964446865cf0a7ba4823a8cdfa460013de2ac`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git29-wave269-landing-1213.md` F3). Subject landed sha
`9e985c249cf65f6b30460057be22d7870d9ea285` (git-measured, ancestor of HEAD
and of origin/main, blob-equal). Candidate READY sha for the subject row
`a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (resolves, ancestor of HEAD, but
fails tree+row checks). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config
outside this row's brief; it is not staged — commit by explicit `studies/` path
only.

## FILES

studies/git29-wave279b-landing-1213.md (new — this file only)