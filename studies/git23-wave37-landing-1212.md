# SL-GOAL study (fill23b): git23 wave37 landing audit — subject row t_26121205492324d83e, squash commit 57ae91f2 at 2026-12-12T06:15:12Z, LANDED (done) flip 2026-12-12T06:20:06Z (third-last of wave)

Slug: `git23-wave37-landing-1212` · Date: 2026-12-12 · Seat: git23 · Row (this study): t_261212062335137d7c; subject (just-landed) row: t_26121205492324d83e

Files: studies/git23-wave37-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone before this
write — the allocated file does not exist
(`ls studies/git23-wave37-landing-1212.md` → no such file, grep exit 2) and no
`*wave37*` slug exists in `studies/`. No other row landed this slug first.
Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present
in this worktree (model/mcp config, not row work). DECIDED: it is reverted
before commit, so the committed diff and final `git status` list only this
study file (precedent `studies/git23-wave35-landing-1212.md:12-15`).

Freeze times, stated once: hub counts are frozen at this row's fill23b brief
(burst_lander landed 25+ git rows 2026-12-12, done_at 06:18:08Z–06:20:17Z as
briefed, wave may have continued; leader probe 2026-12-12T06:23:03Z: OPEN=0
for the twenty-three allocated seats; ~26 claimed git rows remain post-wave
on a READY-no-verdict pre-wave snapshot, per brief). Git facts are frozen at
this clone's HEAD on `main`
`406e28280acdd68a4f510f0145e637b0b03983a1` (authored
2026-12-12T06:53:20Z). Nothing below uses a post-06:23:03Z hub count; the
clone HEAD merely postdates the brief freeze.

