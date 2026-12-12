# SL-GOAL study: git1 double landing in the 01:42Z cohort — two chains, one seat, 10 lands between

Slug: `git1-double-landing-1212` · Date: 2026-12-12 · Seat: git1 · Rows: t_2612120048236faaa1, t_261212005258556aec

FILES: studies/git1-double-landing-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (1 line, read 2026-12-12: `git diff --stat` shows 1 insertion,
1 deletion). It is not row work, is left untouched, and is not committed by
this row (in-tree precedent `studies/overnight-wave-accounting-1210.md:12-15`).
After this row's commit, the branch diff vs base lists exactly one path, this
file.

Freeze times: brief freeze / leader probe 2026-12-12T01:49:57Z (OPEN=0 for
this seat); cohort hub window 2026-12-12T01:42:24Z–01:43:19Z (23 LANDED,
3 FIX->todo), all brief-quoted (B) below. Git committer times are measured
from this clone and converted from `-05:00` to UTC; they are never relabelled
as hub `done_at`. No number below is invented.

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** Audit this seat's TWO landed rows in the 01:42Z cohort, side by
  side: `t_2612120048236faaa1` LANDED `e3486638b0cb` at 01:42:49Z and
  `t_261212005258556aec` LANDED `03c3e1340312` at 01:43:17Z (brief, B). For
  each: the full note chain that repo evidence carries (SEEN/BURST/mirror ->
  READY at/by -> LANDED sha/at), READY->LANDED latency as far as evidence
  bounds it, first-try or not, and the squash equivalence of the landed sha
  verified from git, not assumed. Then >=5 dated sources and a ranked fleet
  lesson (first = do first). Deliverable: this one studies file only.
- **BEST:** Reuse the fleet's two landed predecessors rather than re-deriving
  method: `studies/same-seat-double-landing-1210.md` (git47, the prior-wave
  same-seat pair: FIFO queue position, no `enqueued_at` clock, seat-grouping
  refuted in strict form) and this seat's own row-A deliverable
  `studies/overnight-wave-accounting-1210.md` (two-clock discipline: git
  committer time kept apart from hub `done_at`, offset measured per case).
  The gap this file owns is only the cycle121 pair: whether the prior wave's
  verdicts survive a pair where both shas, parents and diffs are in hand.
- **DATA:** Brief (B): cohort 23 LANDED 01:42:24Z–01:43:19Z, 3 FIX->todo
  (git5/git14/git41); git1 pair LANDED above; leader probe 01:49:57Z
  OPEN=0. Measured 2026-12-12 in this clone (`git show`, `git log`,
  `git rev-list`): row A commit `e3486638b0cb22577e9c99cb8da2e2cd57b0d90c`,
  parent `be3d159d8780`, committer 2026-12-12T01:39:50Z, 1 file added
  (+308); row B commit `03c3e134031248065b6aa9ff2fb10b2b7bcbcea0`, parent
  `e3fb2b3b81f5`, committer 2026-12-12T01:40:16Z, 1 file modified (+3/-3);
  `git merge-base --is-ancestor` A-in-B = yes; `git rev-list --count
  A..B` = 11. Hub board notes are not in this clone (`.gitignore` excludes
  `.superleader/`), and neither row's burst branch is present locally, so
  SEEN/BURST/READY note times are absent here and are bounded, not invented.
  Stand-down check (done-when 0): the slug was absent from `studies/` and
  from `git ls-files` on this base, so no stand-down applies.
- **PLAN:** (1) tabulate both chains with clocks labelled per row; (2) verify
  squash shape per sha (single parent, one-file diff vs that parent, subject
  encodes seat+row) and ancestry between the pair; (3) list the intervening
  lands between the pair from git order; (4) bound READY->LANDED latency and
  first-try status from what the clone carries; (5) test the predecessor
  predictors (seat grouping, READY-age, queue position) on this pair;
  (6) ranked conclusion with first executable step; (7) brief CHECK,
  freshness tool and full suite, outputs pasted.
