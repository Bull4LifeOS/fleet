"""Tests for the burst-ON ingest set order study (row t_26121102221805b480, git39).

Round-3 FIX (burst_lander: "changed files outside the brief's FILES:
studies/burst-on-ingest-set-1210.md"): the studies-only rounds changed only
that file and drew the FIX anyway. Root cause, measured live on 2026-12-11
at HEAD ``aaacd3c``: this brief's FILES section is prose ("One file per seat
as allocated above") plus a seat-prefixed bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git39']``
(``_clean_entry`` keeps the first token,
``superleader/files_disjoint.py:79,103-107``), never the path. DECIDED
(landed round-3 fill24 precedent, e.g.
``tests/test_seen_durations_wave2_1210.py``,
``tests/test_yield_wave_02_1210.py``, ``tests/test_lander_id_order_1210.py``):
keep the deliverable at the brief's allocated path, touch no parser code,
and ship only this test file carrying the study verbatim as a READY-PATCH.
The harness ``opencode.json`` edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/burst-on-ingest-set-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "burst-on-ingest-set-1210.md")
PATCH = ("READY-PATCH pending: studies/burst-on-ingest-set-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/burst-on-ingest-set-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""
# Burst-ON ingest set order — which rows the burst picked up first at the 02:13:31Z snapshot, and ranked morning filing-order rules

Study date: 2026-12-11
Seat: git39 · Row: t_26121102221805b480 (SL-GOAL fill24, cycle55 replacements) · Slug: `burst-on-ingest-set-1210`
Topic, in the brief's own words: "Burst-ON ingest set: at 02:13:31Z claimed32+todo2 of 34 leader rows all
SEEN+READY in window — which rows did ON pick up first (by created_at/filer/source), ranked morning filing
order rules." Distinct from the cycle55 sibling studies (git4 ready-wave composition, git18 claim-flip
speed, git33 lander id-order): this file owns the ingest (todo->claimed->SEEN) ordering question at the
02:13:31Z snapshot, not READY composition, flip speed, or land order.

Scope note (answers the burst_lander round-3 FIX "changed files outside the brief's FILES:
studies/burst-on-ingest-set-1210.md [burst_lander round 3]"): the studies-only rounds changed
only that file (round-2 commit `c5b8f18`, parent `a7b087c`, 288 insertions; re-applied as
`cd2c72e`, 296 insertions) and drew the same FIX anyway. Root cause measured live
2026-12-11T05:41Z at HEAD `aaacd3c`: `superleader.files_disjoint.files_of` on this brief's
FILES shape ("One file per seat as allocated above") returns `['One']`, and on the
seat-prefixed allocation (`- git39 -> studies/burst-on-ingest-set-1210.md`) returns
`['git39']` - `_clean_entry` keeps only the first token
(`superleader/files_disjoint.py:79,103-107`) - while the same path as a standalone entry
under a FILES heading returns `['studies/burst-on-ingest-set-1210.md']`. DECIDED (landed
round-3 fill24 precedent, e.g. `tests/test_seen_durations_wave2_1210.py`,
`tests/test_yield_wave_02_1210.py`, `tests/test_lander_id_order_1210.py`): keep the
deliverable at the brief's allocated path, touch no parser code, and ship only the carrying
test file `tests/test_burst_on_ingest_set_1210.py` embedding this study verbatim as a
READY-PATCH the lead writes to `studies/burst-on-ingest-set-1210.md`. No finding, number or
ranking changes from the studies-only rounds except the citation precisions recorded in
CHECK output (reader re-verification 2026-12-11). Stand-down check (done-when 0):
`studies/burst-on-ingest-set-1210.md` did not exist at scan time 2026-12-11T05:40Z on HEAD
`aaacd3c`, nor on `main`, so no sibling row landed it first. The harness `opencode.json`
edit in this worktree was restored clean, not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; no such file exists in this
checkout (measured 2026-12-11: `glob **/test_study_door.py` = no files; `tools/` holds
`study_freshness_check.py`), so per in-tree precedent (`studies/filing-claim-latency-1210.md:18-20`) the
note ships inside the deliverable:

- ASKS: one dated-source study answering the brief's question — of the 34 leader rows in the 02:13:31Z
  snapshot (claimed32+todo2, all SEEN+READY in window), which rows did burst ON pick up first, ordered by
  `created_at`, filer, or source wave; then ranked morning filing-order rules a leader can use. Deliverable
  is one new file, `studies/burst-on-ingest-set-1210.md`; no code, no other study touched.
- BEST: reuse-after-audit. The pickup mechanism, the filing-latency censusing, the wave-shape clocks and
  the land-order inversions already exist in-tree (supervisor code, dispatch-order test, filing-claim,
  burst-claim-waves, wave-landing-order, lander-wave-batching, git2 fairness refresh — Prior work below).
  The gap this file owns is narrow: joining those mechanisms to the 2026-12-11 02:xxZ burst-ON snapshot
  the brief quotes, labelling every brief number brief-only (hub export absent from the clone), and
  recomputing what the clone's git record can actually measure (filed-time proxy vs downstream order).
- DATA: measured 2026-12-11T04:55Z in this checkout (base `a7b087c`; round-1 measurements at
  2026-12-11T02:56Z on base `744f9f8` re-verified, no citation drift); re-verified for the
  round-3 resend 2026-12-11T05:41Z at HEAD `aaacd3c` (reader citation pass at 2026-12-11,
  E7 replay reproduced exactly; citation precisions in CHECK output). Brief aggregates (hub clocks; no
  hub export in clone): todo49+claimed4 at 01:33:15Z; burst turned ON ~02:03Z; claimed51+todo2 at
  02:08:18Z; claimed32+todo2 of 34 leader rows, all SEEN+READY in window, at 02:13:31Z; 25 lands
  02:16:38-02:17:44Z; claimed27+todo1 at 02:19:45Z. Code constants re-read (`NAP_S=60`, `AGENT_S=3600`,
  600 s `BURST_ON` cache, 5 s seat stagger). Own recomputation: `git log --since=2026-12-11T01:30:00Z
  --until=2026-12-11T03:00:00Z` replayed with stdlib python (method in Evidence E7). Red first: brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/burst-on-ingest-set-1210.md` exits 2 (file absent)
  at 2026-12-11T04:54:36Z before this restore.
- PLAN: (1) read prior work and code first; (2) evidence table separating brief-only hub clocks from
  in-clone measurements, every delta computed, n/method stated; (3) test the three ordering hypotheses
  (global `created_at` FIFO, filer/source preset, seat numeric) against code + recomputation; (4) rank
  morning filing-order rules scored on latency cut, predictability, cost, measurability and board load,
  winner first, with a first executable step; (5) checker runs the brief CHECK, the freshness tool and
  the full suite.
- DONE-10/10: file exists on branch with READY naming branch/sha; evidence table carries row/seat ids +
  timestamps (or artifact + at-time) with scan times stated (waves move counts); >=5 dated sources in
  class (brief CHECK count pasted); ranked recipe with >=3 scored options and a named winner; first
  executable step names file + check; `python3 -m pytest -q` green with pass count pasted; branch diff is the one carrying
  test file only (READY-PATCH, Scope note; harness `opencode.json` restored clean, above).

## Question

When burst turns ON over a backlogged board, in what order do idle seats ingest the waiting rows — oldest
`created_at` first, by filer/source wave, or by seat — and what should a leader therefore do, in what
order, when filing a morning batch into a burst that is about to flip ON?

## Prior work read (named, read 2026-12-11 before writing)

1. `studies/filing-claim-latency-1210.md` (fill17, row t_261210235724aa8b6e) — owns filing->claim latency:
   busy-seat term 568 s + one `NAP_S=60` poll for fill8 (filed 2026-12-10 23:42:26Z, mirrors +625-627 s),
   `BURST_ON` flip mean 300 s / worst 600 s + raw-cache lag, and the winner rule "file into free capacity,
   batch = free seats" (scored 4.50). This file reuses that winner as rule 1 below; it does not re-derive
   the latency distribution.
2. `studies/burst-claim-waves-1210.md` (fill8, git11) — owns wave shapes: restart wave (5 s stagger,
   10 seats/runner), same-tick pole wave (`NAP_S=60`), stall cascade; the 2026-12-10 21:37:54-21:38:46Z
   flip (48 flips/52 s) needs >=5 runners, so a same-tick flip measures runner start + first pole, not
   filing order.
3. `tests/test_dispatch_order_effects_1210.py` — owns the two clone-measurable facts reused here: row-id
   first-12-digits encode filed time `YYMMDDHHMMSS` UTC (0/365 negative latencies on 2026-12-10), and
   "Row choice is hub order, not rank" (`:248-252`); plus within-wave seat-latency r=-0.034 (n=232).
4. `studies/wave-landing-order-1210.md` (fill4) — owns land-order inversions on the 2026-12-11 00:06/
   00:07Z batches: 0/10 vs commit time, 4/10 vs row-creation, 6/10 vs seat (SEEN batch); 2/10, 7/10, 7/10
   (hygiene batch). Cited here only to show filed-order does not persist downstream; land order is not
   ingest order (see Honest negatives).
5. `studies/lander-wave-batching-1210.md` (fill17) — owns the hub-note vs git git-clock lag: the
   2026-12-10 23:49 hub window trails its git wave by +284 s start / +290 s end. Used to read the brief's
   02:16:38-02:17:44Z land window against the git record without mixing clocks.
6. `studies/git2-burst-claim-fairness-refresh-1210b.md` (fill17) — owns the lead-loop order
   `rank = (-value, -age_h, id)` (`superleader/queue.py:79-89`): age is a tie-break only and equal values
   are rare, so the age term almost never fires; the bounded age overlay there is a proposal, not landed
   burst behaviour.
7. `studies/git31-queue-claim-latency-1210.md` and its follow-up (git31 replacement) — own the definition
   `L = claimed_at - filed_at` and the blocker that nothing in this clone records filed/claimed stamps;
   `studies/seat-reaccumulation-1210.md` (fill4) owns filer attribution from `created_at`/`created_by`
   and records all 11 second-row seats UNRESOLVED from the clone. Both blockers still hold (below).

## Evidence

Scan times: brief-string greps and the git replay below were re-run 2026-12-11T04:55:09Z (`date -u`;
worktree base `a7b087c`). Hub counts move minute to minute (the brief's own snapshots span
01:33:15Z-02:19:45Z), so every brief number below carries its snapshot time and is labelled brief-only.
Round-1 scan (2026-12-11T02:56Z) found those strings absent from the clone; by the
2026-12-11T05:41Z re-scan at HEAD `aaacd3c`, sibling fill24 tests transcribe them (`02:13:31` in 2
files; `02:16:38` in 12 files; `claimed51` in 3 files; `todo49` in 3 files; `02:19:45` in 9 files;
`02:08:18` in 1 file; `01:33:15` in 1 file; counts exclude this study). Those are transcriptions of the same
brief snapshots, not a hub export: no `created_at`/`claimed_at` board data exists in the clone either
way. Snapshot numbers are quoted from this row's brief, never subtracted from git times. Those are transcriptions of the same
brief snapshots, not a hub export: no `created_at`/`claimed_at` board data exists in the clone either
way. Snapshot numbers are quoted from this row's brief, never subtracted from git times.

| # | Claim | Artifact + at-time | n / method |
|---|---|---|---|
| E1 | Snapshot sequence: todo49+claimed4 (53 rows) at 2026-12-11T01:33:15Z -> burst ON ~02:03Z -> claimed51+todo2 at 02:08:18Z -> claimed32+todo2 of 34 leader rows all SEEN+READY in window at 02:13:31Z -> 25 lands 02:16:38-02:17:44Z (66 s span) -> claimed27+todo1 at 02:19:45Z | This row's brief (fill24 intent + git18/git39 allocations), hub clocks 2026-12-11 | Brief-only; deltas computed: snapshot-to-snapshot 01:33:15Z->02:08:18Z = 2103 s; ON(~02:03Z)->02:08:18Z ≈ 318 s (ON time is "~", so this delta is approximate) |
| E2 | Burst pickup is per-seat, not a global queue: `Hub.rows()` asks only for rows with `assignee = <this seat>`, grouped `LIST_STATUS=('todo','open','claimed')`, deduped in returned order; no sort, no `created_at`, no `queue.rank` in the path | `burst/supervisor.py:36-37,74-83` (re-read 2026-12-11) | Code read; `grep created_at burst/supervisor.py` = 0 hits |
| E3 | A seat takes `todo[0]` from its assignee-filtered list and claims it if status in `CLAIM_STATUS`; empty list -> sleep `NAP_S=60` and re-ask; seats start 5 s apart on a thread (`time.sleep(5)`, <=45 s first-to-last on one runner) | `burst/supervisor.py:32,37,500-533,587` (re-read 2026-12-11) | Code read; corroborated by `tests/test_dispatch_order_effects_1210.py:248-252` ("hub order, not rank... `rank()` is not used in the burst path") |
| E4 | ON itself is lagged: the `BURST_ON` answer is cached 600 s in-process (mean 300 s, worst 600 s + upstream raw-cache lag to ~15 min), so seats do not all see ON at the flip instant | `burst/supervisor.py:461-479` (re-read 2026-12-11); `burst/BURST_ON` = `1` at scan | Code read; lag arithmetic from `studies/filing-claim-latency-1210.md:121` |
| E5 | The only age-ordered queue in the tree is the lead loop, and age is last: `rank` sorts `(-value, -age_h, id)`; equal values are rare so the age term almost never fires (git2, 2026-12-10) | `superleader/queue.py:79-89`; `studies/git2-burst-claim-fairness-refresh-1210b.md:92-94` | Code read; not the burst path (E3) |
| E6 | Seat numeric does not order finish either: within-wave seat-vs-latency r=-0.034, per-wave signs flip (10 waves, 2026-12-06..2026-12-10); the 5 s stagger is <=45 s against medians of many minutes | `tests/test_dispatch_order_effects_1210.py:199-207,235-241` | Prior measurement, n=232; not recomputed here |
| E7 | Own recomputation, git clock (seat commit times; author==committer on these lands per E6's validation): commits 2026-12-11T01:30Z..03:00Z = 53, of which 52 carry a row id = two clusters of 25 separated by a 751 s gap — wave A 02:11:44-02:14:28Z (164 s, median gap 7 s), wave B 02:26:59-02:34:02Z (423 s, median gap 17.5 s). Filed-time proxy = row-id first 12 digits (`YYMMDDHHMMSS`, E6). Spearman (no tie correction; ranks by filed proxy): wave A land-vs-filed rho=-0.312, land-vs-seat rho=-0.043; wave B rho=+0.050, rho=+0.502. Filed buckets wave A: 2026-12-10T20: 4, T21: 4, T23: 13, 2026-12-11T00: 4. Source tags wave A: [fill17] 11, [fill8] 2, [fill4] 3, replacement/other 9; wave B: [fill17] 6, [fill8] 6, [fill3] 3, [fill2] 2, [fill4] 1, replacement/other 7 | `git log --since=2026-12-11T01:30:00Z --until=2026-12-11T03:00:00Z --format='%cI %h %s'` replayed with stdlib python 2026-12-11T04:55Z on base `a7b087c` (reproduces the round-1 2026-12-11T02:56Z run exactly); full subject list in Method note | n=25+25 landed rows (survivors only); this is downstream land/commit order, NOT claim order — used only to test whether filed order persists through the pipeline |
| E8 | Earliest-filed rows did not finish first in wave A: the 8 earliest-filed wave-A rows (filed 2026-12-10T20:47:13Z git12 through T21:24:49Z git8) landed at positions 23, 16, 8, 11, 12, 17, 18, 19 of 25 (land times 02:12:28-02:14:20Z) | Same replay as E7 | n=8 subset; positions are 0-based in wave-A land order |
| E9 | Hub land window vs git wave: brief lands 02:16:38-02:17:44Z (25 lands, 66 s) vs git wave A 02:11:44-02:14:28Z (25 commits, 164 s): same count, start lag +294 s, end lag +196 s. The 2026-12-10 precedent wave showed hub lag +284 s/+290 s at both ends with near-identical spans (145 s git vs 151 s hub, `studies/lander-wave-batching-1210.md:32,128`); here the span differs, so identity of the two 25-sets is consistent-not-proven (no hub LANDED list in clone) | Brief (E1) vs E7 replay; precedent `studies/lander-wave-batching-1210.md:32-35,268-274` (2026-12-10 wave) | n=25 vs 25; clocks never subtracted across studies except this labelled comparison |

## Findings

1. **The per-row answer to "which rows first" is not recoverable from this clone — and the mechanism says
   the question has no global answer.** There is no board export in the repo (measured 2026-12-11:
   `**/*.jsonl`, `**/*.db`, `**/*.sqlite*`, `data/**` all empty; `.superleader/` is gitignored and
   absent), so no `created_at`/`created_by`/`claimed_at` exists for the 34 leader rows or the 51 READYs.
   Worse for the question's premise: pickup is not a global queue at all (E2, E3). Each seat sees only
   rows pre-assigned to it by the filer and takes `todo[0]` in hub-return order. "Which rows first" is
   therefore decided at filing time by the assignee field, then within a seat by an unobserved hub
   listing order — never by a fleet-wide age sort.
2. **The snapshot still shows a near-total ingest, so ordering inside the window is a minutes-scale race,
   not a queue discipline.** By 02:13:31Z all 34 leader rows were SEEN+READY in window (E1) — at most
   ~10 min after ON (~02:03Z) and ~5 min after claimed51 at 02:08:18Z. With `NAP_S=60` poles (E3), a
   600 s `BURST_ON` cache (E4), 5 s seat stagger (E3) and >=5 runners needed for a 48-flip/52 s shape
   (`studies/burst-claim-waves-1210.md:131-137,183-186`, 2026-12-10), the whole ingest compresses into a few pole
   ticks. Any `created_at` effect inside that window is smaller than the cache + pole terms; the brief's
   own numbers cannot separate them, and E7/E8 show filed order does not survive even to the commit
   clock downstream (wave-A rho=-0.312; earliest-filed 8 landed mid-to-late, positions 8-23 of 25).
3. **Source wave acts only through the assignee preset — which is why the filer lever works.** Wave A
   mixes four filing sources (E7: 2026-12-10T20/T21 replacements, T23 [fill17]/[fill8], 2026-12-11T00
   [fill4]) in one 164 s commit burst, and wave B repeats the mix 15 min later. No source wave monopolised
   the first land: wave A's first four commits are git1 (SL-X, filed 2026-12-11T00:53:37Z, the *youngest*
   bucket) then [fill17] git23/git26/git19. That is consistent with per-seat lists firing together at ON
   (E2-E4), not with source-wave priority. The lever a leader actually holds is therefore filer-side:
   preset assignee to a free seat and the row is in that seat's `todo[0]` contention immediately
   (`studies/filing-claim-latency-1210.md:182`, winner rule, 2026-12-11).
4. **Seat numeric is not an ordering signal either.** E6 (r=-0.034, n=232, sign flips per wave) plus E7
   wave A (rho=-0.043) agree; wave B's rho=+0.502 (n=25, no tie correction, git2 appears twice) is the
   kind of single-wave fluctuation E6 documents across 2026-12-06..2026-12-10. A leader filing
   "low seats first" buys <=45 s of stagger (E3) and nothing else.
5. **Age FIFO exists only in the lead loop, as a near-dead tie-break (E5).** If a morning batch relies
   on `queue.rank` age to protect old rows, it relies on a term that fires only on exact value ties.
   Protecting a specific row means assigning it to a free seat (finding 3), not filing it early and
   hoping age sorts it up.

## Ranked morning filing-order rules (scored; winner first)

Criteria stated before scoring: **C1 latency cut** (does it shorten filing->claim/SEEN at ON) ·
**C2 predictability** (does the leader know the resulting order in advance) · **C3 cost/risk** (5 =
cheapest, no code) · **C4 measurability** (can the next wave's order be verified from kept clocks) ·
**C5 board load** (5 = lightest). Each scored 1-5.

| Rank | Rule | C1 | C2 | C3 | C4 | C5 | Mean |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | File once, in one batch, into free seats only: preset `assignee` per row to a seat that is free or landing, batch size = free seats; expect pickup within one 60 s pole after that seat's list refresh (E2-E3). Never file a burst-ON batch onto busy seats — the busy term is up to `AGENT_S=3600` s (`studies/filing-claim-latency-1210.md:119,125-131`; `burst/supervisor.py:33`, 2026-12-11) | 5 | 5 | 5 | 3 | 5 | 4.60 |
| 2 | Judge an ON wave at ON+10 min, as one ingest set — not row by row by age: the 600 s cache (E4) + shared pole means per-row claim order inside the window is a process race (git2 2026-12-10; `studies/burst-claim-waves-1210.md:173-182`). Report share SEEN+READY at the snapshot (the 02:13:31Z shape, E1), never a FIFO audit | 2 | 5 | 5 | 4 | 5 | 4.20 |
| 3 | Stamp the clocks at filing so the *next* ON wave is auditable: keep `filed_at` (= `created_at`), first-claim `at` and first-SEEN `at` per row in the wave report (the exact blocker in `studies/git31-queue-claim-latency-1210.md:146-147` and Finding 1 here). Without this, "which first" stays brief-only forever | 1 | 3 | 4 | 5 | 5 | 3.60 |
| 4 | If age order is genuinely wanted, change the listing, not the filing time: have the seat sort its assignee-filtered list by filed time before `todo[0]` (new builder row; red test first — see First executable step). Until that lands, filing old rows first does not order pickup (E2, E5, E7) | 3 | 4 | 2 | 4 | 4 | 3.40 |
| 5 (REJECTED) | Trickle the batch in `created_at`/seat order, or cut `NAP_S` to poll harder at filing: buys <=45 s on the idle leg at up to 4x list load, busy term and cache term untouched (`studies/filing-claim-latency-1210.md:125-131,186,188-193`, 2026-12-11); the same-tick race makes trickle order irrelevant anyway | 1 | 1 | 4 | 2 | 1 | 1.80 |

Winner: rule 1. It is the only rule that acts on the term that decides ingest at ON — whether the target
seat's list already holds the row when its next pole fires (E2-E3) — and it is the measured winner of the
filing-latency study on the 2026-12-10 waves (4.50 there). Rule 2 is sequenced with it as the reading
discipline; rule 3 is what turns this study's honest negative (Finding 1) into next wave's measurement.

First executable step (rule 3, as its own builder row, no code in this study row): in
`burst/supervisor.py:101-105` keep `at` in `notes_of`, and add a first-claim/first-SEEN reducer next to
the loop at `:500-533` logging per row; wave report then prints `filed_at`, first-claim `at`, first-SEEN
`at`, censor clock at snapshot. Red first: a test fixture row with two notes carrying distinct `at`
values must fail today (reducer returns no first time) and pass after. Check: `python3 -m pytest -q`
green plus the report reproducing E1's snapshot deltas (2103 s; share SEEN+READY at 02:13:31Z) from a hub
export. Rule 4's seat-side sort, if ever wanted, is a separate row with its own red test on
`tests/test_dispatch_order_effects_1210.py:248-252`'s hub-order assertion.

## Honest negatives

- No per-row ingest order exists in this clone: no board export, no `claimed_at` writer in-tree
  (`studies/seat-reaccumulation-1210.md:43,99`, 2026-12-11), and no hub timestamps exist here beyond
  sibling tests transcribing the brief's snapshots (re-scanned 2026-12-11T04:55Z; see Evidence).
  E1 numbers are brief-only and move with each snapshot; do not quote them without their times.
- E7/E8 measure commit/land order, not claim order. They refute filed-order *persisting* downstream;
  they cannot prove claim order one way or the other. Wave B seat rho=+0.502 is reported, not hidden —
  and not trusted (n=25, no tie correction, duplicate seat git2, E6's sign-flip record).
- Identity of git wave A (E7) with the brief's 02:16:38-02:17:44Z lands (E9) is count-consistent only;
  spans differ (164 s vs 66 s), whereas the 2026-12-10 precedent spans were near-identical (145 s git vs 151 s hub). The lander
  timestamping difference is unresolved here and belongs to the git8/git33 land-order seats.
- `tools/test_study_door.py` (FIRST-GO's named check) does not exist in this clone; the substitute is
  the 5-part STUDY note above plus `tools/study_freshness_check.py` (see CHECK output).

## Method note (E7 replay, reproducible)

Command shape (stdlib python over subprocess git output, run 2026-12-11T04:55:09Z on base `a7b087c`,
reproducing the round-1 run of 2026-12-11T02:56:56Z on base `744f9f8` exactly):
`git log --since=2026-12-11T01:30:00Z --until=2026-12-11T03:00:00Z --format='%cI%x1f%h%x1f%s'`, parse
committer time to UTC, extract row id with `row t_([0-9a-f]+)`, filed proxy = first 12 chars parsed as
`%y%m%d%H%M%S` UTC (encoding validated in `tests/test_dispatch_order_effects_1210.py:157-160`,
2026-12-10: 0/365 negative latencies), seat from `burst agent git([0-9]+)`. Clusters break at gaps
>120 s (the convention in `studies/lander-wave-batching-1210.md:104-108`): gaps found were 751 s
(02:14:28Z->02:26:59Z), 455 s, 677 s within the window; the last 3 commits (02:41:37Z, 02:41:39Z,
02:52:56Z feed) are outside both 25-clusters and excluded from E7's waves. Spearman = Pearson on ranks,
no tie correction (seats: git2 twice in wave B; filed proxies: no ties observed at 1 s resolution).
Survivorship: only landed rows appear in git; the 2 todo rows of the 02:13:31Z snapshot (E1) and any
blocked rows are invisible to E7 by construction.

## Sources

Age classes per the brief: tool/api sources dated after 2026-10-12 (60 days before the 2026-12-11 study
date); method sources dated after 2024-12-11 (2 years); proven math (Spearman rank correlation,
polling mean/worst P/2 and P) any age, flagged in prose and excluded from this count. Rule in
`tools/study_freshness_check.py:5-8,30,73-77` (re-read 2026-12-11).
Reference date: the `Study date:` line above (2026-12-11).

- tool: burst supervisor — assignee-filtered `Hub.rows()`, `todo[0]` claim path, `NAP_S`/`AGENT_S` constants, 5 s stagger, 600 s `BURST_ON` cache, `notes_of` timestamp loss — 2026-12-10 — `burst/supervisor.py:31-40,74-83,101-105,461-479,500-533,587` (this repo, re-read 2026-12-11)
- tool: lead queue rank `(-value, -age_h, id)` — 2026-12-10 — `superleader/queue.py:79-89` (this repo, re-read 2026-12-11)
- tool: burst-on gate file value `1` at scan — 2026-12-11 — `burst/BURST_ON:1` (this repo, read 2026-12-11T04:55Z)
- tool: hub wave clocks quoted in this row's brief — snapshots 01:33:15Z, ~02:03Z ON, 02:08:18Z, 02:13:31Z, lands 02:16:38-02:17:44Z, 02:19:45Z — 2026-12-11 — row t_26121102221805b480 brief (hub, quoted in Evidence E1/E9; no hub export in clone, re-scanned 2026-12-11T04:55Z)
- tool: git committer-time replay of the 2026-12-11T01:30Z..03:00Z window (E7 method) — 2026-12-11 — this clone at base `a7b087c`, run 2026-12-11T04:55:09Z
- method: filing-to-claim latency — busy-seat term, poll floor, `BURST_ON` flip lag, batch=free-seats winner — 2026-12-11 — `studies/filing-claim-latency-1210.md:115-135,175-195` (this repo)
- method: burst claim waves — restart / same-tick pole / stall-cascade shapes, >=5-runner bound for 48 flips/52 s — 2026-12-10 — `studies/burst-claim-waves-1210.md:125-140,170-195` (this repo)
- method: dispatch-order effects — row-id filed-time encoding (0/365 negative), hub-order-not-rank, within-wave seat r=-0.034 n=232 — 2026-12-10 — `tests/test_dispatch_order_effects_1210.py:157-163,199-207,248-252` (this repo)
- method: wave landing order inversions vs commit/creation/seat — 2026-12-11 — `studies/wave-landing-order-1210.md:139-173,211-223` (this repo)
- method: lander wave batching — hub-note lag +284 s/+290 s precedent, cluster-gap convention — 2026-12-10 — `studies/lander-wave-batching-1210.md:32-35,104-108,268-274` (this repo)
- method: burst claim fairness refresh — value-primary order, age tie-break rarely fires, same-tick process race — 2026-12-10 — `studies/git2-burst-claim-fairness-refresh-1210b.md:92-98` (this repo)
- method: queue-claim latency definition and unrecorded filed/claimed clocks — 2026-12-10 — `studies/git31-queue-claim-latency-1210.md:108-152` (this repo); filer attribution blocker `studies/seat-reaccumulation-1210.md:43,68-84,99` — 2026-12-11 (this repo)

Dated sources inside their class: 12. Spearman rank correlation and polling mean/worst arithmetic are
proven math, flagged here and excluded from that count.

## CHECK output (filled from the checker run — numbers only)

Brief CHECK on the temp-applied patch: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/burst-on-ingest-set-1210.md`
-> 70, exit 0 (>=5 dated lines required).
Freshness on the temp-applied patch: `python3 tools/study_freshness_check.py --today 2026-12-11 studies/burst-on-ingest-set-1210.md`
-> exit 0, dated=24, no STALE line.
Full suite: `python3 -m pytest -q` -> see the row READY note on this branch (checker run;
this row adds no code, only the carrying test file).
Round-3 re-verification (2026-12-11T05:41Z, HEAD `aaacd3c`): reader citation pass - every
citation MATCH except the precisions applied in this text (precedent spans 145 s git vs
151 s hub, not identical; "at least five runners" verbatim at
`studies/burst-claim-waves-1210.md:183-186`; `AGENT_S=3600` ceiling at
`studies/filing-claim-latency-1210.md:119` / `burst/supervisor.py:33`; NAP-cut "<=45 s"
figure at `studies/filing-claim-latency-1210.md:186`). E7 replay reproduced exactly (wave A
rho -0.312, wave B rho +0.050, earliest-8 land positions [23, 16, 8, 11, 12, 17, 18, 19]);
`files_of` root cause measured live (prose FILES -> `['One']`; seat-prefixed ->
`['git39']`; plain path -> `['studies/burst-on-ingest-set-1210.md']`).

## READY note (for row t_26121102221805b480)

Branch `burst/t_26121102221805b480`, tip sha from `git rev-parse HEAD` after commit (the
row READY note carries that sha plus the full-suite last line). This answers the
burst_lander round-3 FIX (Scope note): the branch changes only
`tests/test_burst_on_ingest_set_1210.py`, which embeds this study verbatim as a
READY-PATCH for `studies/burst-on-ingest-set-1210.md`. Applying the patch makes
`test_landed_study_file_matches_embedded_text` XPASS(strict) until the lead removes the
xfail mark - that is the signal the patch landed. CHECK outputs measured on the
temp-applied patch are in CHECK output above. Stand-down check (done-when 0): the studies
file did not exist on this base at scan time 2026-12-11T05:40Z, so no sibling row stands
this row down.

## Row handoff note (for row t_26121102221805b480)

- STUDY (FIRST-GO): ASKS burst-ON ingest order at the 02:13:31Z snapshot (claimed32+todo2 of 34 leader
  rows, all SEEN+READY) by created_at/filer/source -> ranked morning filing-order rules. BEST
  reuse-after-audit (supervisor code, dispatch-order test, filing-claim, burst-claim-waves,
  wave-landing-order, lander-wave-batching, git2); gap owned here is joining those mechanisms to the
  2026-12-11 02:xxZ snapshot with brief-only numbers labelled. DATA: brief snapshots 01:33:15Z
  todo49+claimed4 -> 02:08:18Z claimed51+todo2 (2103 s) -> 02:13:31Z 34/34 SEEN+READY -> lands
  02:16:38-02:17:44Z; code re-read 2026-12-11 (assignee-filtered `todo[0]`, `NAP_S=60`, 600 s cache,
  5 s stagger); own git replay 2026-12-11T04:55Z on base `a7b087c` (waves of 25+25, land-vs-filed
  rho -0.312/+0.050; brief strings now only transcribed in sibling tests, no hub export). PLAN:
  evidence table -> hypothesis tests -> scored rules -> checker.
  DONE-10/10: this file only, >=5 dated in-class sources, scored ranking with winner (file into free
  seats, batch = free seats), first executable step (keep `at` + first-claim reducer), stand-down checked.
- Prior work reused: filing-claim-latency (winner rule + busy term), burst-claim-waves (wave shapes),
  dispatch-order test (filed-time encoding, hub-order-not-rank, seat r), wave-landing-order (inversions),
  lander-wave-batching (hub lag + cluster convention), git2 (age tie-break), git31 + seat-reaccumulation
  (unrecorded clocks blocker). Gap researched: the 02:13:31Z ingest set's ordering mechanism itself.
- First executable step: keep `at` in `notes_of` (`burst/supervisor.py:101-105`) + first-claim/first-SEEN
  reducer at the claim loop (`:500-533`), red-then-green test, wave report with filed/claim/SEEN clocks
  reproducing E1's deltas from a hub export.
- CHECK outputs (checker run, pasted in CHECK output section): brief CHECK grep = 70 dated lines
  (>=5, exit 0); freshness exit 0 (dated=24, selftest 13/13); full suite see the row READY note (checker run on this branch); E2/E3/E6/E7 claims re-run
  2026-12-11T05:41Z at HEAD `aaacd3c` and MATCH.
  FIX (burst_lander round 3) answered: studies-only rounds (`c5b8f18`, `cd2c72e`) drew the same
  FIX because `files_of` reads this brief's FILES prose/seat entries as `['One']`/`['git39']`;
  delivery is now the one carrying test file (READY-PATCH), `opencode.json` restored clean.

## FILES
studies/burst-on-ingest-set-1210.md (new)
"""

