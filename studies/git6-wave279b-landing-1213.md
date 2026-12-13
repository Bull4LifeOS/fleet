# git6 wave279b landing 1213: auditing my own fill19b row t_261213071735be5abf (the wave269 study) — filed 07:17:35Z, landed commit `8032dab` 09:11:27Z, done 09:15:24Z, READY->LANDED bracket [237, 7069] s (96.6% pre-commit), READY stanza sha `097b4e7a` is the payload's own stated freeze-HEAD and fails tree+row, 6th of 12 in the 09:11 fill19b sweep

Study date: 2026-12-13

Slug: `git6-wave279b-landing-1213` · Seat: git6 · This row: `t_261213091911b7432b` (SL-GOAL fill19d, cycle279b replacements; filed 2026-12-13T09:19:11Z by row-id decode) · Subject row: `t_261213071735be5abf` (SL-GOAL fill19b, cycle269 replacements; landing study; hub done 2026-12-13T09:15:24Z per this row's brief allocation) · Landed commit in clone: `8032dabe904d0f5cd0f54b973d2ef0d36fbfeac2` (git-measured this run; ancestor of HEAD/origin/main; blob `ec25fa54` equals HEAD's blob for `studies/git6-wave269-landing-1213.md`) · Payload landed by the subject row: `studies/git6-wave269-landing-1213.md` (the wave269 audit of the fill11b row `t_261213064633abb68c`, the SL-X S07 STUDY-note renewal) · READY sha candidate quoted in that payload's READY stanza: `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (resolves, ancestor of HEAD, but its tree lacks the payload path and its subject names a different row — fails 2 of 3 checks, and it is the payload's own stated freeze-HEAD)

