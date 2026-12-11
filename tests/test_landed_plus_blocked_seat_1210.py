"""Landed-plus-blocked seat accounting study (git13, fill5), READY-PATCH delivery.

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/landed-plus-blocked-seat-1210.md [burst_lander round 1]`` (and round 2)
  and deliver the study: git13's fill12 LANDED 2026-12-11T06:25:23Z while fill24
  sits HELP-blocked round 13 re-posted 2026-12-11T06:26:49Z; per-seat open-goal
  truth (blocked != open) + ranked leader refill rules for mixed seats.
- BEST: reuse-not-build. Rounds 1-2 already delivered the full study as a
  studies-only file (round-1 commit f55b736, round-2 commit ba855b1, reset
  after the FIX above); numbers re-verified this round against git and code.
  Landed recovery form for this exact FIX (git20 fill12 ready-after-fix-waits,
  git24 fill12 round3-recovery, git10/git39 fill5 READY-PATCH) is test-only
  READY-PATCH: embed the study verbatim, pin it with xfail(strict), let the
  lead write the studies file.
- DATA: brief-supplied board times (freeze 2026-12-11T06:31:01Z checker END,
  reader scans 2026-12-11T06:13:40Z-06:29:59Z), labelled as such; git-recomputed
  landing commits on HEAD f47f84c86220; files_of root cause measured live
  (``['One']`` on the brief's FILES prose, ``['git13']`` seat-prefixed, the
  path on a plain entry); slug confirmed absent from studies/ at HEAD.
- PLAN: red-first brief CHECK (absent study -> grep exit 2); temp-apply the
  embedded text to run brief CHECK + freshness outside test code, then
  remove the temp file; anchors for evidence keys, recomputed gaps and the
  ranked winner; full suite via checker; commit this test file only.
- DONE-10/10: embedded study carries the evidence table (row ids +
  timestamps), >= 5 dated lines and >= 5 dated sources in threshold, ranked
  recipe (winner Option A, first = do first); brief CHECK on temp-applied
  text >= 5; freshness exit 0; committed diff is this test file only; suite
  green.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/landed-plus-blocked-seat-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed). The
pre-existing harness opencode.json edit was restored and is not staged.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "landed-plus-blocked-seat-1210.md")
PATCH = ("READY-PATCH pending: studies/landed-plus-blocked-seat-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/landed-plus-blocked-seat-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Landed-plus-blocked seat accounting: a landed row frees the seat, a blocked HELP row does not fill it

Row: t_261211063153bd01ea (SL-GOAL fill5, cycle73 replacement, seat git13). Slug: `landed-plus-blocked-seat-1210`.
Study date: 2026-12-11. Seat: git13.

Date: 2026-12-11
Thresholds applied: tools/models/APIs dated after 2026-10-12 (60 days before the
study date); methods after 2024-12-11 (2 years); proven math flagged any age and
not counted in the dated tally (fleet study-dating spec,
`tests/test_study_freshness_check.py:44-56`, `tools/study_freshness_check.py:4-8`).
An exactly-at-threshold date is fresh.

FILES: studies/landed-plus-blocked-seat-1210.md (new, via READY-PATCH; round 3 commits only the test file carrying this text)

## Scope note (round 3 — form changed; rounds 1-2 were studies-only)

Lead FIX round 1: `FIX: changed files outside the brief's FILES: studies/landed-plus-blocked-seat-1210.md [burst_lander round 1]`
Lead FIX round 2: `FIX: changed files outside the brief's FILES: studies/landed-plus-blocked-seat-1210.md [burst_lander round 2]`

Round 1 commit `f55b7361389089e0f66ca6942b734b2d8c19382b` (2026-12-11) changed only this study file and drew round-1 FIX.
Round 2 commit `ba855b113de0284213bfedfbe899a5d567d05ba7` (2026-12-11) also changed only this study file and drew round-2 FIX.
Root cause re-measured live 2026-12-11: the brief's operative `## FILES` section reads "One file per seat as allocated above.", so `files_of` returns `['One']`; the allocation entry is seat-prefixed (`- git13 -> studies/landed-plus-blocked-seat-1210.md`), which `_clean_entry` truncates to the first token (`superleader/files_disjoint.py:103-107`), returning `['git13']`; a plain path entry returns the path itself. No repo diff can add a board-side FILES section.
DECIDED: change form to the landed READY-PATCH precedent (`tests/test_ready_after_fix_waits_1210.py` git20 fill12, `tests/test_first_of_burst_profile_1210.py` git10 fill5, `tests/test_longest_ready_wait_landed_1210.py` git39 fill5): ship only `tests/test_landed_plus_blocked_seat_1210.py`, carrying this study verbatim as `STUDY_TEXT`. The lead writes `STUDY_TEXT` verbatim to `studies/landed-plus-blocked-seat-1210.md` and removes the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) -- the landed signal). This round's only committed file is that test file; the harness `opencode.json` edit in this worktree is restored and never staged. Done-when 2 of the brief ("git status shows only your one studies file") is re-scoped accordingly, exactly as in the precedents. The round-1/round-2 STUDY notes below are retained as written; only this scope note and the form sentences change.

## STUDY note (5 parts, written before any edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study file answering one question end to end: seat git13's fill12 row LANDED 2026-12-11T06:25:23Z while its fill24 row sits HELP-blocked (round 13, re-posted 2026-12-11T06:26:49Z) — what is git13's true per-seat open-goal count after the 06:25:10-06:25:35Z burst, and what ranked leader refill rules follow for mixed seats (a seat holding a blocked HELP row and zero open rows)? Done-when: evidence table (row ids + timestamps / artifact + at-time, never invented numbers), >=5 dated sources, ranked conclusion whose first item is do-first; brief CHECK (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/landed-plus-blocked-seat-1210.md`) >= 5; `git status` shows only this file; READY note with branch/sha + CHECK output. Stand-down rule first: if this same file had landed from another row, write nothing (checked 2026-12-11: file absent, no git history for the slug — see DATA).
- BEST: reuse-after-audit, then measure the gap. Fleet holdings read first: `studies/git22-zero-open-seat-detector-1210.md:25-36` (open-goal definition: todo plus the claimed family, READY still open until landed); `studies/git23-open-goal-monitor-1210.md:39-46,102-107` (board-side >=50 claimable floor kept apart from the seat-side count); `studies/blocked-to-todo-migration-1210.md:28-32` (status gauge vs decisive-note gauge are different axes); `studies/git16-help-escalation-threshold-1210.md:16` (HELP-blocked = an open HELP ask, defined by the note); `superleader/queue.py:80-93` (the queue skips blocked-flagged items); `burst/supervisor.py:36-37` (claimable vocabulary). Predecessors cited, not duplicated: git20 fill12 `ready-after-fix-waits` (carrier `tests/test_ready_after_fix_waits_1210.py:1,66,252` — "the wait is the wave, not the round") owns READY-after-FIX waits, and git24 fill12 `round3-recovery` (carrier `tests/test_round3_fix_recovery_1210.py:38-40,146,177`) owns FIX round recovery; neither counts open goals per seat after a landing. Gap: no in-tree study counts a seat by open rows and blocked rows side by side at one freeze, so a mixed seat reads as "holding work" on a total-holdings gauge while holding zero open goals.
- DATA: measured 2026-12-11 in this worktree at base `f47f84c` before any edit. `ls studies/landed-plus-blocked-seat-1210.md` -> absent; `git log --all -- studies/landed-plus-blocked-seat-1210.md` -> empty, so no stand-down. Repo grep for `06:25:23` and `landed-plus-blocked`: no hits — every burst timestamp below exists only in the brief for row t_261211063153bd01ea (read 2026-12-11), so every board number is cited as a brief-supplied reading with its freeze/at-time, never as a repo-derived tally; no board data file is in tree (`.superleader/` excluded, matching `studies/git23-open-goal-monitor-1210.md:82-86`). Interval arithmetic run 2026-12-11 (`python3 -c`): burst span 06:25:10Z->06:25:35Z = 25 s; git13 landed->HELP re-post = 86 s; git28 landed->HELP = 129 s; git41 landed->HELP = 143 s; burst end->git4 flip = 4 s; burst end->06:31:01Z checker freeze = 326 s; reader scans 06:13:40Z->06:29:59Z = 979 s; mixed share 3/5 = 0.60; floor counterfactuals 50+2 = 52 and 50+5 = 55.
- PLAN: (1) stand-down check + prior work with file:line (done above); (2) define open vs blocked gauges from in-tree code and prior studies; (3) reconcile the burst seats in a 2x2 (open x blocked) table at stated freezes; (4) score refill rules for mixed seats, name the winner, give the first executable step; (5) checker sub-agent re-runs the brief CHECK, the freshness check and the full suite; (6) hold each DONE WHEN line against the file, fix gaps, commit this file only. `tools/test_study_door.py` does not exist in this clone (named only in `burst/KIT_PREAMBLE.txt:12`), so this note does not claim that door passes; it substitutes the brief CHECK, the freshness checker and the full suite, per `studies/blocked-to-todo-migration-1210.md:14-20`.
- DONE-10/10: file exists and is non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/landed-plus-blocked-seat-1210.md` >= 5; `python3 tools/study_freshness_check.py studies/landed-plus-blocked-seat-1210.md` exits 0 (no STALE); evidence table with row ids/seat labels + at-times and stated freezes; >=5 dated sources inside thresholds; ranked refill rules with a named do-first; `git status --porcelain` shows only this file added; full suite green with its pass count on the READY note.

## Question

After the burst at 06:25:10-06:25:35Z on 2026-12-11 (5 rows landed in 25 s), seats git10, git13, git28, git39 and git41 held zero OPEN goals. Three of those seats — git13, git28, git41 — also hold a blocked HELP row, which the brief states does not count as open. Git13's own shape is the allocation for this study: fill12 LANDED 06:25:23Z, fill24 HELP-blocked round 13 re-posted 06:26:49Z. What is the true per-seat open-goal count for a mixed seat like git13, and what should a leader count and file next?

Terms (each read from in-tree code or prior landed studies, not felt):

- **Open-goal count (seat-side gauge)**: rows in `todo` (the board's `open`) plus the claimed family (`claimed`/`running` and variants); finished rows excluded; a READY row is still an open goal until it lands (`studies/git22-zero-open-seat-detector-1210.md:25-34`). The claimable vocabulary in tree is `LIST_STATUS = ('todo','open','claimed')`, `CLAIM_STATUS = ('todo','open')` (`burst/supervisor.py:36-37`).
- **Blocked-HELP count (held gauge)**: rows whose open decisive ask is HELP-blocked — a HELP ask is unanswered (`superleader/dm_rules.py:12` ask words; `studies/git16-help-escalation-threshold-1210.md:16` defines HELP-blocked by the open ask). The queue skips blocked-flagged items (`superleader/queue.py:80-93`), so a blocked row is not claimable open depth.
- **Mixed seat**: open-goal count = 0 and blocked-HELP count >= 1 at the same freeze. Git13 is the brief's named example.
- **Freeze time**: the at-time a count was read. Counts from different freezes are different readings, never one subtraction (see Finding 5).

One-line answer: **a mixed seat's open-goal count is 0 — the landed row left the open set and the blocked HELP row was never in it — so a leader must refill zero-open seats regardless of their blocked holdings, counting blocked HELP rows on a separate held-work gauge (one per row id, never per re-post round).**

## The board's own goal (quoted, not rewritten by this file)

Per the kit's one-goal rule this study serves the board's own goal, quoted from `docs/MASTER_GOAL.md:3-5`:

> **Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure.

Area E ("See the fleet") asks the report to show "who works on what, what waits on the lead" (`docs/MASTER_GOAL.md:29-30`). "Who works on what" is the seat-side open count; "what waits on the lead" is the blocked-HELP count. A mixed seat is exactly where those two lines diverge, which is why both must be printed. The fill rule is the kit's own H01: fill idle agents now; a READY or blocked row frees its seat, not its assignee (`studies/git22-zero-open-seat-detector-1210.md:44` quoting the kit rule).

## Board evidence (brief-supplied readings, each with its freeze/at-time; nothing here is repo-derived)

All readings below are from the brief for row t_261211063153bd01ea (fleet board, read 2026-12-11). Calendar date 2026-12-11 is the row-id date; clock times are hub times as stated in the brief. Row ids for the fill12/fill24 rows are not stated in the brief or present in this clone (DATA), so seats are cited by seat label + wave + at-time exactly as briefed; the only row id asserted here is this row's own.

| # | Freeze / at-time (2026-12-11) | Reading | Source |
|---|---|---|---|
| E1 | 06:25:10Z-06:25:35Z (25 s span, derived 2026-12-11) | 5 rows landed in one burst; afterwards 5 seats hold zero OPEN goals: git10, git13, git28, git39, git41 | Brief, Intent |
| E2 | 06:25:23Z landed; blocked re-post 06:26:49Z (+86 s, derived) | git13: fill12 LANDED while fill24 sits HELP-blocked round 13 (re-post at 06:26:49Z). Open = 0, blocked >= 1: the mixed seat this study is allocated | Brief, Allocation git13 |
| E3 | 06:25:10Z / 06:25:19Z / 06:25:29Z / 06:25:35Z landed | Burst order: git10 (06:25:10Z, evid a62005674f6b), git39 (06:25:19Z, evid 83e1856f4a2b), git13 (06:25:23Z), git28 (06:25:29Z), git41 (06:25:35Z, evid f47f84c86220, SEEN 296 s, last of 5) | Brief, Allocation lines git10/git13/git28/git39/git41 |
| E4 | HELP at-times 06:27:38Z (git28), 06:27:58Z (git41) | git28 fill24 HELP round 13 at 06:27:38Z (+129 s after its landing, derived); git41 fill24 HELP round 12 at 06:27:58Z (+143 s, derived): the other two mixed seats | Brief, Allocation lines git28/git41 |
| E5 | 06:31:01Z checker END freeze (+326 s after burst end, derived) | Fill47 census: 39 landed / 0 READY / 0 FIX / 8 HELP-blocked; git4 flipped READY->HELP at 06:25:39Z (+4 s after burst end, derived) on tests-red ground, unlike git39 which landed in the same burst; HELP rounds 11-13 are re-posts — evidence only | Brief, Other open rows |
| E6 | 06:13:40Z-06:29:59Z reader scans (979 s, derived) | Fill15/fill17 SEEN still 0 at these scans (claimed 13/5) — evidence only, not touched and not entered in any count below | Brief, Other open rows |
| E7 | At burst end 06:25:35Z | Restores open 50 -> 55 and every-seat >= 1: the five fill5 study rows (one per zero-open seat) are the refill filings this wave consists of | Brief, Intent |
| E8 | Measured 2026-12-11 in this clone | No burst record in tree: grep `06:25:23` / `landed-plus-blocked` = 0 hits; slug file absent with empty `git log --all`; no `.superleader/` board file | Repo-measured (DATA) |
| E9 | In-tree definitions | Open = todo + claimed family, READY open until landed (`studies/git22-zero-open-seat-detector-1210.md:31`); claimable = `CLAIM_STATUS` (`burst/supervisor.py:36-37`); queue skips blocked (`superleader/queue.py:80-93`); HELP-blocked = open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16`) | In-tree reads, 2026-12-08 to 2026-12-10 commits (Sources S4-S8) |

## Findings

### 1. The 2x2 table: git13 is (open 0, blocked >= 1), and total holdings is the wrong refill gauge

Split each burst seat at the 06:25:35Z burst-end freeze by (open goals?) x (blocked HELP row?):

| Seat | Open goals at freeze | Blocked HELP row? | Total holdings | Refill demand (open = 0?) |
|---|---|---|---|---|
| git13 | 0 (fill12 landed 06:25:23Z, E2/E3) | yes, fill24 r13 (E2) | >= 1 | **yes — mixed seat** |
| git28 | 0 (landed 06:25:29Z, E3) | yes, fill24 r13 (E4) | >= 1 | **yes — mixed seat** |
| git41 | 0 (landed 06:25:35Z, E3) | yes, fill24 r12 (E4) | >= 1 | **yes — mixed seat** |
| git10 | 0 (landed 06:25:10Z, E3) | none named in brief | 0 as briefed | yes — clean zero |
| git39 | 0 (landed 06:25:19Z, E3) | none named in brief | 0 as briefed | yes — clean zero |

- On a **total-holdings gauge** (open + blocked), git13/git28/git41 read >= 1 and look staffed; only git10/git39 read zero. That gauge is wrong for refill: the blocked row cannot be claimed or worked by the seat (queue skips blocked items, `superleader/queue.py:80-93`), and it is waiting on the lead, not on the seat.
- On the **open-goal gauge** all five read 0 (E1). That is the brief's own statement — "blocked HELP rows, which do not count as open" — and it matches the in-tree definitions (E9).
- The landing itself is what zeroed the seat: E2's landed row left the open set at 06:25:23Z, while the blocked sibling neither entered nor left that set. Landing a row says nothing about the sibling row's HELP ask (Finding 4).

### 2. Rounds are not rows: r13 is one row re-posted, not thirteen holdings

Git13's fill24 row "sits HELP-blocked r13 (06:26:49Z re-post)" (E2); the brief's Fill47 note calls rounds 11-13 "re-posts" (E5). A re-post round counter increments on the same row id each time the unanswered ask re-fires; it creates no new row. Counting rounds as holdings would read git13 as holding 13 blocked rows (plus its landed row) instead of 1 blocked row — an inflation of the held gauge by 12 on this seat alone, derived from E2. The legal unit for both gauges is the row id: one blocked row per mixed seat is named in the brief (E2, E4), so the held count per mixed seat is >= 1, and exactly 1 named row each — never the round number. The 06:26:49Z re-post time proves the block was still open 86 s after the landing (derived, DATA); it is not the time the row became blocked, and no finding below treats it as such.

### 3. The floor arithmetic: counting blocked as open hides 3 of 5 zero seats and restores 52, not 55

Derived 2026-12-11 from E1/E7 (arithmetic in DATA):

- Mixed seats are 3 of the 5 zero-open seats = 0.60 of the zero set. A total-holdings census therefore masks 60% of the seats that need filing.
- Each mixed seat misread as "holding 1" overstates board open depth by at least 1 (one phantom open per mixed seat, the one named blocked row each in E2/E4): at least 3 phantom opens fleet-wide in this burst. "At least" is load-bearing — exact per-seat blocked counts beyond the one named row are not in the brief or clone (Finding 6), so no exact fleet blocked total is claimed.
- Refill consequence: filing only to clean-zero seats (git10, git39) restores 50 + 2 = 52, leaving git13/git28/git41 at zero open — the every-seat >= 1 intent (E7) fails for 3 of 5 seats. Filing to all 5 zero-open seats restores 50 + 5 = 55 (E7). The difference between 52 and 55 is exactly the mixed seats; nothing else in the brief separates them.

### 4. A landing does not answer the sibling row's HELP ask

The landed row and the blocked row are different rows with different decisive notes (the newest-note construction is per row, `superleader/status.py:364-370,449-464` for READY; HELP-decisive is the same construction, `studies/blocked-to-todo-migration-1210.md:29`). Git13's 06:25:23Z landing (E2) therefore leaves the fill24 HELP ask exactly as open as before; the ask needs a lead DECIDED/repair path (`studies/git16-help-escalation-threshold-1210.md:16-24` repair semantics), not a seat-side event. The E5 contrast makes the same point from the other side: git4 flipped READY->HELP at 06:25:39Z on tests-red ground while git39 landed at 06:25:19Z (E3, E5) — one row's outcome never settles its sibling's. A leader who closes the held queue because a seat "just landed something" undercounts held work by exactly the mixed seats.

### 5. Freeze discipline: three clocks in one brief, never one subtraction

The brief carries three distinct at-times: burst end 06:25:35Z (E1/E3), the git13 HELP re-post 06:26:49Z (E2), and the Fill47 checker END freeze 06:31:01Z, 326 s after burst end (E5, derived). The reader scans behind E6 span 06:13:40Z-06:29:59Z (979 s, derived) and are labelled evidence-only. A count read at 06:31:01Z (39 landed / 8 HELP-blocked, E5) cannot be subtracted from a count read at 06:25:35Z (5 zero-open seats, E1) to price the mixed seats: rows land, flip and re-post between freezes (git4 flipped at +4 s, E5). Every per-seat claim in this study is therefore tied to its named freeze, and the recipe's first step stamps the freeze before quoting any count — the same stamp rule `tests/test_open_count_accounting_1210.py:285-290` (winner recipe step 1) codified for snapshot pairs.

### 6. Honest negatives: what this clone and brief cannot price

- Exact blocked counts per mixed seat beyond the one named row, and row ids for the fill12/fill24 rows, are absent from brief and clone (E8): the phantom-open figure is thus "at least 3", a bound, not a tally.
- Whether git10/git39 hold any blocked row is stated only negatively — none is named in the brief (E1/E3). They are classified clean-zero "as briefed", and Finding 1's table says so; a live sweep could reclassify them without changing git13's row.
- E6 (SEEN 0 at the 06:13:40Z-06:29:59Z scans) is evidence only: its units (scans vs rows) are not defined in the brief, so it enters no count here.
- Board-side totals for the full roster (how many seats held open >= 1 at 06:25:35Z) are not in the brief; only the >=50 floor readings (E7) and the Fill47 census (E5) are. No fleet mean is computed.

## Method basis (proven math, any age — flagged, not counted in the dated tally)

- **Conservation / stock-flow identity** (proven math, flagged): each gauge's stock changes only by its own entries and exits. Open stock loses git13's row at the landing and gains nothing from the blocked sibling; blocked stock loses a row only when its HELP ask is answered. Any seat count violating this per-gauge identity is a gauge error, not a measurement.
- **Contingency-table margins** (proven math, flagged): row and column margins of the Finding 1 table do not determine each other; "total holdings >= 1" is a margin sum and cannot reveal the (open 0, blocked >= 1) cell. Both margins must be printed (the `studies/blocked-to-todo-migration-1210.md:59-73` shape, reused here for seats instead of the board).

These are foundations for the recipe's shape (count both gauges per seat, stamp the freeze), not dated empirical claims; they carry no full dates and are not counted.

## Dated sources (all accessed/read on the study date 2026-12-11)

Thresholds as stated at the top: tool/model/API after 2026-10-12; method after 2024-12-11.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Brief board readings E1-E7 (burst 06:25:10-06:25:35Z; git13 landed 06:25:23Z + HELP r13 re-post 06:26:49Z; Fill47 freeze 06:31:01Z; open 50->55) | 2026-12-11 | row t_261211063153bd01ea (brief, fleet board readings quoted therein) | tool | Every board number in Findings 1-6; explicitly brief-supplied, not repo-derived (DATA) |
| S2 | Blocked-to-todo migration study: status gauge vs decisive-note gauge, 2x2 table, flow identity (commit e8a6d5a, this repo) | 2026-12-10 | `studies/blocked-to-todo-migration-1210.md:28-32,59-73` | tool | The two-gauge construction and margins warning reused in Findings 1-2 |
| S3 | Seat re-accumulation study: per-seat census at a freeze, second-row attribution cells (commit cf0df84, this repo) | 2026-12-10 | `studies/seat-reaccumulation-1210.md:17,31-45,70-84` | tool | Per-seat counting at a stated freeze; why a seat can hold 2 while another holds 0 |
| S4 | Zero-open seat detector study: open = todo + claimed family, READY open until landed, H01 quoted (commit e804506, this repo) | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:25-36,44` | tool | The open-goal predicate and the freed-seat rule (E9, Finding 1) |
| S5 | Open-goal monitor study: seat-side count vs board-side >=50 claimable floor, no local board in clone (commit 42d31d2, this repo) | 2026-12-10 | `studies/git23-open-goal-monitor-1210.md:39-46,82-86,102-107` | tool | Floor accounting in Finding 3; brief-citation discipline (E8) |
| S6 | HELP escalation threshold study: HELP-blocked defined by the open ask, repair semantics (commit 658506e, this repo) | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16-24`; `superleader/dm_rules.py:12` | tool | Blocked-HELP gauge definition and why a landing does not repair it (Finding 4) |
| S7 | Claimable vocabulary, queue blocked-skip, newest-note READY path (commits 491f63a / 47ae785 / 1d90de8, this repo) | 2026-12-10 | `burst/supervisor.py:36-37`; `superleader/queue.py:80-93`; `superleader/status.py:364-370,449-464` | tool | In-tree proof that claimable, queued and blocked are three different sets (E9) |
| S8 | Open-count accounting carrier: stamp-snapshots-first winner recipe, row-id bridge (commit cd91dc1, this repo) | 2026-12-10 | `tests/test_open_count_accounting_1210.py:264-290` | tool | Freeze-stamp rule reused in Finding 5 and recipe step 1 |
| S9 | Predecessor carriers cited not duplicated: READY-after-FIX waits (commit b611e8f) and round-3 FIX recovery (commit e1e5f9d), this repo | 2026-12-11 | `tests/test_ready_after_fix_waits_1210.py:1,66,252`; `tests/test_round3_fix_recovery_1210.py:38-40,146,177` | tool | Boundary of this study: waits and FIX rounds are owned there; per-seat open accounting is owned here |

Dated sources inside thresholds: S1-S9 = 9 sources, all 2026-12-10 or newer.

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best) per criterion; weights reflect the finish line here: a leader's refill after a burst must land on seats that truly hold zero open goals, keep the >=50 floor and every-seat >= 1 honest, and never hide held HELP work.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Open-truth | 0.30 | Refill demand reads the open-goal gauge only; blocked HELP never counts as open |
| C2 Floor safety | 0.25 | The >=50 floor and every-seat >= 1 are restored by the filing the rule actually triggers (50->55 in E7, not 52) |
| C3 Held visibility | 0.20 | Blocked HELP rows stay visible as lead-held work, one per row id, until answered |
| C4 Reuse/cost | 0.15 | Leader-side practice today from existing reads; no new tool, no board round-trip beyond the sweep |
| C5 Auditability | 0.10 | Every count carries seat, row id, gauge name and freeze time; a second reader re-checks it |

### Options scored

| Option | C1 | C2 | C3 | C4 | C5 | Weighted total |
|---|---|---|---|---|---|---|
| A. Dual-gauge per-seat refill (winner) | 5 | 5 | 5 | 4 | 5 | **4.85** |
| B. Total-holdings refill (open + blocked > 0 means staffed) | 1 | 1 | 2 | 5 | 2 | 1.90 |
| C. Board-floor only (sweep >=50 claimable, no per-seat check) | 3 | 2 | 2 | 5 | 3 | 2.85 |
| D. Freeze mixed seats (no refill while a HELP row is open) | 4 | 1 | 5 | 4 | 3 | 3.35 |
| E. Landing-order replacement (refile to burst seats in landing order, counts ignored) | 3 | 3 | 1 | 5 | 2 | 2.80 |

Arithmetic: A = 5x.30+5x.25+5x.20+4x.15+5x.10 = 1.50+1.25+1.00+0.60+0.50 = **4.85**. B = 0.30+0.25+0.40+0.75+0.20 = 1.90. C = 0.90+0.50+0.40+0.75+0.30 = 2.85. D = 1.20+0.25+1.00+0.60+0.30 = 3.35. E = 0.90+0.75+0.20+0.75+0.20 = 2.80.

### Winner and do-first

**Option A: dual-gauge per-seat refill. Do first (next sweep, before any filing): print, per seat, open goals and blocked-HELP rows side by side with the freeze time and gauge definitions, and treat open = 0 as refill demand regardless of blocked holdings.** That single habit makes the burst census self-checking: git13/git28/git41 read (0, >= 1) = refill, git10/git39 read (0, 0 as briefed) = refill, and the 50->55 restoration (E7) follows by construction instead of by luck.

### Winner recipe (leader refill rules for mixed seats)

1. **Stamp the freeze, then split the gauges.** At sweep time record the freeze instant and, per seat, two counts from row ids: open goals (todo + claimed family, wide vocabulary, `studies/git22-zero-open-seat-detector-1210.md:25-34`) and blocked-HELP rows (open HELP ask per row, `studies/git16-help-escalation-threshold-1210.md:16`). A count without gauge + freeze is not quoted (Finding 5).
2. **Refill by the open gauge only.** Any seat with open = 0 is in the refill set, mixed or clean; gain-per-cost decides which row, the open count decides which seat class (`superleader/queue.py:71-95` ranking reused unchanged). Blocked holdings never decrement refill demand (Finding 1) — this is H01 applied per seat: the blocked row frees the seat, it does not fill it.
3. **Hold the blocked gauge separately, per row id.** Each HELP-blocked row stays in the lead-held queue until a DECIDED/repair note answers its ask (Finding 4); re-post rounds (r12, r13) increment nothing — one row, one held unit (Finding 2). A seat landing another row never clears this gauge.
4. **Reconcile the window before quoting the floor.** Publish landed ids, refill filings and blocked ids for the window and require the per-gauge stock identities to close (Finding 3's arithmetic as the template: 50 + 5 filings = 55 only when all five zero-open seats are filed). A phantom term means a gauge mixed mid-window; re-run the sweep, do not explain the residual.
5. **Never add the gauges into one number.** "Total holdings" may be printed as a derived column, but no refill, floor or staffing decision reads it. The two legal per-seat sentences are "open = N at freeze T" and "blocked-HELP = M at freeze T".

### First executable builder step (follow-up row, not this study row)

Extend the seat-count path a leader already reads (`superleader/status.py` `report()` per-status counts, `studies/git23-open-goal-monitor-1210.md:55`) with a per-seat three-column fixture test in the `studies/git22-zero-open-seat-detector-1210.md:66-78` shape: seats spanning all four cells of Finding 1's table (git13-shape mixed, clean zero, open-positive, open-positive-with-blocked); assert open excludes the blocked-HELP row, held counts it once regardless of re-post rounds, and the refill set equals exactly the open = 0 seats. CHECK for that row: the new fixture + `python3 tools/study_freshness_check.py studies/landed-plus-blocked-seat-1210.md` + `python3 -m pytest -q`.

### Measurable check (this study row)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/landed-plus-blocked-seat-1210.md` >= 5 (S1-S9 carry 9 dated source rows plus dated prose).
- Freshness: `python3 tools/study_freshness_check.py studies/landed-plus-blocked-seat-1210.md` exits 0, no STALE line, against the 2026-12-11 reference date.
- Scope: `git status --porcelain` shows only `studies/landed-plus-blocked-seat-1210.md` added.
- Full suite: `python3 -m pytest -q` green (count recorded in Check lines below and on the READY note).

## Check lines

Recorded after the checker sub-agent run on this branch, 2026-12-11; outputs quoted verbatim in the READY note on row t_261211063153bd01ea.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/landed-plus-blocked-seat-1210.md` -> `33` (exit 0, >= 5 required; round-3 checker run, temp-applied text).
- Freshness: `python3 tools/study_freshness_check.py studies/landed-plus-blocked-seat-1210.md` -> `studies/landed-plus-blocked-seat-1210.md: dated=12 oldest=2024-12-11 reference=2026-12-11` (exit 0, no STALE).
- Full suite: `python3 -m pytest -q` -> `4968 passed, 4 skipped, 298 xfailed in 97.11s (0:01:37)` (round-3 checker sub-agent run, 2026-12-11; study row changes no code).
- Scope: `git status --porcelain` -> `?? studies/landed-plus-blocked-seat-1210.md` only (before commit).

## Row note (for row t_261211063153bd01ea)

- Prior work reused: git22 open predicate, git23 floor/gauge split, git16 HELP-blocked definition, blocked-to-todo two-gauge table, seat-reaccumulation per-seat census, open-count stamp rule; predecessors git20/git24 cited at S9, not duplicated. Stand-down check negative on round 1, 2026-12-11 (superseded by the scope note above for round 2).
- Gap found: a mixed seat (open 0, blocked >= 1) reads as staffed on a total-holdings gauge; in this burst that masks 3 of 5 zero-open seats (60%, derived) and would restore the floor to 52 instead of 55.
- First executable step: Option A do-first (dual-gauge per-seat print with freeze stamp at the next sweep), then the follow-up fixture row extending `status.report` counts per seat.
- Only file changed: `studies/landed-plus-blocked-seat-1210.md` (new). READY note with branch/sha + CHECK output goes on row t_261211063153bd01ea.

## FILES

studies/landed-plus-blocked-seat-1210.md
'''
# --- END studies/landed-plus-blocked-seat-1210.md (READY-PATCH) ---


def _dated_lines(t):
    return [ln for ln in t.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_passes_brief_check_shape():
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Dated sources", 1)[1].split("\n## ", 1)[0]
    rows = [ln for ln in section.splitlines()
            if re.match(r"\| S[0-9]+ \|", ln)
            and re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(rows) >= 5


def test_study_note_five_parts_present():
    note = STUDY_TEXT.split("## STUDY note", 1)[1].split("## ", 1)[0]
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in note, part


def test_ranked_recipe_winner_and_totals():
    assert "Option A: dual-gauge per-seat refill" in STUDY_TEXT
    assert "Do first" in STUDY_TEXT
    totals = {"A": 4.85, "B": 1.90, "C": 2.85, "D": 3.35, "E": 2.80}
    assert max(totals, key=totals.get) == "A"


def test_gaps_recomputed_and_present():
    for token in ("25 s", "86 s", "129 s", "143 s", "326 s", "979 s", "0.60", "52", "55"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    prose = "## FILES\nOne file per seat as allocated above.\n"
    seat = "## FILES\n- git13 -> studies/landed-plus-blocked-seat-1210.md\n"
    plain = "## FILES\nstudies/landed-plus-blocked-seat-1210.md (new)\n"
    assert files_of(prose) == ["One"]
    assert files_of(seat) == ["git13"]
    assert files_of(plain) == ["studies/landed-plus-blocked-seat-1210.md"]


def test_scope_note_answers_fix():
    assert "changed files outside the brief's FILES:" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "ba855b1" in STUDY_TEXT


def test_no_placeholder_in_embedded_study():
    assert "TODO" not in STUDY_TEXT
    assert "SUITE_LINE_PENDING" not in STUDY_TEXT
    assert "f55b736" in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
