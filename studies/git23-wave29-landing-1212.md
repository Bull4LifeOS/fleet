# SL-GOAL study (fill24b): git23 wave29 landing audit — subject row t_2612120235004cfb7e, squash commit 4f03f7af at 2026-12-12T03:25:07Z, LANDED flip 2026-12-12T03:28:59Z

Slug: `git23-wave29-landing-1212` · Date: 2026-12-12 · Seat: git23 · Row (this study): t_261212034046e95c76; subject (just-landed) row: t_2612120235004cfb7e

Files: studies/git23-wave29-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone — the
allocated file does not exist before this write and
`git log --all -- studies/git23-wave29-landing-1212.md` is empty. No other
row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present
in this worktree. DECIDED: it is not row work — it is reverted before
commit, so the committed diff and final `git status` list only this study
file (precedent `studies/git23-wave27-landing-1212.md:12-16`).

Freeze times, stated once: hub counts are frozen at this row's brief
(burst_lander landed 25 git rows 2026-12-12, done_at 03:28:45Z–03:29:55Z
window as briefed; leader probe 2026-12-12T03:40:27Z: OPEN=0 for the
twenty-four allocated seats; 7 READY rows git2/git3/git4/git5/git7/git8/
git29 still awaiting verdicts at that freeze). Git facts are frozen at
this clone's HEAD `a6574fd07902` (authored 2026-12-12T03:53:11Z). Nothing
below uses a post-03:40:27Z hub count; the clone HEAD merely postdates the
brief freeze.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git23's just-landed subject row
  `t_2612120235004cfb7e` (the fill20 wave27 study row, its deliverable is
  `studies/git23-wave27-landing-1212.md`; brief: LANDED 2026-12-12T03:28:59Z):
  full note chain claim/SEEN -> READY -> LANDED, READY->LANDED latency,
  first-try or FIX-rounds, squash equivalence verified by me (not assumed
  from the lander's note text), >=5 dated sources, ranked fleet lesson
  (first = do first).
- **BEST:** Re-measure the landed commit, its parent chain both ways, and
  the whole 25-commit squash cohort in this clone; recompute every
  interval with stdlib datetime; label every timestamp git/doc/brief.
  Reuse the subject row's own landed study
  (`studies/git23-wave27-landing-1212.md`) for its deliverable facts —
  re-measured, not copied on trust.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `4f03f7afc4871c81453a89b9928c501d92bc9dca` authored
  2026-12-11T22:25:07-05:00 = 2026-12-12T03:25:07Z, 1 file +267, parent
  `a7e3029178fb` (git39), child `07ef445c81d1` (git1, parent = this commit);
  blob `3e4539a15e6c` at that commit = blob at HEAD. Cohort: 25 commits
  2026-12-12T03:24:53Z–03:26:33Z, 24/24 parent links contiguous. Hub note
  times (claim/SEEN/READY) are absent from this clone; the LANDED instant
  is brief-sourced. Door check `tools/test_study_door.py` does not exist
  in this clone (ls: no such file, 2026-12-12); this in-file note is the
  house substitute, as in the predecessor study — the door is not claimed
  to pass.
- **PLAN:** (1) evidence table with provenance per row; (2) computed stage
  durations for this row and the 25/24 cohort (squash span, flip span,
  order equality, per-seat commit->flip offsets); (3) findings incl.
  first-try bound and READY-latency limit; (4) ranked recipe, first = do
  first; (5) brief CHECK + freshness + full suite via the checker
  sub-agent, then hold each done-when against the file.
- **DONE-10/10:** this file is the only committed addition; evidence table
  carries the subject row id, landed commit sha and 03:28:59Z LANDED time
  with provenance; READY->LANDED stated only as far as records allow
  (bound, never borrowed from cohort mates); >=5 dated in-threshold
  sources; every duration computed; ranked recipe first item = do first;
  brief CHECK `grep -cE` measured >=5; full suite green, last line on the
  READY note (final report line).

## Question

Did git23's wave29-landed study row land first-try as a clean squash, how
long was each leg (READY->LANDED included, as far as records allow), and
what should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill24b brief (hub-sourced, not in this repo). The brief's
LANDED times are the lander's note text — the squash equivalence below
was verified against git objects, not assumed.

### This row — t_2612120235004cfb7e, slug `git23-wave27-landing-1212`, seat git23

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant, pattern of Source #2) | 2026-12-12T02:35:00Z | git (id `t_2612120235004cfb7e`) + doc pattern `studies/git23-wave27-landing-1212.md:84` (same encoding, the subject row's own predecessor audit) |
| 2 | claim / SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits) |
| 3 | READY posted | — (before #4, exact instant absent) | absent from clone; bound only, see durations |
| 4 | Landed squash commit `4f03f7afc4871c81453a89b9928c501d92bc9dca`: 1 file `studies/git23-wave27-landing-1212.md` +267/−0, subject names row t_2612120235004cfb7e | 2026-12-12T03:25:07Z (2026-12-11T22:25:07-05:00) | git: `git show --stat 4f03f7af`, re-measured 2026-12-12 |
| 5 | Parent = git39 landed commit `a7e3029178fb` (row t_261212023515dea0e6, 03:25:04Z); child = git1 `07ef445c81d1` (row t_261212025250aec6b3, 03:25:09Z, parent = #4) | 2026-12-12 | git: `git show -s --format=%P` both neighbours, 2026-12-12 |
| 6 | LANDED (brief allocation, git23) | 2026-12-12T03:28:59Z | brief (this row) |
| 7 | Squash equivalence check: single-file diff at #4 is exactly the subject row's FILES (`studies/git23-wave27-landing-1212.md`, +267); blob at #4 `3e4539a15e6cde19c1732ef0a2da6b58d829f3ff` = blob at HEAD; `git log --all --grep=t_2612120235004cfb7e` = 1 commit (#4), and that file's history is still only #4 | 2026-12-12 | git, executed 2026-12-12 |
| 8 | FIX on this row | none named | brief names no FIX for git23 (its "Other open rows" and allocation text); #7 single-commit history |

### Cohort placement — the wave29 squash cohort and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Squash cohort in author window | 25 commits, 2026-12-12T03:24:53Z–03:26:33Z (100 s span), base parent `355727ad1f54` | git: `git log -30 <git6 commit>` sweep ending at the git6 commit, 2026-12-12 |
| C2 | Parent chain | 24/24 links: each commit's parent is the previous cohort commit — one contiguous mainline chain, no branching | git: `%H|%P` sweep executed 2026-12-12 |
| C3 | Brief LANDED times (allocated 24) | 24 times, 2026-12-12T03:28:45Z (git36, first) – 03:29:51Z (git24, last), 66 s span | brief (this row, allocation list) |
| C4 | Flip order == squash order for the allocated 24 | identical seat sequence (git36, git13, git26, git49, git39, git23, git1, git37, git35, git38, git34, git46, git33, git32, git43, git27, git28, git21, git30, git40, git50, git25, git22, git24) — executed comparison, 2026-12-12 | git + brief |
| C5 | 1 squash commit not in the allocated 24 | git6 (`8818f13a4127`, 03:26:33Z, last of the 25) — in the cohort on main, not named in the brief's allocation and not in its 7 READY-at-freeze list either; this study asserts nothing about its hub state beyond those two brief facts | git (C1) + brief (allocation, freeze) |
| C6 | Squash pauses collapse in the flip pass | squash gaps of 11 s (git40->git50) and 12 s (git25->git22) are not replayed: flip gaps there are 3 s and 3 s; commit->flip offsets fall from 233 s (head of cohort) to 200 s (git24, tail) | computed 2026-12-12 |
| C7 | git23 position | 6th of 25 squash commits; 6th of 24 allocated flips; 14 s after first flip, 52 s before last allocated flip | computed 2026-12-12 |

### Per-seat commit -> LANDED offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); LANDED times are brief allocation
times (C3), in squash order. Offset range for the allocated 24: 200–233 s.

| Seat | Squash commit (UTC) | LANDED (UTC) | Offset (s) |
|---|---|---|---|
| git36 | 03:24:53 | 03:28:45 | 232 |
| git13 | 03:24:56 | 03:28:48 | 232 |
| git26 | 03:24:58 | 03:28:51 | 233 |
| git49 | 03:25:01 | 03:28:54 | 233 |
| git39 | 03:25:04 | 03:28:57 | 233 |
| **git23 (subject)** | **03:25:07** | **03:28:59** | **232** |
| git1 | 03:25:09 | 03:29:02 | 233 |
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
| Filed (#1) -> squash commit authored (#4) | 3007 s (50m07s) | git/doc pattern |
| Squash commit authored (#4) -> LANDED (#6) | 232 s (3m52s) | brief LANDED instant |
| Filed -> LANDED total | 3239 s (53m59s) | — |
| Builder-side share (filed->commit) | 3007/3239 = 92.8% | conditional on #1, #6 |
| READY -> LANDED | **not computable**: READY instant absent; READY precedes #4 (the lander squashes the READY branch — predecessor pattern, `studies/git23-wave27-landing-1212.md:141`), so READY->LANDED > 232 s, exact value unrecorded | bound only |

Comparison legs from the subject row's own predecessor study (Source #2,
cited not duplicated): commit->LANDED was 216 s on the seat's previous
row (02:24:52Z->02:28:28Z) and 179 s on the one before; this row's 232 s
is in the same few-minutes order while the builder leg grew (2067 s ->
3007 s filed->commit). Author times in this cohort are the lander's
squash sequence (25 commits, mostly 2–3 s apart, C1/C2), not 25 builder
commits — do not read #4 as builder finish time.

## Findings

1. **Squash equivalence verified by object, not by note text.** No sha is
   quoted in the allocation for this seat, so the verification runs the
   other way: the one commit naming this row (#4) has parent = previous
   cohort commit and child = next cohort commit (#5, C2), its single-file
   diff is exactly the subject row's FILES (+267, #7), and its blob is
   byte-identical to HEAD's copy. The lander note text (LANDED 03:28:59Z)
   and the git object agree on every check available in-clone.
2. **The flip pass replays squash order exactly, compressed.** C4: the
   24 allocated LANDED times follow squash order seat-for-seat, first
   git36 and last git24 on both clocks. The pass ran ~3.3–3.9 min after
   the squash sequence (offsets 200–233 s) and did not replay its 11 s
   and 12 s pauses (C6): squash span 100 s compressed to flip span 66 s.
   Any "seat jumped the queue" claim for wave29 is refuted by C4.
3. **Denominators must stay separate: 25 commits, 24 allocated flips.**
   C1/C5: the 25-commit squash cohort contains 1 commit (git6, last)
   not in this brief's allocation. The brief's "25 git rows landed"
   and its 24-seat allocation are different counts; this study reports
   both under their own names and does not reconcile the brief's "25"
   beyond that (same discipline as the predecessor study, Source #2).
4. **First-try, as far as records bound it.** No FIX is named for git23
   (#8); the row has exactly one commit in history and its file has not
   been touched since (#7) — the subject file itself recorded its own
   checks at landing (`studies/git23-wave27-landing-1212.md:260-263`).
   Hub notes are absent from the clone, so "first-try" is brief+git-
   bounded, not board-proven — and a hub FIX that produced no new
   commit would be invisible here.
5. **READY->LANDED is again unrecorded for this seat — three waves
   running.** r3wave18: bound only (>179 s). wave27: bound only
   (>216 s, predecessor study). This wave: bound only (>232 s). The
   READY instant exists only on the hub, so the one latency a leader
   watches (READY age at landing) is not computable from the clone —
   a recurring record gap, not a zero.
6. **The flip leg is noise; the builder leg is the wait.** 232 s
   commit->LANDED of 3239 s filed->LANDED (7.2%); cohort-wide the
   squash sequence took 100 s and flips 66 s (C1, C3). Throughput is
   set before the lander runs. Optimising flip order saves seconds.

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort ·
**C2 record support** (mechanism in git/brief) · **C3 cost** (5 = smallest)
· **C4 decidability** from records alone · **C5 verdict safety** (5 =
cannot change any land/hold outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the row's landed commit by row-id subject, check parent/child are the neighbouring cohort commits, single-file diff matches the row's FILES, blob diff vs HEAD = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: align squash order vs flip order (identical here, C4) before claiming queue-jumping, seat priority, or a flipped-out-of-turn row | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: stamp READY-at (and LANDED-at) in a clone-visible carrier — landing note, commit body, or study file — so READY->LANDED is computable; three git23 waves running it is bound-only (>179 s, >216 s, >232 s) | 5 | 3 | 5 | 5 | 5 | 23* |
| 4 | R4: count landed rows and allocated flips under separate denominators — this wave is 25 squash commits vs 24 allocated flips (C5), and counting either as the other misstates the cohort | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 | R5: save time in the lander/flip leg or reorder seats — refuted here: flip leg 232 s of 3239 s (7.2%), order preserved exactly, squash pauses not replayed | 1 | 2 | 2 | 2 | 1 | 8 |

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
| 1 | This row's fill24b brief (cycle133 replacements; git23 allocation LANDED 03:28:59Z, 03:40:27Z probe OPEN=0, 7 READY rows awaiting verdicts) | 2026-12-12 | row t_261212034046e95c76 | LANDED instant, cohort context, freeze |
| 2 | tool: subject row's own landed study (the deliverable of #4, blob-checked at #7) | 2026-12-12 | `studies/git23-wave27-landing-1212.md`, commit `4f03f7afc487` | subject deliverable; filed-encoding pattern `:84`; READY-before-squash bound pattern `:141`; its own recorded checks `:260-263` |
| 3 | tool: cohort squash log (25 commits 03:24:53Z–03:26:33Z, 24/24 parent links, base `355727ad1f54`) | 2026-12-12 | `git log` sweep ending at commit `8818f13a4127`, 2026-12-12 | C1, C2, C5, commit column of offset table |
| 4 | tool: prior-wave landing audit, same two-pass pattern (squash sequence, then flip pass) | 2026-12-12 | `studies/git37-wave25-landing-1212.md` (Date line) | two-pass landing is the recurring mechanism, not wave29-specific |
| 5 | tool: last-wave landing audit (rank/order decidability cautions for allocated subsets) | 2026-12-12 | `studies/git46-lastwave-landing-1212.md` (Date line) | allocated-subset rank must be stated against its own denominator (C7: 6/24 flips vs 6/25 commits) |
| 6 | tool: READY-to-LANDED latency study (READY age distribution; wave-time READY age is a look, not an alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (Date line) | context for the >232 s bound: minutes-scale READY waits are normal in a landing wave |
| 7 | tool: lander wave batching study (squash+flip throughput in a wave) | 2026-12-11 | `studies/lander-wave-batching-1210.md` (Date line) | cohort spans of 100 s / 66 s are the expected wave shape |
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

- claim/SEEN/BURST/mirror/READY hub instants for this row are absent
  from this clone; READY->LANDED is a >232 s bound, and "first-try"
  rests on the brief's FIX naming plus single-commit git history, not
  a board export.
- Filed instant (#1) is decoded from the row id using the predecessor's
  documented encoding (Source #2); if the encoding differed for this
  row, filed-based durations shift, commit->LANDED (232 s) does not.
- LANDED instants (C3, offset table) are brief-sourced; commit times,
  parents and blobs (C1, C2, C4, #7) are git-measured. Order equality
  (C4) is conditional on the brief's allocation list.
- The brief calls wave29 "25 git rows landed" and allocates 24 seats;
  in-clone, the 25-commit squash cohort (C1) has 1 commit (git6, C5)
  outside the allocation. This study reports both counts under their
  own names and asserts nothing about git6's hub state beyond the
  brief facts recorded at C5.
- `tools/test_study_door.py` (FIRST-GO check named in the kit preamble)
  does not exist in this clone; door compliance is via the in-file STUDY
  note only, per the seat predecessor's recorded substitute. Not claimed
  to pass a door that is absent.
- n=1 row, n=25/24 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave29-landing-1212.md` — 39 (>= 5), measured 2026-12-12 by checker sub-agent.
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave29-landing-1212.md` — exit 0: `dated=13 oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` — `5069 passed, 4 skipped, 309 xfailed in 184.71s` (checker sub-agent run 2026-12-12; this study adds no code).
- Scope: committed diff lists only `studies/git23-wave29-landing-1212.md` (harness delta reverted before commit, per Scope note).

## FILES

studies/git23-wave29-landing-1212.md (new)
