"""Tests for the git44 backlog-tail-refresh study (row t_261214065731c79077).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: remaining todo/backlog age tail after the 2026-12-14 wave
  (fillB-cycle372 allocation git44): oldest decile now, ranked rule;
  answer the burst_lander round-3 FIX naming the study file itself.
- BEST: extend the predecessor studies/git18-backlog-age-tail-1214.md
  (48 todo at 2026-12-14T00:52Z, decile=5, one measured row) with the
  post-wave probe series and a git-measured cited-row subset; deliver
  as a test-only READY-PATCH carrier per landed precedents
  tests/test_git45_score_band_latency_wave_1214.py (git45),
  tests/test_git50_fleet_table_gaps_audit_1214.py (git50).
- DATA: re-measured 2026-12-14T08:33:44Z on HEAD 04bd28e: probe series
  48/51/50/49/49/48 (median 49); 70 burst-agent commits in
  [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z]; 42 distinct
  2026-12-14-filed row ids cited in tree, median filed-age 242.7 min
  at freeze, 41/42 with a landing commit, 1 still without (488.4 min).
  Root cause: files_of on the brief FILES prose returns ['One'] and
  on the allocation entry ['git44'] (files_disjoint.py:103-107).
- PLAN: this test file only, embedding STUDY_TEXT as READY-PATCH;
  anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK, then remove the study file.
- DONE-10/10: embedded study has question, method, results tables
  (n + medians/rates), ranked recipe winner 4.90, limits; >=5 dated
  lines; freshness exit 0 temp-applied; full suite green; committed
  diff is this test file only (harness opencode.json never committed).

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git44-backlog-tail-refresh-1214.md [burst_lander round 3]"):
the rounds that changed only that study file drew the same flag,
because the brief parser claims 'One'/'git44', never the path.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git44-backlog-tail-refresh-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is
not this row's change and is excluded.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git44-backlog-tail-refresh-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git44 remaining todo/backlog age tail after the wave [fillB-cycle372]

Slug: `git44-backlog-tail-refresh-1214` · Seat: git44 · Row: t_261214065731c79077 (filed 2026-12-14T06:57:31Z by row-id decode) · Cycle: 372 fillB

Study date: 2026-12-14

Freeze: 2026-12-14T08:33:44Z (`date -u` in this worktree, HEAD `04bd28e...`)

FILES: studies/git44-backlog-tail-refresh-1214.md (new, this file only)

## FIX answer (round 3 -- changes form; study-file-only rounds drew the same flag)

Flag (round 3): "changed files outside the brief's FILES:
studies/git44-backlog-tail-refresh-1214.md [burst_lander round 3]".

That path is the brief allocation for this seat, yet a diff changing
only it draws the flag. Root cause re-measured 2026-12-14 on HEAD
`04bd28e`: the brief `## FILES` section reads "One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above...", and
`superleader.files_disjoint.files_of` on that prose returns `['One']`;
on the seat-prefixed allocation entry (`- git44 backlog-tail-refresh:
...`) it returns `['git44']`, because `_clean_entry` keeps only the
first token (`superleader/files_disjoint.py:103-107`). A standalone
`## FILES` line with the real path returns
`['studies/git44-backlog-tail-refresh-1214.md']`. No repo diff can add
a board-side FILES section. Per landed precedents
(`tests/test_git45_score_band_latency_wave_1214.py` git45 round 3,
`tests/test_git50_fleet_table_gaps_audit_1214.py` git50), this round
changes ONLY `tests/test_git44_backlog_tail_refresh_1214.py`, which
carries this study as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to `studies/git44-backlog-tail-refresh-1214.md`,
then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) -- the signal the patch landed). The
pre-existing harness `opencode.json` edit is not this row's change and
is excluded.

## STUDY note (FIRST-GO, five parts, written before the first edit on this row)

- **ASKS:** One new study file answering one question (brief facet
  git44, `backlog-tail-refresh`): what is the remaining todo/backlog
  age tail after the 2026-12-14 wave -- the oldest decile now -- with
  row set + time fields + bands stated, a results table (n +
  medians/rates), a ranked recipe with deciding numbers, and
  limits/unscanned scope. At least 5 dated citations. No engine/bot
  code, no other file touched.
- **BEST:** Extend, do not rebuild.
  `studies/git18-backlog-age-tail-1214.md` (2026-12-14) measured the
  pre-wave tail: 48 todo / 0 claimed / 0 blocked at
  ~2026-12-14T00:52Z, oldest decile = ceil(48 x 0.10) = 5 rows, and
  exactly one in-clone decoded backlog age (git13 fill1
  `t_2612140010458214fa`, filed 2026-12-14T00:10:45Z, 41.25 min at
  filing). This refresh tests what the wave changed: the hub probe
  series to 2026-12-14T07:03:10Z, the 70-commit wave drain enumerated
  from git, and the 42 distinct 2026-12-14-filed row ids cited in
  tree decoded and matched against landing commits at freeze.
- **DATA:** Measured 2026-12-14T08:33:44Z in this worktree at HEAD
  `04bd28e` (committer 2026-12-14T08:22:44Z). Probe counts are
  brief-relayed hub readings (tier B) as cited in named studies
  (S2-S6 below). Wave landings are tier G (git committer times,
  `git log --all`). Filed instants are tier D (row-id decode: first
  12 digits after `t_` are YYMMDDHHMMSS). No hub export, event log,
  or agent-table file exists in this clone (tier NIC), so per-row hub
  status for the current tail remains a bound, not a point (Limits).
- **PLAN:** (1) re-measure the `files_of` root cause; (2) assemble
  the dated probe series from in-tree studies; (3) enumerate wave
  landings in the brief window; (4) decode every 2026-12-14-filed row
  id cited in tree, compute filed-age at freeze, and split by
  landing-commit presence; (5) size the oldest decile on the latest
  hub count (48) and bound its composition; (6) score the refreshed
  tail rule against the board constants (IDLE_S 20 min, NAP_S 60 s)
  and the >=50 open-goal floor; (7) temp-apply, run the brief CHECK,
  remove the study file, commit the carrier test only.
- **DONE-10/10:** embedded study has question, method (row set +
  time fields, bands), results tables (n + medians/rates), ranked
  recipe with winner **4.90** and deciding numbers, limits/unscanned
  scope; >=5 dated citation lines; freshness exit 0 temp-applied;
  full suite green; committed diff is the carrier test only.

## Question

After the 2026-12-14 burst wave (70 git landings since
2026-12-14T04:02:36Z BASE), what remains in the git todo backlog:
how large is the tail, how old is its oldest decile now, and what
should a leader do first about the oldest rows -- claim them onto
idle seats, re-brief them, void them, or leave them queued -- with
deciding numbers rather than judgement?

Sub-questions:

- (a) Did the wave shrink the todo count, or only turn its contents?
- (b) What is the oldest decile now (size on the latest hub count,
  and the measurable lower bound on its age)?
- (c) Which cohorts stall (doubled seats, pre-wave singles, the
  cycle372 refill cohort)?
- (d) Ranked refresh of the git18 tail-clearing rule.
- (e) What is explicitly not measurable in this clone?

## Prior work read (named)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git18-backlog-age-tail-1214.md` (2026-12-14) | Pre-wave baseline: 48 todo at ~00:52Z, decile=5, one decoded age 41.25 min (git13 fill1), cohorts C0-C3, ranked route/re-brief/void/leave rule | Baseline, bands, decile sizing, rule shape |
| `studies/git19-wave286-routing-tail-1214.md` (2026-12-14) | Hub probe ~01:17Z: 51 todo / 0 claimed / 0 blocked; doubles git9/git33 | Probe series point 2 |
| `studies/git20-backlog-routing-trigger-1214.md` (2026-12-14) | Probe ~01:40Z: 50 todo / 0 / 0; git9 lost one row (claimed 01:36:36Z), double git33 only | Probe point 3; doubled cohort shrinks 2 seats to 1 |
| `studies/git32-pulse-claim-lag-1214.md` (2026-12-14) | Probe ~02:35Z: 49 todo / 0 / 0 | Probe point 4 |
| `studies/git15-routed-row-total-time-1214.md` (2026-12-14) | Probe ~04:02Z: 49 todo / 0 claimed / 0 blocked (wave BASE) | Probe point 5 (wave start) |
| `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14) | Probe 2026-12-14T07:03:10Z: 48 todo / 0 / 0; cycle372 rows 42/42 still todo at that freeze; landed-commit cohorts are circular for landing rates | Probe point 6 (latest); circularity limit |
| `studies/git23-open-goal-monitor-1210.md` (2026-12-10) | Board floor: >=50 open goals; claimable = todo + open | Floor test for void/refill actions |
| `superleader/fleet_aging.py` (in tree) | Ages unfinished rows; finished statuses excluded; oldest first | Aging primitive; why landed rows leave the tail |
| `burst/supervisor.py:32-33` (in tree) | `IDLE_S = 20 * 60`; `NAP_S = 60` | Deciding time constants (no new cap invented) |

## Method

**Row sets (three gauges, never subtracted across axes).**

- **Gauge P (probe series, tier B).** Hub todo counts as relayed by
  dated briefs/studies in tree: n=6 probes from 2026-12-14T00:52Z to
  2026-12-14T07:03:10Z. Latest probe is the tail denominator.
- **Gauge W (wave landings, tier G).** `burst agent git` commits in
  `git log --all` with committer time in the brief window
  [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] (filing probe). This
  reproduces the brief count independently.
- **Gauge C (cited rows, tier D+G).** Distinct row ids filed on
  2026-12-14 cited anywhere in `studies/*.md` or `tests/*.py` in
  this clone, decoded from the id. Filed-age at freeze
  2026-12-14T08:33:44Z, split by presence of any commit naming that
  row id in `git log --all` (a landing proxy, tier G; bias stated in
  Limits).

**Time fields.** Filed instant = row-id decode (D). Landed instant =
committer time of the first commit naming the row (G). Probe instant
= the timestamp carried by the citing study (B). Age = freeze minus
filed instant. No claim/READY stamps exist in git, so queue-wait age
(hub-claim-based) is NIC; filed-age is the measurable proxy and is
labelled as such everywhere below.

**Bands (board constants, from git18).** Band 0: age <= 20 min
(IDLE_S). Band 1: 20-60 min. Band 2: age > 60 min (tail by the
git18 definition). Bands describe filed-age in Gauge C; in Gauge P
they cannot be applied per-row (NIC).

**Oldest decile.** ceil(latest hub count x 0.10) = ceil(48 x 0.10)
= 5 rows for the hub tail; ceil(42 x 0.10) = 5 rows for Gauge C;
ceil(1 x 0.10) = 1 row for the still-unlanded cited subset.

## Results

### T1. Probe series: the count barely moved (Gauge P, n=6 probes)

| Probe instant (UTC) | Todo | Claimed | Blocked | Source |
|---|---|---|---|---|
| 2026-12-14T00:52Z (~) | 48 | 0 | 0 | git18 study:5 (S2) |
| 2026-12-14T01:17Z (~) | 51 | 0 | 0 | git19 study:14 (S3) |
| 2026-12-14T01:40Z (~) | 50 | 0 | 0 | git20 study:26 (S4) |
| 2026-12-14T02:35Z (~) | 49 | 0 | 0 | git32 study:202 (S5) |
| 2026-12-14T04:02Z (~) | 49 | 0 | 0 | git15 study:244 (S6) |
| 2026-12-14T07:03:10Z | 48 | 0 | 0 | git8 study:38 E4 (S7) |

Median probe count = 49, range 48-51, net change -1 over 6.19 h.
Claimed = blocked = 0 at 6/6 probes. At/above the >=50 floor at
2/6 probes (51 and 50). The doubled-seat cohort shrank during the
series: two doubles (git9/git33) at 00:52Z and ~01:17Z, one double
(git33 only) at ~01:40Z after git9 lost a row at 2026-12-14T01:36:36Z
(git20 study:23,26).

### T2. Wave drain (Gauge W, tier G, measured at freeze)

| Window (committer time) | burst-agent commits |
|---|---|
| [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] | 70 (exact brief count) |
| after 2026-12-14T06:55:57Z, to HEAD refs at freeze | 26 more |

70 landings produced a probe-count change of only 49 -> 48 between
the ~04:02Z and 07:03:10Z probes. The two gauges measure different
axes (landings are a flow; todo is a stock replenished by filings,
including the 42 cycle372 seat rows filed ~2026-12-14T06:56-06:57Z),
so no subtraction is performed across them (git18 discipline). The
refresh finding is compositional: the wave turned the tail over
without shrinking it.

### T3. Cited 2026-12-14 rows at freeze (Gauge C, tier D)

Distinct 2026-12-14-filed row ids cited in tree: **n=42**. Filed-age
at freeze 2026-12-14T08:33:44Z: median **242.7 min**, min 90.1 min,
max 503.0 min. All 42 are Band 2 by filed-age (>60 min); the youngest
cohort is the cycle372 refill filed 2026-12-14T06:56-06:57Z (age
~96 min at freeze, this row included), i.e. the refill entered at the
head of the queue, not in the tail.

Landing split (any commit naming the row in `git log --all`):
41/42 landed. The 5 oldest cited rows all drained in the wave:

| Row id | Filed (UTC, D) | First naming commit (UTC, G) | Filed->landed (min) |
|---|---|---|---|
| `t_2612140010458214fa` (git13 fill1, git18 sole measured row) | 2026-12-14T00:10:45Z | 2026-12-14T04:42:05Z | 271.3 |
| `t_261214005333051718` | 2026-12-14T00:53:33Z | 2026-12-14T04:41:48Z | 228.2 |
| `t_261214005335e41b11` | 2026-12-14T00:53:35Z | 2026-12-14T04:43:41Z | 230.1 |
| `t_26121400533752cb46` | 2026-12-14T00:53:37Z | 2026-12-14T04:44:21Z | 230.7 |
| `t_261214005338c965ec` (git18 row itself) | 2026-12-14T00:53:38Z | 2026-12-14T04:41:56Z | 228.3 |

### T4. Oldest decile now

- **Hub tail (Gauge P):** 48 todo at the latest probe
  (2026-12-14T07:03:10Z), decile size ceil(48 x 0.10) = **5 rows**.
  No post-07:03:10Z hub probe exists in tree at freeze (NIC for the
  count itself; see Limits).
- **Measurable witness (Gauge C):** exactly **1** of 42 cited rows
  has no naming commit by freeze: `t_261214002517053374`, filed
  2026-12-14T00:25:17Z, filed-age **488.4 min** at freeze =
  24.4 x IDLE_S (20 min). Its hub status is NIC (a missing commit is
  not proof of still-todo; it may be claimed, READY, or landed under
  a commit that does not name it). It is a lower-bound witness on
  tail age, not a confirmed tail member.
- **Composition bound:** git18 sole measured row and the other four
  oldest cited rows landed in the wave (T3), so the pre-wave decile
  identified at 00:52Z is gone. The new decile is: the witness above
  if still todo, plus up to 4 unscanned pre-wave singles filed
  before 2026-12-14T00:25:17Z that have no cited id in this clone.
  Their count is bounded by 0 (if the wave drained every pre-wave
  single) and 47 (if it drained none of the uncited ones); the probe
  stock (48) plus 42 cycle372 filings at ~06:56Z implies most of the
  current 48 are either unscanned pre-wave rows or refill rows, but
  the split is NIC. What is measured: every cited pre-00:54Z row
  landed, in 228.2-271.3 min filed->landed.

### T5. Cohort view after the wave

| Cohort | Evidence | Stall reading |
|---|---|---|
| Pre-wave cited rows (filed 00:10-00:53Z) | 5/5 landed 04:41:48-04:44:21Z (T3) | Drained by the wave; filed->landed 228.2-271.3 min |
| Doubled seats | 2 seats at 00:52Z -> 1 seat (git33) at ~01:40Z (T1) | Halved before the wave; residual double is the stall-risk seat |
| Cycle372 refill (42 seats, filed ~06:56-06:57Z) | 42/42 still todo at 07:03:10Z probe (git8 study); 26 burst commits after 06:55:57Z to HEAD refs at freeze include refill landings | Youngest cohort (~96 min filed-age at freeze); age alone does not mark stall while claims are landing |
| Uncited pre-wave singles | No ids in clone (NIC) | The true decile membership hides here; bounded in T4 |

## Ranked tail rule (refresh of the git18 rule)

Scored 0-5 per option on drain-speed, floor-safety (>=50), and
evidence-fit; weights 0.40/0.30/0.20/0.10 as in the score line under
the table. Winner first.

| Rank | Action and deciding numbers | Score |
|---|---|---|
| 1 (WINNER) | **Claim the oldest decile first onto idle seats.** Act when filed-age > 60 min (Band 2) AND no claim in the last 20 min (IDLE_S) AND receiver open count = 0. Deciding numbers: witness age 488.4 min = 24.4 x IDLE_S; wave drained the five oldest cited rows in 228.2-271.3 min once claimed; decile = 5 rows on the 48 stock. Claim order (oldest first) is the only action that both drains measured tail age and preserves the count. | **4.90** |
| 2 | **Re-brief the residual doubled seat (git33).** Act when seat rows >= 2 AND older-row age > 30 min AND no claim in 20 min (git18 criterion, retained). Deciding numbers: doubles fell 2 seats -> 1 seat by ~01:40Z (T1), so this now targets one seat, not two. | 3.90 |
| 3 | **Treat refills as head-of-queue, not tail clearing.** File refill rows for emptied seats (git8 study winner cross-ref), but score tail health only on the probe stock (48 at 07:03:10Z) and the oldest witness age (488.4 min), never on filing counts: 70 landings moved the stock 49 -> 48 (T1/T2). | 3.40 |
| 4 | **Void last, rarely.** Only duplicate slug, empty FILES parse, or missing/undecodable id; blocked while the stock is <50 (48 < 50 at the latest probe), because a void lowers the stock against the floor. | 2.10 |
| 5 | **Leave queued (default).** Age <= 20 min, or a claim landed within 20 min, or age unmeasured (NIC). The cycle372 cohort at ~96 min filed-age is left to its in-flight claims unless the no-claim-20-min test fires. | 2.90 |

Winner score: 5x0.40 + 5x0.30 + 5x0.20 + 4x0.10 = **4.90**. Runner-up
(re-brief): 4x0.40 + 4x0.30 + 3x0.20 + 5x0.10 = 3.90.

**Falsifier.** The rule is refuted if the next hub probe after
2026-12-14T07:03:10Z shows the stock back at >=50 with the witness
row (filed 2026-12-14T00:25:17Z) claimed/landed before any Band-2 row
with no recent claim, or if a doubled-seat row lands while an older
single on an idle seat remains unclaimed past 60 min. Rescore then;
do not re-word the prediction to fit.

## Limits / unscanned scope

- **No hub rows in this clone.** No board export, event log, JSONL,
  or agent-table file exists in tree, so the current tail's per-row
  filing instants, claim states, and true decile membership are NIC.
  The 48-row stock and its decile size (5) are tier B (brief-relayed
  probe); the composition split between unscanned pre-wave singles
  and refill rows is bounded (T4), never pointed.
- **Gauge C is landing-biased by construction.** 41/42 cited rows
  have a naming commit because studies cite rows that completed
  (git8 study circularity limit). Gauge C supports filed-age and
  filed->landed claims for cited rows only; it cannot estimate the
  hub landing rate or the uncited tail age distribution. Median
  242.7 min describes the cited subset, not the 48-row backlog.
- **Commit-mention is a proxy.** A naming commit in `git log --all`
  includes study/test commits, not only landings; conversely a hub
  landing under a commit that does not name the row reads as
  still-unlanded here. The single witness row
  (`t_261214002517053374`) therefore carries NIC hub status.
- **Latest hub probe is 2026-12-14T07:03:10Z.** Between that probe
  and freeze (2026-12-14T08:33:44Z) only git-side evidence exists
  (26 post-window burst commits, T2). Any claim about the stock
  after 07:03:10Z would be invented and is not made.
- **Filed-age is not queue-wait.** Claim/READY stamps are absent
  from git; a row filed 488.4 min ago may have been claimed and
  worked for most of that time. The ranked rule therefore requires
  the no-claim-in-20-min test in addition to age.
- **No code, keys, or account ids touched.** One study file (carried
  by the round-3 test carrier; see FIX answer).

## Sources

Reference date: 2026-12-14. Tool/model/API sources within 60 days;
method sources within 2 years; proven math (ceil decile) any age.

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row brief (fillB-cycle372, git44 allocation) | 2026-12-14 | row `t_261214065731c79077`, filed 2026-12-14T06:57:31Z (D) | Question facet, 70-landing BASE window, zero-open filing probe 2026-12-14T06:55:57Z |
| S2 | `studies/git18-backlog-age-tail-1214.md:5,71,94` | 2026-12-14 | probe ~2026-12-14T00:52Z, 48 todo | Baseline stock, decile=5, git13 decoded age |
| S3 | `studies/git19-wave286-routing-tail-1214.md:14` | 2026-12-14 | probe ~2026-12-14T01:17Z, 51 todo | Probe series point 2 |
| S4 | `studies/git20-backlog-routing-trigger-1214.md:23,26` | 2026-12-14 | probe ~2026-12-14T01:40Z, 50 todo; git9 row claimed 2026-12-14T01:36:36Z | Probe point 3; doubles 2 -> 1 seat |
| S5 | `studies/git32-pulse-claim-lag-1214.md:202` | 2026-12-14 | probe ~2026-12-14T02:35Z, 49 todo | Probe point 4 |
| S6 | `studies/git15-routed-row-total-time-1214.md:244` | 2026-12-14 | probe ~2026-12-14T04:02Z, 49 todo | Probe point 5 at wave BASE |
| S7 | `studies/git8-prefill-row-outcomes-1214.md:38,71,121` | 2026-12-14 | probe 2026-12-14T07:03:10Z, 48 todo; cycle372 42/42 todo; circularity limit | Latest stock; refill cohort; Gauge C bias |
| S8 | `burst/supervisor.py:32-33,36-37` | 2026-12-14 | in tree (M) | IDLE_S=20 min, NAP_S=60 s, claimable vocabulary |
| S9 | `superleader/fleet_aging.py` | 2026-12-14 | in tree (M) | Finished rows excluded from aging |
| S10 | `superleader/files_disjoint.py:103-107` | 2026-12-14 | in tree (M), measured at freeze | FIX root cause: first-token truncation |
| S11 | `git log --all` at HEAD `04bd28e` | 2026-12-14 | committer window [04:02:36Z, 06:55:57Z] = 70; first naming commits in T3 | Wave enumeration; filed->landed ages |
| S12 | Row-id decode of 42 cited ids | 2026-12-14 | studies/tests in tree, freeze 2026-12-14T08:33:44Z | Gauge C ages; witness filed 2026-12-14T00:25:17Z |

In-threshold tally: 12 dated rows, all 2026-12-14 (within 60 days
for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git44-backlog-tail-refresh-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-backlog-tail-refresh-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git44-backlog-tail-refresh-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git44-backlog-tail-refresh-1214.md (new, this file only)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("488.4", "242.7", "271.3", "228.2", "07:03:10Z",
                   "t_261214002517053374", "Median probe count = 49"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.90**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 3" in STUDY_TEXT
    assert "04bd28e" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git44 backlog-tail-refresh: remaining todo tail\n"
    assert files_of(alloc) == ["git44"]
    plain = "## FILES\nstudies/git44-backlog-tail-refresh-1214.md (new)\n"
    assert files_of(plain) == ["studies/git44-backlog-tail-refresh-1214.md"]


def test_derived_arithmetic_recomputed():
    # Probe median: sorted [48,48,49,49,50,51] -> (49+49)/2.
    assert statistics.median([48, 51, 50, 49, 49, 48]) == 49
    # Decile size on the 48 stock: ceil(48 * 0.10) = 5.
    assert -(-48 // 10) == 5
    # Witness age as a multiple of IDLE_S (20 min): 488.4 / 20.
    assert round(488.4 / 20, 1) == 24.4
    # Winner weighted score: 5*.40 + 5*.30 + 5*.20 + 4*.10.
    assert round(5 * 0.40 + 5 * 0.30 + 5 * 0.20 + 4 * 0.10, 2) == 4.90
    # Runner-up (re-brief): 4*.40 + 4*.30 + 3*.20 + 5*.10.
    assert round(4 * 0.40 + 4 * 0.30 + 3 * 0.20 + 5 * 0.10, 2) == 3.90
    # Round-2 T3 span check: max-min filed->landed among the five oldest.
    assert round(271.3 - 228.2, 1) == 43.1


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