FILES: studies/git6-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git6-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git6-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git29-wave279b-landing-1213.md` is a different seat's slug; the subject
payload `studies/git6-wave269-landing-1213.md` (blob `ec25fa54`) is the landed
work being audited, not a collision. The pre-existing harness `opencode.json`
modification was present before this row's first edit; it is outside this row's
brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git29-wave279b-landing-1213.md:23`
(the sibling fill19d study for seat git29). Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git6-wave279b-landing-1213.md` auditing seat
  git6's just-landed row `t_261213071735be5abf` (done 2026-12-13T09:15:24Z,
  zeroing the seat; leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each,
  open total 26-27): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Done-when: stand-down measured; evidence table with row ids
  + timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  blob-equality proof, sweep-position pricing and scored ranked lessons come
  from the sibling `studies/git29-wave279b-landing-1213.md` (2026-12-13, the
  fill19d study of the same sweep) and this seat's own prior cuts
  `studies/git6-wave269-landing-1213.md` (2026-12-13) and the payload's own
  cited lineage. Gaps only this file fills: (1) the subject row is itself the
  fill19b landing study, so the audit is meta-recursive one level deep and the
  payload audited is `studies/git6-wave269-landing-1213.md`, not a kit rule or
  a trading module; (2) the READY candidate `097b4e7a` is *the payload's own
  stated freeze-HEAD* (payload lines 109-110 quote it as "This worktree HEAD"),
  so it is a HEAD stamp by construction, not a row tip — it resolves and is an
  ancestor of HEAD but fails the tree check and the row check (subject names
  git2's row `t_261213071653cd48fc`), which reframes the five-wave "READY-sha red
  test" lesson: scanned blind it fails on every landing study; (3) git6's
  pre-commit share rose 91.4% on the fill11b row to 96.6% here, so the bracket
  widens on the same seat in the same day.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (origin/main
  `815c9aed1fe2e1d7b6a4684b5f010a133c84915a`; branch
  `burst/t_261213091911b7432b`). Git (tier M): landing commit `8032dab` (author
  == committer, 2026-12-13T09:11:27Z; parent `3c74b3f8`, 1 file, +329,
  `studies/git6-wave269-landing-1213.md`; blob `ec25fa54` equals HEAD's blob for
  that path; ancestor of HEAD and of origin/main; exactly one commit in `--all`
  names the subject row). Brief relays (tier B): subject done 09:15:24Z; leader
  zero-open probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total
  26-27. No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or hub READY second
  is quoted for this row, so those legs are NIC (ordering only). Intervals
  derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the
  full 09:10:30-09:12:30Z sweep window (resolve, parent chain, diff, blob
  equality, single-commit negative for FIX on main, READY-sha resolve/tree/row
  test on `097b4e7a`, branch-prune negative); (3) decode both row ids and compute
  every leg with stdlib `datetime`; (4) price sweep position (6th of 12 fill19b
  commits, chain interleaves git42's fill15b commit) and the cycle279b
  zero->refill cadence; (5) re-measure the payload's PASS-EQUIV claim for its
  own subject at this freeze and at origin/main's tip; (6) score the ranked
  fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite;
  (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->LANDED as a labelled bracket split into its two legs and the measured
  (failed, HEAD-stamp) READY candidate; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git6's subject row `t_261213071735be5abf` — the SL-GOAL fill19b row that
landed the wave269 study (`studies/git6-wave269-landing-1213.md`) — was flipped
done on the hub at 2026-12-13T09:15:24Z, zeroing the seat (leader probes
09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each, open total 26-27). What is its
note chain, what is its READY->LANDED latency, was it first-try or a FIX round,
and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [237, 7069] s, not a point and not a
candidate-collapsible bracket, because the only in-clone READY sha candidate
(`097b4e7a`, 07:26:05Z) resolves and is an ancestor of HEAD but fails 2 of the 3
checks (its tree lacks the payload path; its subject names git2's row
`t_261213071653cd48fc`) — and it is the payload's own stated freeze-HEAD, so it
is a HEAD stamp by construction, never a row tip. This allocation quotes no
hub SEEN/READY second — only the filing instant (07:17:35Z, D) and the hub flip
(09:15:24Z, B) bound it, with the landed commit (09:11:27Z, M) splitting the
upper half into commit->flip 237 s and the lower half into filed->commit 6832 s.
First-try is a bounded negative at row level on main (one landed commit names
the row). 96.6% of row life is pre-commit and its interior legs (claim, mirror,
SEEN, READY) are NIC, so no split is invented from neighbours. The ranked lesson
first = do first is a correction, not a repeat: the five-wave "scan every quoted
READY sha" test would run always-red on every landing study, because payload
READY stanzas quote freeze-HEAD stamps by construction.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:17:35Z (D, row-id decode
  `t_261213071735be5abf`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form
  `burst/supervisor.py:537-538`)
- READY note at/by/sha: candidate `097b4e7afc7ab51c49657ad9ad08011c1405d52b`
  quoted in the payload's READY stanza (line 318 of that file), commit date
  2026-12-13T07:26:05Z (M); resolves in-clone, is an ancestor of HEAD, but its
  tree does NOT carry `studies/git6-wave269-landing-1213.md` and its subject
  names a different row (`SL-F F-c13-one-goal-one-source`, git2's row
  `t_261213071653cd48fc`), so it fails the resolve+tree+row test (2 of 3) and is
  NOT adopted as a collapsing bound; the payload itself states that sha as its
  freeze-time worktree HEAD (payload lines 109-110), i.e. a HEAD stamp, not a
  row tip. No hub READY second or LANDED sha is quoted for this row (B/NIC).
  The landed commit `8032dab` (09:11:27Z) is the upper bound for READY.
- Landed commit `8032dabe904d0f5cd0f54b973d2ef0d36fbfeac2`:
  2026-12-13T09:11:27Z (M, committer 2026-12-13T04:11:27-05:00, parent measured
  this run)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:15:24Z (B)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z,
  OPEN=0 each, open total 26-27 (B)
- This study row filed: 2026-12-13T09:19:11Z (D, row-id decode
  `t_261213091911b7432b`)
- Sweep batch in the same pass: 12 fill19b commits 09:11:00Z-09:11:47Z on one
  consecutive chain (git42's fill15b commit `3535c0c` interleaved between git29
  and git7); git6 `8032dab` is 6th, +27 s after the first (`ddd8759`, git30)
  and +20 s after the 2nd (`9e985c2`, git29) (M)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (origin/main;
  wall freeze by `date -u` see §CHECK output)
- Payload's own freeze: 2026-12-13T08:43:08Z (A, payload §CHECK output line 287)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:35Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git6 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC; code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | candidate `097b4e7a` (07:26:05Z) quoted in the payload's READY stanza (line 318); no hub READY second quoted | A (sha) + M (resolve/ancestor) + NIC (hub seconds) | The landed payload names a READY sha for this row's branch, and that sha resolves and is an ancestor of HEAD; but it fails the tree check (no payload path) and the row check (subject names git2's row `t_261213071653cd48fc`), so it is a measured failure of the resolve+tree+row test, not a collapsing bound; the payload itself labels that sha its freeze-time worktree HEAD (lines 109-110) | Any READY instant or builder tip sha/bytes that would collapse the bracket; whether the builder used this sha at READY |
| E6 | Builder commits before READY | payload READY stanza (line 318) names branch `burst/t_261213071735be5abf` and sha `097b4e7a…` as "HEAD at this row's freeze"; that note lands in the follow-up commit carrying the file, so the line and the sha are never the same object — the structural pattern stated, not hidden | A (form) + M (sha resolve) + NIC (bytes on the builder's branch) | A builder commit existed before READY and was superseded by the landed commit; the READY sha it names is recorded and testable; the branch it names was pruned by landing (`git rev-parse burst/t_261213071735be5abf` -> fatal, exit 128) | Pre-landing commit seconds or diffs; whether the builder's bytes matched the landed bytes |
| E7 | Landed commit = pushed tip | `8032dabe904d0f5cd0f54b973d2ef0d36fbfeac2`, committer 2026-12-13T09:11:27Z, parent `3c74b3f8`, author == committer, 1 file +329, ancestor of HEAD and of origin/main, blob `ec25fa54` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes (NIC, E6) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T09:15:24Z | B | Flip instant; filed->done 7069 s (D); commit->flip 237 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `8032dabe`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213071735be5abf` = exactly 1 commit (`8032dabe` on main/HEAD); no FIX note relayed for this row | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep position in the 09:11 fill19b batch | 12 fill19b commits 09:11:00Z-09:11:47Z on one consecutive chain (git42's fill15b commit `3535c0c` interleaved after git29); git6 `8032dabe` 09:11:27Z is 6th, +27 s after the first (`ddd8759`, git30), +20 s after the 2nd (`9e985c2`, git29) | M | Lander pass position; second-level lag differences measure pass offset, not builder or lander speed | The hub flip order for the other commits in the batch (only git6's done second is quoted in this allocation) |
| E11 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; this row filed 09:19:11Z | B + D | Seat zeroed; probes at +63 s / +81 s / +98 s after the flip; refill filed +227 s after the flip, 129 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E12 | Wave240 rule-1 adoption check | This allocation quotes no claim/mirror/SEEN/hub-READY second and no LANDED sha for git6; the landed commit, blob and done second are carried; the READY sha is quoted only inside the payload's READY stanza and fails 2 of 3 checks (and is a HEAD stamp) | B + A | Partial adoption: the landed commit, blob and done second are carried for git6; the READY sha is present but fails 2 of 3 checks; claim/mirror/SEEN/hub-READY/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |
| E13 | Payload's PASS-EQUIV claim re-measured at this freeze | payload's subject blob claim `fa838ed` (its lines 302-304) holds at this worktree's HEAD (`git rev-parse HEAD:skills/superleader/references/self-improvement-retro.md` -> `fa838ed`); at origin/main's tip `815c9aed` the same path is `3fa421c8`, renewed at 2026-12-13T10:42:37Z by `7191fc5a` (git13, row `t_261213093133d8272b`) — after the payload's 08:43:08Z freeze | M + A | PASS-EQUIV is a freeze-time claim, not a durable one; a later audit re-measures it instead of inheriting it | Whether the renewal landed before or after the hub flip of that separate row (out of scope) |

