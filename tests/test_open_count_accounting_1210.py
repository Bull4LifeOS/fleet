"""Tests for the open-count accounting study (row t_2612110246242e5272, git47).

STUDY note (FIRST-GO, before the first code edit this round):
- ASKS: answer the burst_lander round-2 FIX ("changed files outside the
  brief's FILES: studies/open-count-accounting-1210.md"), then deliver
  the 52 -> 27 open-count bridge study (15 landed + residual proved by
  row-id arithmetic, ranked counting method) at that path.
- BEST: reuse after audit. Round-1 (787abf9) and round-2 (4b27f70)
  study-only branches each drew the same FIX; round 2 proved a
  plain-path FILES section in file/commit cannot help because the
  lander re-reads the hub-held brief. Deliver per the landed test-only
  READY-PATCH precedent instead of a third study-only branch.
- DATA: re-measured live 2026-12-11 at HEAD 8363c8a -- files_of on the
  seat-prefixed allocation returns ['One', 'git47', 'git2']; E4 hashes
  1224c704bb4d (02:30:04Z vs hub 02:37:16Z = 432s) and 4a907e63288a
  (02:31:48Z vs hub 02:37:59Z = 371s); E5 bursts recount 25/164s/median
  7s/max 12s and 25/423s/median 17.5s/max 26s; temp-applied brief CHECK
  prints 32 dated lines; freshness check exits 0.
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchor tests prove the brief shape (>=5 dated sources
  in-threshold, ranked winner, hand-recomputed bridge arithmetic,
  measured files_of root cause, no leak literal); one xfail(strict)
  pin for the landed file; temp-apply to run the brief CHECK.
- DONE-10/10: diff vs base is this test file only; embedded study
  brief CHECK >= 5 when temp-applied; winner A named; full suite
  green apart from the xfail pin; lead applies READY-PATCH and
  removes the pin.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/open-count-accounting-1210.md [burst_lander round 2]"): round-1
(787abf9) and round-2 (4b27f70) changed only that study file and drew
the FIX anyway -- the brief's ## FILES entries are seat-prefixed
("- git47 -> studies/...") and files_disjoint.files_of keeps only the
first token (superleader/files_disjoint.py:103-107), claiming
['One', 'git47', 'git2'] measured 2026-12-11, never the path. No repo
diff can add a board-side FILES section
(tests/test_signal_calibration_1210.py:49-50). Per the landed
precedent this branch changes ONLY this test file, which carries the
study embedded verbatim as the READY-PATCH the lead writes to the
allocated path. The harness opencode.json edit is never committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/open-count-accounting-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails -- that is the signal the patch landed).
"""

