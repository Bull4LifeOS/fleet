# SL-GOAL study (fill23b): git1 wave37 landing audit — subject row t_261212055252cc1174, squash commit b3fad8bf223a13118c3f7ab8580cab7be127ae3e at 2026-12-12T06:10:40Z, LANDED flip 2026-12-12T06:18:21Z

Slug: `git1-wave37-landing-1212` · Date: 2026-12-12 · Seat: git1 · Row (this study): t_261212062314129a8c; subject (just-landed) row: t_261212055252cc1174

Files: studies/git1-wave37-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone —
`studies/git1-wave37-landing-1212.md` does not exist before this write, no
`studies/*wave37*` file exists, and
`git log --all -- studies/git1-wave37-landing-1212.md` is empty (0 lines).
No other row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta (model/mcp
config written by the harness for this session) is present in this worktree.
DECIDED: it is not row work — it stays unstaged and uncommitted; the commit
adds this study file by explicit path, never `git add -A`.

Freeze times, stated once: hub counts are frozen at this row's brief
(leader probe 2026-12-12T06:23:03Z: OPEN=0 for the twenty-three allocated
seats; the brief's other context — roughly 26 claimed git rows remaining
post-wave on a pre-wave snapshot, fill16b/fill5b claimed-stuck BURST
brief-404, the git15 todo evidence row, HELP-blocked 7 — is context, not
the landed rows audited here). The brief Intent states the burst_lander
landed 25+ git rows with done_at 2026-12-12T06:18:08Z–06:20:17Z; the
allocation list below is those 23 seats inside that window. Git facts are
frozen at this clone's HEAD
`406e28280acdd68a4f510f0145e637b0b03983a1` (authored
2026-12-12T06:53:20Z), measured 2026-12-12T06:57:40Z. This study's own row
id encodes filed 2026-12-12T06:23:14Z. Nothing hub-side is claimed past
the 06:23:03Z probe.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git1's just-landed subject row `t_261212055252cc1174`
  (SL-E C6 finish-line-endpoint STUDY-note renewal; brief: done
  2026-12-12T06:18:21Z): full note chain claim/SEEN/mirror -> READY at/by/sha
  -> LANDED note sha/at as far as records allow, READY->LANDED latency
  (bound if the instant is unrecorded), first-try or FIX-rounds,
  brief-404/mirror lag if any leg is recorded for this seat, squash
  equivalence verified against git objects (not assumed from lander note
  text), >=5 dated sources, ranked fleet lesson (first = do first).
- **BEST:** Re-measure the landed commit, its parent/child neighbours, and
  the whole 06:09:55Z–06:15:43Z landing window in this clone; align squash
  order against the brief's 23 flip times; recompute every interval with
  stdlib datetime; label every timestamp git/doc/brief. Reuse the previous
  git1 wave audit structure (`studies/git1-wave33-landing-1212.md`)
  re-measured, not copied on trust.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `b3fad8bf223a13118c3f7ab8580cab7be127ae3e` authored
  2026-12-12T01:10:40-05:00 = 2026-12-12T06:10:40Z, 1 file
  (`skills/superleader/references/verification-landing.md`) +1/-1, parent
  `1dc31dea65e7` (git4 subject), child `3b9cfcc74769` (git5 subject); blob
  `8b8bc28597ec` at that commit = blob at HEAD. Window sweep
  2026-12-12T06:09:00Z–06:16:30Z returns exactly 25 commits, 24/24 parent
  links contiguous: the 23 allocated seats plus 2 interleaved SL-PLAN
  commits. All 23 allocated rows resolve to exactly 1 commit each by
  row-id grep. Hub note times (claim/SEEN/READY/FIX) are absent from this
  clone; the LANDED flip instant is brief-sourced. Door check
  `tools/test_study_door.py` does not exist in this clone (`ls tools/` =
  only `study_freshness_check.py`); this in-file note is the house
  substitute — the door is not claimed to pass.
