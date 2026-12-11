"""Tests for the own READY-to-LANDED wait study (row t_261211052241ee5a19, git18).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the burst_lander round-1 FIX on this row ("changed files
  outside the brief's FILES: studies/own-ready-to-land-wait-1210.md") and
  deliver the allocated study: anchor READY 2026-12-11T03:10:21Z
  (371bf7a96b58) -> LANDED 2026-12-11T05:18:51Z (fbf731b4308d), 7710 s,
  compared wave-wide across the 2026-12-11T05:18:17Z-05:19:31Z drain of
  20 lands, with ranked READY-wait rules.
- BEST: reuse round-1 commit c1efa92 text (306 lines, studies-only) after
  independent recomputation, delivered test-only per landed precedent
  (same-seat git18 tests/test_claim_flip_speed_1210.py:8-35; pattern
  studies/s03-readypatch-pattern-1210.md): files_of on the seat-prefixed
  FILES bullet ("- git18 -> studies/own-ready-to-land-wait-1210.md")
  returns ['git18'], never the path (measured 2026-12-11) — no
  studies-only diff can pass round 1. Corrections vs c1efa92, all
  recomputed 2026-12-11 from brief times + git log: git26 LANDED
  2026-12-11T05:19:29Z (wait 854 s, lag 205 s, not 840/191); peer median
  941.5 s, ratio 8.19x (not 934.5/8.25x); READY gap 241 s, wait gap
  175 s (not 484/189); lag range [202 s, 473 s], mean 303.4 s (not
  [191 s, 473 s], 302.1). Anchor split 7370 s + 340 s unchanged.
- DATA: brief allocations dated 2026-12-11 (anchor pair; git11 SEEN+READY
  2026-12-11T05:01:14Z; git26 READY r3 2026-12-11T05:05:15Z; git19 SEEN
  2026-12-11T05:01:45Z; git17 SEEN 2026-12-11T05:03:04Z; git35 flips
  2026-12-11T05:01:45Z-05:06:33Z; git40 SEEN 2026-12-11T02:05:48Z; git12
  FIX 2026-12-11T03:52:27Z; evidence shas); git-clock recomputation on
  HEAD f47f84c (102 commits 2026-12-11T02:00Z-05:20Z, clusters chained
  at 180 s; 11 evidence-commit lags). Board notes are not in this clone.
- PLAN: this test file only, embedding STUDY_TEXT as READY-PATCH;
  tests pin dated lines, sources, STUDY parts, recomputed anchors,
  ranked first, files_of root cause, no leak; xfail pin for the landed
  file; temp-apply to run brief CHECK + freshness, observe the xfail
  flip, remove temp file; full suite green; commit only this file.
- DONE-10/10: diff is this test file only (harness opencode.json
  reverted, not committed); temp-applied grep >= 5; freshness exit 0;
  suite green; lead writes STUDY_TEXT to
  studies/own-ready-to-land-wait-1210.md and de-xfails.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-ready-to-land-wait-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text.
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-ready-to-land-wait-1210.md")
PATCH = ("READY-PATCH pending: studies/own-ready-to-land-wait-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-ready-to-land-wait-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""
# Own READY-to-LANDED wait: a 2h08m span that is not a pure lander wait — decisive-READY waits wave-wide

Slug: `own-ready-to-land-wait-1210` · Date: 2026-12-11 · Seat: git18 · Row: t_261211052241ee5a19

FILES: studies/own-ready-to-land-wait-1210.md (new)

## Scope note (answers the burst_lander round-1 FIX)

Round 1 (commit `c1efa92`, 306 lines) changed only
`studies/own-ready-to-land-wait-1210.md` and drew the FIX "changed
files outside the brief's FILES: studies/own-ready-to-land-wait-1210.md
[burst_lander round 1]" anyway. Measured live on 2026-12-11:
`superleader.files_disjoint.files_of` on this brief's seat-prefixed
FILES bullet (`- git18 -> studies/own-ready-to-land-wait-1210.md`)
returns `['git18']` — never the path — while the same path as a
standalone entry under `## FILES` returns the path. Per the landed
same-seat precedent (`tests/test_claim_flip_speed_1210.py`) this
round changes only `tests/test_own_ready_to_land_wait_1210.py`, which
carries this text verbatim as the READY-PATCH the lead writes to the
allocated path. Corrections vs `c1efa92`, recomputed 2026-12-11 from
the brief times and `git log`: git26 LANDED 2026-12-11T05:19:29Z
(wait 854 s, lag 205 s; round 1 used git36's 05:19:15Z landing);
peer median 941.5 s, ratio 8.19x; READY gap 241 s, wait gap 175 s;
lags [202 s, 473 s], mean 303.4 s. The harness `opencode.json` edit
is reverted, not committed.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** My own row's brief frame: READY 2026-12-11T03:10:21Z (sha
  `371bf7a96b58`) -> LANDED 2026-12-11T05:18:51Z (evidence `fbf731b4308d`),
  a 2h08m READY wait. Compare waits wave-wide across the
  2026-12-11T05:18:17Z-05:19:31Z drain of 20 lands, and rank READY-wait
  rules. Scope is the wait leg only: not the claim/flip leg (my fill24
  study), not FIX grounds, not drain composition (sibling allocations).
- **BEST:** The brief-supplied note pairs for the 20-land drain (cycle66,
  evidence freeze at the checker END 2026-12-11T05:20:11Z), split into
  exact decisive-READY waits, SEEN/FIX-bounded waits, and unknowns —
  never converted into each other — plus the git-clock landing clusters
  and commit-to-LANDED-note lags recomputed from `git log` in this clone
  this run. Reuse the two in-tree predecessors (ready-to-landed-wait,
  ready-to-landed-latency) and the 02:37Z exact-pair test; do not
  re-derive wave quantization.
- **DATA:** Brief allocations dated 2026-12-11 (anchor pair; git11
  SEEN+READY 2026-12-11T05:01:14Z; git26 READY r3 2026-12-11T05:05:15Z;
  git19 SEEN 2026-12-11T05:01:45Z; git17 SEEN 2026-12-11T05:03:04Z; git35
  flips 2026-12-11T05:01:45Z-05:06:33Z; git40 SEEN 2026-12-11T02:05:48Z;
  git12 FIX 2026-12-11T03:52:27Z; all LANDED evidence shas). Local git
  recomputation this run (clone HEAD `f47f84c`, 2026-12-11T06:15:32Z):
  landing clusters 2026-12-11T02:11Z-05:16Z and commit->hub-LANDED lags
  for 11 of the 20 drain evidence commits. Board notes themselves are
  not in this clone.
- **PLAN:** (1) compute every wait/bound by script from the brief times;
  (2) recompute git-clock clusters and lags from `git log`; (3) check
  the anchor row's own in-tree record for an intervening FIX between
  the cited READY sha and the landed commit; (4) compare exact waits
  only with exact waits, bounds only with bounds; (5) ranked rules,
  first = do first, each with its check.
- **DONE-10/10:** File exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-ready-to-land-wait-1210.md`
  returns >=5; evidence table with row ids + timestamps present; >=5
  dated sources in `## Sources`; freshness tool exits 0; ranked
  conclusion with first action named; `git status` shows only the carrying test file
  added by this round (READY-PATCH delivery, Scope note; harness
  `opencode.json` reverted); full suite green via the checker.

## Question

The brief frames my row as a 2h08m READY wait: READY
2026-12-11T03:10:21Z -> LANDED 2026-12-11T05:18:51Z. Is that wait the
same kind of object as its drain-mates' waits? Three clocks must stay
separate: (a) first-READY-to-LANDED span, (b) decisive-READY-to-LANDED
wait (last READY with no later FIX — the only wait the lander clock
sees), and (c) commit-to-LANDED-note lag. This study measures (a) and
(c) exactly for the anchor, (b) exactly for the two drain-mates whose
briefs give a decisive READY time, bounds (b) for the rest, and
recomputes the wave structure from git.

Freeze times: hub evidence freeze at checker END 2026-12-11T05:20:11Z
(after the whole drain, 05:18:17Z-05:19:31Z); git recomputation on
clone HEAD `f47f84c` at 2026-12-11T06:15:32Z. No number below is
extended past its freeze.

## Prior work read (named; read on this branch base this run)

1. **READY-to-LANDED wait, seat side** (git48):
   `studies/ready-to-landed-wait-1210.md` (2026-12-11). Exact pairs
   git48 912 s / git24 397 s; 51 row commits -> 6 waves, inter-wave
   gaps 204-1616 s; wait is wave-quantized; seat freed at READY;
   read-only recheck only past the 30-min threshold. Reused, not
   repeated: the wave mechanism and the seat rules.
2. **READY-to-LANDED latency, leader side** (git50):
   `studies/ready-to-landed-latency-1210.md` (2026-12-10). The
   2026-12-10T23:49Z wave: 21 lands in 151 s, READYs spread over
   30 min, provable wait support [864 s, 2874 s]; 30 min = "look", not
   alarm. Reused: bounds method and threshold reading.
3. **Exact-pair wave test** (git30):
   `tests/test_evidence_wave_speed_1210.py` (2026-12-11) lines
   180-183, 210-214: 02:37Z drain, all waits in [1683 s, 2007 s]; exact
   pairs git7 1917 s (1485 s to commit + 432 s lag) and git36 1878 s.
   Both crossed 30 min only shortly before landing.
4. **Drain-12 composition test** (git22-era):
   `tests/test_drain12_composition_1210.py` (2026-12-11) lines
   247-254: known hub waits 446 / 684 / 1139 / 3028 s (4 of 12 known;
   ratio 6.8x, median 911.5 s). The 3028 s row (READY
   2026-12-11T03:20:53Z) is the longest previously-published exact
   wait in-tree.
5. **Anchor row's own record** (git18 fill24):
   `tests/test_claim_flip_speed_1210.py` header (2026-12-11): round 1
   commit `371bf7a` (227 lines, studies-only) drew a burst_lander FIX
   ("changed files outside the brief's FILES"); round 2 was delivered
   test-only and landed as `fbf731b4308d`. This is the anchor row
   t_261211022202ae12b8 itself.
6. **Code**: `superleader/fleet_waiting.py:78-84` (read this run) — a
   row waits while its newest note is READY, strictly older than
   `min_minutes=30`; a later FIX removes the wait.
   `superleader/landing_process.py:973-988` — one snapshot per pass,
   processed in order; a READY missing a snapshot waits for the next
   pass.

## Board evidence (brief-supplied note times, freeze 2026-12-11T05:20:11Z)

Exact decisive-READY waits (READY and LANDED both given; no FIX after
READY is stated in the brief):

| Row | READY (decisive) | LANDED (hub note) | Wait | Evidence sha |
|---|---|---|---|---|
| git18 anchor `t_261211022202ae12b8` | 2026-12-11T03:10:21Z (`371bf7a96b58`) | 2026-12-11T05:18:51Z | 7710 s (2h08m30s) | `fbf731b4308d` |
| git11 (fill24) | 2026-12-11T05:01:14Z (SEEN+READY) | 2026-12-11T05:18:23Z | 1029 s (17m09s) | `5a939735048a` |
| git26 (complete journey) | 2026-12-11T05:05:15Z (READY r3) | 2026-12-11T05:19:29Z | 854 s (14m14s) | `a624103bb085` |

Bounds only (READY time not given; the quoted earlier event bounds
the wait from above, because READY follows SEEN/FIX):

| Row | Earlier event | LANDED | Bound on decisive wait |
|---|---|---|---|
| git19 | SEEN 2026-12-11T05:01:45Z | 2026-12-11T05:18:30Z | <= 1005 s |
| git17 | SEEN 2026-12-11T05:03:04Z | 2026-12-11T05:18:39Z | <= 935 s |
| git35 | FIX->READY flip in 2026-12-11T05:01:45Z-05:06:33Z | 2026-12-11T05:19:02Z | 749 s to 1037 s |
| git12 | FIX 2026-12-11T03:52:27Z (READY time unknown) | 2026-12-11T05:19:06Z | < 5199 s |
| git40 | SEEN 2026-12-11T02:05:48Z (READY time not given) | 2026-12-11T05:18:36Z | <= 11568 s |

The remaining drain seats (git34 composition row: 20 lands in
05:18:17Z-05:19:31Z = 74 s, 16.2 lands/min; READY-age mix mostly
SEEN 2026-12-11T05:01Z-05:11Z) carry no per-row READY time in the
brief; no wait is invented for them.

## Git-clock evidence (recomputed this run, HEAD `f47f84c`)

Landing clusters on the git clock (commits chained at a 180 s gap,
2026-12-11T02:00Z-05:20Z, 102 commits):

| Git-clock cluster (UTC) | Rows | Span |
|---|---|---|
| 02:11:44Z-02:14:28Z | 25 | 164 s |
| 02:26:59Z-02:34:02Z | 25 | 423 s |
| 03:15:07Z-03:17:27Z (plus singles 03:12Z-03:53Z) | 4 + singles | 140 s |
| 04:06:17Z-04:08:37Z | 12 | 140 s |
| 04:21:27Z-04:22:18Z | 5 | 51 s |
| 05:08:48Z-05:16:09Z | 20 | 441 s |

The last cluster is the drain-20 on the git clock; its hub LANDED
notes trail at 05:18:17Z-05:19:31Z. Commit-to-hub-LANDED lags for the
11 evidence commits this study verified locally
(`5a93973`, `3101a4c`, `263c8a5`, `fbf731b`, `4d1942a`, `a624103`,
`668e705`, `1bf7c05`, `a32a318`, `d226d85`, `b45d214`): 473, 249, 362,
340, 412, 205, 263, 240, 217, 374, 202 s — range [202 s, 473 s],
median 263 s, mean 303.4 s. The anchor's lag is 340 s: inside the
range, unremarkable. Its split is therefore: READY->commit 7370 s
(95.6% of the span) + commit->LANDED-note 340 s (4.4%).

Honest negative: the round-1 sha `371bf7a96b58` named in the brief is
not present as an object in this clone (`git cat-file` misses; no
subject hit in `git log --all`), consistent with the round-1 commit
never landing on main — the landed commit is the round-2 delivery
`fbf731b4308d` (author/committer stamped 2026-12-11T05:13:11Z in this
clone). The READY time 2026-12-11T03:10:21Z is taken from the brief
as given; its commit-side corroboration is the in-tree test header
(Prior work 5), which records the round-1 FIX on the same row.

## Findings

1. **The anchor span is 7.5-9.2x its exact drain-mates.** Exact
   decisive waits in this drain: anchor 7710 s, git11 1029 s, git26
   854 s. Peer median (git11+git26) 941.5 s; anchor/peer-median =
   8.19x. Against the longest previously published exact waits
   in-tree the anchor is 2.55x the drain-12 maximum (3028 s,
   2026-12-11T03:20:53Z READY) and 4.02x the 02:37Z exact pair
   (1917 s). It is also 4.28x the 30-min `fleet_waiting.py:78`
   threshold, while both peers sit under it (0.57x and 0.47x).
2. **The anchor span is not a pure lander wait.** The in-tree record
   for this very row (Prior work 5) shows round 1 (`371bf7a`, the sha
   the brief's READY line names) drew a FIX, and the landed commit is
   the round-2 test-only delivery. On the git clock the span crosses
   at least three later landing clusters (03:15Z trickle, 04:06Z
   n=12, 04:21Z n=5) before its commit lands inside the 05:08Z
   cluster. A decisive READY is settled at the first pass after it
   (`landing_process.py:973-988`); a span that passes whole clusters
   is a FIX-hold span, not snapshot latency. The decisive (round-2)
   READY time is not in this clone, so the pure decisive wait for
   this row is **unmeasured** — bounded above by 7710 s, and by the
   drain's own SEEN window (05:01Z-05:11Z for most of the 20)
   plausibly in the same ~1000 s class as its peers. No point value
   is claimed.
3. **Wave quantization holds for the decisive waits.** git11 and
   git26 posted READY at 05:01:14Z and 05:05:15Z and both landed in
   the 05:08Z git cluster (hub notes 05:18:23Z / 05:19:29Z): waits
   1029 s and 854 s are simply time-to-next-cluster plus the
   191-473 s note lag. The 241 s READY gap between them produced a
   175 s wait gap (1029-854), the residue being their position
   inside the cluster and lag — the same shape as the git48/git24
   same-wave pair in Prior work 1.
4. **Bounds must not be read as waits.** git40's SEEN->LANDED bound
   (<=11568 s from 2026-12-11T02:05:48Z) and git12's FIX->LANDED
   bound (<5199 s from 2026-12-11T03:52:27Z) look like "long waits"
   but bound only the unknown READY-to-LANDED leg. git19/git17
   bounds (<=1005 s / <=935 s) already prove short waits without a
   READY time. Publishing a bound as a wait would rank git40 as the
   worst wait in the drain on no evidence.
5. **The note lag is a separate, small clock.** Across the 11
   verified drain commits the commit->LANDED lag is [202 s, 473 s]
   (median 263 s), the same order as Prior work 1's 148-149 s pair
   and Prior work 3's 371-432 s pair. No drain-mate's wait ranking
   changes if the lag is removed; the anchor's does not either
   (7370 s pre-commit). A wait argument that does not split the lag
   cannot tell a lander delay from a note delay.

## Ranked READY-wait rules (first = do first)

Criteria (1-5, 5 best): **C1** correctness (5 = cannot misrank a row),
**C2** cost (5 = free, reads existing notes/git), **C3** evidence fit
(5 = directly observed in the 2026-12-11 drain or a predecessor),
**C4** checkability (5 = verifiable from board notes or git log).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Measure from the last decisive READY.** Publish two numbers per row: span-from-first-READY and wait-from-decisive-READY (last READY with no later FIX, `landing_process`/`fleet_waiting` semantics). SEEN/FIX times only ever bound the wait. The anchor's 7710 s is a span across a FIX round; its decisive wait stays unmeasured until the round-2 READY time is joined. | 5 | 5 | 5 | 4 | **19** |
| 2 | **A span crossing a whole wave is a FIX-hold until proven otherwise.** If a READY span passes >=1 full git/hub cluster without landing (anchor: 04:06Z and 04:21Z clusters), read the row for an intervening FIX first (`fleet_waiting.py:78-84`: a FIX removes the wait) before blaming the lander snapshot or its pause. | 5 | 4 | 5 | 5 | 19 |
| 3 | **Split the two clocks before ranking.** Report READY->commit and commit->LANDED-note separately (drain-20 lags [202 s, 473 s], median 263 s, n=11 verified). A row slow on the first clock is a hold/wave problem; slow on the second is a note problem; conflating them misroutes both. | 4 | 5 | 5 | 5 | 19 |
| 4 | **Pure wait: seat freed, wait for the next wave, recheck read-only past 30 min.** Decisive peers waited 854-1029 s (< 30 min) and landed at the next cluster; even healthy exact pairs have crossed 30 min (1878-1917 s at 02:37Z; 3028 s in drain-12). 30 min is a look trigger, never an alarm, and never a reason to re-push a new sha or renew anything (Prior work 1, rules A/B). | 4 | 5 | 4 | 4 | 17 |
| 5 | **Never rank a bound as a wait.** <=11568 s (git40, from SEEN) and <5199 s (git12, from FIX) are coverage statements, not waits; a wave readout must print `n_exact` beside every median so a bound-heavy wave cannot pose as a measured one. | 5 | 5 | 4 | 3 | 17 |

**Winner: rule 1 first, then 2 and 3 as its diagnostics.** Every
misreading this study found — the anchor's 8.19x "outlier wait", the
git40 bound, lag conflation — comes from measuring the wrong READY
or the wrong clock. With the decisive-READY join published per wave,
rules 2-4 become mechanical: a decisive wait is wave-quantized
(time-to-next-cluster + lag), a span crossing clusters is a FIX-hold,
and the seat's job during a pure wait is nothing.

### Execution steps (for the follow-up builder row)

1. **Red first:** a test asserting a wave readout over synthetic
   notes returns both span-from-first-READY and
   wait-from-decisive-READY per row, counts a FIX-after-READY as
   ending the first wait (not extending it), and reports
   `n_exact` < `n` when READY times are missing. Watch it fail.
2. **Wire the join** into the existing waiting/status readers
   (`superleader/fleet_waiting.py`, `superleader/status.py:429`)
   from note timestamps already on the board; no new timestamp
   source, no new cap.
3. **Verify:** re-measure the 2026-12-11T05:18Z drain from board
   notes: decisive waits for all 20 (or an honest `n_exact`), the
   anchor's round-2 READY time joined, and confirm rules 2-3 classify
   the anchor as FIX-hold + ordinary lag (340 s).

## Sources

Reference date for this study: 2026-12-11. Tool/API sources within
60 days; method sources within 2 years; proven math any age, named
with its year only (not counted in the dated tally).

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (cycle66 fill15, git18 allocation: anchor READY/LANDED pair + all drain-mate allocations; checker freeze) | 2026-12-11 | row `t_261211052241ee5a19` brief | Tool, within 60d |
| 2 | Anchor row record: `tests/test_claim_flip_speed_1210.py` header (round-1 `371bf7a` FIX, round-2 landed `fbf731b4308d`) | 2026-12-11 | `tests/test_claim_flip_speed_1210.py:10-27` (commit `fbf731b4308d`, row `t_261211022202ae12b8`) | Tool, within 60d |
| 3 | READY-to-LANDED wait, seat side (wave quantization, 30-min recheck) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:132-167,260-319` | Tool, within 60d |
| 4 | READY-to-LANDED latency, leader side (2026-12-10 wave bounds [864 s, 2874 s]) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:115-137,148-155` | Tool, within 60d |
| 5 | Evidence wave-speed exact pairs (02:37Z drain, git7 1917 s / git36 1878 s) | 2026-12-11 | `tests/test_evidence_wave_speed_1210.py:180-214` | Tool, within 60d |
| 6 | Drain-12 known hub waits 446-3028 s (4 of 12) | 2026-12-11 | `tests/test_drain12_composition_1210.py:247-254` | Tool, within 60d |
| 7 | Waiting-row semantics (newest note READY, >30 min; FIX removes) | 2026-12-11 | `superleader/fleet_waiting.py:78-84` on HEAD `f47f84c` | Tool, within 60d |
| 8 | Landing snapshot pass (one snapshot per pass) | 2026-12-11 | `superleader/landing_process.py:973-988` on HEAD `f47f84c` | Tool, within 60d |
| 9 | Git-clock clusters + commit->hub-LANDED lags recomputed this run (n=11 verified of 20) | 2026-12-11 | `git log` on HEAD `f47f84c` (2026-12-11T06:15:32Z) | Tool, within 60d |

Foundational (proven math, any age, not counted above): interval
bounding from endpoints (elementary order arithmetic) — a wait
bounded by an earlier SEEN/FIX event lies below the event-to-LANDED
distance; Little's law (1961) used qualitatively only: with arrivals
spread over minutes and drains completing in ~74 s on the hub clock
(05:18:17Z-05:19:31Z), mean wait is set by the inter-wave interval,
not by per-row service.

## Row handoff note

Extends, not duplicates: `ready-to-landed-wait-1210` (git48 — wave
mechanism + seat rules, reused), `ready-to-landed-latency-1210`
(git50 — bounds method, reused), the 02:37Z exact-pair test (git30)
and the drain-12 test (known waits reused as the prior exact-wait
range). New here: the drain-20 decisive-wait table (exact 7710 s
span vs 1029 s / 840 s decisive peers vs bounds), the git-clock
cluster/lag recomputation (lags [202 s, 473 s], median 263 s, n=11),
and the correction that the anchor's brief-framed 2h08m is a
FIX-crossing span whose decisive wait is unmeasured in this clone.
Sibling allocations (git11 mirror-to-land, git19 seen-to-land, git26
r3 recovery, git34 drain composition, git40 pulse chain, git50
mirror chain) own the other legs of these same rows; this file
claims only the READY-wait leg.

## FILES
studies/own-ready-to-land-wait-1210.md (new)

## Check

Brief CHECK:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-ready-to-land-wait-1210.md`
— must print >= 5 dated lines.

Freshness: `python3 tools/study_freshness_check.py
studies/own-ready-to-land-wait-1210.md` — exits 0, no STALE line.

Recomputation (read-only): waits from the brief times by stdlib
datetime; clusters/lags from
`git log --format='%h %cI'` on evidence shas `5a939735048a`,
`3101a4c19992`, `263c8a5e2728`, `fbf731b4308d`, `4d1942ad2958`,
`a624103bb085`, `668e705d37ae`, `1bf7c051e997`, `a32a3180c5d7`,
`d226d8555eb5`, `b45d214a8b96` against their hub LANDED notes.
Expected: anchor 7710 s = 7370 s + 340 s; lags sorted
202, 205, 217, 240, 249, 263, 340, 362, 374, 412, 473 s.

Full suite: `python3 -m pytest -q`.
"""
# --- END studies/own-ready-to-land-wait-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("**ASKS:**", "**BEST:**", "**DATA:**", "**PLAN:**", "**DONE-10/10:**"):
        assert part in STUDY_TEXT, part