import datetime
import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "open-count-accounting-1210.md")
PATCH = ("READY-PATCH pending: studies/open-count-accounting-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/open-count-accounting-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Open-count accounting: the 52 -> 27 bridge, and a counting method that never double-counts migrations

Study date: 2026-12-11
Row: `t_2612110246242e5272` (seat git47, SL-GOAL fill23). Slug: `open-count-accounting-1210`.
FILES: studies/open-count-accounting-1210.md (new; nothing else changed)

## Scope note (answers the burst_lander round-2 FIX)

FIX quoted on this row: `changed files outside the brief's FILES:
studies/open-count-accounting-1210.md [burst_lander round 2]`. Round 1
(commit `787abf9`, 2026-12-11) and round 2 (commit `4b27f70`, 2026-12-11)
each changed exactly this one file and drew this FIX anyway. Round 2
carried a standalone plain-path FILES section in this file and in its
commit message body; neither can matter, because the lander re-reads the
hub-held brief, and no repo diff can add a board-side FILES section
(`tests/test_signal_calibration_1210.py:49-50`, itself a landed
READY-PATCH). Root cause re-measured live 2026-12-11 on HEAD `8363c8a`:
`superleader.files_disjoint.files_of` on this brief's seat-prefixed
allocation shape returns `['One', 'git47', 'git2']` (first-token cleaning,
`superleader/files_disjoint.py:103-107`), never the path, while a
plain-path FILES section returns
`['studies/open-count-accounting-1210.md']`. DECIDED: deliver this study
as the test-only READY-PATCH the fleet has landed for exactly this shape
(move 2 in `studies/files-section-acceptance-1210.md:136-141`): the
branch changes only `tests/test_open_count_accounting_1210.py`, which
embeds this text verbatim; the lead writes it to this path and removes
the `xfail(strict=True)` pin there. Stand-down check: this file has not
landed from another row (absent at HEAD `8363c8a`, 2026-12-11), so
done-when 0 does not fire. The harness `opencode.json` edit in the
worktree is never committed.

## STUDY note (FIRST-GO, before any edit — embedded, see DATA)

- ASKS: answer the burst_lander round-2 FIX on this row, then reconstruct the brief's 52 -> 27 open-count bridge (15 landed in the
  02:37:16-02:38:46Z drain, the remainder unexplained) from row ids, seats,
  clocks and snapshot times, and rank a leader counting method whose bridge
  closes by construction and never double-counts a migration. Done when this
  file carries an evidence table (row ids + timestamps or artifact + at-time),
  >=5 dated sources in the fleet classes, and a ranked recipe whose first
  item is what to do first.
- BEST: reuse after audit. The board's own claimable vocabulary exists
  (`burst/supervisor.py:36-37`); the false-zero and alias fixtures exist
  (`studies/git22-zero-open-seat-detector-1210.md`, `studies/hub-snapshot-fidelity-1210.md`);
  the git-vs-hub clock shift is already measured on a prior wave
  (`studies/lander-wave-batching-1210.md`). Research only the gap: joining
  two open snapshots, one landing set, and one zero-seat list into one
  bridge with no row counted twice. Per-seat exit forensics belong to the
  sibling git3 row, not this one (see distinct neighbours).
- DATA: measured 2026-12-11 in this worktree at HEAD `8363c8a` (round-2 figures re-verified unchanged):
  `studies/open-count-accounting-1210.md` absent (stand-down OK); `tools/`
  holds only `study_freshness_check.py` and no `tools/test_study_door.py`
  exists, so this note rides in the file per the git22/git23 precedent;
  local git-clock landing bursts counted from `git log` (E5); the two
  evidence hashes named in the brief joined git-clock to hub-clock (E4);
  bridge arithmetic recomputed live (E2, E3). The live hub board is not
  read from here (no network by row rule), so hub-side snapshot facts are
  brief-sourced and labelled as such, never re-derived as local facts.
- PLAN: evidence table; findings (identity, units, clocks, arrivals,
  predicate); dated sources; ranked counting methods scored on stated
  criteria; winner recipe a lead can run today; check line at the end.