Identity note (five chained rows, kept separate): **A** =
t_2612120235004cfb7e, subject of the wave29 study, LANDED
2026-12-12T03:28:59Z, deliverable `studies/git23-wave27-landing-1212.md`.
**B** = t_261212034046e95c76, subject of the wave32 study, LANDED
2026-12-12T04:27:41Z as the LAST flip of wave32, deliverable
`studies/git23-wave29-landing-1212.md`. **C** = t_261212043049106796, subject
of the wave35 study, filed (id-encoded) 2026-12-12T04:30:49Z, deliverable
`studies/git23-wave32-lastflip-1212.md`, LANDED 2026-12-12T05:44:24Z.
**D** = t_26121205492324d83e (this study's subject), filed (id-encoded)
2026-12-12T05:49:23Z, deliverable `studies/git23-wave35-landing-1212.md`,
LANDED (done per brief) 2026-12-12T06:20:06Z. **E** = this row,
t_261212062335137d7c, filed (id-encoded) 2026-12-12T06:23:35Z, deliverable
this file. D's own audit of C is cited below as a source, never conflated
with D's chain.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git23's just-landed subject row D
  `t_26121205492324d83e` (brief: done 2026-12-12T06:20:06Z): full note
  chain claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag
  if any, squash equivalence verified by me (not assumed from the
  lander's note text), >=5 dated sources, ranked fleet lesson
  (first = do first).
- **BEST:** Re-measure D's landed commit, its parent/child and the whole
  25-commit squash cohort in this clone; align squash order vs the 23
  brief LANDED times; recompute every interval with stdlib datetime;
  label every timestamp git/doc/brief. Reuse D's own landed study
  (`studies/git23-wave35-landing-1212.md`) for D-deliverable facts —
  re-measured by blob, not copied on trust.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `57ae91f210c31aa3429c4fe3aeb9aca7c83527fc` authored
  2026-12-12T01:15:12-05:00 = 2026-12-12T06:15:12Z, 1 file +306, parent
  `c07b04c5f41e` (git34), child on main `375a53e85349` (git6, parent =
  this commit); blob `dc887681dd3a` at that commit = blob on main.
  Cohort: 25 commits 2026-12-12T06:09:55Z–06:15:43Z from base
  `2a2d6991d561…`, parent chain contiguous. Hub note times
  (claim/SEEN/mirror/READY) are absent from this clone; the LANDED/done
  instant 06:20:06Z is brief-sourced. Door check
  `tools/test_study_door.py` does not exist in this clone (measured
  2026-12-12 with `ls`; `tools/` holds `study_freshness_check.py`); this
  in-file note is the house substitute, as in D's own study — the door
  is not claimed to pass.
- **PLAN:** (1) evidence table with provenance per leg, incl. the
  brief-404/mirror question; (2) computed stage durations for D and the
  25/23 cohort (squash span, flip span, order equality, per-seat
  commit->flip offsets, non-allocated interleaves); (3) findings incl.
  first-try bound and READY-latency limit; (4) ranked recipe, first =
  do first; (5) brief CHECK + freshness + full suite via the checker
  sub-agent, then hold each done-when against the file.
- **DONE-10/10:** this file is the only committed addition; evidence
  table carries D's row id, landed commit sha and 06:20:06Z LANDED time
  with provenance; READY->LANDED stated only as far as records allow
  (bound, never borrowed from cohort mates); brief-404/mirror answered
  from records (none named for git23); >=5 dated in-threshold sources;
  every duration computed; ranked recipe first item = do first; brief
  CHECK `grep -cE` measured >=5; full suite green, last line on the
  READY note (final report line).

## Question

Did git23's wave37-landed study row land first-try as a clean squash in
third-last position, how long was each leg (READY->LANDED included, as
far as records allow), was there brief-404/mirror lag on this seat, and
what should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill23b brief (hub-sourced, not in this repo). The brief's
LANDED times are the lander's note text — the squash equivalence below
was verified against git objects, not assumed.

### This row — D: t_26121205492324d83e, slug `git23-wave35-landing-1212`, seat git23

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant, pattern of Source #2) | 2026-12-12T05:49:23Z | git (id `t_26121205492324d83e`) + doc pattern `studies/git23-wave35-landing-1212.md:34-35` (same encoding in D's own audit of C) |
| 2 | claim / SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits) |
| 3 | Brief-404 / mirror lag on this seat | none recorded | git+brief: D's file records no 404 (`studies/git23-wave35-landing-1212.md:211-216`); this row's brief is readable and names brief-404 only for the separate fill16b/fill5b cohorts ("claimed-stuck BURST brief-404 (mirror lag) — if your brief shows the same, wait for BRIEF-MIRROR" — it does not, for git23) |
| 4 | READY posted (at/by/sha) | — (before #5, exact instant absent) | absent from clone; hub-only, bound only, see durations |
| 5 | Landed squash commit `57ae91f210c31aa3429c4fe3aeb9aca7c83527fc`: 1 file `studies/git23-wave35-landing-1212.md` +306/−0, subject names row t_26121205492324d83e | 2026-12-12T06:15:12Z (2026-12-12T01:15:12-05:00) | git: `git show --stat 57ae91f2`, re-measured 2026-12-12 |
| 6 | Parent = git34 landed commit `c07b04c5f41e` (row t_261212054940772b9b, 06:15:02Z); child on main = git6 `375a53e85349` (06:15:23Z, parent = #5) | 2026-12-12 | git: `git show -s --format=%H\|%P` both neighbours, 2026-12-12 |
| 7 | LANDED / done (brief allocation, git23) | 2026-12-12T06:20:06Z | brief (this row, fill23b allocation) |
| 8 | Squash equivalence check: single-file diff at #5 is exactly D's FILES (`studies/git23-wave35-landing-1212.md`, +306); blob at #5 `dc887681dd3a125a17f4bd58c8c5ca5e0409d2b1` = blob on main; `git log --all --grep=t_26121205492324d83e` = 1 commit (#5), and that file's history is still only #5 | 2026-12-12 | git, executed 2026-12-12 |
| 9 | D's own recorded checks at its landing (grep=45, freshness dated=12 oldest=2026-12-10, suite `5069 passed, 4 skipped, 309 xfailed`) | 2026-12-12 | doc: `studies/git23-wave35-landing-1212.md:299-302` |
| 10 | FIX on this row | none named | brief names no FIX for git23; #8 single-commit history |

### Cohort placement — the wave37 squash cohort and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Squash cohort in author window | 25 commits, 2026-12-12T06:09:55Z–06:15:43Z (348 s span), base parent `2a2d6991d56150c67ccd4ce434e43d6cbd9d9483` | git: `git log --reverse 2a2d6991..1bea9e64`, 2026-12-12 |
| C2 | Parent chain | 24/24 links: each commit's parent is the previous cohort commit — one contiguous mainline chain, no branching; first commit's parent is the base | git: `%H\|%P` sweep executed 2026-12-12 |
| C3 | Brief LANDED times (allocated 23) | 23 times, 2026-12-12T06:18:08Z (git2, first) – 06:20:17Z (git40, last), 129 s span | brief (this fill23b allocation list) |
| C4 | Flip order == squash order for the allocated 23 | identical seat sequence (git2, git4, git1, git5, git7, git33, git20, git32, git26, git28, git13, git22, git12, git14, git36, git16, git19, git37, git17, git34, git23, git39, git40) — executed comparison, 2026-12-12 | git + brief |
| C5 | 2 squash commits not in the allocated 23 | git3 SL-PLAN round 32 areas I (`9a4dd8a103e9`, 06:11:33Z, position 5/25), git6 SL-PLAN round 32 areas E F (`375a53e85349`, 06:15:23Z, position 23/25) — interleaved inside the cohort on main; this study asserts nothing about their hub state beyond being unpublished in this brief's allocation | git (C1) + brief (allocation) |
| C6 | Flip gaps at the interleave seams | brief flip gaps are 2–17 s; the largest gap is 17 s (git5->git7), spanning position 5 where git3 sits; the git6 seam (position 23) shows a 9 s gap (git23->git39) — consistent with the flip pass mostly ignoring interleaves, not proof of their flip instants | computed 2026-12-12 |
| C7 | git23 position | 22nd of 25 squash commits; 21st of 23 allocated flips; 118 s after first flip, 11 s before last flip (git40) on both clocks | computed + git, 2026-12-12 |

### Per-seat commit -> LANDED offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); LANDED times are brief allocation
times (C3), in squash order. Offset range for the allocated 23: 274–493 s,
drifting −219 s head-to-tail (flip cadence 129 s vs squash allocated span
348 s over the same endpoints — the pass compresses, as in wave35).

| Seat | Squash commit (UTC) | LANDED (UTC) | Offset (s) |
|---|---|---|---|
| git2 | 06:09:55 | 06:18:08 | 493 |
| git4 | 06:10:16 | 06:18:14 | 478 |
| git1 | 06:10:40 | 06:18:21 | 461 |
| git5 | 06:11:06 | 06:18:25 | 439 |
| git7 | 06:12:04 | 06:18:42 | 398 |
| git33 | 06:12:15 | 06:18:50 | 395 |
| git20 | 06:12:21 | 06:18:55 | 394 |
| git32 | 06:12:26 | 06:18:58 | 392 |
| git26 | 06:12:39 | 06:19:02 | 383 |
| git28 | 06:12:45 | 06:19:08 | 383 |
| git13 | 06:12:55 | 06:19:13 | 378 |
| git22 | 06:13:11 | 06:19:19 | 368 |
| git12 | 06:13:24 | 06:19:27 | 363 |
| git14 | 06:13:31 | 06:19:31 | 360 |
| git36 | 06:13:38 | 06:19:36 | 358 |
| git16 | 06:13:45 | 06:19:42 | 357 |
| git19 | 06:13:53 | 06:19:46 | 353 |
| git37 | 06:14:03 | 06:19:51 | 348 |
| git17 | 06:14:25 | 06:19:54 | 329 |
| git34 | 06:15:02 | 06:19:58 | 296 |
| **git23 (subject D)** | **06:15:12** | **06:20:06** | **294** |
| git39 | 06:15:35 | 06:20:15 | 280 |
| git40 | 06:15:43 | 06:20:17 | 274 |

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Bound |
|---|---|---|
| Filed (#1) -> squash commit authored (#5) | 1549 s (25m49s) | git/doc pattern |
| Squash commit authored (#5) -> LANDED (#7) | 294 s (4m54s) | brief LANDED instant |
| Filed -> LANDED total | 1843 s (30m43s) | — |
| Builder-side share (filed->commit) | 1549/1843 = 84.0% | conditional on #1, #7 |
| READY -> LANDED | **not computable**: READY instant absent; READY precedes #5 (the lander squashes the READY branch — D's own bound pattern, `studies/git23-wave35-landing-1212.md:166`), so READY->LANDED > 294 s, exact value unrecorded | bound only |

Comparison legs from D's own audit of C (Source #2, cited not
duplicated): commit->LANDED was 192 s for C, 161 s for B, 232 s for A;
D's 294 s exceeds all three, while its filed->commit leg (1549 s) is far
below C's 4223 s, B's 2654 s and A's 3007 s. Author times in this cohort
are the lander's squash sequence (25 commits in 348 s, C1/C2), not 25
builder commits — do not read #5 as builder finish time.

## Findings

1. **Squash equivalence verified by object, not by note text.** No sha is
   quoted in the allocation for this seat, so the verification runs the
   other way: the one commit naming D (#5) has parent = previous cohort
   commit and child = next main commit (#6, C2), its single-file diff is
   exactly D's FILES (+306, #8), and its blob is byte-identical to main's
   copy. The lander note text (done 06:20:06Z) and the git object agree
   on every check available in-clone.
2. **Third-last flip is an exact replay of squash order, compressed.**
   C4: the 23 allocated LANDED times follow squash order seat-for-seat,
   first git2 and last git40 on both clocks, with git23 third-last on
   both (22nd of 25 commits, 21st of 23 flips, C7). The pass ran 274–493 s
   after the squash sequence (offset table) and compressed 348 s of
   squash into 129 s of flips (−219 s drift) — same sign as wave35's
   −57 s, larger because this squash span was 3.0x wave35's (348 s vs
   115 s). Drift sign carries no queue information; order preservation
   does.
3. **Denominators must stay separate: 25 commits, 23 allocated flips.**
   C1/C5: the 25-commit squash cohort contains 2 commits (git3, git6,
   positions 5/23) not in this brief's allocation. The brief's "landed
   25+ git rows" and its 23-seat allocation are different counts; this
   study reports both under their own names and asserts nothing about
   the 2 interleaved rows' hub state beyond the brief facts at C5.
4. **First-try, as far as records bound it.** No FIX is named for git23
   (#10); D has exactly one commit in history and its file has not been
   touched since (#8) — D itself recorded its own checks at landing (#9,
   suite green). Hub notes are absent from the clone, so "first-try" is
   brief+git-bounded, not board-proven — and a hub FIX that produced no
   new commit would be invisible here.
5. **READY->LANDED is again unrecorded for this seat — six audits
   running.** r3wave18: bound only (>179 s). wave27: bound only
   (>216 s). wave29 (A): bound only (>232 s). wave32 (B): bound only
   (>161 s). wave35 (C): bound only (>192 s). This wave (D): bound only
   (>294 s). The READY instant exists only on the hub, so the one latency
   a leader watches (READY age at landing) is not computable from the
   clone — a recurring record gap, not a zero; D's bound is the largest
   of the six (294 s) while the gap persisted.
6. **No brief-404/mirror lag on this seat, as far as records show.** D's
   file records no 404 (#3) and this row's brief was readable at claim;
   the fill16b/fill5b brief-404 cohort named in the brief is other seats.
   Mirror lag, if any, left no trace in git or in D's own Limits —
   recorded here as an absence-of-evidence bound, not a proof it never
   happened.
7. **The flip leg is still noise; the builder leg is the wait — but the
   squash leg grew.** 294 s commit->LANDED of 1843 s filed->LANDED
   (16.0%, up from C's 4.3%); cohort-wide the squash sequence took 348 s
   and allocated flips 129 s (C1, C3). Throughput is set before the
   lander runs. Optimising flip order saves seconds; the 348 s squash
   span (largest internal gap 37 s, git17->git34) is the leg a leader
   watching lander cadence would actually see.

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort ·
**C2 record support** (mechanism in git/brief) · **C3 cost** (5 = smallest)
· **C4 decidability** from records alone · **C5 verdict safety** (5 =
cannot change any land/hold outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the row's landed commit by row-id subject, check parent/child are the neighbouring cohort commits, single-file diff matches the row's FILES, blob diff vs main = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: align squash order vs flip order (identical here, C4) and state rank against its own denominator (22nd of 25 commits, 21st of 23 flips) before claiming queue-jumping, seat priority, or a flipped-out-of-turn row | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: stamp READY-at (and LANDED-at) in a clone-visible carrier — landing note, commit body, or study file — so READY->LANDED is computable; six git23 audits running it is bound-only (>179 s, >216 s, >232 s, >161 s, >192 s, >294 s) | 5 | 3 | 5 | 5 | 5 | 23* |
| 4 | R4: count landed rows and allocated flips under separate denominators — this wave is 25 squash commits vs 23 allocated flips (C5), and counting either as the other misstates the cohort | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 | R5: save time in the lander/flip leg or reorder seats — refuted here: flip leg 294 s of 1843 s (16.0%), order preserved exactly, drift −219 s carries no priority signal | 1 | 2 | 2 | 2 | 1 | 8 |

\* R2 and R3 tie on score; R2 ranks first because it is decidable from
records that exist today, while R3 requires a future note-format change.
**Do R1 first**: three git commands settle whether the brief's landed
claim is the real git object, before any latency, order, or lesson is
built on it.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2 years.
In-threshold dated sources: 7, plus 1 method row. All dates below are
git author dates or stated brief/doc dates, re-measured 2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill23b brief (cycle149 replacements; git23 allocation done 06:20:06Z, 06:23:03Z probe OPEN=0, ~26 claimed rows remain post-wave) | 2026-12-12 | row t_261212062335137d7c | LANDED instant, cohort context, freeze |
| 2 | tool: subject row D's own landed study (the deliverable of #5, blob-checked at #8) | 2026-12-12 | `studies/git23-wave35-landing-1212.md`, commit `57ae91f210c3` | subject deliverable; filed-encoding pattern `:34-35`; READY-before-squash bound pattern `:166`; its own recorded checks `:299-302` |
| 3 | tool: cohort squash log (25 commits 06:09:55Z–06:15:43Z, 24/24 parent links, base `2a2d6991d561…`) | 2026-12-12 | `git log --reverse 2a2d6991..1bea9e64`, 2026-12-12 | C1, C2, C5, commit column of offset table |
| 4 | tool: READY-to-LANDED latency study (READY age distribution; wave-time READY age is a look, not an alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (Date line) | context for the >294 s bound: minutes-scale READY waits are normal in a landing wave |
| 5 | tool: lander wave batching study (squash+flip throughput in a wave) | 2026-12-11 | `studies/lander-wave-batching-1210.md` (Date line) | cohort spans of 348 s / 129 s are the expected wave shape |
| 6 | tool: freshness thresholds | 2026-12-12 | `tools/study_freshness_check.py:4-8,30` (measured in this clone 2026-12-12) | 60 d / 2 y classes for this table |
| 7 | tool: predecessor landing-audit form (evidence-table + ranked-recipe template this study follows) | 2026-12-12 | `studies/git1-wave33-landing-1212.md` (Date line) | wave33 form; READY-note placement precedent |

Method (dated 2026-12-12): verify-by-object before analysing — resolve
the cited row's landed commit, check parent/child/diff/blob, align the
two cohort sequences, then compute legs; anchored in the evidence table
above (<= 2 y class).

Proven math (named, any age, kept out of the dated count): Little's law
(mean queue wait is order-independent on one work-conserving worker —
consistent with C4: order preservation changed no total; cited via
Source #2's identical use).

## Limits

- claim/SEEN/BURST/mirror/READY hub instants for D are absent from this
  clone; READY->LANDED is a >294 s bound, and "first-try" rests on the
  brief's FIX naming plus single-commit git history, not a board export.
- Filed instant (#1) is decoded from the row id using D's documented
  encoding (Source #2, `:34-35`); if the encoding differed for D,
  filed-based durations shift, commit->LANDED (294 s) does not.
- LANDED instants (C3, offset table) are brief-sourced; commit times,
  parents and blobs (C1, C2, C4, #8) are git-measured. Order equality
  (C4) is conditional on the brief's allocation list.
- The brief calls wave37 "25+ git rows landed" and allocates 23 seats;
  in-clone, the 25-commit squash cohort (C1) has 2 commits (git3, git6,
  C5) outside the allocation. This study reports both counts under
  their own names and asserts nothing about those rows' hub state
  beyond the brief facts recorded at C5. Flip instants for those 2 are
  not briefed, so C6's seam reading is consistency, not proof.
- Brief-404/mirror finding (#3, Findings 6) is absence of evidence in
  clone + brief, not a board export; a mirror delay that left neither
  trace would be invisible here.
- `tools/test_study_door.py` (FIRST-GO check named in the kit preamble)
  does not exist in this clone (measured 2026-12-12); door compliance
  is via the in-file STUDY note only, per D's recorded substitute. Not
  claimed to pass a door that is absent.
- n=1 row, n=25/23 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave37-landing-1212.md` — 47 (>= 5), measured 2026-12-12 (checker sub-agent; final file re-measured by parent before commit).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave37-landing-1212.md` — exit 0: `dated=12 oldest=2026-12-10 reference=2026-12-12` (checker sub-agent, 2026-12-12).
- Full suite: `python3 -m pytest -q` — `5069 passed, 4 skipped, 309 xfailed in 95.35s` (checker sub-agent run 2026-12-12; this study adds no code).
- Scope: committed diff lists only `studies/git23-wave37-landing-1212.md` (harness delta reverted before commit, per Scope note).

## FILES

studies/git23-wave37-landing-1212.md (new)