- **DONE-10/10:** This file exists and is the only file added by this row;
  evidence tables carry both row ids, LANDED shas and timestamps with the
  clock named per row; >=5 dated in-threshold sources in `## Sources`;
  ranked conclusion with first = do first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-1212.md`
  measured >=5; freshness tool exits 0 with no STALE line;
  `python3 -m pytest -q` green; READY note on the row carries branch/sha
  plus CHECK output.

## Question

When one seat lands two rows 28 seconds apart in one burst-lander wave, are
the two landings adjacent (seat-grouped), do they cross source waves, and
what does each landed sha actually prove about the branch it replaced?

## Prior work read (read 2026-12-12 before writing)

1. `studies/same-seat-double-landing-1210.md` (2026-12-11, git47) — owns the
   prior-wave test: alternating order refuted strict seat-grouping, FIFO
   queue position fits trivially, READY-age untestable without a clock
   (`:124-164`), winner = stamp `enqueued_at` + snapshot position (`:176`).
   This file is the next-wave replication, not a re-derivation.
2. `studies/overnight-wave-accounting-1210.md` (2026-12-12, git1) — row A's
   own deliverable; owns the two-clock method and the measured hub-vs-git
   offset discipline (`:102-104`), and carries row A's READY/handoff
   template (`:283-305`). Its overnight offset (107–141 s, n=4) is *not*
   reused for this wave; this wave's offset is measured fresh in E4.
3. `tests/test_own_double_landing_morning_1210.py` (2026-12-11, git23) —
   same-seat pair in an earlier wave, ranked R1 = treat same-seat rows as
   independent, stamp the clock (`:286`). Cited as the standing fleet
   verdict this replication checks.
4. `studies/git8-lander-queue-fairness-1210.md` (2026-12-10) — the queue
   fairness study both predecessors reuse: FIFO record, no clock, ignored
   `sort`, re-create age reset; winner A = explicit `enqueued_at`.
5. Cohort siblings in this row's brief (2026-12-12): git2 is the other
   double landing in this wave (01:42:34Z + 01:43:19Z, the last flip);
   git9 is the first flip (01:42:24Z); git5/git14/git41 went FIX->todo and
   are context only. Their audits are their own files; quoted here only as
   wave endpoints.

## Method

Squash equivalence is verified per sha, not assumed from the brief's LANDED
note text, by three checks run 2026-12-12 in this clone:

1. `git show --stat <sha>` — exactly one parent, and the diff vs that parent
   is the row's one deliverable file.
2. Subject encodes `(burst agent git1, row <row id>)` — the lander's rewrite,
   so the landed commit names its row with no merge commit in between.
3. `git merge-base --is-ancestor A B` and `git rev-list --count A..B` — the
   pair's order and queue distance in main ancestry.

The original burst branches are absent from this clone (checked 2026-12-12:
no local or remote-tracking branch matches either row id, and
`git log --all --grep=<row id>` returns exactly one commit per row), so
patch-id equality against a pre-land branch tip cannot be re-run here:
equivalence rests on checks 1–3, and that limit is stated, not papered over.

Two clocks, kept apart (row A's method, `studies/overnight-wave-accounting-1210.md:102-104`):
git committer time is the only clock in this clone; hub LANDED times exist
only as brief-quoted (B) values. Offsets are computed only where the brief
quotes both a sha and a hub time.

## Evidence

### E1 — Chain A: row `t_2612120048236faaa1` (SL-GOAL fill19 study)

| Link | Value | Clock / provenance |
|---|---|---|
| Row id | `t_2612120048236faaa1` | identifier only; no time is decoded from it |
| Deliverable | `studies/overnight-wave-accounting-1210.md` (new, +308 lines) | `git show --stat e3486638b0cb`, measured 2026-12-12 |
| Subject | `SL-GOAL study overnight-wave-accounting-1210 [fill19] (burst agent git1, row t_2612120048236faaa1)` | landed commit subject |
| Parent | `be3d159d8780` (git12 zero-seat-recovery study) | single parent, `git show` |
| Committer time | 2026-12-12T01:39:50Z (written `20:39:50-05:00`) | git clock |
| LANDED note | `e3486638b0cb` at 2026-12-12T01:42:49Z | hub clock (B), brief allocation |
| SEEN/BURST/mirror -> READY times | not in this clone; row's own READY template at `studies/overnight-wave-accounting-1210.md:283-305` carries no timestamps | hub notes absent (`.superleader/` gitignored) |

### E2 — Chain B: row `t_261212005258556aec` (SL-F feeder rule)

| Link | Value | Clock / provenance |
|---|---|---|
| Row id | `t_261212005258556aec` | identifier only; no time is decoded from it |
| Deliverable | `skills/superleader/references/memory-playbook.md` (+3/-3, the C13 one-goal-one-source line trimmed to its short form) | `git show 03c3e1340312`, measured 2026-12-12 |
| Subject | `SL-F F-c13-one-goal-one-source: one home source for every fact a reader sees (burst agent git1, row t_261212005258556aec)` | landed commit subject |
| Parent | `e3fb2b3b81f5` (git8 own-r27 study) | single parent, `git show` |
| Committer time | 2026-12-12T01:40:16Z (written `20:40:16-05:00`) | git clock |
| LANDED note | `03c3e1340312` at 2026-12-12T01:43:17Z | hub clock (B), brief allocation |
| SEEN/BURST/mirror -> READY times | not in this clone; the row id has zero hits in the pre-land tree text (its only trace is the landed commit) | hub notes absent |

So the pair crosses source waves: row A is an SL-GOAL fill study land, row B
is an SL-F feeder land, landed by the same burst pass 11 queue positions
apart (E3). "Same seat" is the only thing the two rows share.

### E3 — The pair in main order: 10 intervening lands, not adjacent

`git rev-list --count e3486638b0cb..03c3e1340312` = 11, so A is an ancestor
of B with exactly 10 landed commits between them (`git log` A..B, git
committer clock, all 2026-12-12):

| # | Git time (UTC) | Seat | Sha (short) |
|---|---|---|---|
| 0 | 01:39:50 | git1 (A) | `e348663` |
| 1 | 01:39:52 | git23 | `3c742d4` |
| 2 | 01:39:54 | git7 | `fd738b3` |
| 3 | 01:39:56 | git50 | `36fcd0a` |
| 4 | 01:39:58 | git24 | `d4f9f65` |
| 5 | 01:40:00 | git30 | `5cb2a0a` |
| 6 | 01:40:07 | git29 | `adfdcc6` |
| 7 | 01:40:09 | git10 | `ea076db` |
| 8 | 01:40:11 | git4 | `f6a7260` |
| 9 | 01:40:12 | git3 | `dd02060` |
| 10 | 01:40:14 | git8 | `e3fb2b3` |
| 11 | 01:40:16 | git1 (B) | `03c3e13` |

Pair gaps: git clock 01:39:50Z -> 01:40:16Z = 26 s; hub clock (B)
01:42:49Z -> 01:43:17Z = 28 s. A small wall-clock gap with 10 other seats'
landings inside it: wall gap is not queue adjacency, in this wave measurably.

### E4 — Two clocks in this wave: hub LANDED is 179–182 s after git commit

Computed 2026-12-12 from brief hub times (B) against git committer times,
for the four rows where the brief quotes both (wave endpoints + this pair):

| Case | Git committer (UTC) | Hub LANDED (B) | Offset |
|---|---|---|---|
| git9 first flip `6e1880cfd509` | 2026-12-12T01:39:23Z | 2026-12-12T01:42:24Z | 181 s |
| git1 A `e3486638b0cb` | 2026-12-12T01:39:50Z | 2026-12-12T01:42:49Z | 179 s |
| git1 B `03c3e1340312` | 2026-12-12T01:40:16Z | 2026-12-12T01:43:17Z | 181 s |
| git2 last flip `b2ce2e3a36b6` | 2026-12-12T01:40:17Z | 2026-12-12T01:43:19Z | 182 s |

n=4: min 179 s, median 181 s, max 182 s. Wave spans agree on either clock:
hub (B) 01:42:24Z–01:43:19Z = 55 s; git 01:39:23Z–01:40:17Z = 54 s. The
offset is wave-specific and larger than the overnight wave's 107–141 s
(`studies/overnight-wave-accounting-1210.md:132`): a pooled constant would
misstate this wave's per-row times by up to ~70 s. Per-row ordering inside
the wave (gaps of 1–7 s, E3) is far below the offset, so git order and hub
order must never be interleaved in one table without naming the clock.

### E5 — READY->LANDED latency and first-try status, as far as the clone bounds them

- **READY->LANDED latency is bounded below, not measured.** The land gate
  lands a row only from its own notes with a deciding READY
  (`superleader/land_gate.py:110`, `decide`), so each row's READY precedes
  its commit, which precedes its hub LANDED flip: A > 179 s, B > 181 s
  (E4 offsets). The READY instants themselves are hub-note times absent
  from this clone, so no exact latency, and no READY-age ordering, is
  claimed for either row. Inventing them from row-id strings would be a
  second invented clock; this study does not.
- **First-try on main evidence.** Each row id appears in exactly one landed
  commit in `git log --all` (checked 2026-12-12), each commit is a
  single-parent one-file squash (E1/E2), and neither row drew a FIX->todo
  flip in the brief's cohort accounting (the 3 FIX->todo rows are
  git5/git14/git41, B). Branch-local FIX rounds, if any occurred, left no
  trace in this clone (branches absent, Method), so "first-try" here means
  first-try as far as main history and the brief can see.
- **Queue position is still the only order the record carries.** Re-read
  2026-12-12: `enqueue` at `superleader/landing_queue.py:371`, default
  dequeue `pop(0)` at `:480`; `ready_waiting` oldest-first by note time is a
  status view at `superleader/status.py:468` (sort `:467`), not read by the
  landing pass. A grep for `enqueued_at` over `superleader/` on 2026-12-12
  returns no hits (hits exist only in studies/tests): the clock the
  predecessor ranked first is still unshipped in the landing code.

## Findings

- F1. **Seat-grouping is refuted again, now with positions, not just order.**
  In the prior wave the pairs alternated (git47, git7, git47, git7). Here
  git1's pair is 11 positions apart with 10 other seats between (E3): if the
  lander grouped by seat, B would follow A directly. It does not. The
  predecessor's verdict survives replication on a wave where the full
  intervening set is visible in git.
- F2. **The pair crosses source waves.** A is a fill study, B is a feeder
  rule (E1/E2): the burst pass that flushed the 01:42Z cohort interleaved
  fill and feeder rows in one queue (git9's SL-PLAN and git2's SL-A are the
  wave endpoints, E4). Any per-seat or per-wave count that assumes one
  source per seat mislabels at least this pair.
- F3. **Small wall gap, large queue distance.** 26 s (git) / 28 s (hub)
  apart, 10 lands between. Latency talk ("landed together") must name
  positions; seconds alone would call this pair simultaneous.
- F4. **Each landed sha is a verified single-parent squash of one file**
  (checks in Method): A adds its 308-line study, B edits 3 lines of the
  playbook. Equivalence to the (absent) pre-land branches cannot be
  patch-checked in this clone — that is a standing audit limit, closed only
  by a lander log line naming row, sha and snapshot position (ranked step 1).
- F5. **READY-age remains untestable from repo evidence.** Both READY times
  are hub-only (E5). FIFO position fits the observed order; whether rows
  were enqueued in READY-age order is still confounded, exactly as the
  predecessor found. The confound is now at least bounded: any
  READY->LANDED claim for this pair must exceed 179/181 s respectively.
- F6. **The hub-vs-git offset moved between waves** (107–141 s overnight,
  179–182 s here, E4). It is a per-wave measured quantity, not a constant
  to carry forward.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (the predecessor's, reused): **C1 fit** to
this wave's observed order · **C2 code support** (a mechanism in the tree) ·
**C3 cost** (5 = smallest diff, stdlib, reuse) · **C4 testability**
(decidable from records alone) · **C5 no verdict risk** (5 = cannot change
any land/hold outcome). Scores are judgement under these criteria; the
measurement in rank 1 exists to replace them with counts.

| Rank | Lesson / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Stamp `enqueued_at` (earliest carried across re-create) + snapshot position on every queue record, and have the lander log one line per landing (row, sha, position, newest-note kind) — log only, no reorder; then score FIFO vs READY-age inversions per wave** | 5 | 4 | 4 | 5 | 5 | **23** |
| 2 | Treat same-seat rows as independent rows: no seat grouping, priority or affinity in queue order — refuted twice now (alternating prior wave; 10 intervening lands here, F1) | 5 | 3 | 5 | 4 | 5 | 22 |
| 3 | Name the clock on every wave time and measure the hub-vs-git offset per wave (here 179–182 s, n=4); never pool it with a prior wave's offset (F6) | 4 | 4 | 5 | 5 | 5 | 23* |
| 4 | Count a wave by source bucket (fill vs feeder), not by seat: this seat's pair is one of each (F2), so seat totals hide the mix the burst pass interleaved | 4 | 3 | 5 | 4 | 4 | 20 |
| 5 | Note-type priority (READY/HELP rows jump the queue) — no mechanism in the pass, no note times in evidence; cannot carry a rule (F5) | 1 | 1 | 3 | 2 | 3 | 10 |

\* Rank 3 ties rank 1 on raw score but is ranked below it because it is an
accounting discipline, not a mechanism: it prevents misreading the wave,
while rank 1 makes the next wave decidable. Do rank 1 first; ranks 2–4 are
free and ride with it.

### First executable builder step (a follow-up row, not this one)

- **File (red first):** `tests/test_landing_queue_order.py` — the test file
  the predecessor already specified: `enqueue` stamps `enqueued_at`;
  `list()` returns `(enqueued_at, row, branch)` order; a re-created record
  keeps the earliest stamp. It must fail today (no `enqueued_at` in
  `superleader/`, E5) and pass after.
- **Then wire:** the stamp at `superleader/landing_queue.py:371` (enqueue)
  with carry-forward on re-create, and one landing log line per row from
  the pass (snapshot position, row, landed sha, newest-note kind + time) —
  log only, no reorder, no verdict change. With that log, E3's intervening
  table and E5's latency bound become computable from the repo alone.
- **Decide on the next double-landing wave:** compute FIFO inversion count
  (predicted order = snapshot position) and READY-age inversion count
  (predicted order = newest READY/HELP note time) against actual land
  order; the predictor with zero inversions on a wave where they disagree
  is the order rule. Until then, change no ordering behaviour.

## Sources

Every row dated; age class per the brief (tools/data within 60 days, methods
within 2 years of the 2026-12-12 study date). In-threshold dated sources: 8.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's brief, cycle121 fill21 replacements (cohort: 23 LANDED 01:42:24Z–01:43:19Z, 3 FIX->todo; git1 pair `e3486638b0cb` 01:42:49Z + `03c3e1340312` 01:43:17Z; probe 01:49:57Z OPEN=0) | 2026-12-12 | row t_26121201500828dac8 | Hub LANDED times, cohort window and wave endpoints used in E1–E4 |
| 2 | Git land history of this clone: row A commit, parent, one-file diff (+308) | 2026-12-12 | `e3486638b0cb`, `git show --stat` | Chain A links and squash shape (E1) |
| 3 | Git land history of this clone: row B commit, parent, one-file diff (+3/-3) | 2026-12-12 | `03c3e1340312`, `git show` | Chain B links and squash shape (E2) |
| 4 | Git ancestry between the pair (A ancestor of B, 11 steps, 10 intervening lands listed in E3) | 2026-12-12 | `git rev-list --count e3486638b0cb..03c3e1340312` | Non-adjacency of the pair (F1, F3) |
| 5 | Prior-wave same-seat double landing study (alternating order, FIFO fits, READY-age untestable, winner = `enqueued_at` stamp) | 2026-12-11 | studies/same-seat-double-landing-1210.md:124-180 | Predecessor verdicts this wave replicates |
| 6 | This seat's overnight wave accounting (row A deliverable; two-clock method, its wave's 107–141 s offset) | 2026-12-12 | studies/overnight-wave-accounting-1210.md:102-104,125-134 | Clock discipline and the prior wave's offset (F6) |
| 7 | This repo: landing queue and gate, re-read this run (enqueue, `pop(0)` dequeue, `decide` per-row) | 2026-12-12 | superleader/landing_queue.py:371,480; superleader/land_gate.py:110 | Queue position is the only order carried; gate is per-row (E5) |
| 8 | Same-seat morning double landing, embedded study (ranked R1: independent rows, stamp the clock) | 2026-12-11 | tests/test_own_double_landing_morning_1210.py:286 | Standing fleet verdict checked here |

Proven math (named, any age, kept out of the dated count): Little's law (a
work-conserving single queue's mean wait is order-independent, so land order
is a fairness/measurability question, not a throughput one); aging in
priority scheduling (a priority without an age floor can starve). Both via
the git8 queue-fairness study's method basis, predecessor source 2.

## Limits

- SEEN/BURST/READY note times for both rows are hub-only and absent from
  this clone; READY->LANDED latency is a lower bound (179/181 s), and
  READY-age is bounded, not tested (F5).
- Pre-land branch tips are absent from this clone, so squash equivalence is
  the three-check form in Method, not a patch-id comparison (F4).
- "First-try" is bounded to main history plus the brief's cohort accounting;
  branch-local retries would leave no trace here (E5).
- Ranked-table scores are judgement under stated criteria; rank 1's log
  exists to replace them with inversion counts.
- Hub times are brief-quoted (B) for 4 of the 23-wave rows (E4 cases); the
  other 19 hub times are not in evidence and are not estimated. Git order
  for the full wave is in the clone; hub order beyond the quoted cases is
  not claimed.

## Check

- Brief CHECK (measured after writing; recorded on the row's READY note):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-1212.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-1212.md`
- Full suite: `python3 -m pytest -q`
- `git status` shows only this file added by this row (the pre-existing
  `opencode.json` harness edit, Scope note, is untouched and uncommitted).

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only, no new dates.

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-1212.md` -> 39, exit 0
(checker run; >=5 dated lines satisfied).
Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-1212.md`
-> exit 0, no STALE line (dated=9 counted, oldest in sources is within 60 days).
Full suite: `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0 (checker run;
this row adds no code).

## READY note (for row t_26121201500828dac8; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_26121201500828dac8 <sha>` — the study file
`studies/git1-double-landing-1212.md` added on this branch (one file
changed; harness `opencode.json` edit excluded, see Scope note). The brief
CHECK, freshness tool and full-suite outputs are pasted in the CHECK output
section above. Stand-down check (done-when 0): the file did not exist on
this base, so no sibling row's landing stands this row down.

## FILES

studies/git1-double-landing-1212.md (new, this file only)