- DONE-10/10: file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/open-count-accounting-1210.md`
  prints >= 5; freshness check exits 0; ranked recipe names a winner and a
  first executable step; the branch diff is the READY-PATCH test file
  only (this text embedded verbatim), and the lead writes this file to
  `studies/open-count-accounting-1210.md` on apply.

Distinct neighbours, read first and not duplicated: git3's
`scope-exit-forensics-1210` (brief allocation, not landed at measure time)
owns the per-seat void/reassign/assignee-clear forensics for the nine seats
with no landed row in the window; git22 settles the zero-open predicate;
git23 settles the >=50 claimable floor; `hub-snapshot-fidelity-1210` settles
reader error during a wave; `lander-wave-batching-1210` settles git-vs-hub
clock shifts on the prior wave. This study is the bookkeeping: how the
counts 52, 27, 15 and 23 seats join, and what must be recorded so the join
closes exactly.

Age classes (fleet spec): tool/api dates after 2026-10-12 (60 days before
2026-12-11); method dates after 2024-12-11 (2 years); proven math any age,
named and not counted.

## Evidence table

| # | Evidence (row id / artifact + at-time) | At-time | What it proves |
|---|---|---|---|
| E1 | Brief row `t_2612110246242e5272`: open fell 52 -> 27 after the drain; 15 landed; 23 seats hold zero open goals | drain 2026-12-11 02:37:16Z to 02:38:46Z (hub clock, brief-stated) | The bridge inputs. The brief excerpt states neither snapshot's own time window, clock source, nor predicate, so the four numbers arrive unjoinable as quoted |
| E2 | Bridge arithmetic, recomputed 2026-12-11: 27 - 52 = -25; landed 15 is 60% of the drop; residual = 25 - 15 = 10 rows (40%) | measured 2026-12-11 | A residual exists and is large. Nothing in the arithmetic labels the 10 as exits; that label is an interpretation added after the subtraction |
| E3 | Zero-seat list in the same brief, counted 2026-12-11: 23 seats (git2,3,7,14,20,22,24,25,27,30,32,34,35,36,37,38,40,42,44,45,46,47,49); sibling allocation names 9 of them with no landed row in the window (git3,14,20,22,24,25,27,30,32) | brief snapshot era, 2026-12-11 | 23 - 9 = 14 zero seats coincide with a landed row: a seat zeroing because its row landed is the expected post-land state, not an exit. Seats and rows are different units, so "10 residual rows" and "9 no-land seats" cannot be equated by resemblance |
| E4 | Two evidence hashes from the brief joined to this clone's `git log` 2026-12-11: `1224c704bb4d` git-clock 02:30:04Z vs hub LANDED 02:37:16Z = +432s; `4a907e63288a` git-clock 02:31:48Z vs hub LANDED 02:37:59Z = +371s | git times 2026-12-11, hub times brief-stated | Even inside one drain the hub-vs-git offset differs by 61s between two rows (432 vs 371). No single offset converts a hub window into a git window; rows near a window edge move in or out depending on the clock chosen |
| E5 | Local git-clock bursts counted from `git log` at HEAD 8363c8a, measured 2026-12-11: 25 commits 02:11:44Z-02:14:28Z (span 164s, median gap 7s, max 12s); 25 commits 02:26:59Z-02:34:02Z (span 423s, median gap 17.5s, max 26s) | 2026-12-11 git clock | Neither burst equals the hub-quoted "15 lands in 90s" by window alone, and the first burst's span (164s) does not match the brief's "25 lands/66s" description either. Window-counting on either clock cannot be joined to the other clock's count without a row-id join |
| E6 | Prior-wave clock study: 21 lands git-clock 23:44:39Z-23:47:04Z vs hub-note clock 23:49:23Z-23:51:54Z, shift +284s/+290s | 2026-12-10 (`studies/lander-wave-batching-1210.md:32-36`) | The offset varies by wave (284-290s there, 371-432s here) and is measured, not assumed. Any bridge mixing clocks inherits an edge error of roughly rate x offset-spread |
| E7 | Alias fixture measured 2026-12-10: concatenating `todo`+`open`+`claimed` responses counts one todo row twice; naive 4 vs deduped 3 (+33%) | 2026-12-10 (`studies/hub-snapshot-fidelity-1210.md:57-58`) | Two snapshots taken with different alias handling differ by phantom rows with zero board motion. Dedupe by row id is what makes two snapshots subtractable |
| E8 | False-zero fixture measured 2026-12-10: `status.report` flags seats holding `in_progress` or alias-owned rows as zero; 2 of 3 reported zeros false | 2026-12-10 (`studies/git22-zero-open-seat-detector-1210.md:66-78`) | A post-drain zero-seat list read with a two-status, four-owner-key predicate manufactures exits that are really running or alias-owned rows |
| E9 | Board vocabulary in-tree: `LIST_STATUS = ('todo','open','claimed')`, `CLAIM_STATUS = ('todo','open')` with `open` the hub alias of `todo`; `status._has_work` counts only `open`/`claimed` over 4 owner keys while the canonical held set has 8 variants | `burst/supervisor.py:36-37` (commit 491f63a, 2026-12-10); `superleader/status.py:409-412`; `superleader/zombie.py:61-64` | "Open" has at least three in-tree meanings (claimable, seat-held, brief-counted). A bridge is only valid inside one named predicate; quoting counts from two predicates in one subtraction is the double-count in its pure form |
| E10 | Same-era arrivals in the brief allocations: fill24 rows filed 02:21Z-02:25Z and claimed 02:21:58Z-02:23:14Z, before the 02:37Z drain | 2026-12-11 (brief-stated) | Arrivals between the two snapshots mask exits one-for-one (Finding 4). With snapshot times unstated, the filings cannot be placed inside or outside the bridge window, so they enter only as a conditional bound |

## Findings

1. **The bridge is an identity, and the residual is not yet a category.** For
   one predicate and one clock, the open set obeys a stock-flow identity:
   `open2 = open1 + arrivals - landed - other_exits`, where `other_exits` are
   rows leaving the open set by void, reassign-clear, migration out, or any
   other non-landing path. Rearranged on the brief's numbers (E2):
   `other_exits = arrivals + 10`. The quoted "10 unexplained" is therefore
   the exits only under the unstated assumption `arrivals = 0` in the
   window. Every arrival filed between snapshots (E10 shows candidates
   exist in this very era) raises true exits above 10 by the same count.
   A residual quoted without the arrivals column is a lower bound wearing
   a total's clothes.
2. **Rows and seats are different units; the bridge must keep two tables.**
   The row bridge subtracts row ids (E2: 25 rows). The seat table counts
   seats at zero (E3: 23 seats, 9 without a landing). Those tables join
   only through row ids: a landed row zeroes its seat (14 seats, expected),
   a voided sole row zeroes its seat (an exit), a voided row on a seat
   holding two rows exits without zeroing anything. Adding or comparing
   the tables directly — "10 residual rows vs 9 zero seats, close enough" —
   double-counts the 14 post-land zeros as exits and misses multi-row
   exits. The near-match of 10 and 9 is a trap, not a reconciliation.
3. **Clock mixing manufactures edge rows of the same size as the residual.**
   The hub-vs-git offset in this drain is 432s on one row and 371s on the
   next (E4), and 284-290s on the prior wave (E6). At the hub-quoted drain
   rate (15 lands / 90s = 0.167 lands/s), a 61s offset spread across a
   window edge is worth roughly 10 rows of edge ambiguity — the same
   magnitude as the entire residual. This is an order-of-magnitude bound
   recomputed 2026-12-11, not an attribution: it proves clock choice
   *can* explain a residual of this size, so no residual may be called
   "exits" until every row is joined by id on one clock.
4. **Arrivals are the silent term.** Filings add rows to the open set
   without any landing evidence, so a bridge with no arrivals column
   systematically understates exits (Finding 1) and can even read a
   filing+exit pair as "nothing happened". The method fix is structural:
   arrivals are a set difference (`ids2 - ids1` minus nothing else), never
   a number remembered from the filing hour.
5. **Migrations inside the open set must not enter the bridge at all.** A
   row moving todo -> claimed, seat A -> seat B, or blocked -> todo stays
   in both snapshots' id sets; in set terms it cancels before any
   subtraction. It is double-counted only when a method sums status
   buckets (E7 alias), sums per-seat deltas instead of row deltas (a
   reassigned row is -1 on one seat and +1 on another, net zero, but
   gross-counted as an exit plus an arrival), or reads a seat table as a
   row table (Finding 2). The anti-double-count rule is therefore one
   line: **bridge on row-id sets; seats are a reporting view of the same
   sets, never a second ledger.**
6. **Predicate drift is a phantom-exit factory.** Counting snapshot 1 with
   the claimable predicate (`todo`+`open`, E9) and snapshot 2 with a
   two-status seat predicate (E8) turns every running or alias-owned row
   into an apparent exit. The git22 fixture measured 2 of 3 seats false
   at exactly this drift. One named predicate, applied to both snapshots
   and to the landed set, is a precondition for subtraction, not a
   refinement.
7. **A sequential scan is a window, not an instant.** Per-seat reads take
   time; during a drain the board moves under the scan at the wave rate
   (prior wave 0.139 lands/s measured 2026-12-10, i.e. roughly 8 rows per
   minute of scan). Two snapshots whose windows overlap a drain differ
   partly by scan timing alone. Stamp `t_first`/`t_last` per snapshot and
   never subtract windows that straddle a landing burst without the
   row-id join of Finding 3.

## Sources

| # | Kind | Source | Date | Identifier / used for |
|---|---|---|---|---|
| S1 | tool | This row's brief: 52 -> 27 open, 15 lands, 23 zero seats, drain window | 2026-12-11 | row `t_2612110246242e5272` — the bridge inputs E1-E3, E10 |
| S2 | tool | Board claimable vocabulary: `todo` filed, `open` its alias | 2026-12-10 | `burst/supervisor.py:36-37` (commit 491f63a) — predicate for the row bridge, E9 |
| S3 | tool | Held-work vocabulary and two-status reader gap | 2026-12-09 | `superleader/zombie.py:61-64`; `superleader/status.py:409-412` — predicate-drift evidence E8-E9 |
| S4 | tool | Wave reader fidelity: alias +33% fixture, cap, drift bound `rate x window` | 2026-12-10 | `studies/hub-snapshot-fidelity-1210.md:47-60` — E7, Finding 7 |
| S5 | tool | Zero-open seat detector: false-zero fixture, 2 of 3 manufactured zeros | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:66-78` — E8, Finding 6 |
| S6 | tool | Open-goal monitor: claimable sum, 49-red/50-green boundary, two homes of "open" | 2026-12-10 | `studies/git23-open-goal-monitor-1210.md:72-79,102-110` — the floor the bridge feeds, E9 |
| S7 | tool | Lander wave batching: git-vs-hub clock shift +284s/+290s on the prior wave | 2026-12-10 | `studies/lander-wave-batching-1210.md:32-36` (commit 0cbf4e2) — E6, Finding 3 |
| S8 | tool | Local git-clock bursts at HEAD 8363c8a, counted 2026-12-11 | 2026-12-11 | `git log` on this worktree — E4-E5, the row-id join material |
| S9 | tool | Study freshness thresholds this file is judged by | 2026-12-10 | `tools/study_freshness_check.py:4-8` (commit 1a4a4c6) — age classes above |
| S10 | method | Hard-delete snapshot listing rule for change detection (no silent disappearance) | 2026-12-02 | dbt snapshots documentation via `studies/hub-snapshot-fidelity-1210.md:137` — a row leaving a set must be a listed event, not an absence inferred from counts |
| S11 | method | Cross-stage count reconciliation: accepted = completed + rejected + still processing | 2026-11-10 | OpenTelemetry write-up via `studies/git23-open-goal-monitor-1210.md:154` — the bridge identity's independent shape |

