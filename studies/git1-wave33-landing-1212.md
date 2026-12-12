# SL-GOAL study (fill11): git1 wave33 landing audit — subject row t_26121203525107b859, squash commit 6600cf99 at 2026-12-12T04:39:18Z, LANDED flip 2026-12-12T04:41:23Z

Slug: `git1-wave33-landing-1212` · Date: 2026-12-12 · Seat: git1 · Row (this study): t_2612120447559e665a; subject (just-landed) row: t_26121203525107b859

Files: studies/git1-wave33-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone —
`studies/git1-wave33-landing-1212.md` does not exist before this write, no
`studies/*wave33*` file exists, and
`git log --all -- studies/git1-wave33-landing-1212.md` is empty. No other
row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta (model/mcp
config written by the harness for this session) is present in this worktree.
DECIDED: it is not row work — it stays unstaged and uncommitted; the commit
and the staged diff list only this study file (add done by explicit path,
never `git add -A`).

Freeze times, stated once: hub counts are frozen at this row's brief
(leader probe 2026-12-12T04:47:46Z: OPEN=0 for the eleven allocated seats;
the brief's other context — 16 fill16 rows claimed-stuck BURST brief-404,
the git15 WORKFLOW-PATCH evidence-only row, HELP-blocked 7 — is context,
not the landed rows audited here). The brief Intent window for the eleven
flips is 2026-12-12T04:41:14Z–04:41:45Z while its allocation list runs
04:41:23Z–04:41:45Z; both are reported under their own names below (C3).
Git facts are frozen at this clone's HEAD
`f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (authored
2026-12-12T04:53:05Z, parent = last cohort commit). Nothing below uses a
post-04:47:46Z hub count; the clone HEAD merely postdates the brief freeze.
This study's own row id encodes filed 2026-12-12T04:47:55Z.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git1's just-landed subject row `t_26121203525107b859`
  (SL-A C12 free-model price-check reword; brief: done 2026-12-12T04:41:23Z,
  first flip of the window): full note chain claim/SEEN/mirror -> READY ->
  LANDED as far as records allow, READY->LANDED latency (bound if the
  instant is unrecorded), first-try or FIX-rounds, brief-404/mirror lag if
  any leg of it is recorded for this seat, squash equivalence verified by
  me against git objects (not assumed from the lander's note text),
  >=5 dated sources, ranked fleet lesson (first = do first).
- **BEST:** Re-measure the landed commit, its parent/child neighbours, and
  the whole 11-commit wave33 squash cohort in this clone; recompute every
  interval with stdlib datetime; label every timestamp git/doc/brief.
  Reuse the previous git1 wave audit structure
  (`studies/git1-wave29-landing-1212.md`) re-measured, not copied on trust.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `6600cf99adaf3d6a74c6ab7fca3ab7c395bab2b8` authored
  2026-12-11T23:39:18-05:00 = 2026-12-12T04:39:18Z, 1 file
  (`skills/superleader/references/cost-routing.md`) +8/-8, parent
  `8cf267b4dfc5`, child `673ad4ebe17e` (git22, parent = this commit); blob
  `e2d644230434` at that commit = blob at HEAD. Cohort: 11 commits
  2026-12-12T04:39:18Z–04:39:35Z, 10/10 parent links contiguous, exactly
  the 11 allocated seats. Hub note times (SEEN/BURST/READY) are absent
  from this clone; the LANDED flip instant is brief-sourced. Door check
  `tools/test_study_door.py` does not exist in this clone (`ls tools/` =
  only `study_freshness_check.py`, 2026-12-12); this in-file note is the
  house substitute — the door is not claimed to pass.
- **PLAN:** (1) evidence table with provenance per row; (2) computed stage
  durations for this row and the 11-seat cohort (squash span, flip span,
  order equality, per-seat commit->flip offsets); (3) findings incl.
  first-try bound, READY-latency limit, and the Intent-vs-allocation
  window discrepancy; (4) ranked recipe, first = do first; (5) brief
  CHECK + freshness + full suite via the checker sub-agent, then hold
  each done-when against the file.
- **DONE-10/10:** this file is the only committed addition; evidence table
  carries the subject row id, landed commit sha and 04:41:23Z flip with
  provenance; READY->LANDED stated only as far as records allow (bound,
  never borrowed from cohort mates); >=5 dated in-threshold sources; every
  duration computed; ranked recipe first item = do first; brief CHECK
  `grep -cE` measured >=5; full suite green, last line on the READY note
  (final report line).

## Question

Did git1's wave33-landed row land first-try as a clean squash, how long
was each leg (READY->LANDED included, as far as records allow), and what
should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill11 brief (hub-sourced, not in this repo). The brief's
LANDED times are the lander's note text — the squash equivalence below
was verified against git objects, not assumed. The brief allocation
quotes no LANDED sha, so the sha in #4 is the one verified here.

### This row — t_26121203525107b859, slug subject `A-c12-free-model-price-check`, seat git1

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant, pattern of Source #4) | 2026-12-12T03:52:51Z | git (id `t_26121203525107b859`) + doc pattern `studies/git1-wave29-landing-1212.md:84` (same encoding, previous-wave git1 row) |
| 2 | SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits). The brief names no brief-404/mirror leg for git1 (plain allocation line); the fill3 seats git3/git4/git6 and fill15 seat git9 carry brief-named 404->mirror chains (brief allocation). Mechanism in tree: a not-readable brief posts BURST (`burst/supervisor.py:429`, read 2026-12-12), and SEEN+READY post only after the branch is pushed and pytest exits 0 (`burst/supervisor.py:490-491`, read 2026-12-12) |
| 3 | READY posted | — (before #4, exact instant absent) | absent from clone; bound only, see durations. No READY instant for this id is stated in the brief, and none is transferred from cohort mates |
| 4 | Landed squash commit `6600cf99adaf3d6a74c6ab7fca3ab7c395bab2b8`: 1 file `skills/superleader/references/cost-routing.md` +8/-8, subject names row t_26121203525107b859 | 2026-12-12T04:39:18Z (2026-12-11T23:39:18-05:00) | git: `git show --stat 6600cf99`, re-measured 2026-12-12 |
| 5 | Parent = `8cf267b4dfc5` (git23 wave29 study, 2026-12-12T04:25:00Z); child = git22 `673ad4ebe17e` (row t_2612120340457d664d, 04:39:21Z, parent = #4) | 2026-12-12 | git: `%P` of #4 and child, 2026-12-12 |
| 6 | LANDED flip (brief allocation, git1; brief calls git1 the first flip of the window) | 2026-12-12T04:41:23Z | brief (this row) |
| 7 | Squash equivalence check: single-file diff at #4 is exactly the subject row's FILES (`skills/superleader/references/cost-routing.md`, +8/-8: own-row STUDY header, rule 14 reworded to the verb-led listing check, one checklist line aligned); blob at #4 `e2d644230434240c18def789395d75ad3dfcf21d` = blob at HEAD; `git log --all --grep=t_26121203525107b859` = 1 commit (#4) | 2026-12-12 | git, executed 2026-12-12 |
| 8 | FIX on this row | none named | brief names no FIX for git1; #7 single-commit history. The STUDY header replaced at #4 belongs to the previous row t_26121120523977414c (its own landed pattern), not a FIX round on this row |
| 9 | Deliverable pin test re-run on HEAD | 5 passed | git/doc: `tests/test_exam_c12_free_model_price.py`, run 2026-12-12 |

### Cohort placement — the wave33 squash cohort and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Squash cohort in author window | 11 commits, 2026-12-12T04:39:18Z–04:39:35Z (17 s span), base parent `8cf267b4dfc5` — exactly the 11 allocated seats, no interleaved commit: a `--since/--until` sweep of the window returns 11 commits and every one is an allocated seat | git: `git log --since=2026-12-12T04:38:00Z --until=2026-12-12T04:41:00Z`, 2026-12-12 |
| C2 | Parent chain | 10/10 links: each commit's parent is the previous cohort commit — one contiguous mainline chain, no branching; HEAD `f4ea304727ec` is a child of the last cohort commit (git9) | git: `%H|%P` sweep executed 2026-12-12 |
| C3 | Brief LANDED flips | allocated 11 flips 2026-12-12T04:41:23Z (git1, first) – 04:41:45Z (git9, last), 22 s span. The brief Intent additionally states the window as 04:41:14Z–04:41:45Z (31 s); the 04:41:14Z start is 9 s before the first allocated flip and no seat is named for it in the allocation — reported here as stated, not reconciled by guessing a seat | brief (this row, Intent + allocation list) |
| C4 | Flip order == squash order for the allocated 11 | identical seat sequence (git1, git22, git10, git4, git5, git2, git3, git7, git6, git8, git9) on both clocks — executed comparison, 2026-12-12 | git + brief |
| C5 | Commit->flip offsets compress to a tight band | 124–130 s (mean 126.27 s, computed 2026-12-12) against 200–233 s in wave29 (Source #4) and the 201–234 s band reported for wave28 (`studies/git10-wave28-landing-1212.md:141`, 2026-12-12): this wave's flip pass ran ~2.1 min after the squash sequence, roughly half the previous git1 wave's lag | git + brief, computed 2026-12-12 |
| C6 | The flip span expands slightly instead of compressing | squash span 17 s (gaps 3,1,2,2,1,2,1,2,2,1 s) -> allocated flip span 22 s (gaps 2,2,2,2,2,2,2,3,2,3 s): the flip pass runs at an even ~2 s cadence and does not replay the squash gaps — the mirror image of wave29, where the pass compressed 98 s to 66 s (Source #4) | computed 2026-12-12 |
| C7 | git1 position | 1st of 11 squash commits; 1st of 11 allocated flips; 0 s after first allocated flip, 22 s before last allocated flip | computed 2026-12-12 |

### Per-seat commit -> flip offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); flip times are brief allocation
times (C3). Listed in squash order (== flip order, C4). Offset range
for the allocated 11: 124–130 s.

| Seat | Squash commit (UTC) | LANDED flip (UTC) | Offset (s) |
|---|---|---|---|
| **git1 (subject)** | **04:39:18** | **04:41:23** | **125** |
| git22 | 04:39:21 | 04:41:25 | 124 |
| git10 | 04:39:22 | 04:41:27 | 125 |
| git4 | 04:39:24 | 04:41:29 | 125 |
| git5 | 04:39:26 | 04:41:31 | 125 |
| git2 | 04:39:27 | 04:41:33 | 126 |
| git3 | 04:39:29 | 04:41:35 | 126 |
| git7 | 04:39:30 | 04:41:37 | 127 |
| git6 | 04:39:32 | 04:41:40 | 128 |
| git8 | 04:39:34 | 04:41:42 | 128 |
| git9 | 04:39:35 | 04:41:45 | 130 |

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Bound |
|---|---|---|
| Filed (#1) -> squash commit authored (#4) | 2787 s (46m27s) | git/doc pattern |
| Squash commit authored (#4) -> LANDED flip (#6) | 125 s (2m05s) | brief LANDED instant |
| Filed -> LANDED total | 2912 s (48m32s) | — |
| Builder-side share (filed->commit) | 2787/2912 = 95.7% | conditional on #1, #6 |
| READY -> LANDED | **not computable**: READY instant absent; READY precedes #4 (the lander squashes the READY branch after SEEN+READY post on a green pushed branch, `burst/supervisor.py:490-491`), so READY->LANDED > 125 s, exact value unrecorded | bound only |

Comparison legs from the previous git1 wave audit (Source #4, cited not
duplicated): commit->LANDED was 233 s there; this row's 125 s is -108 s
— the flip leg roughly halved while the order law (C4) held exactly.
Author times in this cohort are the lander's squash sequence (11
commits, 17 s total, C1), not 11 builder commits — do not read #4 as
builder finish time.

## Findings

1. **Squash equivalence verified by object, not by note text.** The one
   commit naming this row (#4) has parent = previous mainline commit
   and child = next cohort commit (#5, C2), its single-file diff is
   exactly the subject row's FILES (+8/-8, #7), and its blob is
   byte-identical to HEAD's copy. The lander note text (flip
   04:41:23Z, #6) and the git object agree on every check available
   in-clone.
2. **The flip pass replays squash order exactly, at an even cadence —
   again.** C4: the 11 allocated flips follow squash order
   seat-for-seat, first git1 and last git9 on both clocks; git1 is 1st
   on both (C7). The pass ran ~2.1 min after the squash sequence
   (offsets 124–130 s, C5) and expanded the 17 s squash span to 22 s
   (C6). Any "seat jumped the queue" claim for wave33 is refuted by C4.
3. **Commit count == allocated flip count this wave — 11 = 11.** C1:
   the window sweep returns exactly the 11 allocated seats, no
   interleaved extra commit (against 25 commits vs 24 allocated flips
   in wave29, Source #4). The remaining count trap is definitional:
   the brief Intent window starts 04:41:14Z, 9 s before the first
   allocated flip, with no seat named for that instant (C3) — window
   text and allocation list must be quoted separately, never merged.
4. **First-try, as far as records bound it.** No FIX is named for git1
   (#8); every one of the 11 cohort rows has exactly one commit in
   history (`--grep` count 1 each, measured 2026-12-12); the subject
   carrier file's pin test is green on HEAD (#9). Hub notes are absent
   from the clone, so "first-try" is brief+git-bounded, not
   board-proven — and a hub FIX that produced no new commit would be
   invisible here. Brief-404/mirror lag is likewise hub-side: the
   brief names that chain for the fill3 seats (git3/git4/git6) and the
   fill15 seat git9, and names no such leg for git1 (#2).
5. **READY->LANDED is again unrecorded for this seat — a recurring
   record gap, not a zero.** Wave27 git23: bound only (>216 s,
   predecessor study). Wave29 git1: bound only (>233 s, Source #4).
   This wave: bound only (>125 s). Three waves running, the READY
   instant exists only on the hub, so the one latency a leader watches
   (READY age at landing) is not computable from the clone. The bound
   shrank this wave because the commit->flip leg shrank (C5), not
   because READY was recorded any better.
6. **The flip leg is noise; the builder leg is the wait.** 125 s
   commit->flip of 2912 s filed->flip (4.3%); cohort-wide the squash
   sequence took 17 s and the allocated flips 22 s (C1, C3).
   Throughput is set before the lander runs. Optimising flip order
   saves seconds.

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort ·
**C2 record support** (mechanism in git/brief) · **C3 cost** (5 =
smallest) · **C4 decidability** from records alone · **C5 verdict
safety** (5 = cannot change any land/hold outcome). Scores are this
study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the row's landed commit by row-id subject, check parent/child are the neighbouring cohort commits, single-file diff matches the row's FILES, blob diff vs HEAD = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: align squash order vs flip order (identical here, C4) before claiming queue-jumping, seat priority, or a flipped-out-of-turn row | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: stamp READY-at (and LANDED-at) in a clone-visible carrier — landing note, commit body, or study file — so READY->LANDED is computable; three waves running it is bound-only (>216 s wave27 git23, >233 s wave29 git1, >125 s here) | 5 | 3 | 5 | 5 | 5 | 23* |
| 4 | R4: quote the brief Intent window and the allocation list separately, and count done rows by flips, never by mainline commits — here the counts agree (11 = 11, C1) but the Intent window starts 9 s before the first allocated flip with no seat named (C3) | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 | R5: save time in the lander/flip leg or reorder seats — refuted here: flip leg 125 s of 2912 s (4.3%), order preserved exactly, even ~2 s flip cadence regardless of squash gaps (C6) | 1 | 2 | 2 | 2 | 1 | 8 |

\* R2 and R3 tie on score; R2 ranks first because it is decidable from
records that exist today, while R3 requires a future note-format
change. **Do R1 first**: three git commands settle whether the brief's
landed claim is the real git object, before any latency, order, or
lesson is built on it.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2
years. In-threshold dated sources: 8, plus 1 method row. All dates
below are git author dates or stated brief dates, re-measured
2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill11 brief (cycle140 replacements; git1 allocation flip 04:41:23Z first of window, Intent window 04:41:14Z–04:41:45Z, 04:47:46Z probe OPEN=0) | 2026-12-12 | row t_2612120447559e665a | LANDED flip instants, cohort context, freeze, C3 discrepancy |
| 2 | tool: subject row's landed squash commit (the deliverable of #4, blob-checked at #7) | 2026-12-12 | commit `6600cf99adaf` (authored 2026-12-11T23:39:18-05:00) | subject change; STUDY-note-first pattern in `cost-routing.md:2` |
| 3 | tool: cohort squash log (11 commits 04:39:18Z–04:39:35Z, 10/10 parent links, base `8cf267b4dfc5`) | 2026-12-12 | `git log --since/--until` + `%H|%P` sweep, 2026-12-12 | C1, C2, C4, commit column of offset table |
| 4 | tool: seat predecessor audit, previous git1 wave (row-id filing encoding, commit->LANDED 233 s, 25-vs-24 count gap) | 2026-12-12 | `studies/git1-wave29-landing-1212.md:84,106-136` | #1 encoding pattern, READY bound pattern, leg comparisons |
| 5 | tool: subject deliverable's pin test (marker/rule/checklist fragments for C12 rule 14) | 2026-12-12 | `tests/test_exam_c12_free_model_price.py`, re-run 2026-12-12: 5 passed | #9 deliverable still green on HEAD |
| 6 | tool: fill15 seat audit recording hub-note absence and the fill3 brief-404 freeze | 2026-12-12 | `studies/git9-wave28-landing-1212.md:75,81` | #2 mechanism context; fill3 404 lag existed at the 03:16:09Z freeze |
| 7 | tool: READY-to-LANDED latency study (READY age distribution; wave-time READY age is a look, not an alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (Date line) | context for the >125 s bound: minutes-scale READY waits are normal in a landing wave |
| 8 | tool: freshness thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8,30`, commit `1a4a4c6` | 60 d / 2 y classes for this table |

