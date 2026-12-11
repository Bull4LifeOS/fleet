# Hub snapshot fidelity during waves: bulk caps, per-seat exact counts, claimed/todo drift

Study date: 2026-12-10
Row: `t_261210235731406ab7` (seat git41, SL-GOAL fill17). Slug: `hub-snapshot-fidelity-1210`.
FILES: studies/hub-snapshot-fidelity-1210.md (new; nothing else changed)

## STUDY note (FIRST-GO, before any edit — embedded, see DATA)

- ASKS: one dated study answering one hub-side question: during a landing wave,
  which reader method gives trustworthy claimed/todo and per-seat counts, and
  how large is each method's error? Done when this file carries an evidence
  table (row ids + timestamps or artifact + at-time), >=5 dated sources in the
  fleet classes, and a ranked recipe whose first item is what to do first.
- BEST: reuse after audit. The hub client already reads per seat exactly
  (`burst/supervisor.py:74-83`); count vocabulary already exists
  (`superleader/status.py`, the git22 detector study). Research only the gap:
  the bulk-list cap (`shown=300`, brief-stated, no in-repo reader), alias
  double-counting, and wave-rate drift between snapshots minutes apart.
- DATA: measured 2026-12-10 in this worktree at base `2804a73`:
  `ls studies/hub-snapshot-fidelity-1210.md` -> absent (stand-down OK);
  `ls tools/` -> only `study_freshness_check.py`, and no
  `tools/test_study_door.py` exists, so this note rides in the file per the
  git22/git23 precedent; a grep for `shown` in `superleader/board.py` and
  `burst/supervisor.py` -> no hits (exit 1). Wave arithmetic and the two
  fixtures below were recomputed live (Findings 3, 5, 7).
- PLAN: evidence table; findings with error sizes; dated sources; ranked
  reader methods scored on stated criteria; winner recipe a lead can run;
  check line at the end.