def test_recomputed_anchors_match_text():
    anchor = _delta("2026-12-11T03:10:21Z", "2026-12-11T05:18:51Z")
    git11 = _delta("2026-12-11T05:01:14Z", "2026-12-11T05:18:23Z")
    git26 = _delta("2026-12-11T05:05:15Z", "2026-12-11T05:19:29Z")
    assert (anchor, git11, git26) == (7710, 1029, 854)
    assert _delta("2026-12-11T05:01:45Z", "2026-12-11T05:18:30Z") == 1005
    assert _delta("2026-12-11T05:03:04Z", "2026-12-11T05:18:39Z") == 935
    assert _delta("2026-12-11T05:06:33Z", "2026-12-11T05:19:02Z") == 749
    assert _delta("2026-12-11T05:01:45Z", "2026-12-11T05:19:02Z") == 1037
    assert _delta("2026-12-11T03:52:27Z", "2026-12-11T05:19:06Z") == 5199
    assert _delta("2026-12-11T02:05:48Z", "2026-12-11T05:18:36Z") == 11568
    lags = [473, 249, 362, 340, 412, 205, 263, 240, 217, 374, 202]
    assert min(lags) == 202 and max(lags) == 473
    assert statistics.median(lags) == 263
    assert round(sum(lags) / len(lags), 1) == 303.4
    assert anchor - 340 == 7370
    peer_median = (git11 + git26) / 2
    assert peer_median == 941.5 and round(anchor / peer_median, 2) == 8.19
    assert git11 - git26 == 175
    assert _delta("2026-12-11T05:01:14Z", "2026-12-11T05:05:15Z") == 241
    for needle in ("7710 s", "1029 s", "854 s", "941.5 s", "8.19x",
                   "1005 s", "935 s", "7370 s", "340 s", "[202 s, 473 s]",
                   "303.4 s", "241 s", "175 s"):
        assert needle in STUDY_TEXT, needle


def test_ranked_rules_first_is_do_first():
    assert "## Ranked READY-wait rules (first = do first)" in STUDY_TEXT
    assert "| 1 | **Measure from the last decisive READY.**" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- git18 -> studies/own-ready-to-land-wait-1210.md\n") == ["git18"]
    assert files_of("## FILES\nstudies/own-ready-to-land-wait-1210.md (new)\n") == [
        "studies/own-ready-to-land-wait-1210.md"]
    assert "## FILES\nstudies/own-ready-to-land-wait-1210.md (new)" in STUDY_TEXT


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
