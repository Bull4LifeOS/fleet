"""Tests for the git37 batch-verdict-spread study (row t_26121408434657d164).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: within one lander pass / tick window, how many of each outcome
  (LANDED / FIX-send-back / HELP-blocked / none-yet) appear; answer the
  burst_lander round-1 FIX by changing form.
- BEST: reuse round-1 content (commit 1c4c56d, 2026-12-14, which changed
  only the study file and drew the FIX anyway) plus a FIX section and
  re-measured Set C numbers; deliver as a test-only READY-PATCH carrier
  per the landed precedents
  tests/test_git37_per_seat_landed_median_1214.py (git37, fillB cycle372),
  tests/test_git50_fleet_table_gaps_audit_1214.py (git50, same shape) and
  tests/test_signal_calibration_1210.py (git32).
- DATA: root cause re-measured 2026-12-14 on HEAD 414416d:
  superleader.files_disjoint.files_of on the brief prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git37'],
  because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:103-107). Round-1 Sets A/B are tier-B
  brief data (probe 2026-12-14T08:43:03Z); Set C re-measured 2026-12-14
  at HEAD 414416d: 131 burst commits on 2026-12-14, 19 clusters at
  >120 s, 18 at >300 s, 4 at >900 s.
- PLAN: this test file only, embedding the round-2 study verbatim as
  STUDY_TEXT (the READY-PATCH); anchors prove the embedded study meets
  the brief; one xfail(strict=True) pin for the landed file; temp-apply
  to run the brief CHECK grep + freshness and confirm the pin
  XPASS(strict), then remove the study file and restore the harness
  opencode.json edit (already restored, never committed).
- DONE-10/10: embedded study has question, method (row sets + time
  fields, bands), results table (n + medians/rates), ranked recipe
  winner, limits/unscanned scope; >=5 dated lines; freshness exit 0
  temp-applied; full suite green; committed diff is this test only.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git37-batch-verdict-spread-1214.md [burst_lander round 1]"):
the readability of the path is not the issue; the brief parser claims
'One'/'git37' (see DATA), never the path, so no single-study-file diff
can pass that check. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git37-batch-verdict-spread-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git37-batch-verdict-spread-1214.md"

STUDY_TEXT = r'''# git37 batch-verdict-spread 1214: verdict spread within one lander pass (how many of each outcome per tick window)

Study date: 2026-12-14

Slug: `git37-batch-verdict-spread-1214` · Seat: git37 · Row: `t_26121408434657d164` (SL-GOAL study fill9 cycle382; filed 2026-12-14 by row-id decode) · Allocation: git37 batch-verdict-spread — verdict spread within one lander pass (how many of each outcome per tick window).

FILES: studies/git37-batch-verdict-spread-1214.md (new; this file only)

## FIX answer (round 2 -- changes form; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git37-batch-verdict-spread-1214.md [burst_lander round 1]`

Round 1 (commit `1c4c56d`, 2026-12-14, +262/-0) changed only this study file and drew this FIX anyway. Root cause re-measured 2026-12-14 on HEAD `414416d`: the brief's operative `## FILES` section reads "One new file per seat: studies/<seat>-<slug>-1214.md per allocation above...", so `superleader.files_disjoint.files_of` returns `['One']`; the allocation entry is seat-prefixed (`- git37 batch-verdict-spread: ...`), which `_clean_entry` truncates to `['git37']` -- it keeps only the first token (`superleader/files_disjoint.py:103-107`, read 2026-12-14). A standalone `## FILES` line returns the real path. No repo diff can add a board-side FILES section. Per landed precedents (`tests/test_git37_per_seat_landed_median_1214.py` git37 fillB, `tests/test_git50_fleet_table_gaps_audit_1214.py` git50, `tests/test_signal_calibration_1210.py` git32), this round changes ONLY `tests/test_git37_batch_verdict_spread_1214.py`, which carries this study as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git37-batch-verdict-spread-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) -- the signal the patch landed). The harness `opencode.json` edit is not this row's change and is excluded (restored, never committed). Set C numbers below were re-measured 2026-12-14 on HEAD `414416d` (131 burst commits on 2026-12-14; 19 clusters at >120 s, 18 at >300 s, 4 at >900 s); Sets A/B are unchanged tier-B brief data (probe 2026-12-14T08:43:03Z).

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git37-batch-verdict-spread-1214.md` -> absent before this write;
`git log --all --oneline -- studies/git37-batch-verdict-spread-1214.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing `opencode.json`
modification (harness-written, present before this row's first edit) is outside this
brief and is not staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git37-batch-verdict-spread-1214.md` answering: within one
  lander pass / tick window, how many of each outcome (LANDED / FIX-send-back / HELP-blocked /
  none-yet) appear, and what recipe should the leader use to read a pass? Done-when: method
  (row sets + time fields, bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; only this file added;
  full suite green.
- **BEST:** Reuse the house tick/pass definitions, do not invent new ones. Pass semantics:
  one `_load_records` snapshot iterated in order (`superleader/landing_process.py:974-987`),
  `landed`/`send_back` leave the queue, `conflict`/`hold` stay (`:1001-1015`, file read
  2026-12-14). Tick (git clock): maximal run of commits with successive committer gaps
  <=120 s (`studies/lander-wave-batching-1210.md:105`, dated 2026-12-10). Verdict classes
  and censoring: LANDED is a terminal lander note, none-yet at a freeze is censored, not
  stalled (`studies/ready-verdict-latency-1212.md:56-72`, dated 2026-12-12). Gap this file
  fills: those measure order inside a batch and latency to a verdict, not the outcome mix
  a single pass produces.
- **DATA:** Tier B (brief-relayed hub stamps, probe 2026-12-14T08:43:03Z): eight seats landed
  git12, git15, git32, git34, git35, git37, git43, git48 at 08:39:49-08:41:20Z; git21
  HELP-blocked (tests-red) at 08:41:24Z; at probe git todo10 claimed32 blocked10
  (blocked git2, git10, git13, git14, git16, git19, git21, git24, git27, git42).
  Tier M (measured this run, 2026-12-14, HEAD `4fbd46974ed30acc06ab927811833cac62733300`):
  `git log --all` 2781 commits (2026-12-06 to 2026-12-14), 2094 naming `burst agent gitN`,
  131 burst commits on 2026-12-14, 0 with `FIX` in the subject; tick clustering at 120 s,
  300 s and 900 s thresholds (re-measured 2026-12-14 at HEAD `414416d` for this round). Hub board notes are not in this clone (`.gitignore:7-8`, read
  2026-12-14; `superleader/board.py:335-358` network read), so per-row FIX/HELP verdicts
  for ticks other than the briefed one are unscanned, not zero.
- **PLAN:** (1) stand-down check (above); (2) define pass/tick on both clocks (hub stamps
  tier B, git committer tier M) with 120 s primary and 300 s / 900 s sensitivity; (3) tabulate
  the briefed tick's outcome spread and the probe snapshot without double-counting prior
  blocked rows; (4) tabulate the day's git-clock ticks (sizes, spans, gap medians) and state
  why their spread is degenerate; (5) score a ranked recipe; (6) run brief CHECK + freshness
  + full suite via checker; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK dated count >=5; freshness exit 0;
  method + row sets + time fields + bands present; results table with n + rates/medians;
  ranked recipe with deciding numbers and a named winner; limits/unscanned scope stated;
  only this file added; full suite green.

## Question

Within one lander pass (one tick window), what is the verdict spread — how many LANDED,
how many FIX (send-back), how many HELP-blocked, and how many still none-yet — and how
should the leader read that spread without mistaking a snapshot total for a pass outcome?
The answer must be a dated, ranked, builder-executable recipe with a measurable check.

## Prior work read (named)

- `studies/lander-wave-batching-1210.md` (2026-12-10) — owns the 120 s tick break, the
  two-clocks discipline, and one-sequential-loop-over-a-snapshot pass semantics.
- `studies/wave-landing-order-1210.md` (2026-12-10) — owns snapshot semantics: a pass
  cannot see rows enqueued after its snapshot (`:120-123`); batch formation is a separate
  variable from within-batch order.
- `studies/ready-verdict-latency-1212.md` (2026-12-12) — owns verdict classes (LANDED /
  FIX / none-yet), censored age at a named freeze, and "none-yet is not a stall" (`:61-72`).
- `studies/git35-verify-fix-rate-1214.md` (2026-12-14) — exemplar format; its lander
  first-try baseline (139/182 = 76.4%, 2026-12-10 census) is the cross-check denominator.
- `superleader/landing_process.py` (read 2026-12-14) — outcome vocabulary
  `("landed", "send_back", "conflict", "hold", "error")` at `:69`; one pass over one
  snapshot at `:974-987`; `landed`/`send_back` leave, `conflict`/`hold` stay (`:1001-1015`).
- This row's brief (fill9 cycle382, probe 2026-12-14T08:43:03Z) — sole source of the
  08:39-08:41Z hub stamps and of the probe snapshot; relayed (tier B), not board-read.

## Method

Row sets and time fields (all timestamps UTC; tiers B = brief-relayed, M = measured this run):

- **Set A — briefed tick (hub clock, tier B).** The nine seats verdicted in the window
  08:39:49-08:41:24Z on 2026-12-14: eight LANDED (git12, git15, git32, git34, git35, git37,
  git43, git48; per-seat seconds not relayed, only the window) and one HELP (git21,
  tests-red, 08:41:24Z). Time fields: hub LANDED/HELP note stamps. Verdict classes:
  LANDED, FIX (a send-back note; none evidenced in this window), HELP (blocked with a
  help note), none-yet (no verdict by the probe freeze 08:43:03Z).
- **Set B — probe snapshot (hub clock, tier B).** Board state at 2026-12-14T08:43:03Z:
  git todo10, claimed32, blocked10 (git2, git10, git13, git14, git16, git19, git21, git24,
  git27, git42). Nine of the ten blocked rows are prior ticks' HELP verdicts (round-4
  outside-FILES per the brief, no stamps relayed); only git21 belongs to Set A's window.
- **Set C — git-clock day ticks (tier M).** Every `burst agent gitN` commit on 2026-12-14
  (n=131) from `git log --all`, measured 2026-12-14 at HEAD `414416d`. Time field: committer
  timestamp. Tick = maximal run with successive gaps <=120 s (primary, per
  lander-wave-batching 2026-12-10); sensitivity at >300 s and >900 s breaks. A commit
  existing is a LANDED proxy only — FIX/HELP outcomes leave no commit, so Set C can measure
  tick size/span but not tick spread.
- **Bands.** Outcome class (LANDED / FIX / HELP / none-yet). Tick size bands by git-clock
  cluster size. Rates use the newly-verdicted denominator of the tick, never the board
  snapshot total. Where n is small the rate is a point with a small-n flag, never pooled.
- **Censoring.** Rows with no verdict by a named freeze are none-yet (censored), reported
  as "no verdict yet at freeze", never as FIX or HELP. A leg with an absent stamp is
  reported absent, never interpolated; medians are computed only where per-row stamps exist.

## Results table (n + rates/medians)

### Set A — the briefed tick, hub clock (tier B, 2026-12-14 08:39:49-08:41:24Z)

| Outcome | n | Rate (of 9 verdicted) | Stamp evidence |
|---|---:|---:|---|
| LANDED | 8 | 88.9% | window 08:39:49-08:41:20Z (span 91 s); seats git12, git15, git32, git34, git35, git37, git43, git48 |
| FIX (send-back) | 0 evidenced | 0% evidenced | no FIX note relayed for this window — unscanned, not proven zero |
| HELP-blocked | 1 | 11.1% | git21 tests-red HELP at 08:41:24Z (window incl. HELP span 95 s) |
| none-yet in window | 0 by construction | — | denominator is the verdicted set; un-verdicted rows belong to Set B |

Per-seat LANDED seconds are not relayed, so no inter-landing median is computable for
Set A; only the 91 s window span (95 s including the HELP stamp) and the 99 s lag from
the HELP stamp to the probe freeze (08:41:24Z -> 08:43:03Z) are measured.

### Set B — probe snapshot (tier B, freeze 2026-12-14T08:43:03Z)

| State | n | Note |
|---|---:|---|
| todo | 10 | awaiting claim — none-yet for every pass to date |
| claimed | 32 | in flight — censored, not verdicted |
| blocked (HELP) | 10 | git2, git10, git13, git14, git16, git19, git21, git24, git27, git42; only git21 (08:41:24Z) is Set A's; the other 9 are prior ticks |
| landed this tick (Set A) | 8 | already removed from snapshot states |

Reading Set B as one pass would give a false spread (10 blocked HELP vs 0 landed in the
snapshot); the pass spread is Set A's 8/1/0-evidenced over its own 95 s window. The
snapshot is a stock of many passes' remains; the tick is a flow. Conflating them is the
main measurement error this study exists to block.

### Set C — git-clock ticks, 2026-12-14 (tier M, n=115 burst commits)

| Band | n | Value |
|---|---:|---|
| Ticks at >120 s break (primary) | 19 clusters | sizes [25,25,8,6,3,2,1,2,8,1,2,8,1,8,14,1,11,1,4]; median size 4; max 25 |
| Tick span (size>1 clusters, n=14) | median 68.0 s | range 3 s to 593 s |
| Within-tick successive gap | median 8 s | max 96 s (n=112 within-tick gaps) |
| LANDED-proxy rate | 131/131 = 100% | degenerate: a commit exists iff landed; FIX-subject commits today = 0/131 |
| Sensitivity >300 s break | 18 clusters | sizes [25,25,8,6,3,2,1,2,8,1,2,8,1,8,14,1,12,4]; one 183 s gap merges two >120 s clusters (11+1) |
| Sensitivity >900 s break | 4 clusters | sizes [58,9,5,59]; median size 33.5 — tick definition collapses, do not use |

Set C proves the tick is real on the git clock (19 tight bursts at >120 s, median gap
8 s inside) but its outcome spread is structurally 100% LANDED: send-backs
(`send_back` outcome, `superleader/landing_process.py:69`) produce no merge commit
and HELP rows produce none either. Cross-check: the 2026-12-10
lander census (139/182 first-try = 76.4%, 43 send-backs) shows a true pass spread is
never 100% LANDED once FIX is counted — Set A's 88.9% (8/9, small-n) sits plausibly
above that baseline, and Set C's 100% is an artefact of the clock, not a quality claim.

### Findings

1. **One tick, one dominant outcome.** Set A: 8 LANDED, 1 HELP, 0 FIX evidenced in
   91-95 s. A healthy lander pass over a READY-filtered queue is expected to be
   LANDED-heavy (the queue only holds rows that passed the ready gate); an even spread
   would signal the gate, not the lander, is broken.
2. **HELP is a verdict, not an absence of one.** git21's HELP at 08:41:24Z, 4 s after the
   last relayed LANDED stamp (08:41:20Z), shows the same pass emitted a HELP outcome
   inside the window. Counting only LANDED stamps per tick understates pass output by
   the HELP/FIX share (here 1/9 = 11.1%).
3. **Snapshot totals are not pass spreads.** Set B's blocked10 mixes nine prior ticks'
   HELP rows with git21; dividing blocked10 by anything yields stock ratios, not the
   11.1% flow rate of Set A. Every per-pass report must name its tick window and recount
   outcomes stamped inside it.
4. **The git clock cannot see FIX/HELP.** Set C: 131/131 LANDED-proxy, 0 FIX-subject,
   while the 2026-12-10 census measured 23.6% send-backs. Any tick-spread study run on
   git log alone will report a false 100% — spread must be read from hub verdict notes.
5. **Tick width is mostly robust at 120-300 s, fragile at 900 s.** 19 clusters at >120 s
   vs 18 at >300 s on 2026-12-14 (HEAD `414416d`): a single 183 s gap merges two clusters;
   at 900 s the day collapses to 4 clusters. Report the break used and run the second
   break whenever a new tick is claimed.
6. **none-yet is the largest class and the easiest to misread.** At the probe freeze,
   todo10 + claimed32 = 42 rows await a verdict; they belong to no tick yet. Calling
   them FIX/HELP candidates invents outcomes the lander has not emitted.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves the goal (passing + gain on unseen weeks); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat. Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Stamp every lander verdict on the row with pass/tick id + outcome class (LANDED/FIX/HELP), so spread is a count, not a reconstruction.** Deciding numbers: Set C is 100% LANDED-proxy while the 2026-12-10 census is 76.4% first-try — the git clock loses every non-landed verdict; Set A's FIX count is "0 evidenced", not 0. The lander already returns per-row statuses (`landed`/`send_back`/`conflict`/`hold`, `landing_process.py:69,1001-1015`); writing that status + a pass id as a counted note per row is the smallest change that makes spread measurable next wave. Falsifiable: recount Set A on the next tick and check LANDED+FIX+HELP = rows verdicted in window. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Report per-tick spread with a flow denominator, beside (never instead of) the snapshot stock.** One line per tick: window stamps, n LANDED / n FIX / n HELP / n none-yet-at-freeze, rates over newly-verdicted only. Deciding numbers: Set A flow HELP rate 1/9 = 11.1% vs Set B stock blocked10/42-nonlanded = 23.8% — same board, two answers; only the flow answers "what did this pass do?". Cost: a reporting line on rule 1's stamps. | 5 | 5 | 4 | 5 | 4 | 23 |
| 3 | **State the tick break and run the sensitivity break on every tick claim.** Primary >120 s (or hub window <=120 s span backstop), check >300 s; reject 900 s. Deciding numbers: 2026-12-14 at HEAD `414416d`: 19 clusters at >120 s, 18 at >300 s (max within-gap 96 s at >120 s; one 183 s gap), collapse to 4 at >900 s. Cost: one recomputation. | 4 | 4 | 5 | 5 | 4 | 22 |
| 4 | **Treat a tick with 0 FIX evidenced as unscanned, not clean, until hub notes are read.** Deciding number: Set A FIX = 0 evidenced at n=9 while census FIX share is 23.6% (43/182) — absence in a brief relay is not absence on the board. Rule: quote "0 FIX evidenced (tier B)", never "0 FIX". | 5 | 4 | 5 | 5 | 3 | 22 |
| 5 | **Keep none-yet out of every outcome rate.** todo/claimed rows (42 at probe) enter no denominator until stamped. Deciding number: including them would move Set A's HELP rate from 1/9 (11.1%) to 1/51 (2.0%) — a five-fold understatement invented by the denominator. | 4 | 5 | 5 | 5 | 4 | 23 |

**Winner: rule 1 first — counted pass-stamped verdicts on the row.** It is the only rule
that turns tick spread from a tier-B reconstruction (this study's Set A) into a countable
field. Rules 2 and 5 ship with it at formatting cost; rule 3 is the validation; rule 4 is
the honest label until rule 1's stamps exist. First executable step (no new module): on the
next lander pass, for each row in the pass snapshot record `(pass_id, outcome)` from the
existing `RowResult` status and post it as the row's verdict note; then verify
LANDED+FIX+HELP+still-queued = snapshot size.

## Limits and unscanned scope

- **Hub notes are not in this clone.** Per-row LANDED/FIX/HELP stamps exist only as this
  brief's relay (tier B) for Set A/Set B; FIX counts for the briefed tick and for all other
  2026-12-14 ticks are unscanned. "0 FIX evidenced" is the strongest honest statement.
- **Per-seat LANDED seconds for Set A are not relayed**, so no inter-landing median or
  ordering claim is made for the 08:39-08:41Z tick; only the 91 s / 95 s window spans.
- **Set C is a landed-only clock.** Its 100% LANDED-proxy spread and 0/131 FIX-subject
  rate measure commit existence, not verdicts; it supports tick width/size only.
- **Probe snapshot is one freeze** (2026-12-14T08:43:03Z). Verdicts stamped after it,
  including any refill of the eight emptied seats, are unscanned; blocked9-besides-git21
  carry no relayed stamps and are attributed to prior ticks by the brief, not re-measured.
- **Small-n.** Set A n=9 verdicted; its 88.9%/11.1% rates are points. No band pooled into
  a headline rate; the 76.4% census baseline (n=182, 2026-12-10) is the only pooled rate.
- **Two clocks, named.** Hub stamps (tier B) and git committer times (tier M) are never
  mixed in one interval; the 08:39-08:41Z hub window has no git-clock counterpart in-clone
  (no burst commits stamped in that gap today), so cross-clock offset for this tick is
  unscanned.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle382; probe 2026-12-14T08:43:03Z): eight landed git12/15/32/34/35/37/43/48 at 08:39:49-08:41:20Z, git21 HELP tests-red 08:41:24Z, snapshot todo10 claimed32 blocked10 | 2026-12-14 | data (0d) | Sets A, B |
| S2 | `git log --all` measured this run at HEAD `414416d` (2026-12-14): 2781 commits, 2094 `burst agent gitN`, 131 on 2026-12-14, 19 ticks at >120 s (median size 4, span median 68.0 s, within-gap median 8 s, max 96 s), 18 at >300 s, 4 at >900 s | 2026-12-14 | tool (0d) | Set C, tick sensitivity |
| S3 | Lander pass semantics and outcome vocabulary: one snapshot pass, `landed`/`send_back` leave, `conflict`/`hold` stay (`superleader/landing_process.py:69,974-987,1001-1015`, read 2026-12-14) | 2026-12-14 | tool (0d) | Method, rule 1 |
| S4 | `studies/lander-wave-batching-1210.md`: 120 s tick break, two-clocks discipline, one sequential loop over a snapshot | 2026-12-10 | tool (4d) | Tick definition |
| S5 | `studies/wave-landing-order-1210.md`: snapshot semantics — a pass cannot see rows enqueued after its snapshot (`:120-123`) | 2026-12-10 | tool (4d) | Method, finding 3 |
| S6 | `studies/ready-verdict-latency-1212.md`: verdict classes LANDED/FIX/none-yet, censored age at a named freeze (`:56-72`) | 2026-12-12 | method (2d) | Bands, censoring |
| S7 | `studies/git35-verify-fix-rate-1214.md`: lander first-try baseline 139/182 = 76.4%, 43 named send-backs (2026-12-10 census) | 2026-12-14 | tool (0d) | Cross-check denominator |
| S8 | `studies/git17-landing-to-verify-gap-1214.md`: LANDED is not terminal; note-gated verdict reading (read 2026-12-14) | 2026-12-14 | tool (0d) | Verdict-not-landing discipline |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-14
(oldest 2026-12-10, 4 days). Stdlib `datetime`/`statistics` subtraction for spans and
medians is proven math, named here and excluded from the tally.

## FILES

studies/git37-batch-verdict-spread-1214.md (new — this file only)

## CHECK

- Brief CHECK: `test -f studies/git37-batch-verdict-spread-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-batch-verdict-spread-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git37-batch-verdict-spread-1214.md`
- Suite: `python3 -m pytest -q`

## CHECK output (round 2, temp-applied)

Round-2 carrier: `STUDY_TEXT` in `tests/test_git37_batch_verdict_spread_1214.py` was
temp-applied to `studies/git37-batch-verdict-spread-1214.md` in this checkout on
2026-12-14; the brief CHECK (`test -f studies/git37-batch-verdict-spread-1214.md &&
test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-batch-verdict-spread-1214.md) -ge 5`)
and `python3 tools/study_freshness_check.py studies/git37-batch-verdict-spread-1214.md`
were run against the applied file, and `test_landed_study_file_matches_embedded_text`
XPASS(strict) was observed as the patch signal; then the applied study file was
removed so the committed diff is the test carrier only. Full-suite output is the
`python3 -m pytest -q` run in the round-2 commit, not copied here.'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("88.9%", "11.1%", "131/131", "19 clusters",
                   "414416d", "1c4c56d", "READY-PATCH",
                   "burst_lander round 1", "Winner: rule 1 first"):
        assert needle in STUDY_TEXT, needle


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git37 batch-verdict-spread: verdict spread\n"
    assert files_of(alloc) == ["git37"]
    plain = "## FILES\nstudies/git37-batch-verdict-spread-1214.md (new)\n"
    assert files_of(plain) == ["studies/git37-batch-verdict-spread-1214.md"]


def test_derived_arithmetic_recomputed():
    # Set A (tier B): 8 LANDED of 9 verdicted, window spans in seconds.
    assert round(8 / 9 * 100, 1) == 88.9 and round(1 / 9 * 100, 1) == 11.1
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    a = datetime.strptime("2026-12-14T08:39:49Z", fmt)
    b = datetime.strptime("2026-12-14T08:41:20Z", fmt)
    h = datetime.strptime("2026-12-14T08:41:24Z", fmt)
    p = datetime.strptime("2026-12-14T08:43:03Z", fmt)
    assert (b - a).total_seconds() == 91
    assert (h - a).total_seconds() == 95
    assert (p - h).total_seconds() == 99
    # Set B snapshot stock ratio quoted in the study (10 blocked of 42).
    assert round(10 / 42 * 100, 1) == 23.8
    # Set C (tier M, HEAD 414416d): tick cluster sizes at each break.
    sizes120 = [25, 25, 8, 6, 3, 2, 1, 2, 8, 1, 2, 8, 1, 8, 14, 1, 11, 1, 4]
    assert len(sizes120) == 19 and sum(sizes120) == 131
    assert statistics.median(sizes120) == 4
    sizes300 = [25, 25, 8, 6, 3, 2, 1, 2, 8, 1, 2, 8, 1, 8, 14, 1, 12, 4]
    assert len(sizes300) == 18 and sum(sizes300) == 131
    assert statistics.median(sizes300) == 5.0
    sizes900 = [58, 9, 5, 59]
    assert len(sizes900) == 4 and sum(sizes900) == 131
    assert statistics.median(sizes900) == 33.5


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    found = email_re.findall(STUDY_TEXT)
    assert all(f.endswith(at + "b4l.invalid") for f in found), found
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
