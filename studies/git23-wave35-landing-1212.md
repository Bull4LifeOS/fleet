# SL-GOAL study (fill23): git23 wave35 landing audit — subject row t_261212043049106796, squash commit 3f18963f at 2026-12-12T05:41:12Z, LANDED (done) flip 2026-12-12T05:44:24Z (second-last of wave)

Slug: `git23-wave35-landing-1212` · Date: 2026-12-12 · Seat: git23 · Row (this study): t_26121205492324d83e; subject (just-landed) row: t_261212043049106796

Files: studies/git23-wave35-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone before this
write — the allocated file does not exist
(`ls studies/git23-wave35-landing-1212.md` → no such file) and no `*wave35*`
slug exists in `studies/`. No other row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present
in this worktree (model/mcp config, not row work). DECIDED: it is reverted
before commit, so the committed diff and final `git status` list only this
study file (precedent `studies/git23-wave32-lastflip-1212.md:13-16`).

Freeze times, stated once: hub counts are frozen at this row's fill23 brief
(burst_lander landed 25 git rows 2026-12-12, done_at 05:43:28Z–05:44:26Z as
briefed; leader probe 2026-12-12T05:48:55Z: OPEN=0 for the twenty-three
allocated seats; ~10 READY rows still awaiting verdicts at that freeze, per
brief). Git facts are frozen at this clone's HEAD on `main`
`7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (authored
2026-12-12T05:52:54Z). Nothing below uses a post-05:48:55Z hub count; the
clone HEAD merely postdates the brief freeze.

Identity note (four chained rows, kept separate): **A** =
t_2612120235004cfb7e, subject of the wave29 study, LANDED
2026-12-12T03:28:59Z, deliverable `studies/git23-wave27-landing-1212.md`.
**B** = t_261212034046e95c76, subject of the wave32 study, LANDED
2026-12-12T04:27:41Z as the LAST flip of wave32, deliverable
`studies/git23-wave29-landing-1212.md`. **C** = t_261212043049106796 (this
study's subject), filed (id-encoded) 2026-12-12T04:30:49Z, deliverable
`studies/git23-wave32-lastflip-1212.md`, LANDED (done per brief)
2026-12-12T05:44:24Z. **D** = this row, t_26121205492324d83e, filed
(id-encoded) 2026-12-12T05:49:23Z, deliverable this file. B's and C's own
audits of their predecessors are cited below as sources, never conflated
with C's chain.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git23's just-landed subject row C
  `t_261212043049106796` (brief: done 2026-12-12T05:44:24Z): full note
  chain claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag
  if any, squash equivalence verified by me (not assumed from the
  lander's note text), >=5 dated sources, ranked fleet lesson
  (first = do first).
- **BEST:** Re-measure C's landed commit, its parent/child and the whole
  25-commit squash cohort in this clone; align squash order vs the 23
  brief LANDED times; recompute every interval with stdlib datetime;
  label every timestamp git/doc/brief. Reuse C's own landed study
  (`studies/git23-wave32-lastflip-1212.md`) for C-deliverable facts —
  re-measured by blob, not copied on trust.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `3f18963fcc3e5485603d6a33a7daf7ad6311f387` authored
  2026-12-12T00:41:12-05:00 = 2026-12-12T05:41:12Z, 1 file +304, parent
  `0dc8334c3318` (git22), child on main `e52887505a18` (git28, parent =
  this commit); blob `16280ad760dd` at that commit = blob on main.
  Cohort: 25 commits 2026-12-12T05:39:23Z–05:41:18Z from base
  `2ca394da9218…`, parent chain contiguous. Hub note times
  (claim/SEEN/mirror/READY) are absent from this clone; the LANDED/done
  instant 05:44:24Z is brief-sourced. Door check
  `tools/test_study_door.py` does not exist in this clone (measured
  2026-12-12 with `ls`; `tools/` holds `study_freshness_check.py`); this
  in-file note is the house substitute, as in C's own study — the door
  is not claimed to pass.
- **PLAN:** (1) evidence table with provenance per leg, incl. the
  brief-404/mirror question; (2) computed stage durations for C and the
  25/23 cohort (squash span, flip span, order equality, per-seat
  commit->flip offsets, non-allocated interleaves); (3) findings incl.
  first-try bound and READY-latency limit; (4) ranked recipe, first =
  do first; (5) brief CHECK + freshness + full suite via the checker
  sub-agent, then hold each done-when against the file.
- **DONE-10/10:** this file is the only committed addition; evidence
  table carries C's row id, landed commit sha and 05:44:24Z LANDED time
  with provenance; READY->LANDED stated only as far as records allow
  (bound, never borrowed from cohort mates); brief-404/mirror answered
  from records (none named for git23); >=5 dated in-threshold sources;
  every duration computed; ranked recipe first item = do first; brief
  CHECK `grep -cE` measured >=5; full suite green, last line on the
  READY note (final report line).

## Question

Did git23's wave35-landed study row land first-try as a clean squash in
second-last position, how long was each leg (READY->LANDED included, as
far as records allow), was there brief-404/mirror lag on this seat, and
what should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill23 brief (hub-sourced, not in this repo). The brief's
LANDED times are the lander's note text — the squash equivalence below
was verified against git objects, not assumed.

### This row — C: t_261212043049106796, slug `git23-wave32-lastflip-1212`, seat git23

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant, pattern of Source #2) | 2026-12-12T04:30:49Z | git (id `t_261212043049106796`) + doc pattern `studies/git23-wave32-lastflip-1212.md:100` (same encoding in C's own audit of B) |
| 2 | claim / SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits) |
| 3 | Brief-404 / mirror lag on this seat | none recorded | git+brief: C's file records no 404 (`studies/git23-wave32-lastflip-1212.md:270-287` Limits name hub absence, not a 404); this row's brief is readable and names brief-404 only for the separate fill16b cohort ("if your brief shows the same, wait for BRIEF-MIRROR" — it does not, for git23) |
| 4 | READY posted (at/by/sha) | — (before #5, exact instant absent) | absent from clone; hub-only, bound only, see durations |
| 5 | Landed squash commit `3f18963fcc3e5485603d6a33a7daf7ad6311f387`: 1 file `studies/git23-wave32-lastflip-1212.md` +304/−0, subject names row t_261212043049106796 | 2026-12-12T05:41:12Z (2026-12-12T00:41:12-05:00) | git: `git show --stat 3f18963f`, re-measured 2026-12-12 |
| 6 | Parent = git22 landed commit `0dc8334c3318` (row t_261212044811b7290d, 05:41:06Z); child on main = git28 `e52887505a18` (05:41:18Z, parent = #5) | 2026-12-12 | git: `git show -s --format=%H\|%P` both neighbours, 2026-12-12 |
| 7 | LANDED / done (brief allocation, git23) | 2026-12-12T05:44:24Z | brief (this row, fill23 allocation) |
| 8 | Squash equivalence check: single-file diff at #5 is exactly C's FILES (`studies/git23-wave32-lastflip-1212.md`, +304); blob at #5 `16280ad760dd825413e605424e1f0fcab712c8eb` = blob on main; `git log --all --grep=t_261212043049106796` = 1 commit (#5), and that file's history is still only #5 | 2026-12-12 | git, executed 2026-12-12 |
| 9 | C's own recorded checks at its landing (grep=43, freshness dated=13, suite `5069 passed, 4 skipped, 309 xfailed`) | 2026-12-12 | doc: `studies/git23-wave32-lastflip-1212.md:297-300` |
| 10 | FIX on this row | none named | brief names no FIX for git23; #8 single-commit history |

### Cohort placement — the wave35 squash cohort and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Squash cohort in author window | 25 commits, 2026-12-12T05:39:23Z–05:41:18Z (115 s span), base parent `2ca394da9218bd1890518bd5d74f194689c8fd85` | git: `git log --reverse 2ca394da..e5288750`, 2026-12-12 |
| C2 | Parent chain | 24/24 links: each commit's parent is the previous cohort commit — one contiguous mainline chain, no branching; first commit's parent is the base | git: `%H\|%P` sweep executed 2026-12-12 |
| C3 | Brief LANDED times (allocated 23) | 23 times, 2026-12-12T05:43:28Z (git34, first) – 05:44:26Z (git28, last), 58 s span | brief (this fill23 allocation list) |
| C4 | Flip order == squash order for the allocated 23 | identical seat sequence (git34, git18, git32, git13, git20, git35, git39, git26, git24, git19, git31, git12, git40, git3, git17, git27, git6, git29, git30, git21, git22, git23, git28) — executed comparison, 2026-12-12 | git + brief |
| C5 | 2 squash commits not in the allocated 23 | git4 wave33 study (`1ef064a27f6a`, 05:39:45Z, position 6/25), git9 SL-PLAN round 31 areas C D (`5cdc6a264657`, 05:40:02Z, position 11/25) — interleaved inside the cohort on main; this study asserts nothing about their hub state beyond being unpublished in this brief's allocation | git (C1) + brief (allocation) |
| C6 | Flip gaps at the interleave seams | brief flip gaps are 2–5 s except none larger; the largest gap is 5 s (git24->git19), spanning position 11 where git9 sits; the git4 seam (position 6) shows no enlarged gap (git20->git35 = 4 s) — consistent with the flip pass mostly ignoring interleaves, not proof of their flip instants | computed 2026-12-12 |
| C7 | git23 position | 24th of 25 squash commits; 22nd of 23 allocated flips; 56 s after first flip, 2 s before last flip (git28) on both clocks | computed + git, 2026-12-12 |

### Per-seat commit -> LANDED offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); LANDED times are brief allocation
times (C3), in squash order. Offset range for the allocated 23: 188–245 s,
drifting −57 s head-to-tail (flip cadence 58 s vs squash allocated span
115 s over the same endpoints — the pass compresses, opposite to wave32).

| Seat | Squash commit (UTC) | LANDED (UTC) | Offset (s) |
|---|---|---|---|
| git34 | 05:39:23 | 05:43:28 | 245 |
| git18 | 05:39:27 | 05:43:32 | 245 |
| git32 | 05:39:36 | 05:43:34 | 238 |
| git13 | 05:39:39 | 05:43:36 | 237 |
| git20 | 05:39:42 | 05:43:39 | 237 |
| git35 | 05:39:49 | 05:43:43 | 234 |
| git39 | 05:39:51 | 05:43:46 | 235 |
| git26 | 05:39:54 | 05:43:48 | 234 |
| git24 | 05:39:58 | 05:43:51 | 233 |
| git19 | 05:40:06 | 05:43:56 | 230 |
| git31 | 05:40:09 | 05:43:58 | 229 |
| git12 | 05:40:13 | 05:44:00 | 227 |
| git40 | 05:40:18 | 05:44:03 | 225 |
| git3 | 05:40:22 | 05:44:06 | 224 |
| git17 | 05:40:26 | 05:44:08 | 222 |
| git27 | 05:40:34 | 05:44:10 | 216 |
| git6 | 05:40:41 | 05:44:12 | 211 |
| git29 | 05:40:49 | 05:44:15 | 206 |
| git30 | 05:40:54 | 05:44:17 | 203 |
| git21 | 05:41:01 | 05:44:19 | 198 |
| git22 | 05:41:06 | 05:44:21 | 195 |
| **git23 (subject C)** | **05:41:12** | **05:44:24** | **192** |
| git28 | 05:41:18 | 05:44:26 | 188 |

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Bound |
|---|---|---|
| Filed (#1) -> squash commit authored (#5) | 4223 s (70m23s) | git/doc pattern |
| Squash commit authored (#5) -> LANDED (#7) | 192 s (3m12s) | brief LANDED instant |
| Filed -> LANDED total | 4415 s (73m35s) | — |
| Builder-side share (filed->commit) | 4223/4415 = 95.7% | conditional on #1, #7 |
| READY -> LANDED | **not computable**: READY instant absent; READY precedes #5 (the lander squashes the READY branch — C's own bound pattern, `studies/git23-wave32-lastflip-1212.md:163`), so READY->LANDED > 192 s, exact value unrecorded | bound only |

Comparison legs from C's own audit of B (Source #2, cited not
duplicated): commit->LANDED was 161 s for B and 232 s for A; C's 192 s
sits between them, while its filed->commit leg (4223 s) exceeds B's
2654 s and A's 3007 s. Author times in this cohort are the lander's
squash sequence (25 commits in 115 s, C1/C2), not 25 builder commits —
do not read #5 as builder finish time.

## Findings

1. **Squash equivalence verified by object, not by note text.** No sha is
   quoted in the allocation for this seat, so the verification runs the
   other way: the one commit naming C (#5) has parent = previous cohort
   commit and child = next main commit (#6, C2), its single-file diff is
   exactly C's FILES (+304, #8), and its blob is byte-identical to main's
   copy. The lander note text (done 05:44:24Z) and the git object agree
   on every check available in-clone.
2. **Second-last flip is an exact replay of squash order, compressed.**
   C4: the 23 allocated LANDED times follow squash order seat-for-seat,
   first git34 and last git28 on both clocks, with git23 second-last on
   both. The pass ran 188–245 s after the squash sequence (offset table)
   and compressed 115 s of squash into 58 s of flips (−57 s drift) —
   the opposite sign to wave32's +12 s stretch, on a 42 s cohort. Drift
   sign carries no queue information; order preservation does.
3. **Denominators must stay separate: 25 commits, 23 allocated flips.**
   C1/C5: the 25-commit squash cohort contains 2 commits (git4, git9,
   positions 6/11) not in this brief's allocation. The brief's "landed
   25 git rows" and its 23-seat allocation are different counts; this
   study reports both under their own names and asserts nothing about
   the 2 interleaved rows' hub state beyond the brief facts at C5.
4. **First-try, as far as records bound it.** No FIX is named for git23
   (#10); C has exactly one commit in history and its file has not been
   touched since (#8) — C itself recorded its own checks at landing (#9,
   suite green). Hub notes are absent from the clone, so "first-try" is
   brief+git-bounded, not board-proven — and a hub FIX that produced no
   new commit would be invisible here.
5. **READY->LANDED is again unrecorded for this seat — five audits
   running.** r3wave18: bound only (>179 s). wave27: bound only
   (>216 s). wave29 (A): bound only (>232 s). wave32 (B): bound only
   (>161 s). This wave (C): bound only (>192 s). The READY instant
   exists only on the hub, so the one latency a leader watches (READY
   age at landing) is not computable from the clone — a recurring
   record gap, not a zero; C's bound grew back (161 s -> 192 s) while
   the gap persisted.
6. **No brief-404/mirror lag on this seat, as far as records show.** C's
   file records no 404 (#3) and this row's brief was readable at claim;
   the fill16b brief-404 cohort named in the brief is other seats.
   Mirror lag, if any, left no trace in git or in C's own Limits —
   recorded here as an absence-of-evidence bound, not a proof it never
   happened.
7. **The flip leg is noise; the builder leg is the wait.** 192 s
   commit->LANDED of 4415 s filed->LANDED (4.3%); cohort-wide the squash
   sequence took 115 s and allocated flips 58 s (C1, C3). Throughput is
   set before the lander runs. Optimising flip order saves seconds.

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort ·
**C2 record support** (mechanism in git/brief) · **C3 cost** (5 = smallest)
· **C4 decidability** from records alone · **C5 verdict safety** (5 =
cannot change any land/hold outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the row's landed commit by row-id subject, check parent/child are the neighbouring cohort commits, single-file diff matches the row's FILES, blob diff vs main = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: align squash order vs flip order (identical here, C4) and state rank against its own denominator (24th of 25 commits, 22nd of 23 flips) before claiming queue-jumping, seat priority, or a flipped-out-of-turn row | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: stamp READY-at (and LANDED-at) in a clone-visible carrier — landing note, commit body, or study file — so READY->LANDED is computable; five git23 audits running it is bound-only (>179 s, >216 s, >232 s, >161 s, >192 s) | 5 | 3 | 5 | 5 | 5 | 23* |
| 4 | R4: count landed rows and allocated flips under separate denominators — this wave is 25 squash commits vs 23 allocated flips (C5), and counting either as the other misstates the cohort | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 | R5: save time in the lander/flip leg or reorder seats — refuted here: flip leg 192 s of 4415 s (4.3%), order preserved exactly, drift −57 s carries no priority signal | 1 | 2 | 2 | 2 | 1 | 8 |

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
| 1 | This row's fill23 brief (cycle146 replacements; git23 allocation done 05:44:24Z, 05:48:55Z probe OPEN=0, ~10 READY rows awaiting verdicts) | 2026-12-12 | row t_26121205492324d83e | LANDED instant, cohort context, freeze |
| 2 | tool: subject row C's own landed study (the deliverable of #5, blob-checked at #8) | 2026-12-12 | `studies/git23-wave32-lastflip-1212.md`, commit `3f18963fcc3e` | subject deliverable; filed-encoding pattern `:100`; READY-before-squash bound pattern `:163`; its own recorded checks `:297-300` |
| 3 | tool: cohort squash log (25 commits 05:39:23Z–05:41:18Z, 24/24 parent links, base `2ca394da9218…`) | 2026-12-12 | `git log --reverse 2ca394da..e5288750`, 2026-12-12 | C1, C2, C5, commit column of offset table |
| 4 | tool: READY-to-LANDED latency study (READY age distribution; wave-time READY age is a look, not an alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (Date line) | context for the >192 s bound: minutes-scale READY waits are normal in a landing wave |
| 5 | tool: lander wave batching study (squash+flip throughput in a wave) | 2026-12-11 | `studies/lander-wave-batching-1210.md` (Date line) | cohort spans of 115 s / 58 s are the expected wave shape |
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

- claim/SEEN/BURST/mirror/READY hub instants for C are absent from this
  clone; READY->LANDED is a >192 s bound, and "first-try" rests on the
  brief's FIX naming plus single-commit git history, not a board export.
- Filed instant (#1) is decoded from the row id using C's documented
  encoding (Source #2, `:100`); if the encoding differed for C,
  filed-based durations shift, commit->LANDED (192 s) does not.
- LANDED instants (C3, offset table) are brief-sourced; commit times,
  parents and blobs (C1, C2, C4, #8) are git-measured. Order equality
  (C4) is conditional on the brief's allocation list.
- The brief calls wave35 "25 git rows landed" and allocates 23 seats;
  in-clone, the 25-commit squash cohort (C1) has 2 commits (git4, git9,
  C5) outside the allocation. This study reports both counts under
  their own names and asserts nothing about those rows' hub state
  beyond the brief facts recorded at C5. Flip instants for those 2 are
  not briefed, so C6's seam reading is consistency, not proof.
- Brief-404/mirror finding (#3, Findings 6) is absence of evidence in
  clone + brief, not a board export; a mirror delay that left neither
  trace would be invisible here.
- `tools/test_study_door.py` (FIRST-GO check named in the kit preamble)
  does not exist in this clone (measured 2026-12-12); door compliance
  is via the in-file STUDY note only, per C's recorded substitute. Not
  claimed to pass a door that is absent.
- n=1 row, n=25/23 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave35-landing-1212.md` — 45 (>= 5), measured 2026-12-12 (checker sub-agent; final file re-measured by parent before commit).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave35-landing-1212.md` — exit 0: `dated=12 oldest=2026-12-10 reference=2026-12-12` (checker sub-agent, 2026-12-12).
- Full suite: `python3 -m pytest -q` — `5069 passed, 4 skipped, 309 xfailed in 152.35s` (checker sub-agent run 2026-12-12; this study adds no code).
- Scope: committed diff lists only `studies/git23-wave35-landing-1212.md` (harness delta reverted before commit, per Scope note).

## FILES

studies/git23-wave35-landing-1212.md (new)
