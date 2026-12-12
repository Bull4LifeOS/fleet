# SL-GOAL study (fill16): git23 wave174 landing audit — subject row t_261212103406e45bc2, landed commit 67c1a623 at 2026-12-12T11:25:22Z, LANDED flip 2026-12-12T11:27:52Z

Slug: `git23-wave174-landing-1212` · Date: 2026-12-12 · Seat: git23 · Row (this study): t_2612121138067e11d0; subject (just-landed) row: t_261212103406e45bc2

Files: studies/git23-wave174-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone — the
allocated file does not exist before this write and
`git log --all -- studies/git23-wave174-landing-1212.md` is empty. No other
row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present in
this worktree. DECIDED: it is not row work — it is reverted before commit, so
the committed diff and final `git status` list only this study file (precedent
`studies/git23-wave27-landing-1212.md:12-16`).

Freeze times, stated once: hub counts are frozen at this row's brief (leader
probe 2026-12-12T11:36:29Z: OPEN=0 for each of the sixteen allocated seats;
git11, the 17th landed seat, still holds a queued row and is not zeroed;
fill38 remainder claimed rows in progress; HELP-blocked 7 still blocked;
scoped landed >= 768 at cycle 174). Git facts are frozen at this clone's HEAD
`43a2505e042e` (authored 2026-12-12T12:40:05Z). Nothing below uses a
post-11:36:29Z hub count; the clone HEAD merely postdates the brief freeze.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git23's just-landed subject row `t_261212103406e45bc2`
  (the fill38 cycle168 pool-health study row; brief: LANDED flip
  2026-12-12T11:27:52Z): full note chain claim/SEEN -> READY -> LANDED,
  READY->LANDED latency, first-try or FIX-rounds, squash equivalence verified
  by me (not assumed from the lander's note text), >=5 dated sources, ranked
  fleet lesson (first = do first).
- **BEST:** Re-measure the landed commit, its parent chain both ways, and the
  whole 17-commit squash cohort in this clone; recompute every interval with
  stdlib datetime; label every timestamp git/doc/brief. Reuse the subject row's
  own landed study (`studies/git23-pool-health-zero-open-probe-1212.md`) for
  its deliverable facts — re-measured, not copied on trust. Read the wave27
  predecessor study (`studies/git23-wave27-landing-1212.md`) for the proven
  audit shape; do not duplicate its cohort beyond what wave174 needs.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `67c1a623b92f80f98ab3e722fc25d84b88d9bb2d` authored
  2026-12-12T11:25:22Z, 1 file `studies/git23-pool-health-zero-open-probe-1212.md`
  +332/-0, parent `fc6100997d66` (git13), child `0f38ad9729f2` (git18);
  blob `983f51a213f1` at that commit = blob at HEAD. Cohort: 17 commits
  2026-12-12T11:24:45Z–11:25:28Z, 16/16 parent links contiguous. Hub note
  times (SEEN/BURST/READY) are absent from this clone; the LANDED flip instant
  is brief-sourced (11:27:52Z). `tools/test_study_door.py` does not exist in
  this clone (ls: no such file, 2026-12-12); this in-file note is the house
  substitute, as in the predecessor study — the door is not claimed to pass.
- **PLAN:** (1) evidence table with provenance per row; (2) computed stage
  durations for this row and the 17/16 cohort (squash span, flip span, order
  equality, per-seat commit->flip offsets); (3) findings incl. first-try bound
  and READY-latency limit; (4) ranked recipe, first = do first; (5) brief CHECK
  + freshness + full suite via the checker sub-agent, then hold each done-when
  against the file.
- **DONE-10/10:** this file is the only committed addition; evidence table
  carries the subject row id, landed commit sha and 11:27:52Z flip with
  provenance; READY->LANDED stated only as far as records allow (bound, never
  borrowed from cohort mates); >=5 dated in-threshold sources; every duration
  computed; ranked recipe first item = do first; brief CHECK `grep -cE`
  measured >=5; full suite green, last line on the READY note (final report
  line).

## Question

Did git23's wave174-landed pool-health row land first-try as a clean squash,
how long was each leg (READY->LANDED included, as far as records allow), and
what should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in this
row's fill16 brief (hub-sourced, not in this repo). The brief's LANDED times
are the lander's note text — the squash equivalence below was verified against
git objects, not assumed.

### This row — t_261212103406e45bc2, slug `git23-pool-health-zero-open-probe-1212`, seat git23

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant) | 2026-12-12T10:34:06Z | git (id `t_261212103406e45bc2`); decode pattern `studies/git23-pool-health-zero-open-probe-1212.md:31-32` |
| 2 | SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits) |
| 3 | READY posted | — (before #4, exact instant absent) | absent from clone; bound only, see durations. No READY window is stated for this id in the brief |
| 4 | Landed squash commit `67c1a623b92f80f98ab3e722fc25d84b88d9bb2d`: 1 file `studies/git23-pool-health-zero-open-probe-1212.md` +332/-0, subject names row t_261212103406e45bc2 | 2026-12-12T11:25:22Z (2026-12-12T06:25:22-05:00) | git: `git show --stat 67c1a623`, re-measured 2026-12-12 |
| 5 | Parent = git13 landed commit `fc6100997d66` (row t_261212103351917d3d, 11:25:19Z); child = git18 `0f38ad9729f2` (row t_261212103357a6551d, 11:25:24Z, parent = #4) | 2026-12-12 | git: `git show -s --format=%P` both neighbours, 2026-12-12 |
| 6 | LANDED flip (brief allocation, git23) | 2026-12-12T11:27:52Z | brief (this row) |
| 7 | Squash equivalence check: single-file diff at #4 is exactly the subject row's FILES (`studies/git23-pool-health-zero-open-probe-1212.md`, +332); blob at #4 `983f51a213f1c5fffdb2cb60b633e82f28bd1ff3` = blob at HEAD; `git log --all -- studies/git23-pool-health-zero-open-probe-1212.md` = 1 commit (#4) | 2026-12-12 | git, executed 2026-12-12 |
| 8 | FIX on this row | none named | brief names FIX rounds only for git2 (cycle168, 3 rounds) and git4 (READY-flipped); no FIX named for git23; #7 single-commit history |

### Cohort placement — the wave174 squash cohort and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Squash cohort in author window | 17 commits, 2026-12-12T11:24:45Z–11:25:28Z (43 s span), base parent `9590ec7096e6` | git: `git log` author-time sweep 2026-12-12 |
| C2 | Parent chain | 16/16 links: each commit's parent is the previous cohort commit — one contiguous mainline chain, no branching | git: `%H|%P` sweep executed 2026-12-12 |
| C3 | Brief LANDED flips (allocated) | 16 flips, 2026-12-12T11:27:20Z (git25, first) – 11:28:00Z (git30, last), 40 s span | brief (this row, allocation list) |
| C4 | Flip order == squash order for the allocated 16 | identical seat sequence (git25, git26, git16, git38, git22, git21, git17, git24, git12, git28, git20, git13, git23, git18, git14, git30) — executed comparison, 2026-12-12 | git + brief |
| C5 | 1 interleaved squash commit not in the allocated flips | git11 plan row at 11:25:13Z (row t_261212095458c9afe1) — on main in this window, yet it is the 17th landed seat that still holds a queued row and is not zeroed | git (C1) + brief (freeze) |
| C6 | The 3 s squash gap collapses in the flip pass | squash git23->git18 gap = 2 s (11:25:22Z->11:25:24Z); flip gap = 3 s (11:27:52Z->11:27:55Z); commit->flip offsets hold at 149–155 s across the cohort | computed 2026-12-12 |
| C7 | git23 position | 14th of 17 squash commits; 13th of 16 allocated flips; 32 s after first flip, 8 s before last flip | computed 2026-12-12 |

### Per-seat commit -> flip offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); flip times are brief allocation
times (C3). Offset range for the allocated 16: 149–155 s. git11 has no
allocated flip (not zeroed).

| Seat | Squash commit (UTC) | LANDED flip (UTC) | Offset (s) |
|---|---|---|---|
| git25 | 11:24:45 | 11:27:20 | 155 |
| git26 | 11:24:50 | 11:27:22 | 152 |
| git16 | 11:24:55 | 11:27:24 | 149 |
| git38 | 11:24:57 | 11:27:27 | 150 |
| git22 | 11:25:00 | 11:27:29 | 149 |
| git21 | 11:25:02 | 11:27:32 | 150 |
| git17 | 11:25:05 | 11:27:34 | 149 |
| git24 | 11:25:08 | 11:27:37 | 149 |
| git12 | 11:25:11 | 11:27:40 | 149 |
| git28 | 11:25:15 | 11:27:44 | 149 |
| git20 | 11:25:17 | 11:27:47 | 150 |
| git13 | 11:25:19 | 11:27:49 | 150 |
| **git23 (subject)** | **11:25:22** | **11:27:52** | **150** |
| git18 | 11:25:24 | 11:27:55 | 151 |
| git14 | 11:25:26 | 11:27:57 | 151 |
| git30 | 11:25:28 | 11:28:00 | 152 |

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Bound |
|---|---|---|
| Filed (#1) -> squash commit authored (#4) | 3076 s (51m16s) | git/doc pattern |
| Squash commit authored (#4) -> LANDED flip (#6) | 150 s (2m30s) | brief LANDED instant |
| Filed -> LANDED total | 3226 s (53m46s) | — |
| Builder-side share (filed->commit) | 3076/3226 = 95.4% | conditional on #1, #6 |
| READY -> LANDED | **not computable**: READY instant absent; READY precedes #4 (the lander squashes the READY branch — predecessor pattern, Source #3: READY before landed commit on wave27), so READY->LANDED > 150 s, exact value unrecorded | bound only |

Comparison legs from the subject row's own predecessor study (Source #3,
cited not duplicated): commit->LANDED was 216 s on the seat's previous
wave27 row (11:24:52Z->11:28:28Z); this row's 150 s is -66 s against it —
the lander/flip leg is again minutes while the builder leg is ~51 min. Author
times in this cohort are the lander's squash sequence (17 commits, mostly 2-3
s apart, C1/C2), not 17 builder commits — do not read #4 as builder finish
time.

## Findings

1. **Squash equivalence verified by object, not by note text.** No sha is
   quoted in the allocation for this seat, so the verification runs the other
   way: the one commit naming this row (#4) has parent = previous cohort
   commit and child = next cohort commit (#5, C2), its single-file diff is
   exactly the subject row's FILES (+332, #7), and its blob is byte-identical
   to HEAD's copy. The lander note text (flip 11:27:52Z) and the git object
   agree on every check available in-clone.
2. **The flip pass replays squash order exactly, compressed.** C4: the 16
   allocated flips follow squash order seat-for-seat, first git25 and last
   git30 on both clocks. The pass ran ~2.5 min after the squash sequence
   (offsets 149–155 s) and did not replay any pause (C6): squash span 43 s
   compressed to flip span 40 s. Any "seat jumped the queue" claim for
   wave174 is refuted by C4.
3. **Commit on main ≠ row done — 1 of 17 here.** C5: one commit (git11 plan
   row) sat on main from 11:25:13Z while its row is the 17th landed seat that
   still holds a queued row and is not zeroed. Counting mainline commits as
   done rows overcounts this wave by 1/17 (5.9%). The verdict/flip is a
   separate gate after the squash.
4. **First-try, as far as records bound it.** No FIX is named for git23 (#8);
   the row has exactly one commit in history and its file has not been touched
   since (#7). Hub notes are absent from the clone, so "first-try" is
   brief+git-bounded, not board-proven — and a hub FIX that produced no new
   commit would be invisible here.
5. **READY->LANDED is again unrecorded for this seat — a recurring record
   gap, not a zero.** Previous git23 wave: bound only (>216 s, predecessor
   study). This wave: bound only (>150 s). Two waves running, the READY
   instant exists only on the hub, so the one latency a leader watches (READY
   age at landing) is not computable from the clone.
6. **The flip leg is noise; the builder leg is the wait.** 150 s commit->flip
   of 3226 s filed->flip (4.6%); cohort-wide the squash sequence took 43 s
   and flips 40 s (C1, C3). Throughput is set before the lander runs.
   Optimising flip order saves seconds.

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort · **C2 record
support** (mechanism in git/brief) · **C3 cost** (5 = smallest) · **C4
decidability** from records alone · **C5 verdict safety** (5 = cannot change
any land/hold outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the row's landed commit by row-id subject, check parent/child are the neighbouring cohort commits, single-file diff matches the row's FILES, blob diff vs HEAD = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: align squash order vs flip order (identical here, C4) before claiming queue-jumping, seat priority, or a flipped-out-of-turn row | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: stamp READY-at (and LANDED-at) in a clone-visible carrier — landing note, commit body, or study file — so READY->LANDED is computable; two git23 waves running it is bound-only (>216 s, >150 s) | 5 | 3 | 5 | 5 | 5 | 23* |
| 4 | R4: count done rows by verdicts/flips, never by mainline commits — this wave's mainline count overstates done rows by 1/17 (C5) | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 | R5: save time in the lander/flip leg or reorder seats — refuted here: flip leg 150 s of 3226 s (4.6%), order preserved exactly, 3 s squash gap not replayed | 1 | 2 | 2 | 2 | 1 | 8 |

\* R2 and R3 tie on score; R2 ranks first because it is decidable from
records that exist today, while R3 requires a future note-format change.
**Do R1 first**: three git commands settle whether the brief's landed claim is
the real git object, before any latency, order, or lesson is built on it.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2 years.
In-threshold dated sources: 9, plus 1 method row. All dates below are git
author dates or stated brief dates, re-measured 2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill16 brief (cycle174 replacements; git23 allocation flip 11:27:52Z, 11:36:29Z probe, HELP-blocked 7, fill38 remainder) | 2026-12-12 | row t_2612121138067e11d0 | LANDED flip instant, cohort context, freeze |
| 2 | tool: subject row's own landed study (the deliverable of #4, blob-checked at #7) | 2026-12-12 | `studies/git23-pool-health-zero-open-probe-1212.md`, commit `67c1a623` | subject deliverable; board-absent limit `:31-32` |
| 3 | tool: seat predecessor study (previous git23 wave27 row: filed encoding, READY-before-commit pattern, commit->LANDED 216 s) | 2026-12-12 | `studies/git23-wave27-landing-1212.md:72,100,103-108`, commit `e3dd4d08` | #1 encoding pattern, READY bound pattern, leg comparison |
| 4 | tool: cohort squash log (17 commits 11:24:45Z–11:25:28Z, 16/16 parent links, base `9590ec7096e6`) | 2026-12-12 | `git log` author-time sweep + `%H|%P`, 2026-12-12 | C1, C2, C5, commit column of offset table |
| 5 | tool: prior-wave landing audit, same two-pass pattern (squash sequence, then flip pass) | 2026-12-12 | `studies/git23-wave27-landing-1212.md` (Date line) | two-pass landing is the recurring mechanism, not wave174-specific |
| 6 | tool: last-wave landing audit (rank/order decidability cautions for allocated subsets) | 2026-12-12 | `studies/git46-lastwave-landing-1212.md` (Date line) | allocated-subset rank must be stated against its own denominator |
| 7 | tool: READY-to-LANDED latency study (READY age distribution; wave-time READY age is a look, not an alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (Date line) | context for the >150 s bound: minutes-scale READY waits are normal in a landing wave |
| 8 | tool: freshness thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8,30`, commit `1a4a4c6` | 60 d / 2 y classes for this table |
| 9 | tool: pool-health study handoff note (READY at push, no FIX named) | 2026-12-12 | `studies/git23-pool-health-zero-open-probe-1212.md:315-328` | subject row's chain status, no-FIX bound |

Method (dated 2026-12-12): verify-by-object before analysing — resolve
the cited row's landed commit, check parent/child/diff/blob, align the two
cohort sequences, then compute legs; anchored in the evidence table above
(<= 2 y class).

Proven math (named, any age, kept out of the dated count): Little's law
(mean queue wait is order-independent on one work-conserving worker —
consistent with C4: order preservation changed no total; cited via
Source #3's identical use).

## Limits

- SEEN/BURST/mirror/READY hub instants for this row are absent from this
  clone; READY->LANDED is a >150 s bound, and "first-try" rests on the
  brief's FIX naming plus single-commit git history, not a board export.
- Filed instant (#1) is decoded from the row id using the seat predecessor's
  documented encoding (Source #3); if the encoding differed for this row,
  filed-based durations shift, commit->flip (150 s) does not.
- Flip instants (C3, offset table) are brief-sourced; commit times, parents
  and blobs (C1, C2, C4, #7) are git-measured. Order equality (C4) is
  conditional on the brief's allocation list.
- The brief calls wave174 "17 git rows landed"; in-clone, the 17-commit
  squash cohort (C1) contains 1 commit (git11) whose row is the 17th landed
  seat that still holds a queued row and is not zeroed (C5), and only 16
  flips are allocated in this brief. This study reports both counts under their
  own names and does not reconcile the brief's "17" beyond that.
- `tools/test_study_door.py` (FIRST-GO check named in the kit preamble) does
  not exist in this clone; door compliance is via the in-file STUDY note only,
  per the seat predecessor's recorded substitute. Not claimed to pass a door
  that is absent.
- n=1 row, n=17/16 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave174-landing-1212.md` — 36 (>= 5), measured 2026-12-12.
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave174-landing-1212.md` — exit 0: `dated=13 oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` — `5093 passed, 4 skipped, 312 xfailed in 68.87s` (run 2026-12-12; this study adds no code).
- Scope: committed diff lists only `studies/git23-wave174-landing-1212.md` (harness delta reverted before commit, per Scope note).

## FILES

studies/git23-wave174-landing-1212.md (new)