- **PLAN:** (1) evidence table with provenance per row; (2) computed stage
  durations for this row and the 23-seat cohort (squash span, flip span,
  order equality, per-seat commit->flip offsets, filed clusters);
  (3) findings incl. first-try bound, READY-latency bracket, and the
  25-vs-23 count reconciliation; (4) ranked recipe, first = do first;
  (5) brief CHECK + freshness + full suite via the checker sub-agent, then
  hold each done-when line against the file.
- **DONE-10/10:** this file is the only committed addition; evidence table
  carries the subject row id, landed commit sha and 06:18:21Z flip with
  provenance; READY->LANDED stated only as a bound/bracket, never a
  borrowed instant; >=5 dated in-threshold sources; every duration
  computed; ranked recipe first item = do first; brief CHECK `grep -cE`
  measured >=5; full suite green, last line on the READY note.

## Question

Did git1's wave37-landed row land first-try as a clean squash, how long
was each leg (READY->LANDED included, as far as records allow), and what
should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill23b brief (hub-sourced, not in this repo). The brief's
LANDED times are the lander's note text — the squash equivalence below
was verified against git objects, not assumed. The brief allocation
quotes no LANDED sha, so the sha in #5 is the one verified here.

### This row — t_261212055252cc1174, seat git1, subject `SL-E E-c6-finish-line-endpoint`

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant, first 12 digits after `t_` as YYMMDDHHMMSS) | 2026-12-12T05:52:52Z | git (id `t_261212055252cc1174`) + doc pattern `studies/git1-wave33-landing-1212.md:93` and `tests/test_fill23_claim_to_land_1210.py:147-148` (read 2026-12-12) |
| 2 | Claim / SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits). No brief-404/mirror leg is named for git1 in this brief (plain allocation line). Mechanism in tree: a not-readable brief posts BURST and waits (`burst/supervisor.py:429`, read 2026-12-12), and SEEN+READY post only after the branch is pushed and pytest exits 0 (`burst/supervisor.py:490-491`) |
| 3 | Builder branch commit `6374a728` on `burst/t_261212055252cc1174` renewing the same file's STUDY note | 2026-12-12T05:57:20Z | doc: `studies/git3-wave35-landing-1212.md:160-161,181` (recorded 2026-12-12; object `6374a728` is not present in this clone — `git show 6374a728` is an unknown revision here, measured 2026-12-12 — so this leg is doc-tier, not git-tier here) |
| 4 | READY posted (`READY burst/<row> <sha>` per `burst/supervisor.py:491`) | — (after #3, before #5, exact instant absent) | absent from clone; bracket only, see durations. No READY instant for this id is stated in the brief, and none is transferred from cohort mates |
| 5 | Landed squash commit `b3fad8bf223a13118c3f7ab8580cab7be127ae3e`: 1 file `skills/superleader/references/verification-landing.md` +1/-1, subject names row t_261212055252cc1174 | 2026-12-12T06:10:40Z (2026-12-12T01:10:40-05:00) | git: `git show b3fad8bf`, re-measured 2026-12-12 |
| 6 | Parent = `1dc31dea65e7` (git4 subject row, 2026-12-12T06:10:16Z); child = `3b9cfcc74769` (git5 subject row, 2026-12-12T06:11:06Z, parent = #5) | 2026-12-12 | git: `%P` of #5, child sweep, 2026-12-12 |
| 7 | LANDED flip (brief allocation, git1) | 2026-12-12T06:18:21Z | brief (this row) |
| 8 | Squash equivalence check: the #5 diff is exactly one line — the STUDY-note header row id renewed from t_26121204525855e141 to t_261212055252cc1174 in `verification-landing.md:2` (rule 14, marker, Why line and checklist unchanged, lines 3-26 read 2026-12-12); blob at #5 `8b8bc28597ec1313a1013f8ab2b846bd2c59f334` = blob at HEAD; `git log --all --grep=t_261212055252cc1174` = 1 commit (#5) | 2026-12-12 | git, executed 2026-12-12 |
| 9 | FIX on this row | none named | brief names no FIX for git1; #8 single-commit history. A hub FIX producing no new commit would be invisible in-clone (Limits) |
| 10 | Deliverable pin test re-run on HEAD | 5 passed | git/doc: `tests/audit/test_verification_landing_c06.py`, run 2026-12-12 (`5 passed in 0.06s`) |

### Cohort placement — the 25-commit landing window and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Landing window in author time | 25 commits, 2026-12-12T06:09:55Z (git2 `efb463e`) – 06:15:43Z (git40 `1bea9e6`), 348 s span: the 23 allocated seats plus 2 interleaved SL-PLAN round-32 commits not in the allocation — git3 areas I `9a4dd8a103e9` at 06:11:33Z (row t_2612120552575c3eae) between git5 and git7, and git6 areas E F `375a53e85349` at 06:15:23Z (row t_261212055258ad8e44) between git23 and git39. This reconciles the brief Intent's "25+ git rows" against its 23 allocations | git: `git log --since/--until` sweep, 2026-12-12 |
| C2 | Parent chain | full window 24/24 links contiguous — one mainline chain, no branching. Inside the allocation alone, contiguity reads 20/22, breaking exactly at the 2 interleaved commits in C1 | git: `%H|%P` sweep executed 2026-12-12 |
| C3 | Brief LANDED flips | 23 allocated flips 2026-12-12T06:18:08Z (git2, first — brief marks it "FIRST flip counted") – 06:20:17Z (git40), 129 s span, gaps 2–17 s. The first flip starts 145 s after the last squash commit (06:15:43Z) | brief (this row, Intent + allocation) + git C1 |
| C4 | Flip order == squash order for the allocated 23 | identical seat sequence on both clocks (git2, git4, git1, git5, git7, git33, git20, git32, git26, git28, git13, git22, git12, git14, git36, git16, git19, git37, git17, git34, git23, git39, git40) — executed comparison 2026-12-12. git1 is 3rd on both clocks | git + brief |
| C5 | Commit->flip offsets compress | 274–493 s, mean 372.78 s (computed 2026-12-12), falling monotonically in squash order (493 s first -> 274 s last): the offset measures "wait for the flip pass", which started only after the whole 348 s squash sequence, not per-row lander speed. Squash span 348 s compresses to flip span 129 s | computed 2026-12-12 |
| C6 | Filed clusters (row-id decode) | three filing clusters converge on one landing window: 05:52:52–05:52:58Z (5 seats: git1, git2, git4, git5, git7; filed->flip 1514–1544 s), 05:49:09–05:49:45Z (13 seats; filed->flip 1759–1843 s), 05:21:05–05:21:12Z (5 seats: git14, git16, git33, git36, git37; filed->flip 3462–3519 s) | computed 2026-12-12, #1 pattern |

### Per-seat commit -> flip offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); flip times are brief allocation
times (C3). Listed in squash/flip order (C4, identical). Offset range
for the allocated 23: 274–493 s, mean 372.78 s.

| Seat | Squash commit (UTC) | LANDED flip (UTC) | Offset (s) |
|---|---|---|---|
| git2 | 06:09:55 | 06:18:08 | 493 |
| git4 | 06:10:16 | 06:18:14 | 478 |
| **git1 (subject)** | **06:10:40** | **06:18:21** | **461** |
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
| git23 | 06:15:12 | 06:20:06 | 294 |
| git39 | 06:15:35 | 06:20:15 | 280 |
| git40 | 06:15:43 | 06:20:17 | 274 |

### Stage durations — subject row (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Bound |
|---|---|---|
| Filed (#1) -> builder commit (#3, doc tier) | 268 s | doc |
| Builder commit (#3) -> squash commit authored (#5) | 800 s | doc+git, conditional on #3 |
| Filed (#1) -> squash commit (#5) | 1068 s (17m48s) | git/doc pattern |
| Squash commit (#5) -> LANDED flip (#7) | 461 s (7m41s) | brief LANDED instant |
| Filed -> LANDED total | 1529 s (25m29s) | — |
| Filed->squash share of filed->flip | 1068/1529 = 69.8% | conditional on #1, #7; includes READY wait + lander queue — squash author times are the lander's sequence (C5), not builder finish |
| READY -> LANDED | **bracket only**: READY posts after the pushed branch commit + green pytest (`burst/supervisor.py:490-491`) and precedes the squash, so unconditionally READY->flip > 461 s; on the doc-tier #3 (READY after 2026-12-12T05:57:20Z), READY->flip lies in (461, 1261] s and READY->squash in [0, 800) s | bound/bracket, never a point value |

Comparison leg: the previous git1 wave audit measured commit->flip
125 s (wave33, Source #6). This row's 461 s is +336 s — not a slower
flip pass (C3 flips ran at 2–17 s gaps once started) but a batch effect:
flips began 145 s after the last of 25 squash commits (C3/C5), so early
commits carry the whole sequence's wait in their offset.

## Findings

1. **Squash equivalence verified by object, not by note text.** The one
   commit naming this row (#5) sits in a contiguous 24/24 mainline chain
   (C2) with git4 parent (#6) and git5 child (#6), its one-line diff is
   exactly the subject row's deliverable (#8: the FIRST-GO header renewal
   for this row id in `verification-landing.md:2`, rule 14 untouched),
   and its blob is byte-identical to HEAD's copy. The brief's flip time
   (06:18:21Z, #7) and the git object agree on every check available
   in-clone.
2. **The flip pass replays squash order exactly — 23/23 again.** C4:
   identical seat sequence on both clocks, git2 first on both (matching
   the brief's "FIRST flip counted" for git2) and git1 3rd on both. Any
   "seat jumped the queue" claim for wave37 is refuted by C4.
3. **25 commits, 23 flips — reconciled, not a discrepancy.** C1: the
   window sweep returns 25 commits = 23 allocated + the 2 named
   interleaved SL-PLAN commits (git3 `9a4dd8a`, git6 `375a53e`), exactly
   matching the brief Intent's "25+ git rows". Counting done rows by
   mainline commits without resolving subjects would overcount this
   wave by 2; counting by allocated flips (23) and by window commits
   (25) are both correct under their own definitions — quote which one.
4. **Commit->flip offset is a batch-position measure here, not a speed.**
   Offsets fall monotonically 493 s -> 274 s in squash order (mean
   372.78 s, C5) because the flip pass (129 s span, C3) started 145 s
   after the 348 s squash sequence ended. Git1's 461 s offset says
   "3rd of 25 in the queue", nothing about git1 being slow — and the
   +336 s versus wave33's 125 s (Source #6) is the same effect at
   larger batch size, not a lander regression anyone can act on.
5. **First-try, as far as records bound it.** No FIX is named for git1
   (#9); all 23 allocated rows have exactly one commit naming them
   (measured 2026-12-12); the subject pin test stays green on HEAD
   (#10, 5 passed). The change itself is contention-shaped — successive
   rows renew the same one-line STUDY header in
   `verification-landing.md` (the #5 diff replaces the previous row's
   header), and a parallel builder commit for this row sat unmerged at
   05:57:20Z (#3, same-file contention in Source #4) — yet it landed as
   a single clean +1/-1 squash. Hub notes are absent from the clone, so
   "first-try" is brief+git-bounded, not board-proven. Brief-404/mirror
   lag is likewise hub-side: the brief names that chain for other
   seats and names no such leg for git1 (#2), and a builder commit
   existed by 05:57:20Z (#3) — the earliest recorded point by which the
   mirror demonstrably existed for this row.
6. **READY->LANDED is still unrecorded for this seat — now bracketed,
   still not computable.** Wave33 git1: bound only (>125 s, Source #6).
   This wave: >461 s unconditionally, (461, 1261] s on the doc-tier
   builder commit (#3/#4 durations). The READY instant lives only on
   the hub; the lane a leader watches for landing queues cannot be
   measured from the clone. The bracket widened with batch size
   because READY-to-squash now spans the lander's 348 s sequence.
7. **Filed time predicts almost nothing here; filing cluster does.**
   C6: filed->flip splits cleanly by cluster (05:52 cluster ~25 min,
   05:49 cluster ~30 min, 05:21 cluster ~58 min) while all three landed
   in the same 06:09:55Z–06:15:43Z window. Throughput questions should
   be asked per filing cluster (why did the 05:21 cluster wait ~32 min
   longer?), not per seat.

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort ·
**C2 record support** (mechanism in git/brief) · **C3 cost** (5 =
smallest) · **C4 decidability** from records alone · **C5 verdict
safety** (5 = cannot change any land/hold outcome). Scores are this
study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the row's landed commit by row-id subject, check parent/child are the neighbouring cohort commits, diff matches the row's FILES, blob diff vs HEAD = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: read commit->flip offsets as batch position, not speed — quote squash span, flip span and last-squash->first-flip gap (348 s / 129 s / 145 s here, C3/C5) before comparing offsets across waves or seats | 5 | 5 | 5 | 5 | 4 | 24 |
| 3 | R3: stamp READY-at (and LANDED-at) in a clone-visible carrier — landing note, commit body, or study file — so READY->LANDED is computable; it is bound-only in wave27, wave29, wave33 and now wave37 git1 | 5 | 3 | 5 | 5 | 5 | 23 |
| 4 | R4: reconcile window-commit count vs allocated-flip count by subject resolution before citing either (25 vs 23 here, C1) — never count done rows by raw mainline commits | 5 | 4 | 4 | 4 | 4 | 21 |
| 5 | R5: reorder seats or speed up the flip cadence to cut latency — refuted here: order preserved exactly (C4), flip span only 129 s of the 348+145 s lander sequence, and per-seat wait is set by queue position (C5) | 1 | 2 | 2 | 2 | 1 | 8 |

\* R1 and R2 tie on score; R1 ranks first because it is decidable from
records that exist today and gates every other number, while R2 is an
interpretation rule applied after R1 settles which commits are real.
**Do R1 first**: three git commands settle whether the brief's landed
claim is the real git object, before any latency, order, or lesson is
built on it.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2
years. In-threshold dated sources: 8, plus 1 method row. All dates
below are git author dates or stated brief dates, re-measured
2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill23b brief (cycle149 replacements; git1 allocation flip 06:18:21Z, git2 first flip 06:18:08Z, Intent 25+ rows done_at 06:18:08Z–06:20:17Z, probe 06:23:03Z OPEN=0) | 2026-12-12 | row t_261212062314129a8c | LANDED flip instants, cohort context, freeze, C3/C4 flip column |
| 2 | tool: subject row's landed squash commit (the deliverable of #5, blob-checked at #8) | 2026-12-12 | commit `b3fad8bf223a` (authored 2026-12-12T01:10:40-05:00) | subject change; STUDY-note-first renewal in `verification-landing.md:2-26` |
| 3 | tool: cohort landing-window log (25 commits 06:09:55Z–06:15:43Z, 24/24 parent links, interleaved `9a4dd8a`/`375a53e`) | 2026-12-12 | `git log --since/--until` + `%H|%P` sweep, 2026-12-12 | C1, C2, C4, commit column of offset table |
| 4 | tool: fill23 seat audit recording this row's parallel builder commit and same-file contention | 2026-12-12 | `studies/git3-wave35-landing-1212.md:160-161,181` | #3 builder leg (05:57:20Z, doc tier), READY bracket upper end |
| 5 | tool: subject deliverable's pin test (rule 14 marker/Why/checklist fragments for C6) | 2026-12-12 | `tests/audit/test_verification_landing_c06.py`, re-run 2026-12-12: 5 passed | #10 deliverable still green on HEAD |
| 6 | tool: seat predecessor audit, previous git1 wave (commit->flip 125 s, row-id filing encoding) | 2026-12-12 | `studies/git1-wave33-landing-1212.md:93,111,140-147` | #1 encoding pattern, offset comparison leg, READY bound pattern |
| 7 | tool: READY-posting mechanism in the burst supervisor (BURST on unreadable brief; SEEN+READY after pushed branch + green pytest) | 2026-12-12 | `burst/supervisor.py:429,490-491` (read 2026-12-12) | #2/#4 ordering: READY after builder commit, before squash |
| 8 | tool: freshness thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8,30`, commit `1a4a4c6` (2026-12-10T19:27:49Z) | 60 d / 2 y classes for this table |

Method (dated 2026-12-12): verify-by-object before analysing — resolve
the cited row's landed commit, check parent/child/diff/blob, align the
two cohort sequences, then compute legs; anchored in the evidence
table above (<= 2 y class).

Proven math (named, any age, kept out of the dated count): Little's
law (mean queue wait is order-independent on one work-conserving
worker — consistent with C5: batch position, not flip speed, set each
offset; cited via Source #6's identical use).

## Limits

- Claim/SEEN/BURST/mirror/READY/FIX hub instants for this row are
  absent from this clone; READY->LANDED is a >461 s bound, or
  (461, 1261] s on the doc-tier builder commit, and "first-try" rests
  on the brief's FIX naming plus single-commit git history, not a
  board export.
- The builder commit `6374a728` (#3) is recorded only by Source #4 in
  this clone (object absent here); if that record were wrong, the
  (461, 1261] s bracket collapses to the unconditional >461 s bound,
  and filed->builder (268 s) / builder->squash (800 s) durations fall
  with it. Filed->squash (1068 s) and squash->flip (461 s) do not.
- Filed instant (#1) is decoded from the row id using the documented
  encoding (Source #6); if the encoding differed for this row,
  filed-based durations shift, commit->flip (461 s) does not.
- Flip instants (C3, offset table) are brief-sourced; commit times,
  parents and blobs (C1, C2, C4, #8) are git-measured. Order equality
  (C4) is conditional on the brief's allocation list.
- `tools/test_study_door.py` (FIRST-GO check named in the kit
  preamble) does not exist in this clone (`ls tools/`, 2026-12-12);
  door compliance is via the in-file STUDY note only. Not claimed to
  pass a door that is absent.
- A pre-existing unstaged `opencode.json` harness delta is present in
  this worktree and is excluded from the commit (Scope note); the
  committed diff lists only this study file.
- n=1 row, n=23 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave37-landing-1212.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git1-wave37-landing-1212.md`
- Full suite: `python3 -m pytest -q`
- `git status` shows only this file added by this row (the
  pre-existing `opencode.json` harness edit, Scope note, is untouched
  and uncommitted; the temp `GATES.md` used during the work is removed
  before commit).

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only.

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave37-landing-1212.md` -> 43, exit 0
(checker run; >=5 dated lines satisfied).
Freshness: `python3 tools/study_freshness_check.py studies/git1-wave37-landing-1212.md`
-> exit 0: `dated=16 oldest=2026-12-10 reference=2026-12-12` (checker run).
Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 119.23s`, exit 0
(checker run; this row adds no code).
Pin test: `tests/audit/test_verification_landing_c06.py` -> `5 passed in 0.09s`, exit 0
(checker run).

## READY note (for row t_261212062314129a8c; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_261212062314129a8c <sha>` — the study file
`studies/git1-wave37-landing-1212.md` added on this branch (one file
changed; harness `opencode.json` edit excluded, see Scope note). The
brief CHECK, freshness tool and full-suite outputs are pasted in the
CHECK output section above. Stand-down check (done-when 0): the file
did not exist on this base, so no sibling row's landing stands this
row down.

## FILES

studies/git1-wave37-landing-1212.md (new)