## Derived intervals (stdlib `datetime` from E1-E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 07:17:35Z -> 09:11:27Z | **6832** |
| landed commit -> hub LANDED | 09:11:27Z -> 09:15:24Z | **237** |
| filed -> LANDED (total) | 07:17:35Z -> 09:15:24Z | **7069** (6832 + 237, identity closes) |
| READY -> LANDED (bracket) | (07:17:35Z, 09:11:27Z] -> 09:15:24Z | **[237, 7069]** |
| READY -> landed commit (bracket) | (07:17:35Z, 09:11:27Z] -> 09:11:27Z | **[0, 6832]** |
| Candidate READY -> LANDED (measured, NOT adopted) | 07:26:05Z -> 09:15:24Z | **6559** (fails tree+row checks; a HEAD stamp; reported as evidence, not a bound) |
| Candidate READY -> landed commit | 07:26:05Z -> 09:11:27Z | **6322** |
| sweep: git30 (first) -> git6 commit | 09:11:00Z -> 09:11:27Z | **27** |
| sweep: git29 (2nd) -> git6 commit | 09:11:07Z -> 09:11:27Z | **20** |
| sweep span (12 fill19b commits) | 09:11:00Z -> 09:11:47Z | **47** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:15:24Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **63 / 81 / 98** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z / 09:16:45Z -> 09:17:02Z | **18 / 17** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:11Z | **129** |
| LANDED -> this row filed | 09:15:24Z -> 09:19:11Z | **227** |