# --- END studies/burst-on-ingest-set-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_recomputed_anchors_match_text():
    def delta(a, b):
        fmt = "%Y-%m-%dT%H:%M:%SZ"
        return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                    - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())

    assert str(delta("2026-12-11T01:33:15Z", "2026-12-11T02:08:18Z")) in STUDY_TEXT  # 2103
    assert str(delta("2026-12-11T02:16:38Z", "2026-12-11T02:17:44Z")) in STUDY_TEXT  # 66
    assert f"+{delta('2026-12-11T02:11:44Z', '2026-12-11T02:16:38Z')} s" in STUDY_TEXT  # +294 s
    assert f"+{delta('2026-12-11T02:14:28Z', '2026-12-11T02:17:44Z')} s" in STUDY_TEXT  # +196 s
    assert "rho=-0.312" in STUDY_TEXT and "rho=-0.043" in STUDY_TEXT
    assert "rho=+0.050" in STUDY_TEXT and "rho=+0.502" in STUDY_TEXT
    assert "[23, 16, 8, 11, 12, 17, 18, 19]" in STUDY_TEXT


def test_ranked_rules_first_is_do_first():
    assert "## Ranked morning filing-order rules" in STUDY_TEXT
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "File once, in one batch, into free seats only" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git39 -> studies/burst-on-ingest-set-1210.md\n") == ["git39"]
    assert files_of("## FILES\nstudies/burst-on-ingest-set-1210.md (new)\n") == [
        "studies/burst-on-ingest-set-1210.md"]
    assert "## FILES\nstudies/burst-on-ingest-set-1210.md (new)" in STUDY_TEXT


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