- DONE-10/10: file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/hub-snapshot-fidelity-1210.md`
  prints >= 5; freshness check exits 0; ranked recipe names a winner and a
  first executable step; `git status` shows only this file added (the runner's
  pre-existing `opencode.json` harness change stays uncommitted).

Scope, distinct neighbours (read first, not duplicated): git40's board-export
fidelity study (`tests/test_board_export_fidelity_1210.py:65-73`) asks whether
a repo export still matches the hub after a transfer; `board-sync-export-1210`
asks how hub facts move hub-to-repo once, idempotently; git22's zero-open
detector settles the open-goal predicate; git23's monitor settles the >=50
floor. This study is hub-side only: reading live hub counts during a wave,
where a bulk list caps at `shown=300` and rows move between reads.

Age classes (fleet spec): tool/api dates after 2026-10-11 (60 days before
2026-12-10); method dates after 2024-12-10 (2 years); proven math any age,
named and not counted.

## Evidence table

| # | Evidence (row id / artifact + at-time) | At-time | What it proves |
|---|---|---|---|
| E1 | Brief row `t_261210235731406ab7`: 21 rows landed in the wave | 2026-12-10 23:49:23Z to 23:51:54Z | Wave rate: 151 s for 21 lands = 0.139 lands/s, 7.19 s per land (recomputed) |
| E2 | Same brief: post-wave recount, 4 standing READY rows held | 2026-12-10 23:52:45Z | 51 s after wave end; at wave rate ~7.1 more transitions fit in that gap, so this snapshot is already a different board |
| E3 | Same brief: fill8 rows filed, then mirrored | filed 2026-12-10 23:42:26Z; mirrors 23:52:51Z to 23:52:53Z | 625-627 s filing-to-mirror gap spans the whole wave (23:49:23Z start is 417 s after filing) |
| E4 | Same brief allocation line: bulk list shows `shown=300` | 2026-12-10 wave cycle | The cap fact; grep finds no `shown` handling in `superleader/board.py` or `burst/supervisor.py` (measured 2026-12-10, exit 1) |
| E5 | Hosted client `rows()` returns the task list, reads no shown/total/pagination field | `superleader/board.py:335-358`, commit eefdfaa 2026-12-09 | A capped bulk response truncates silently for any repo reader: nothing downstream can see the cut |
| E6 | Hub client per-seat read: `todo`/`open`/`claimed` queries by assignee, dedupe by id | `burst/supervisor.py:36,74-83`, commit 491f63a 2026-12-10 | Per-seat exactness exists in-tree; `open` is the alias of `todo` and answers todo rows too |
| E7 | Live fixture run 2026-12-10: `status.report` on the git22 rows gives counts `{open: 3, in_progress: 2, done: 1, claimed: 1}`, `no_work=['b','c','d']` | measured 2026-12-10 | True zero set is `['c']` (git22 study, counts a=3 b=1 c=0 d=1): 2 of 3 reported zeros are false — running-status and owner-alias drift |
| E8 | Live alias demo 2026-12-10: todo=[r1], open=[r1,r3], claimed=[r2] concatenated = 4 rows; deduped by id = 3 | measured 2026-12-10 | Naive concatenation overcounts by 1 of 3 (+33% on this fixture); dedupe is not optional |
| E9 | Snapshot copy excludes later writes: "rows written to the source afterwards are not in it" | `superleader/board_backup.py:60-67`, commit fdadfac 2026-12-09 | Any snapshot is true only at its start instant; staleness needs a recorded stamp |
| E10 | Offline boundary file measured by git23 study: 55-row file -> claimable 50 OK; 54-row file -> 49 breach | `studies/git23-open-goal-monitor-1210.md:72-79`, 2026-12-10 | One row flips a floor verdict: a count quoted without its snapshot time and method is not evidence |

## Findings

1. **The cap is invisible to every in-repo reader.** The bulk list caps at
   `shown=300` (E4), but the hosted client discards everything except the task
   list (E5) and no in-repo code greps `shown`. A reader who trusts a bulk
   count of exactly 300 cannot distinguish "board has 300 rows" from "board
   has more". Error size when the true total is T: missing = max(0, T-300),
   as a share of T: T=301 -> 1 row (0.3%), T=350 -> 50 (14.3%), T=400 -> 100
   (25.0%), T=600 -> 300 (50.0%) — arithmetic on the stated cap, recomputed
   2026-12-10. Per-seat counts from a capped bulk list are lower bounds, and
   a seat reading zero from bulk is unproven: all of its rows may sit past
   the cut. `shown=300` must be treated as "at least 300", never as a total.
2. **Per-seat exact reads have zero cap error — at their query instant.** The
   hub client's per-assignee queries (E6) are not bulk-capped in any in-repo
   evidence, and dedupe by id removes the alias double-count (E8: 4 naive vs
   3 true). This is the only method here whose completeness error is 0; its
   remaining errors are vocabulary (Finding 4) and time (Finding 5).
3. **Alias double-counting is the cheapest large error.** The hub answers
   `status=open` with the todo rows (E6), so summing raw per-status responses
   counts every todo row twice. Measured size on the E8 fixture: +1 row on a
   3-row board (+33%). On a wave-sized board the same bug inflates `todo`
   toward 2x while leaving `claimed` right — a claimed/todo split error, not
   just a total error.
4. **Vocabulary drift manufactures false zero seats.** Counting only
   `open`/`claimed` misses running rows (`in_progress` family) and rows owned
   via alias keys (`assigned_to` etc.), exactly as measured in E7: 2 of 3
   reported zero seats were false. A per-seat scan is exact only with the
   full predicate git22 specifies: the 8-variant held-work set plus the
   7-key owner union, finished statuses excluded. Error size is seat-shaped,
   not row-shaped: a seat can read 0 while holding its only row in
   `in_progress`.
5. **Between two perfect snapshots, wave motion looks exactly like error.**
   At the E1 rate (0.139 lands/s), expected transitions grow linearly with
   the gap: 51 s -> 7.1, 60 s -> 8.3, 120 s -> 16.7, 300 s -> 41.7 lands.
   Two snapshots minutes apart during the 23:49Z wave therefore legitimately
   differ in claimed/todo counts by roughly 8-17 rows per minute-gap with
   zero reader error. The honest error bound for any scan is
   `rate x scan-window`; a reader that does not record first/last query
   times cannot separate motion from mistake. (This is queue depth times
   wait: depth changes at the service rate while you read — Little's law,
   proven math section below.)
6. **A per-seat scan is sequential, so it is never one instant.** Seats read
   early and seats read late in the same scan see different boards during a
   wave (E2: even 51 s of quiet after the wave fits ~7 transitions at wave
   rate). The scan must stamp its window and quote counts as "at window
   [t_first, t_last]", and a zero-seat verdict must be re-queried immediately
   before anyone acts on it (fill rule H01). A single bulk call would be one
   instant server-side if the hub snapshots atomically — nothing in-repo
   proves that, and the cap breaks its completeness anyway (Finding 1), so
   atomicity is not a reason to prefer bulk.
7. **Reconciliation catches what each method misses alone.** When bulk is
   untruncated (`shown<300`), bulk total must equal the sum of per-seat
   deduped counts, apart from drift inside the scan window (Finding 5 bound).
   When bulk is capped, `per-seat total - shown` sizes the rows past the cut
   that per-seat reads did capture. A mismatch beyond the drift bound is a
   reader bug (alias, vocabulary, or cap) — this is the cross-stage count
   reconciliation pattern in the sources (S10), applied to counts, not logs.
8. **A snapshot without a stamp is a stale-copy trap.** Rows written after a
   snapshot are absent by construction (E9; source S8 says the same for any
   copy: it is a snapshot as of copy start). Every quoted count needs
   row-scope + at-time + method (cap status, dedupe, predicate), or the next
   reader cannot tell "board changed" from "reader erred" (E10).

## Sources

| # | Kind | Source | Date | Identifier |
|---|---|---|---|---|
| S1 | tool | Per-seat hub client: assignee status queries, dedupe by id | 2026-12-10 | `burst/supervisor.py:36,74-83` (commit 491f63a) |
| S2 | tool | Hosted board client returns the task list, reads no cap field | 2026-12-09 | `superleader/board.py:335-358` (commit eefdfaa) |
| S3 | tool | Snapshot copy excludes rows written afterwards | 2026-12-09 | `superleader/board_backup.py:60-67` (commit fdadfac) |
| S4 | tool | Board-export fidelity predecessor (repo-side, distinct scope) | 2026-12-10 | `tests/test_board_export_fidelity_1210.py:65-105,232-238` |
| S5 | tool | Zero-open seat detector study, live false-zero fixture | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:66-78,149` |
| S6 | tool | Open-goal monitor offline boundary counts, 50 vs 49 | 2026-12-10 | `studies/git23-open-goal-monitor-1210.md:72-79` |
| S7 | tool | Study freshness checker class thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8` (commit 1a4a4c6) |
| S8 | method | A backup is a snapshot as of copy start | 2025-11-13 | https://sqlite.org/backup.html (page last updated line, read 2026-12-10) |
| S9 | method | Change-detection snapshot strategies, hard-delete listing rule | 2026-12-02 | dbt snapshots documentation via `tests/test_board_export_fidelity_1210.py:149` |
| S10 | method | Cross-stage count reconciliation for a silent feed | 2026-11-10 | OpenTelemetry missing-telemetry write-up via `studies/git23-open-goal-monitor-1210.md:154` |

Dated tally: 10 sources, all inside thresholds at the 2026-12-10 reference
date (S1-S7 tool class within 60 days; S8-S10 method class within 2 years).

## Proven math anchors (any age, not counted in the dated tally)

- Little's law (Little, 1961): queue depth L = arrival rate x wait W. Here the
  claimed/todo depth a reader sees drifts at the wave's service rate; the
  drift bound `rate x window` in Finding 5 is this identity read backwards.
- Work-conserving discipline (Erlang tradition, 1917/1948): a free seat with
  work queued stays busy. A false-zero seat (Finding 4) breaks it silently,
  which is why zero verdicts need the exact per-seat scan, not bulk.

## Ranked reader methods

Criteria (1-5, 5 best): COMP completeness under the 300 cap; SEAT per-seat
exactness incl. zero seats; DRIFT drift made visible/bounded; COST cheap for
a lead to run today; AUDIT a pasted line a second reader can re-check.

| Rank | Option | COMP | SEAT | DRIFT | COST | AUDIT | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. Per-seat exact scan, deduped, full predicate, stamped window | 5 | 5 | 4 | 3 | 5 | **22** |
| 2 | B. Bulk only when `shown<300`, else fall back to A; totals reconciled | 4 | 4 | 4 | 4 | 4 | **20** |
| 3 | E. Repo mirror/export snapshot read as if live | 3 | 2 | 1 | 5 | 2 | **13** |
| 4 | C. Bulk list alone, cap field ignored | 1 | 2 | 3 | 5 | 1 | **12** |
| 5 | D. Two-snapshot differencing, difference read as error | 1 | 1 | 1 | 5 | 3 | **11** |

**Winner: A, with B's untruncated-bulk cross-check kept as step 3.** Why the
losers lose: B alone still trusts a bulk seat split when `shown<300` but is
one cap away from Finding 1, so it survives only as A's reconciliation check.
E is a stale copy by construction (Finding 8) and answers git40's question,
not this one. C has unbounded completeness error exactly when the board is
busiest. D mistakes wave motion for error (Finding 5: ~8-17 rows per
minute-gap at wave rate is motion, not malfunction).

## Winner recipe (what a lead does first, in order)

1. **Stamp every snapshot.** Record `t_first` and `t_last` of the read and
   quote counts only with that window, the cap status, and the method —
   e.g. `claimed=41 todo=18 window 23:52:45Z-23:52:49Z per-seat deduped`.
   No stamp, no quote (Finding 8, E9/E10).
2. **Read per seat, dedupe by id, count with the full predicate.** For each
   roster seat query assignee + `todo`/`open`/`claimed` as the hub client
   does (E6), dedupe ids across statuses before counting (E8), and classify
   with git22's held-work set and owner-alias union so running rows count
   (E7). Report `todo` (alias counted once) and claimed-family separately.
3. **Reconcile against bulk.** Record the bulk `shown`. If `shown<300`,
   bulk total must equal the per-seat sum within the drift bound
   `rate x window`; a larger gap means a reader bug — hunt alias/cap/
   vocabulary, in that order. If `shown=300`, bulk is a lower bound only;
   `per-seat total - 300` sizes the rows past the cut (Finding 7).
4. **Bound the drift, do not chase it.** When comparing two snapshots,
   expected change <= wave rate x gap (Finding 5: 0.139/s in the 23:49Z
   wave). Inside the bound = wave motion, say so; outside = reader error,
   stop and fix the method before acting on either number.
5. **Never fill a seat from bulk.** A zero-seat verdict comes only from the
   per-seat scan, and is re-queried immediately before the fill action,
   because the scan itself is non-atomic across seats (Finding 6).
6. **Quote error sizes with the counts.** State which error dominates this
   read: cap (0 if per-seat, else `T-300` unknown), alias (0 if deduped,
   else up to +100% on todo), drift (`rate x window`). A count with its
   bound is evidence; a bare count during a wave is not.

First executable builder step (follow-up row, not this study): a test with a
fake hub opener (the `Hub` client takes an injectable opener,
`burst/supervisor.py:60-63`) serving alias-duplicated per-status payloads
plus a capped bulk payload (`shown=300`, 300 tasks) over a known 350-row
board, asserting deduped counts, the `shown==300` lower-bound flag, and
`per-seat total - shown = 50` past the cut. Check:
`python3 -m pytest -q` on that test file, then the full suite.

## Risks and limits

- The hub's bulk ordering and server-side atomicity are not observable from
  this repo; nothing here assumes either. If the hub later serves a total
  field, re-score option B (thresholds in S7's discipline still apply).
- Wave rate 0.139 lands/s is measured on one wave (E1, 2026-12-10); use the
  rate of the wave being read, re-measured from its first/last land times.
- The `shown=300` cap is a brief-stated hub fact for the 2026-12-10 wave
  (E4); repo code neither confirms nor reads it (E5), so the cap leg of
  every recipe step is "check the field", never "assume the number".

## Check line

CHECK: `test -s studies/hub-snapshot-fidelity-1210.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/hub-snapshot-fidelity-1210.md`
(prints the dated-line count, must be >= 5), then
`python3 tools/study_freshness_check.py studies/hub-snapshot-fidelity-1210.md`
(exit 0), then `git status --porcelain` shows only this file added.