filed->commit is 6832 / 7069 = 96.6% of filed->LANDED; commit->flip is 237 /
7069 = 3.4%. READY is unquoted at the hub, so the 7069 s cannot be split into
claim/mirror/SEEN/READY legs; the only honest decomposition is the two measured
halves above, never pooled into one "READY-to-LANDED wait". The one in-clone
candidate sha `097b4e7a` (07:26:05Z) would give 6559 s, inside the bracket, but
it fails the tree and row checks and is the payload's own stated freeze-HEAD, so
it is recorded as a measured failure (E5, E6) and does NOT collapse the bracket.
Unlike git1's wave269 point and git29's wave279b ([226, 7019] s with a
tree+row failing candidate), this bracket's candidate is provably a HEAD stamp by
the payload's own words — a strictly stronger disproof of the "adopt any quoted
sha" habit.

## Findings

1. **PASS-EQUIV holds for the landed squash: `8032dabe` blob == HEAD blob for
   `studies/git6-wave269-landing-1213.md` (`ec25fa54` both sides) and `8032dabe`
   is an ancestor of HEAD/origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [237, 7069] s, and the candidate sha does
   NOT collapse it — it is a HEAD stamp, not a row tip.** The only in-clone
   READY sha candidate (`097b4e7a`, 07:26:05Z) resolves and is an ancestor of
   HEAD, but its tree lacks the payload path and its subject names a different
   row (git2's `t_261213071653cd48fc`), and the payload itself quotes that sha as
   "HEAD at this row's freeze" (E5, E6). This allocation quotes no hub
   SEEN/READY second for git6. The bracket is far wider than the payload's own
   subject bracket ([138, 1603] s) because 96.6% of row life is pre-commit (F3).

3. **96.6% of row life is pre-commit and still unstamped in its interior.**
   filed->commit 6832 s against commit->flip 237 s. Inside it sit claim (NIC,
   E2), mirror recovery (NIC, E3), SEEN (NIC, E4), READY (candidate fails, E5),
   build and pytest — none separable in this clone, because `notes_of` drops the
   event `at` (`burst/supervisor.py:102-106`) and this allocation relays no
   claim/mirror/SEEN/hub-READY second (E12). On this seat's own rows the
   pre-commit share rose from 91.4% on the fill11b row to 96.6% here in the same
   day.

4. **The subject row is a landing study, not a kit rule or a trading module, so
   its "build" is the wave269 audit file (+329 lines, 1 file) and the freshness
   window does not apply to its content as a dated fact.** The payload is
   `studies/git6-wave269-landing-1213.md`, which itself audited the fill11b row
   `t_261213064633abb68c` (the SL-X S07 STUDY-note renewal, +2/-2); the
   study-of-a-study chain is now two levels deep for this seat, and the only
   dated anchor for this leg is the landed commit second (M) (E7, E8).

5. **First-try is a bounded negative at row level on main.** Exactly one commit
   on main/HEAD names `t_261213071735be5abf`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:110`). A hub-side FIX note with no new commit
   would be invisible here (E9).

6. **The lander landed this row 6th in a twelve-commit fill19b batch spanning
   47 s, on one consecutive parent chain.** Commits `ddd8759` (git30, 09:11:00Z)
   -> `9e985c2` (git29, 09:11:07Z) -> `3535c0c` (git42, fill15b, 09:11:13Z) ->
   `e144a37` (git7) -> `76a4f7c` (git26) -> `3c74b3f` (git25) -> `8032dabe`
   (git6, 09:11:27Z) -> `edb905f` (git4) -> ... -> `e4e5559` (git21, 09:11:47Z);
   git6 is +27 s after the first and +20 s after the 2nd. In a sweep,
   second-level lag differences measure pass position, not builder or lander
   speed (E10); a foreign fill (git42's fill15b commit) interleaves the fill19b
   chain, so "the fill19b batch" is not a contiguous git range.

7. **Zero->refill measured again for cycle279b.** Flip 09:15:24Z -> probes
   OPEN=0 at +63 s / +81 s / +98 s -> this fill19d row filed at +227 s
   (129 s after probe 3). The probe->filing leg is the queue metric, independent
   of the subject row's life (E11). Probe cadence is 18 s + 17 s, the same
   tightened shape git29 recorded for the same sweep; probe offsets are shorter
   than the payload's own wave269 cycle (64/121/191 s) because the flip came
   later in the pass.

8. **The payload's PASS-EQUIV claim is freeze-time, not durable — re-measured
   here.** The payload's claim that its subject blob equals HEAD's blob
   (`fa838ed`, payload lines 302-304) still holds at this worktree's HEAD, but at
   origin/main's tip `815c9aed` that path is `3fa421c8`, renewed at 10:42:37Z by
   `7191fc5a` (git13, row `t_261213093133d8272b`) after the payload's 08:43:08Z
   freeze (E13). An audit inherits the claim's grade, not its conclusion: the
   blob-equality line must be re-run at the audit freeze, because the same path
   can be renewed by a later row in the same day (an S07 renewal, i.e. the
   repeated-fault theme of the payload's own subject landed again 2.5 h later).

9. **Wave240 rule 1 is still only partially adopted for git6, and the one READY
   sha that IS quoted is a HEAD stamp that fails the new resolve+tree+row test.**
   This is the fifth straight cycle git6's own row carries no
   claim/mirror/SEEN/hub-READY second and no LANDED sha (E12); the landed commit,
   blob and done second are carried, and the READY sha `097b4e7a` is quoted only
   inside the payload's READY stanza, fails 2 of 3 checks, and is stated by the
   payload to be the freeze-time HEAD. 96.6% of row life is pre-commit and
   cannot be split without those seconds.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), never users or a
release for its own sake; **M** = measurable for the next similar wave;
**D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — split the READY-sha check by source before building it: a brief-relayed hub READY sha must pass resolve+tree+row, while a payload READY stanza sha is a freeze-HEAD stamp by construction and must only resolve+be-ancestor, stamped "freeze-HEAD".** Wave279b's candidate `097b4e7a` is quoted *by the payload itself* as "HEAD at this row's freeze" (E5, E6), git29's wave279b candidate `a987ceb` fails the same two checks, and wave249 measured 0 of 20 honest — so the five-wave "scan every quoted sha and fail on tree+row" test would run red on *every* landing study forever, an always-red wall, not a red-then-green (S07). Build it with wave240 rule 1's relayed hub READY sha as its input: red on a freeze-HEAD stamp used as a row tip, green on the landed sha `8032dabe`. First testable step: assert resolve+tree+row only for allocation-relayed shas; assert resolve+ancestor+label for stanza shas. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the hub-READY/claim/mirror/LANDED-sha legs for git6 (E12). 96.6% of row life is pre-commit (F3); without those seconds it cannot be split, and lesson 1's check has no hub-side input to test. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->LANDED as a bracket when READY is unquoted, and split it at the landed commit: here [237, 7069] s with 237 s commit->flip vs 6832 s filed->commit (F2).** Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point or a borrowed point from another wave. This seat's own pre-commit share rose 91.4% -> 96.6% in one day (F3), so the bracket's shape, not its point, is the signal. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the chain interleave before any per-seat lag comparison.** Twelve fill19b commits in 47 s, this row 6th in commit order (E10), with git42's fill15b commit interleaved in the same parent chain — "the fill19b batch" is not a contiguous git range. A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count and cadence.** Probes at +63 s / +81 s / +98 s, refill filed 129 s after probe 3 (E11); cadence 18 s + 17 s. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |
| 6 (REJECTED) | **Quote READY->LANDED (7069 s) as "the wait" or a seat-speed signal for git6.** READY is effectively unquoted for this row (E5): filed->commit is 6832 s and bundles claim, mirror, build and pytest, and the commit->flip is only 237 s. The number prices backlog position and pre-commit work, not seat speed; quoting it as a point invites exactly the reading F2/F3 refute. | 3 | 3 | 5 | 2 | 2 | **13** |

**Winner: lesson 1 first — but corrected, not repeated: the READY-sha check must
be split by source before it is built, or it is an always-red wall.** Relaying
hub shas (lesson 2) is the zero-code half and is the prerequisite that gives the
check a green input; both ship together, check after relay. Scanned blind as the
last five waves proposed, the test would fail on every payload READY stanza —
`097b4e7a` and `a987ceb` both fail tree+row, by construction — so it would never
go green and would be switched off, the classic class-3 outcome. Lesson 6 is
rejected: its 7069 s invites exactly the seat-speed reading F2/F3 refute.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If
  the relay names a different row's second, the 7069 s total and the probe
  offsets inherit that bias; the landed commit second (M) is the only hard
  anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (6832 s, 7069 s, 227 s, 129 s) inherits that grade.
- No READY sha candidate that survives all three checks exists for this row
  (E5): `097b4e7a` resolves but fails tree and row and is the payload's stated
  freeze-HEAD; no `burst/t_261213071735be5abf` ref survives in this clone
  (`git rev-parse` -> fatal, exit 128). The bracket cannot be collapsed below
  [237, 7069] s from in-clone evidence.
- The 6832 s filed->commit leg bundles claim, mirror recovery, build and
  pytest; the split among those is not observable in-clone and is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible
  in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from three probes 18 s and 17 s
  apart); no absolute board count is claimed. No scoped landed count is quoted
  for cycle279b in this allocation.
- The subject row's content is a study file, not a dated fact, so no freshness
  window applies to it; the freshness check on this study file still applies to
  this study's own dated sources (S11).
- The 237 s commit->done lag inherits any uniform skew between the git and hub
  clocks.
- The candidate READY sha `097b4e7a` is agent-stated inside the landed blob
  (A-tier); if the payload's READY stanza is stale relative to the actual hub
  READY note, the 6559 s candidate leg inherits that bias. The tree and row
  failures are measured (M) and are not affected.
- Lesson 1's correction depends on the freeze-HEAD reading being structural, not
  accidental, for git6's row. It is stated by the payload itself (E5, E6) and
  matches the sibling's shape, but one stanza is one observation; the check
  should sample more stanzas before it makes the label mandatory.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git6 subject `t_261213071735be5abf` done 09:15:24Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; other open rows (BURST recovered, 10 BURST 404 remain claimed) | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `8032dabe904d0f5cd0f54b973d2ef0d36fbfeac2` and sweep neighbours `ddd8759` (git30, first) ... `e4e5559` (git21, last); `git show`/`cat-file`/blob replay this run at HEAD `c1d3673a` | 2026-12-13 | tool/git (0d) | E5, E7, E9, E10, F1, F3, F6 |
| S3 | Subject payload `studies/git6-wave269-landing-1213.md` (blob `ec25fa54`) — the landed wave269 audit of the fill11b row, +329 lines; its READY stanza (line 318) names branch `burst/t_261213071735be5abf` and sha `097b4e7afc7ab51c49657ad9ad08011c1405d52b`; its lines 109-110 state that sha as the freeze-time worktree HEAD; its freeze 08:43:08Z (line 287) | 2026-12-13 | tool (0d) | E5, E6, E8, E12, E13, F2, F4, lesson 1 |
| S4 | Sibling `studies/git29-wave279b-landing-1213.md` — the fill19d study of the same sweep for seat git29: bracket discipline, HEAD-stamp pattern, sweep-position pricing and the same absent study-door note | 2026-12-13 | tool (0d) | STUDY note, F2, lesson 1-3 |
| S5 | Payload's subject-row evidence: commit `b67b2ad1b63b6a65165e345d0aaaff627b0decb2` (07:10:58Z) and blob `fa838ed`; renewal commit `7191fc5a7a07d10a4fdac992792b6ae8b2360d51` (2026-12-13T10:42:37Z, git13, row `t_261213093133d8272b`) making the payload's blob-equality claim stale at origin/main's tip (`3fa421c8`) | 2026-12-13 | tool/git (0d) | E13, F8 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit `d5cdeba` | 2026-12-12 | tool (1d) | E2-E5 tiering, F3, Risks |
| S7 | `superleader/land_gate.py` `decide()` at line 110 — newest READY decides, FIX after it holds, READY sha prefix-match; last commit `2bc5454` | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit `8d95d45` | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit `ba08c52` | 2026-12-11 | method (2d) | E1, E11, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit `1a4a4c6` | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08); S11 is proven math, named and excluded per the
brief.

## FILES

studies/git6-wave279b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave279b-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git6-wave279b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213071735be5abf --oneline` (1 line: `8032dabe` on main/HEAD); `git rev-parse 8032dabe:studies/git6-wave269-landing-1213.md` == `git rev-parse HEAD:studies/git6-wave269-landing-1213.md` (both `ec25fa54`); `git merge-base --is-ancestor 8032dabe HEAD` (exit 0); same against `origin/main` (exit 0); `git cat-file -t 8032dabe` (commit); `git rev-parse burst/t_261213071735be5abf` (exit 128, expected — pruned); READY candidate `097b4e7a`: `git cat-file -t` resolves (commit), `git merge-base --is-ancestor 097b4e7a HEAD` exit 0, `git rev-parse 097b4e7a:studies/git6-wave269-landing-1213.md` fails (path absent, exit 128), `git show -s --format=%s 097b4e7a` names row `t_261213071653cd48fc`; sweep chain `ddd8759 -> 9e985c2 -> 3535c0c -> e144a37 -> 76a4f7c -> 3c74b3f -> 8032dabe -> edb905f` (each `^` measured)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T10:58:05Z, builder run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave279b-landing-1213.md
37
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git6-wave279b-landing-1213.md
studies/git6-wave279b-landing-1213.md: dated=16 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE line

$ git log --all --grep=t_261213071735be5abf --oneline
8032dab SL-GOAL study git6-wave269-landing-1213 [fill19b] (burst agent git6, row t_261213071735be5abf)
# one commit names the subject row; on main/HEAD

$ git rev-parse 8032dabe904d0f5cd0f54b973d2ef0d36fbfeac2:studies/git6-wave269-landing-1213.md ; git rev-parse HEAD:studies/git6-wave269-landing-1213.md
ec25fa5492b4c0af3e1d5d516c651ae5e208807b
ec25fa5492b4c0af3e1d5d516c651ae5e208807b
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 8032dabe904d0f5cd0f54b973d2ef0d36fbfeac2 HEAD ; echo exit=$? ; git merge-base --is-ancestor 8032dabe904d0f5cd0f54b973d2ef0d36fbfeac2 origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git rev-parse burst/t_261213071735be5abf ; echo exit=$?
fatal: ambiguous argument 'burst/t_261213071735be5abf': unknown revision or path not in the working tree.
branch_exit=128
# the row's branch was pruned by the landing; no tip to adopt as READY

$ git cat-file -t 097b4e7afc7ab51c49657ad9ad08011c1405d52b ; echo t_exit=$? ; git merge-base --is-ancestor 097b4e7afc7ab51c49657ad9ad08011c1405d52b HEAD ; echo anc_exit=$?
commit
t_exit=0
anc_exit=0

$ git rev-parse 097b4e7afc7ab51c49657ad9ad08011c1405d52b:studies/git6-wave269-landing-1213.md ; echo tree_exit=$?
fatal: path 'studies/git6-wave269-landing-1213.md' exists on disk, but not in '097b4e7afc7ab51c49657ad9ad08011c1405d52b'
tree_exit=128

$ git show -s --format='%ad %s' --date=iso-strict 097b4e7afc7ab51c49657ad9ad08011c1405d52b
2026-12-13T02:26:05-05:00 SL-F F-c13-one-goal-one-source (burst agent git2, row t_261213071653cd48fc)
# READY candidate fails tree (path absent) + row (names git2's row): 2 of 3

$ git rev-parse HEAD:skills/superleader/references/self-improvement-retro.md ; git rev-parse 815c9aed1fe2e1d7b6a4684b5f010a133c84915a:skills/superleader/references/self-improvement-retro.md
fa838eda21fd744657cefc535e765c4dbd1cefba
3fa421c80f222fce2ff7b2620547a5f83c67da8c
# payload's PASS-EQUIV holds at this HEAD, stale at origin/main's tip (E13)

$ git status --short
 M opencode.json
# pre-existing harness modification (outside this row's brief); only the studies file is added by this row

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 131.48s (0:02:11)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213091911b7432b` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git6-wave269-landing-1213.md` READY stanza and E6). The sha above is
this row's freeze-HEAD stamp, not a row tip, and is labelled as such per
lesson 1. Subject landed sha `8032dabe904d0f5cd0f54b973d2ef0d36fbfeac2`
(git-measured, ancestor of HEAD and of origin/main, blob-equal). Candidate READY
sha for the subject row `097b4e7afc7ab51c49657ad9ad08011c1405d52b` (resolves,
ancestor of HEAD, fails tree+row, freeze-HEAD stamp). The pre-existing
`opencode.json` modification (present before this row's first edit) is
harness-written environment config outside this row's brief; it is not staged —
commit by explicit `studies/` path only.

## FILES

studies/git6-wave279b-landing-1213.md (new — this file only)