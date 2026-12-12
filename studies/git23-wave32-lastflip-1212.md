# SL-GOAL study (fill22): git23 wave32 LAST flip audit — subject row t_261212034046e95c76, squash commit 8cf267b4 at 2026-12-12T04:25:00Z, LANDED (done) flip 2026-12-12T04:27:41Z (last of wave)

Slug: `git23-wave32-lastflip-1212` · Date: 2026-12-12 · Seat: git23 · Row (this study): t_261212043049106796; subject (just-landed) row: t_261212034046e95c76

Files: studies/git23-wave32-lastflip-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone before this
write — the allocated file does not exist
(`ls studies/git23-wave32-lastflip-1212.md` → no such file;
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on it exits 2) and no `*wave32*`
slug exists in `studies/`. No other row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present
in this worktree (model/mcp config, not row work). DECIDED: it is reverted
before commit, so the committed diff and final `git status` list only this
study file (precedent `studies/git23-wave29-landing-1212.md:12-16`).

Freeze times, stated once: hub counts are frozen at this row's fill22 brief
(burst_lander landed 25 git rows 2026-12-12, done_at 04:26:47Z–04:27:41Z as
briefed; leader probe 2026-12-12T04:30:34Z: OPEN=0 for the twenty-two
allocated seats; 11 READY rows still awaiting verdicts at that freeze, per
brief). Git facts are frozen at this clone's HEAD on `main`
`f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (authored
2026-12-12T04:53:05Z). Nothing below uses a post-04:30:34Z hub count; the
clone HEAD merely postdates the brief freeze.

Identity note (three chained rows, kept separate): **A** =
t_2612120235004cfb7e, the subject of the wave29 study, LANDED
2026-12-12T03:28:59Z, deliverable `studies/git23-wave27-landing-1212.md`.
**B** = t_261212034046e95c76 (this study's subject), the fill24b wave29
study row, deliverable `studies/git23-wave29-landing-1212.md`, LANDED
2026-12-12T04:27:41Z as the LAST flip of wave32. **C** = this row,
t_261212043049106796, filed (id-encoded) 2026-12-12T04:30:49Z, deliverable
this file. B's own audit of A is cited below as a source, never conflated
with B's chain.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git23's just-landed subject row B
  `t_261212034046e95c76` (brief: done 2026-12-12T04:27:41Z, LAST flip of
  wave32): full note chain claim/SEEN/mirror -> READY at/by/sha -> LANDED
  note sha/at, READY->LANDED latency, first-try or FIX-rounds,
  brief-404/mirror lag if any, squash equivalence verified by me (not
  assumed from the lander's note text), >=5 dated sources, ranked fleet
  lesson (first = do first).
- **BEST:** Re-measure B's landed commit, its parent/child and the whole
  25-commit squash cohort in this clone; align squash order vs the 22
  brief LANDED times; recompute every interval with stdlib datetime;
  label every timestamp git/doc/brief. Reuse B's own landed study
  (`studies/git23-wave29-landing-1212.md`) for B-deliverable facts —
  re-measured by blob, not copied on trust.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `8cf267b4dfc52ab696565fdf03060ad35d29bb12` authored
  2026-12-11T23:25:00-05:00 = 2026-12-12T04:25:00Z, 1 file +276, parent
  `e3556857f259` (git12), child on main `6600cf99adaf` (git1, parent = this
  commit); blob `b639ed94051c` at that commit = blob on main. Cohort:
  25 commits 2026-12-12T04:24:18Z–04:25:00Z from base
  `3adb38101f925b…`, parent chain contiguous. Hub note times
  (claim/SEEN/mirror/READY) are absent from this clone; the LANDED/done
  instant 04:27:41Z is brief-sourced. Door check
  `tools/test_study_door.py` does not exist in this clone (`tools/` holds
  only `study_freshness_check.py`, measured 2026-12-12); this in-file note
  is the house substitute, as in B's own study — the door is not claimed
  to pass.
- **PLAN:** (1) evidence table with provenance per leg, incl. the
  brief-404/mirror question; (2) computed stage durations for B and the
  25/22 cohort (squash span, flip span, order equality, per-seat
  commit->flip offsets, non-allocated interleaves); (3) findings incl.
  first-try bound and READY-latency limit; (4) ranked recipe, first = do
  first; (5) brief CHECK + freshness + full suite via the checker
  sub-agent, then hold each done-when against the file.
- **DONE-10/10:** this file is the only committed addition; evidence table
  carries B's row id, landed commit sha and 04:27:41Z LANDED time with
  provenance; READY->LANDED stated only as far as records allow (bound,
  never borrowed from cohort mates); brief-404/mirror answered from
  records (none named for git23); >=5 dated in-threshold sources; every
  duration computed; ranked recipe first item = do first; brief CHECK
  `grep -cE` measured >=5; full suite green, last line on the READY note
  (final report line).

## Question

Did git23's wave32-landed study row land first-try as a clean squash in
last position, how long was each leg (READY->LANDED included, as far as
records allow), was there brief-404/mirror lag on this seat, and what
should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill22 brief (hub-sourced, not in this repo). The brief's
LANDED times are the lander's note text — the squash equivalence below
was verified against git objects, not assumed.

### This row — B: t_261212034046e95c76, slug `git23-wave29-landing-1212`, seat git23

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant, pattern of Source #2) | 2026-12-12T03:40:46Z | git (id `t_261212034046e95c76`) + doc pattern `studies/git23-wave29-landing-1212.md:84` (same encoding in B's own audit of A) |
| 2 | claim / SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits) |
| 3 | Brief-404 / mirror lag on this seat | none recorded | git+brief: B's file records no 404 (`studies/git23-wave29-landing-1212.md:245-265` Limits name hub absence, not a 404); this row's brief is readable and names brief-404 only for the separate fill16 cohort ("if your brief shows the same, wait for BRIEF-MIRROR" — it does not, for git23) |
| 4 | READY posted (at/by/sha) | — (before #5, exact instant absent) | absent from clone; hub-only, bound only, see durations |
| 5 | Landed squash commit `8cf267b4dfc52ab696565fdf03060ad35d29bb12`: 1 file `studies/git23-wave29-landing-1212.md` +276/−0, subject names row t_261212034046e95c76 | 2026-12-12T04:25:00Z (2026-12-11T23:25:00-05:00) | git: `git show --stat 8cf267b4`, re-measured 2026-12-12 |
| 6 | Parent = git12 landed commit `e3556857f259` (row t_2612120316244d1f68, 04:24:58Z); child on main = git1 `6600cf99adaf` (04:39:18Z, parent = #5) | 2026-12-12 | git: `git show -s --format=%H\|%P` both neighbours, 2026-12-12 |
| 7 | LANDED / done (brief allocation, git23, LAST flip) | 2026-12-12T04:27:41Z | brief (this row, fill22 allocation) |
| 8 | Squash equivalence check: single-file diff at #5 is exactly B's FILES (`studies/git23-wave29-landing-1212.md`, +276); blob at #5 `b639ed94051cbf5694698ccf46dd03006327b473` = blob on main; `git log --all --grep=t_261212034046e95c76` = 1 commit (#5), and that file's history is still only #5 | 2026-12-12 | git, executed 2026-12-12 |
| 9 | B's own recorded checks at its landing (grep=39, freshness dated=13, suite `5069 passed, 4 skipped, 309 xfailed`) | 2026-12-12 | doc: `studies/git23-wave29-landing-1212.md:269-271` |
| 10 | FIX on this row | none named | brief names no FIX for git23; #8 single-commit history |

### Cohort placement — the wave32 squash cohort and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Squash cohort in author window | 25 commits, 2026-12-12T04:24:18Z–04:25:00Z (42 s span), base parent `3adb38101f925b8d5d70d241877b344a4ad45d96` | git: `git log --reverse 3adb381..8cf267b4`, 2026-12-12 |
| C2 | Parent chain | 24/24 links: each commit's parent is the previous cohort commit — one contiguous mainline chain, no branching; first commit's parent is the base | git: `%H\|%P` sweep executed 2026-12-12 |
| C3 | Brief LANDED times (allocated 22) | 22 times, 2026-12-12T04:26:47Z (git32, first) – 04:27:41Z (git23, last), 54 s span | brief (this fill22 allocation list) |
| C4 | Flip order == squash order for the allocated 22 | identical seat sequence (git32, git28, git45, git38, git31, git39, git13, git43, git49, git50, git44, git26, git11, git40, git30, git27, git46, git25, git35, git29, git12, git23) — executed comparison, 2026-12-12 | git + brief |
| C5 | 3 squash commits not in the allocated 22 | git8 SL-PLAN round 30 areas I (`f3920975ff9d`, 04:24:37Z, position 11/25), git2 wave30 study (`cf2d564018d6`, 04:24:40Z, 13/25), git9 SL-PLAN round 30 areas A B (`ab61862c2769`, 04:24:41Z, 14/25) — interleaved inside the cohort on main; this study asserts nothing about their hub state beyond being unpublished in this brief's allocation | git (C1) + brief (allocation) |
| C6 | Flip gaps at the interleave seam | brief flip gaps are 2–3 s except 5 s (git50->git44) and 6 s (git44->git26), exactly bridging positions 11–15 where the 3 non-allocated commits sit; consistent with the flip pass spending time there, not proof of their flip instants | computed 2026-12-12 |
| C7 | git23 position | 25th of 25 squash commits; 22nd of 22 allocated flips; 54 s after first flip, cohort tail on main (#6 child is 858 s later, next pass) | computed + git, 2026-12-12 |

### Per-seat commit -> LANDED offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); LANDED times are brief allocation
times (C3), in squash order. Offset range for the allocated 22: 149–161 s,
drifting +12 s head-to-tail (flip cadence 54 s vs squash allocated span
42 s over the same endpoints).

| Seat | Squash commit (UTC) | LANDED (UTC) | Offset (s) |
|---|---|---|---|
| git32 | 04:24:18 | 04:26:47 | 149 |
| git28 | 04:24:20 | 04:26:49 | 149 |
| git45 | 04:24:23 | 04:26:52 | 149 |
| git38 | 04:24:25 | 04:26:54 | 149 |
| git31 | 04:24:27 | 04:26:57 | 150 |
| git39 | 04:24:28 | 04:26:59 | 151 |
| git13 | 04:24:30 | 04:27:01 | 151 |
| git43 | 04:24:31 | 04:27:03 | 152 |
| git49 | 04:24:33 | 04:27:07 | 154 |
| git50 | 04:24:35 | 04:27:09 | 154 |
| git44 | 04:24:38 | 04:27:14 | 156 |
| git26 | 04:24:43 | 04:27:20 | 157 |
| git11 | 04:24:45 | 04:27:22 | 157 |
| git40 | 04:24:46 | 04:27:25 | 159 |
| git30 | 04:24:48 | 04:27:27 | 159 |
| git27 | 04:24:50 | 04:27:29 | 159 |
| git46 | 04:24:52 | 04:27:31 | 159 |
| git25 | 04:24:53 | 04:27:33 | 160 |
| git35 | 04:24:55 | 04:27:35 | 160 |
| git29 | 04:24:56 | 04:27:37 | 161 |
| git12 | 04:24:58 | 04:27:39 | 161 |
| **git23 (subject B)** | **04:25:00** | **04:27:41** | **161** |

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Bound |
|---|---|---|
| Filed (#1) -> squash commit authored (#5) | 2654 s (44m14s) | git/doc pattern |
| Squash commit authored (#5) -> LANDED (#7) | 161 s (2m41s) | brief LANDED instant |
| Filed -> LANDED total | 2815 s (46m55s) | — |
| Builder-side share (filed->commit) | 2654/2815 = 94.3% | conditional on #1, #7 |
| READY -> LANDED | **not computable**: READY instant absent; READY precedes #5 (the lander squashes the READY branch — B's own bound pattern, `studies/git23-wave29-landing-1212.md:145`), so READY->LANDED > 161 s, exact value unrecorded | bound only |

Comparison legs from B's own audit of A (Source #2, cited not
duplicated): commit->LANDED was 232 s for A and 216 s on the seat's row
before that; B's 161 s is the shortest of the three, while its
filed->commit leg (2654 s) sits between A's 3007 s and the earlier
2067 s. Author times in this cohort are the lander's squash sequence
(25 commits in 42 s, C1/C2), not 25 builder commits — do not read #5 as
builder finish time.

## Findings

1. **Squash equivalence verified by object, not by note text.** No sha is
   quoted in the allocation for this seat, so the verification runs the
   other way: the one commit naming B (#5) has parent = previous cohort
   commit and child = next main commit (#6, C2), its single-file diff is
   exactly B's FILES (+276, #8), and its blob is byte-identical to main's
   copy. The lander note text (done 04:27:41Z) and the git object agree
   on every check available in-clone.
2. **Last flip is an exact replay of squash order, slightly stretched.**
   C4: the 22 allocated LANDED times follow squash order seat-for-seat,
   first git32 and last git23 on both clocks. The pass ran 149–161 s
   after the squash sequence (offset table) and stretched 42 s of squash
   into 54 s of flips (+12 s drift); its two largest gaps (5 s, 6 s) sit
   exactly at the non-allocated interleave seam (C6). Any "git23 jumped
   the queue / was deprioritised" claim is refuted by C4 — last here
   means last in both sequences.
3. **Denominators must stay separate: 25 commits, 22 allocated flips.**
   C1/C5: the 25-commit squash cohort contains 3 commits (git8, git2,
   git9, positions 11/13/14) not in this brief's allocation. The brief's
   "landed 25 git rows" and its 22-seat allocation are different counts;
   this study reports both under their own names and asserts nothing
   about the 3 interleaved rows' hub state beyond the brief facts at C5.
4. **First-try, as far as records bound it.** No FIX is named for git23
   (#10); B has exactly one commit in history and its file has not been
   touched since (#8) — B itself recorded its own checks at landing (#9,
   suite green). Hub notes are absent from the clone, so "first-try" is
   brief+git-bounded, not board-proven — and a hub FIX that produced no
   new commit would be invisible here.
5. **READY->LANDED is again unrecorded for this seat — four audits
   running.** r3wave18: bound only (>179 s). wave27: bound only (>216 s).
   wave29 (A): bound only (>232 s). This wave (B): bound only (>161 s).
   The READY instant exists only on the hub, so the one latency a leader
   watches (READY age at landing) is not computable from the clone — a
   recurring record gap, not a zero; B's bound even shrank (232 s -> 161 s)
   while the gap persisted.
6. **No brief-404/mirror lag on this seat, as far as records show.** B's
   file records no 404 (#3) and this row's brief was readable at claim;
   the fill16 brief-404 cohort named in the brief is other seats. Mirror
   lag, if any, left no trace in git or in B's own Limits — recorded
   here as an absence-of-evidence bound, not a proof it never happened.
7. **The flip leg is noise; the builder leg is the wait.** 161 s
   commit->LANDED of 2815 s filed->LANDED (5.7%); cohort-wide the squash
   sequence took 42 s and allocated flips 54 s (C1, C3). Throughput is
   set before the lander runs. Optimising flip order saves seconds.

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort ·
**C2 record support** (mechanism in git/brief) · **C3 cost** (5 = smallest)
· **C4 decidability** from records alone · **C5 verdict safety** (5 =
cannot change any land/hold outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the row's landed commit by row-id subject, check parent/child are the neighbouring cohort commits, single-file diff matches the row's FILES, blob diff vs main = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: align squash order vs flip order (identical here, C4) and state rank against its own denominator (25th of 25 commits, 22nd of 22 flips) before claiming queue-jumping, seat priority, or a flipped-out-of-turn row | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: stamp READY-at (and LANDED-at) in a clone-visible carrier — landing note, commit body, or study file — so READY->LANDED is computable; four git23 audits running it is bound-only (>179 s, >216 s, >232 s, >161 s) | 5 | 3 | 5 | 5 | 5 | 23* |
| 4 | R4: count landed rows and allocated flips under separate denominators — this wave is 25 squash commits vs 22 allocated flips (C5), and counting either as the other misstates the cohort | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 | R5: save time in the lander/flip leg or reorder seats — refuted here: flip leg 161 s of 2815 s (5.7%), order preserved exactly, drift only +12 s | 1 | 2 | 2 | 2 | 1 | 8 |

\* R2 and R3 tie on score; R2 ranks first because it is decidable from
records that exist today, while R3 requires a future note-format change.
**Do R1 first**: three git commands settle whether the brief's landed
claim is the real git object, before any latency, order, or lesson is
built on it.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2 years.
In-threshold dated sources: 8, plus 1 method row. All dates below are
git author dates or stated brief/doc dates, re-measured 2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill22 brief (cycle138 replacements; git23 allocation done 04:27:41Z LAST, 04:30:34Z probe OPEN=0, 11 READY rows awaiting verdicts) | 2026-12-12 | row t_261212043049106796 | LANDED instant, cohort context, freeze |
| 2 | tool: subject row B's own landed study (the deliverable of #5, blob-checked at #8) | 2026-12-12 | `studies/git23-wave29-landing-1212.md`, commit `8cf267b4dfc5` | subject deliverable; filed-encoding pattern `:84`; READY-before-squash bound pattern `:145`; its own recorded checks `:269-271` |
| 3 | tool: cohort squash log (25 commits 04:24:18Z–04:25:00Z, 24/24 parent links, base `3adb38101f925b…`) | 2026-12-12 | `git log --reverse 3adb381..8cf267b4`, 2026-12-12 | C1, C2, C5, commit column of offset table |
| 4 | tool: prior-wave last-flip audit, same position question (chain position vs subject-row trap) | 2026-12-12 | `studies/git14-wave28-lastflip-1212.md` (Date line) | last-flip audits recur across waves; identity trap pattern |
| 5 | tool: prior-wave first-flip audit (allocated-subset rank decidability) | 2026-12-12 | `studies/git11-wave28-firstflip-1212.md` (Date line) | first/last rank must be stated against its own denominator (C7) |
| 6 | tool: READY-to-LANDED latency study (READY age distribution; wave-time READY age is a look, not an alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (Date line) | context for the >161 s bound: minutes-scale READY waits are normal in a landing wave |
| 7 | tool: lander wave batching study (squash+flip throughput in a wave) | 2026-12-11 | `studies/lander-wave-batching-1210.md` (Date line) | cohort spans of 42 s / 54 s are the expected wave shape |
| 8 | tool: freshness thresholds | 2026-12-12 | `tools/study_freshness_check.py:4-8,30` (measured in this clone 2026-12-12) | 60 d / 2 y classes for this table |

Method (dated 2026-12-12): verify-by-object before analysing — resolve
the cited row's landed commit, check parent/child/diff/blob, align the
two cohort sequences, then compute legs; anchored in the evidence table
above (<= 2 y class).

Proven math (named, any age, kept out of the dated count): Little's law
(mean queue wait is order-independent on one work-conserving worker —
consistent with C4: order preservation changed no total; cited via
Source #2's identical use).

## Limits

- claim/SEEN/BURST/mirror/READY hub instants for B are absent from this
  clone; READY->LANDED is a >161 s bound, and "first-try" rests on the
  brief's FIX naming plus single-commit git history, not a board export.
- Filed instant (#1) is decoded from the row id using B's documented
  encoding (Source #2, `:84`); if the encoding differed for B, filed-based
  durations shift, commit->LANDED (161 s) does not.
- LANDED instants (C3, offset table) are brief-sourced; commit times,
  parents and blobs (C1, C2, C4, #8) are git-measured. Order equality
  (C4) is conditional on the brief's allocation list.
- The brief calls wave32 "25 git rows landed" and allocates 22 seats;
  in-clone, the 25-commit squash cohort (C1) has 3 commits (git8, git2,
  git9, C5) outside the allocation. This study reports both counts under
  their own names and asserts nothing about those rows' hub state beyond
  the brief facts recorded at C5. Flip instants for those 3 are not
  briefed, so C6's seam reading is consistency, not proof.
- Brief-404/mirror finding (#3, Findings 6) is absence of evidence in
  clone + brief, not a board export; a mirror delay that left neither
  trace would be invisible here.
- `tools/test_study_door.py` (FIRST-GO check named in the kit preamble)
  does not exist in this clone; door compliance is via the in-file STUDY
  note only, per B's recorded substitute. Not claimed to pass a door
  that is absent.
- n=1 row, n=25/22 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave32-lastflip-1212.md` — 43 (>= 5), measured 2026-12-12 (checker sub-agent measured 40 before this Check section was filled; final file re-measured).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave32-lastflip-1212.md` — exit 0: `dated=13 oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` — `5069 passed, 4 skipped, 309 xfailed in 236.80s` (checker sub-agent run 2026-12-12; this study adds no code).
- Scope: committed diff lists only `studies/git23-wave32-lastflip-1212.md` (harness delta reverted before commit, per Scope note).

## FILES

studies/git23-wave32-lastflip-1212.md (new)