Method (dated 2026-12-12): verify-by-object before analysing — resolve
the cited row's landed commit, check parent/child/diff/blob, align the
two cohort sequences, then compute legs; anchored in the evidence
table above (<= 2 y class).

Proven math (named, any age, kept out of the dated count): Little's
law (mean queue wait is order-independent on one work-conserving
worker — consistent with C4: order preservation changed no total;
cited via Source #4's identical use).

## Limits

- SEEN/BURST/mirror/READY hub instants for this row are absent from
  this clone; READY->LANDED is a >125 s bound, and "first-try" rests
  on the brief's FIX naming plus single-commit git history, not a
  board export.
- Filed instant (#1) is decoded from the row id using the
  predecessor's documented encoding (Source #4); if the encoding
  differed for this row, filed-based durations shift, commit->flip
  (125 s) does not.
- Flip instants (C3, offset table) are brief-sourced; commit times,
  parents and blobs (C1, C2, C4, #7) are git-measured. Order equality
  (C4) is conditional on the brief's allocation list.
- The brief Intent window (04:41:14Z start) and its allocation list
  (04:41:23Z first allocated flip) disagree by 9 s at the start (C3);
  no seat is named for 04:41:14Z in the brief and none is guessed
  here. All offsets use the allocation list.
- `tools/test_study_door.py` (FIRST-GO check named in the kit
  preamble) does not exist in this clone (`ls tools/`, 2026-12-12);
  door compliance is via the in-file STUDY note only. Not claimed to
  pass a door that is absent.
- A pre-existing unstaged `opencode.json` harness delta is present in
  this worktree and is excluded from the commit (Scope note); final
  `git status` therefore shows that one harness file alongside this
  study, while the committed diff lists only this study file.
- n=1 row, n=11 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave33-landing-1212.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git1-wave33-landing-1212.md`
- Full suite: `python3 -m pytest -q`
- `git status` shows only this file added by this row (the
  pre-existing `opencode.json` harness edit, Scope note, is untouched
  and uncommitted).

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only.

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave33-landing-1212.md` -> 43, exit 0
(checker run; >=5 dated lines satisfied).
Freshness: `python3 tools/study_freshness_check.py studies/git1-wave33-landing-1212.md`
-> exit 0: `dated=14 oldest=2026-12-10 reference=2026-12-12` (checker run).
Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 163.08s`, exit 0
(checker run; this row adds no code).

## READY note (for row t_2612120447559e665a; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_2612120447559e665a <sha>` — the study file
`studies/git1-wave33-landing-1212.md` added on this branch (one file
changed; harness `opencode.json` edit excluded, see Scope note). The
brief CHECK, freshness tool and full-suite outputs are pasted in the
CHECK output section above. Stand-down check (done-when 0): the file
did not exist on this base, so no sibling row's landing stands this
row down.

## FILES

studies/git1-wave33-landing-1212.md (new)