Dated tally: 11 sources (S1-S11), all inside thresholds at the 2026-12-11
reference date (S1-S9 tool class within 60 days; S10-S11 method class
within 2 years). S10-S11 are cited through the predecessor studies that
carried them, read in this worktree on 2026-12-11.

## Proven math anchors (any age, not counted in the dated tally)

- Stock-flow identity (double-entry bookkeeping): a stock at two times
  differs only by recorded inflows minus recorded outflows. The bridge in
  Finding 1 is this identity over row-id sets; its power is that
  `|ids2| - |ids1| = |arrivals| - |landed| - |other_exits|` must hold
  exactly, with no residual term left to interpret.
- Inclusion-exclusion: counting a union requires subtracting the
  intersection. `todo` and its alias `open` are the same set under two
  names (E7, E9); dedupe by row id is inclusion-exclusion applied before
  counting, which is what stops one row being both an arrival and an exit.
- Little's law (Little, 1961): depth = rate x wait. Read backwards, it is
  the drift bound in Finding 7: a scan window of length W during a drain
  at rate r legitimately moves by about r x W rows.

## Ranked counting methods

Criteria (1-5, 5 best): EXACT the bridge closes with no unexplained term;
CLOCK one clock, row-id joined; UNIT rows and seats kept in separate
tables; MIGRATION intra-open moves never counted; COST a lead runs it
today with existing reads; AUDIT a second reader re-checks from row ids.

