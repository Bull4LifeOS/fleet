# SL-GOAL study (fill24b): git1 wave29 landing audit — subject row t_261212025250aec6b3, squash commit 07ef445c at 2026-12-12T03:25:09Z, LANDED flip 2026-12-12T03:29:02Z

Slug: `git1-wave29-landing-1212` · Date: 2026-12-12 · Seat: git1 · Row (this study): t_261212034040ec54b9; subject (just-landed) row: t_261212025250aec6b3

Files: studies/git1-wave29-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone —
`studies/git1-wave29-landing-1212.md` does not exist before this write, no
`studies/*wave29*` file exists, and `git log --all -- studies/git1-wave29-landing-1212.md`
is empty. No other row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta (model/mcp
config written by the harness for this session) is present in this worktree.
DECIDED: it is not row work — it stays unstaged and uncommitted; the commit
and the staged diff list only this study file (add done by explicit path,
never `git add -A`).

Freeze times, stated once: hub counts are frozen at this row's brief
(leader probe 2026-12-12T03:40:27Z: OPEN=0 for the twenty-four allocated
seats; 7 READY rows git2/git3/git4/git5/git7/git8/git29 still awaiting
verdicts at that freeze; the separate HELP-blocked rows for git13/git21/git28
are not the landed rows audited here). Git facts are frozen at this clone's
HEAD `a6574fd07902` (authored 2026-12-12T03:53:11Z). Nothing below uses a
post-03:40:27Z hub count; the clone HEAD merely postdates the brief freeze.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git1's just-landed subject row `t_261212025250aec6b3`
  (SL-C restart-midturn reword; brief: done 2026-12-12T03:29:02Z): full
  note chain claim/SEEN -> READY -> LANDED as far as records allow,
  READY->LANDED latency (bound if the instant is unrecorded), first-try or
  FIX-rounds, squash equivalence verified by me against git objects (not
  assumed from the lander's note text), >=5 dated sources, ranked fleet
  lesson (first = do first).
- **BEST:** Re-measure the landed commit, its parent/child neighbours, and
  the whole 25-commit wave29 squash cohort in this clone; recompute every
  interval with stdlib datetime; label every timestamp git/doc/brief.
  Reuse the previous wave's audit structure
  (`studies/git23-wave27-landing-1212.md`) re-measured, not copied on trust.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `07ef445c81d1e8ec9b18ac988a5a6b5a42fb20de` authored
  2026-12-11T22:25:09-05:00 = 2026-12-12T03:25:09Z, 1 file
  (`skills/superleader/references/loop.md`) +8/-8, parent `4f03f7afc487`
  (git23), child `278dd3beee3b` (git37, parent = this commit); blob
  `894aa5461866` at that commit = blob at HEAD. Cohort: 25 commits
  2026-12-12T03:24:53Z–03:26:33Z, 24/24 parent links contiguous. Hub note
  times (SEEN/BURST/READY) are absent from this clone; the LANDED flip
  instant is brief-sourced. Door check `tools/test_study_door.py` does not
  exist in this clone (`ls tools/` = only `study_freshness_check.py`,
  2026-12-12); this in-file note is the house substitute — the door is not
  claimed to pass.
- **PLAN:** (1) evidence table with provenance per row; (2) computed stage
  durations for this row and the 24-seat cohort (squash span, flip span,
  order equality, per-seat commit->flip offsets); (3) findings incl.
  first-try bound and READY-latency limit; (4) ranked recipe, first = do
  first; (5) brief CHECK + freshness + full suite via the checker
  sub-agent, then hold each done-when against the file.
- **DONE-10/10:** this file is the only committed addition; evidence table
  carries the subject row id, landed commit sha and 03:29:02Z flip with
  provenance; READY->LANDED stated only as far as records allow (bound,
  never borrowed from cohort mates); >=5 dated in-threshold sources; every
  duration computed; ranked recipe first item = do first; brief CHECK
  `grep -cE` measured >=5; full suite green, last line on the READY note
  (final report line).

## Question

Did git1's wave29-landed row land first-try as a clean squash, how long
was each leg (READY->LANDED included, as far as records allow), and what
should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill24b brief (hub-sourced, not in this repo). The brief's
LANDED times are the lander's note text — the squash equivalence below
was verified against git objects, not assumed.

### This row — t_261212025250aec6b3, slug subject `C-restart-midturn-wait-for-open-turn`, seat git1

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant, pattern of Source #3) | 2026-12-12T02:52:50Z | git (id `t_261212025250aec6b3`) + doc pattern `studies/git23-wave27-landing-1212.md:84` (same encoding, previous-wave git23 row) |
| 2 | SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits) |
| 3 | READY posted | — (before #4, exact instant absent) | absent from clone; bound only, see durations. No READY instant for this id is stated in the brief, and none is transferred from cohort mates |
| 4 | Landed squash commit `07ef445c81d1e8ec9b18ac988a5a6b5a42fb20de`: 1 file `skills/superleader/references/loop.md` +8/−8, subject names row t_261212025250aec6b3 | 2026-12-12T03:25:09Z (2026-12-11T22:25:09-05:00) | git: `git show --stat 07ef445c`, re-measured 2026-12-12 |
| 5 | Parent = git23 landed commit `4f03f7afc487` (row t_2612120235004cfb7e, 03:25:07Z); child = git37 `278dd3beee3b` (row t_2612120224357b292c, 03:25:12Z, parent = #4) | 2026-12-12 | git: `%P` of #4 and child, 2026-12-12 |
| 6 | LANDED flip (brief allocation, git1) | 2026-12-12T03:29:02Z | brief (this row) |
| 7 | Squash equivalence check: single-file diff at #4 is exactly the subject row's FILES (`skills/superleader/references/loop.md`, +8/−8: STUDY header reworded, rule 17 joined into one command, checklist line aligned); blob at #4 `894aa546186624bccfdabf05857e59e2fb862827` = blob at HEAD; `git log --all --grep=t_261212025250aec6b3` = 1 commit (#4) | 2026-12-12 | git, executed 2026-12-12 |
| 8 | FIX on this row | none named | brief names no FIX for git1; #7 single-commit history. The STUDY header replaced at #4 belongs to the previous row t_26121116523776209a (its own landed pattern), not a FIX round on this row |
| 9 | Deliverable pin test re-run on HEAD | 5 passed | git/doc: `tests/test_exam_restart_midturn_loop.py`, run 2026-12-12 |

### Cohort placement — the wave29 squash cohort and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Squash cohort in author window | 25 commits, 2026-12-12T03:24:53Z–03:26:33Z (100 s span), base parent `355727ad1f54` | git: `git log --since=2026-12-12T03:24:00Z --until=2026-12-12T03:27:00Z main`, 2026-12-12 |
| C2 | Parent chain | 24/24 links: each commit's parent is the previous cohort commit — one contiguous mainline chain, no branching | git: `%H|%P` sweep executed 2026-12-12 |
| C3 | Brief LANDED flips (allocated) | 24 flips, 2026-12-12T03:28:45Z (git36, first) – 03:29:51Z (git24, last), 66 s span | brief (this row, allocation list) |
| C4 | Flip order == squash order for the allocated 24 | identical seat sequence (git36, git13, git26, git49, git39, git23, git1, git37, git35, git38, git34, git46, git33, git32, git43, git27, git28, git21, git30, git40, git50, git25, git22, git24) — executed comparison, 2026-12-12 | git + brief |
| C5 | 1 interleaved squash commit not in the allocated flips | git6 at 03:26:33Z (`8818f13a4127`, row t_2612120253140d8cbe) — last commit of the cohort window, not one of the 24 allocated flips in this brief; its hub state at the 03:40:27Z freeze is not stated for git6 in the brief and is not guessed here | git (C1) + brief (allocation list) |
| C6 | The squash gaps compress in the flip pass | squash span 98 s (allocated 24) -> flip span 66 s; commit->flip offsets decline 232–233 s early in the cohort to 200 s at the tail (git22/git24 after 12 s/4 s squash gaps) | computed 2026-12-12 |
| C7 | git1 position | 7th of 25 squash commits; 7th of 24 allocated flips; 17 s after first flip, 49 s before last flip | computed 2026-12-12 |

### Per-seat commit -> flip offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); flip times are brief allocation
times (C3). Offset range for the allocated 24: 200–233 s.

| Seat | Squash commit (UTC) | LANDED flip (UTC) | Offset (s) |
|---|---|---|---|
| git36 | 03:24:53 | 03:28:45 | 232 |
| git13 | 03:24:56 | 03:28:48 | 232 |
| git26 | 03:24:58 | 03:28:51 | 233 |
| git49 | 03:25:01 | 03:28:54 | 233 |
| git39 | 03:25:04 | 03:28:57 | 233 |
| git23 | 03:25:07 | 03:28:59 | 232 |
| **git1 (subject)** | **03:25:09** | **03:29:02** | **233** |
| git37 | 03:25:12 | 03:29:05 | 233 |
| git35 | 03:25:15 | 03:29:08 | 233 |
| git38 | 03:25:18 | 03:29:11 | 233 |
| git34 | 03:25:21 | 03:29:14 | 233 |
| git46 | 03:25:25 | 03:29:17 | 232 |
| git33 | 03:25:31 | 03:29:20 | 229 |
| git32 | 03:25:35 | 03:29:23 | 228 |
| git43 | 03:25:38 | 03:29:26 | 228 |
| git27 | 03:25:41 | 03:29:29 | 228 |
| git28 | 03:25:45 | 03:29:32 | 227 |
| git21 | 03:25:48 | 03:29:35 | 227 |
| git30 | 03:25:54 | 03:29:38 | 224 |
| git40 | 03:26:00 | 03:29:41 | 221 |
| git50 | 03:26:11 | 03:29:44 | 213 |
| git25 | 03:26:15 | 03:29:46 | 211 |
| git22 | 03:26:27 | 03:29:49 | 202 |
| git24 | 03:26:31 | 03:29:51 | 200 |

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Bound |
|---|---|---|
| Filed (#1) -> squash commit authored (#4) | 1939 s (32m19s) | git/doc pattern |
| Squash commit authored (#4) -> LANDED flip (#6) | 233 s (3m53s) | brief LANDED instant |
| Filed -> LANDED total | 2172 s (36m12s) | — |
| Builder-side share (filed->commit) | 1939/2172 = 89.3% | conditional on #1, #6 |
| READY -> LANDED | **not computable**: READY instant absent; READY precedes #4 (the lander squashes the READY branch — predecessor pattern, Source #3), so READY->LANDED > 233 s, exact value unrecorded | bound only |

Comparison legs from the previous wave's git23 audit (Source #3, cited not
duplicated): commit->LANDED was 216 s there; this row's 233 s is +17 s —
same order, and at the cohort maximum (233 s, tied by six early seats).
Author times in this cohort are the lander's squash sequence (25 commits,
mostly 2–3 s apart, C1/C2), not 25 builder commits — do not read #4 as
builder finish time.

## Findings

1. **Squash equivalence verified by object, not by note text.** The one
   commit naming this row (#4) has parent = previous cohort commit and
   child = next cohort commit (#5, C2), its single-file diff is exactly
   the subject row's FILES (+8/−8, #7), and its blob is byte-identical
   to HEAD's copy. The lander note text (flip 03:29:02Z, #6) and the git
   object agree on every check available in-clone.
2. **The flip pass replays squash order exactly, compressed — again.**
   C4: the 24 allocated flips follow squash order seat-for-seat, first
   git36 and last git24 on both clocks; git1 is 7th on both (C7). The
   pass ran ~3.3–3.9 min after the squash sequence (offsets 200–233 s)
   and compressed the 98 s squash span to 66 s (C6): the late squash
   gaps (11 s before git50, 12 s before git22) are not replayed. Any
   "seat jumped the queue" claim for wave29 is refuted by C4.
3. **Commit on main ≠ allocated flip — 1 of 25 here.** C5: the cohort
   window's last commit (git6, 03:26:33Z) is not among this brief's 24
   allocated flips. This wave the gap is 1/25 (4%), against 5/25 (20%)
   in wave27 (Source #3) — the sign of the trap is the same, the size
   shrank. Counting mainline commits as done rows still overcounts.
4. **First-try, as far as records bound it.** No FIX is named for git1
   (#8); the row has exactly one commit in history (#7) and its carrier
   file's pinned test is green on HEAD (#9). Hub notes are absent from
   the clone, so "first-try" is brief+git-bounded, not board-proven —
   and a hub FIX that produced no new commit would be invisible here.
5. **READY->LANDED is again unrecorded for this seat — a recurring
   record gap, not a zero.** Wave27 git23: bound only (>216 s,
   predecessor study). This wave: bound only (>233 s). Two waves
   running, the READY instant exists only on the hub, so the one
   latency a leader watches (READY age at landing) is not computable
   from the clone.
6. **The flip leg is noise; the builder leg is the wait.** 233 s
   commit->flip of 2172 s filed->flip (10.7%); cohort-wide the squash
   sequence took 100 s and flips 66 s (C1, C3). Throughput is set before
   the lander runs. Optimising flip order saves seconds.

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort ·
**C2 record support** (mechanism in git/brief) · **C3 cost** (5 = smallest)
· **C4 decidability** from records alone · **C5 verdict safety** (5 =
cannot change any land/hold outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the row's landed commit by row-id subject, check parent/child are the neighbouring cohort commits, single-file diff matches the row's FILES, blob diff vs HEAD = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: align squash order vs flip order (identical here, C4) before claiming queue-jumping, seat priority, or a flipped-out-of-turn row | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: stamp READY-at (and LANDED-at) in a clone-visible carrier — landing note, commit body, or study file — so READY->LANDED is computable; two waves running it is bound-only (>216 s wave27 git23, >233 s here) | 5 | 3 | 5 | 5 | 5 | 23* |
| 4 | R4: count done rows by verdicts/flips, never by mainline commits — this wave's mainline count overstates allocated flips by 1/25 (C5) | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 | R5: save time in the lander/flip leg or reorder seats — refuted here: flip leg 233 s of 2172 s (10.7%), order preserved exactly, late squash gaps not replayed | 1 | 2 | 2 | 2 | 1 | 8 |

\* R2 and R3 tie on score; R2 ranks first because it is decidable from
records that exist today, while R3 requires a future note-format change.
**Do R1 first**: three git commands settle whether the brief's landed
claim is the real git object, before any latency, order, or lesson is
built on it.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2 years.
In-threshold dated sources: 8, plus 1 method row. All dates below are
git author dates or stated brief dates, re-measured 2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill24b brief (cycle133 replacements; git1 allocation flip 03:29:02Z, 03:40:27Z probe OPEN=0, 7 READY rows awaiting verdicts) | 2026-12-12 | row t_261212034040ec54b9 | LANDED flip instant, cohort context, freeze |
| 2 | tool: subject row's landed squash commit (the deliverable of #4, blob-checked at #7) | 2026-12-12 | commit `07ef445c81d1` (authored 2026-12-11T22:25:09-05:00) | subject change; STUDY-note-first pattern in `loop.md:2` |
| 3 | tool: prior-wave landing audit, same two-pass pattern (READY-before-commit bound, row-id filing encoding, commit->LANDED 216 s) | 2026-12-12 | `studies/git23-wave27-landing-1212.md:84,135-141` | #1 encoding pattern, READY bound pattern, leg comparison |
| 4 | tool: cohort squash log (25 commits 03:24:53Z–03:26:33Z, 24/24 parent links, base `355727ad1f54`) | 2026-12-12 | `git log --since/--until` + `%H|%P` sweep, 2026-12-12 | C1, C2, C5, commit column of offset table |
| 5 | tool: subject deliverable's pin test (marker/rule/checklist fragments, numbering 1-17) | 2026-12-12 | `tests/test_exam_restart_midturn_loop.py`, re-run 2026-12-12: 5 passed | #9 deliverable still green on HEAD |
| 6 | tool: seat predecessor study (previous git1 double-landing audit; same seat, earlier wave) | 2026-12-12 | `studies/git1-double-landing-1212.md` (Date line) | two-clocks discipline: git committer times never relabelled as hub done_at |
| 7 | tool: READY-to-LANDED latency study (READY age distribution; wave-time READY age is a look, not an alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (Date line) | context for the >233 s bound: minutes-scale READY waits are normal in a landing wave |
| 8 | tool: freshness thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8,30`, commit `1a4a4c6` | 60 d / 2 y classes for this table |

Method (dated 2026-12-12): verify-by-object before analysing — resolve
the cited row's landed commit, check parent/child/diff/blob, align the
two cohort sequences, then compute legs; anchored in the evidence table
above (<= 2 y class).

Proven math (named, any age, kept out of the dated count): Little's law
(mean queue wait is order-independent on one work-conserving worker —
consistent with C4: order preservation changed no total; cited via
Source #3's identical use).

## Limits

- SEEN/BURST/mirror/READY hub instants for this row are absent from this
  clone; READY->LANDED is a >233 s bound, and "first-try" rests on the
  brief's FIX naming plus single-commit git history, not a board export.
- Filed instant (#1) is decoded from the row id using the predecessor's
  documented encoding (Source #3); if the encoding differed for this
  row, filed-based durations shift, commit->flip (233 s) does not.
- Flip instants (C3, offset table) are brief-sourced; commit times,
  parents and blobs (C1, C2, C4, #7) are git-measured. Order equality
  (C4) is conditional on the brief's allocation list.
- The brief calls wave29 "25 git rows landed"; in-clone, the 25-commit
  squash cohort (C1) contains 1 commit (git6, C5) not among this brief's
  24 allocated flips, and git6's hub state at freeze is not stated in
  the brief. This study reports both counts under their own names and
  does not reconcile the brief's "25" beyond that.
- `tools/test_study_door.py` (FIRST-GO check named in the kit preamble)
  does not exist in this clone (`ls tools/`, 2026-12-12); door
  compliance is via the in-file STUDY note only. Not claimed to pass a
  door that is absent.
- A pre-existing unstaged `opencode.json` harness delta is present in
  this worktree and is excluded from the commit (Scope note); final
  `git status` therefore shows that one harness file alongside this
  study, while the committed diff lists only this study file.
- n=1 row, n=25/24 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave29-landing-1212.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git1-wave29-landing-1212.md`
- Full suite: `python3 -m pytest -q`
- `git status` shows only this file added by this row (the pre-existing
  `opencode.json` harness edit, Scope note, is untouched and uncommitted).

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only.

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave29-landing-1212.md` -> 38, exit 0
(checker run; >=5 dated lines satisfied).
Freshness: `python3 tools/study_freshness_check.py studies/git1-wave29-landing-1212.md`
-> exit 0: `dated=14 oldest=2026-12-10 reference=2026-12-12` (checker run).
Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 146.61s`, exit 0
(checker run; this row adds no code).

## READY note (for row t_261212034040ec54b9; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_261212034040ec54b9 <sha>` — the study file
`studies/git1-wave29-landing-1212.md` added on this branch (one file
changed; harness `opencode.json` edit excluded, see Scope note). The brief
CHECK, freshness tool and full-suite outputs are pasted in the CHECK output
section above. Stand-down check (done-when 0): the file did not exist on
this base, so no sibling row's landing stands this row down.

## FILES

studies/git1-wave29-landing-1212.md (new)