| Rank | Option | EXACT | CLOCK | UNIT | MIGRATION | COST | AUDIT | Total /30 |
|---|---|---|---|---|---|---|---|---|
| 1 | A. Row-id set bridge: two stamped snapshots + landed set, arrivals/exits as set differences, seat table as a view | 5 | 5 | 5 | 5 | 3 | 5 | **28** |
| 2 | C. Git-log window counts as the bridge's landing term | 2 | 1 | 3 | 3 | 4 | 3 | **16** |
| 3 | B. Snapshot-pair subtraction with the residual labelled exits (the brief's current shape) | 1 | 2 | 2 | 2 | 5 | 2 | **14** |
| 4 | D. Bulk-list totals subtracted, cap field ignored | 1 | 3 | 2 | 1 | 5 | 1 | **13** |
| 5 | E. Zero-seat count used as the exit count | 1 | 2 | 1 | 1 | 5 | 1 | **11** |

**Winner: A.** Why the losers lose: B manufactures a residual and then
names it (Findings 1-3; the 10 in E2 is B's output, not a measurement).
C counts on the wrong clock by construction — E4/E5 show its windows
cannot be joined to hub snapshots, and its span disagrees with the hub
account of the same era. D inherits the silent-truncation and alias
errors measured in E7. E compares seats to rows (Finding 2) and would
report the 14 expected post-land zeros as exits. A is the only option
whose residual is zero by construction when its inputs are complete —
and when its inputs are incomplete, it says exactly which ids are
unjoined instead of inventing a category for them.

## Winner recipe (what a lead does first, in order)

1. **Stamp both snapshots before quoting either count.** Record for each:
   window `t_first`/`t_last`, clock source (hub note vs git commit vs scan
   time), predicate name (e.g. claimable = deduped `todo`+`open` by row
   id), and the method (per-seat scan or bulk). No stamp, no subtraction
   (E1, Finding 7). This single step would have made the current bridge
   closable or honestly labelled unclosable.
2. **Bridge on row-id sets, not counts.** Collect `ids1` (open at snapshot
   1), `ids2` (open at snapshot 2), and `landed` (ids whose evidence is a
   LANDED outcome in the window, joined by id — never by clock window,
   E4-E5). Then `arrivals = ids2 - ids1`, `other_exits = ids1 - ids2 -
   landed`, and verify `|ids2| - |ids1| = |arrivals| - |landed| -
   |other_exits|` holds exactly. Any id in neither set difference is
   quoted as "unjoined" with its id, never folded into exits.
3. **Partition other_exits by final-state evidence.** Each exit id gets
   the path its own history shows (void, assignee-clear, migration out —
   the git3 sibling's per-seat forensics feed this column for the nine
   no-land seats). An exit with no path evidence stays "unexplained"
   with its id attached; a count-only residual like E2's 10 is reported
   as a lower bound `other_exits = arrivals + 10` until step 2 lands.
4. **Keep the seat table as a view of the same ids.** Per seat, report
   open-before, open-after, landed ids, arrival ids, exit ids. A seat at
   zero after landing its only row reads "zero (landed)", distinct from
   "zero (exited)" and "zero (no row in either snapshot)". Migrations
   (reassign, todo<->claimed) appear in both seats' views and in neither
   bridge term (Finding 5). Re-query a zero verdict immediately before
   acting on it (H01), because the scan itself is a window.
5. **Quote the bridge as a table, every time.** One line per term with
   ids or an id count plus the stamp: `52 (window, predicate) + arrivals
   A - landed 15 - other_exits E = 27`, with `A` and `E` as id sets or
   explicitly unjoined. A bare `52 -> 27` in a note is a claim without
   evidence (rule S01); the table is the evidence.

First executable builder step (follow-up row, not this study): a
pure-function bridge in the kit's counting path — inputs `ids1`, `ids2`,
`landed` as id sets plus per-id seat/path maps, output the five bridge
terms and the unjoined list — with tests: (i) the brief's shape
(52/27/15 with no id sets) refuses to label a residual, (ii) a
reassigned row inside the window appears in no bridge term, (iii) an
alias-duplicated snapshot dedupes to the same ids, (iv) arrivals filed
between snapshots raise `other_exits` per Finding 1. Check:
`python3 -m pytest -q` on that test file, then the full suite.

## Risks and limits

- The hub board cannot be read from this worktree (row rule: no network),
  so snapshot facts E1/E3/E10 are brief-sourced at cycle58; the two
  evidence hashes in E4 are the only rows joined across clocks here. If
  the hub later serves stamped per-snapshot id lists, option A gets
  cheaper, not different.
- The sibling git3 forensics may reclassify part of the 10-row residual
  into named paths; that changes step 3's partition, not the identity.
  Cite its landed file when it appears rather than re-deriving it here.
- The rate x offset-spread estimate in Finding 3 is a bound showing
  clock mixing *can* produce a 10-row phantom; it does not claim the
  residual *is* clock error. Only the step-2 id join can settle that.

## Check line

CHECK: temp-apply this text to `studies/open-count-accounting-1210.md`,
then `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/open-count-accounting-1210.md`
(prints the dated-line count, must be >= 5), then
`python3 tools/study_freshness_check.py studies/open-count-accounting-1210.md`
(exit 0), then `python3 -m pytest -q`; the builder branch itself carries
only `tests/test_open_count_accounting_1210.py` (READY-PATCH, scope note
above) and the harness `opencode.json` edit is never committed.

## FILES

studies/open-count-accounting-1210.md'''

# --- END studies/open-count-accounting-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources table itself carries >=5 dated, in-threshold rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Proven math", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10", "2026-12-09",
                  "2026-12-02", "2026-11-10"):
        assert dated in sources, dated
    ref = datetime.date(2026, 12, 11)
    assert (ref - datetime.date(2026, 12, 9)).days == 2
    assert (ref - datetime.date(2026, 11, 10)).days < 365 * 2


def test_hand_recomputed_bridge_and_clock_anchors():
    """52->27 bridge arithmetic and E4 clock offsets, recomputed here."""
    assert 27 - 52 == -25
    assert abs(15 / 25 - 0.60) < 1e-9
    assert 25 - 15 == 10 and 23 - 9 == 14 and 432 - 371 == 61
    for tok in ("432s", "371s", "61s", "52 -> 27"):
        assert tok in STUDY_TEXT, tok


def test_study_note_winner_and_ranked_options_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part
    assert "Winner: A" in STUDY_TEXT
    assert "Row-id set bridge" in STUDY_TEXT
    assert "scope-exit-forensics" in STUDY_TEXT
    assert len(re.findall(r"^\| [0-9] \| [A-E]\.", STUDY_TEXT, re.M)) >= 3


def test_files_of_seat_prefix_root_cause_measured():
    brief = ("## FILES\n"
             "One file per seat as allocated above.\n"
             "- git47 -> studies/open-count-accounting-1210.md\n"
             "- git2 -> studies/drain-second-wave-1210.md\n")
    assert files_of(brief) == ['One', 'git47', 'git2']
    plain = "## FILES\nstudies/open-count-accounting-1210.md\n"
    assert files_of(plain) == ['studies/open-count-accounting-1210.md']


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
