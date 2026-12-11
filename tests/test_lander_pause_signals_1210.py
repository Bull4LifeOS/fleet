"""Tests for the lander pause signals study (row t_2612110246055ee73a, git34).

STUDY (written before the first edit this round, per FIRST-GO):
- ASKS: lander pause signals — hub gap 02:17:44Z -> 02:37:16Z with
  READY-last 27 standing at 02:34:30Z; what note/artifact evidence marks
  pause vs active; ranked leader pause detection. Answering the
  burst_lander round-2 FIX on this row.
- BEST: reuse-after-audit. The round-1 study text (commit ``e616410``,
  studies-file only, flagged again at round 2) is carried over with only:
  HEAD/window re-verification at ``a7b087c`` (own git replay: 52 commits
  02:00-02:45Z, clusters identical), the git-clock bridge from the landed
  git14 sibling (751 s git pause, not 1172 s), a Scope note answering the
  FIX, a standalone ``## FILES`` section, and delivery as a test-only
  READY-PATCH per the landed precedent (``tests/test_lander_drain_cadence_1210.py``
  git14, ``tests/test_evidence_wave_speed_1210.py`` git30).
- DATA: baseline HEAD ``a7b087c24aa0`` (2026-12-11). Measured root cause of
  the FIX (2026-12-11): ``files_of`` on this brief's FILES prose returns
  ``['One']`` and on the seat-prefixed allocation ``['git34']``
  (``superleader/files_disjoint.py`` first-token cleaning), never the path;
  a standalone ``## FILES`` path entry returns the path. Git-clock replay
  re-verified 2026-12-11: clusters 02:11:44-02:14:28Z (25, median gap 7.0s)
  and 02:26:59-02:34:02Z (25, median 17.5s); git pause 751s; hub pause
  1172s = 936 + 236, git pause 751 = 936 - 185.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchors recompute every interval/bridge from the stated endpoint lists
  and prove the files_of root cause; one ``xfail(strict=True)`` pin for the
  landed file; temp-apply the patch to run the brief CHECK + freshness,
  then remove it.
- DONE-10/10: diff vs base is this test file only (harness ``opencode.json``
  edit reverted, not committed); embedded study brief CHECK >=5 dated lines
  and sources >=5 when temp-applied; ranked detection winner first = do
  first; full suite green; landed-file pin xfails until the lead applies
  the patch.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/lander-pause-signals-1210.md [burst_lander round 2]"): the round-1
branch (``e616410``) changed only that study file, with standalone FILES
lines in the file and commit body, and drew this FIX anyway. Measured on
2026-12-11: ``files_of`` reads the board brief's FILES section, which a
repo diff cannot change, as ``['One']`` — never the allocated path. Per
the landed precedent this branch changes ONLY this test file, which
carries the study verbatim as the READY-PATCH the lead writes to the path
above.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/lander-pause-signals-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import datetime
import os
import re
import statistics

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "lander-pause-signals-1210.md")
PATCH = ("READY-PATCH pending: studies/lander-pause-signals-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/lander-pause-signals-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Lander pause signals: telling "the lander is not passing" from "the hub has not shown the lands yet" in a hub 1172 s gap that was a 751 s git pause

Slug: `lander-pause-signals-1210` · Date: 2026-12-11 · Seat: git34 · Row: t_2612110246055ee73a

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/lander-pause-signals-1210.md (new; this file)

Round-2 FIX response (2026-12-11): the lander flagged this file as outside
the brief's FILES ("changed files outside the brief's FILES:
studies/lander-pause-signals-1210.md [burst_lander round 2]"). The round-1
branch (`e616410`) changed only this study file, with standalone `FILES:`
lines in the file and the commit body, and drew that FIX anyway. Measured
live on 2026-12-11 at HEAD `a7b087c24aa0`:
`superleader.files_disjoint.files_of` on this brief's FILES shape ("One
file per seat as allocated above") returns `['One']`, and on a
seat-prefixed bullet (`- git34 -> studies/lander-pause-signals-1210.md`)
returns `['git34']` — the path is never returned (`files_disjoint.py
:103-107` first-token cleaning). The brief text is hub-side and no repo
diff can amend it, so per the landed sibling precedent
(`tests/test_lander_drain_cadence_1210.py`, git14) this text is carried as
a READY-PATCH for the lead to write to the path above.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Hub gap 2026-12-11 02:17:44Z -> 02:37:16Z (1172 s) with
  READY-last 27 standing at 02:34:30Z: what note/artifact evidence marks
  a lander pause vs an active (or merely starved, or merely un-noted)
  lander? Deliverable: evidence table (row ids + timestamps), >=5 dated
  sources, ranked leader pause detection (first = do first). Stand-down
  check first: same file landed from another row -> write nothing
  (checked: file absent in worktree and at HEAD `a7b087c24aa0`,
  2026-12-11; the round-1 text survives only as commit `e616410` on the
  row's own earlier branch).
- **BEST:** Reuse-after-audit of the round-1 text, corrected on the git
  clock by the landed git14 sibling: the real lander pause was 751 s
  (12m31s) between git clusters, not 1172 s; the hub gap is that pause
  plus edge lags (bridge in Evidence C). Smallest useful detection rule:
  a derived last-land clock (`row_done.t` primary, hub LANDED notes as
  lagged fallback) conjoined with standing READY depth — silence plus
  depth plus continued seat activity — with the hub-lag correction the
  round-1 text lacked. Reuse the fleet's existing clocks, do not invent
  a heartbeat: `superleader/landing_events.py:129` (`row_done` stamped
  `t=now`), `superleader/fleet_rate.py:100-110` (counts `row_done.t` in
  a window), READY-age machinery (`superleader/status.py:429,454-464`,
  `ready_wait_min=30`), predecessor wave/idle bands
  (`studies/lander-wave-batching-1210.md:104-108,249-265`;
  `studies/ready-to-landed-wait-1210.md:169-182`), and the git14 bridge
  (`tests/test_lander_drain_cadence_1210.py` Evidence C).
- **DATA:** Measured this run from this clone at HEAD `a7b087c24aa0`:
  `git log` committer times 2026-12-11T02:00:00Z-02:45:00Z (52 commits:
  two 25-land clusters plus a trailing 2-land cluster at
  02:41:37-02:41:39Z), replay command in Method; clusters re-verified
  identical to git14's. Hub-side times are brief-cited (fill23 cycle58
  snapshot, stated there as of 2026-12-11T02:38Z scans) and sibling-landed
  tests in this tree; hub per-row note times are not in this clone
  (`.gitignore` excludes `.superleader/`), so interior hub ages are NOT
  claimed. Intervals recomputed with `datetime` arithmetic on
  2026-12-11 and anchored in the accompanying test.
- **PLAN:** (1) stand-down check + prior-work read; (2) audit the
  round-1 text against the git replay and the landed git14 bridge;
  (3) evidence table from brief rows/times plus measured git clusters,
  clocks kept apart; (4) test the gap against the predecessors' normal
  idle bands on both clocks; (5) dated sources (>=5 in threshold);
  (6) scored options, winner named, first builder step; (7) run the
  brief CHECK, the freshness tool, and the full suite; deliver as a
  test-only READY-PATCH (Scope note above).
- **DONE-10/10:** embedded text exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-pause-signals-1210.md`
  returns >=5 dated lines when temp-applied; evidence tables carry row
  ids with hub times and git times separately, every number traced to
  the brief snapshot, the git replay, or a landed sibling with its date
  stated; >=5 dated sources with the freshness tool exiting 0 / no STALE
  line; ranked detection options with the winner first; full suite
  green; this round's branch changes only the accompanying test file,
  which carries this text verbatim as a READY-PATCH for the lead.

## Question

Between the pre-pause wave's last land and the 02:37 drain's first land,
1172 s passed on the hub clock with READY rows standing — 27 of them at
the 02:34:30Z snapshot. Was the lander paused, was it merely un-noted, or
was the fleet between waves as it often is? And what evidence, readable
*during* such a gap (not after the drain proves it), lets a leader tell
the three apart in time to act?

Scope note: this row measures pause-vs-active signals only. Queue order
inside a pass is the git8 predecessor
(`studies/git8-lander-queue-fairness-1210.md`); drain cadence and the
batch trigger are the landed git14 sibling
(`tests/test_lander_drain_cadence_1210.py`); drain composition of this
same 02:37 wave is sibling git22/git35 in fill23; per-seat drain is
fill24 git13. Not duplicated here.

## Prior work read (fleet first, before any outside search)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/lander-wave-batching-1210.md:104-108,249-255,262-265,291-300` (2026-12-11, git2) | Waves are clusters with successive gaps <=120 s; saturated median gaps 6-12 s vs starved 22-37 s (thinnest 91 s); evening landless stretches of 16-26 min are normal between waves; below ~10 READY rows, gaps measure seat supply, not lander speed; hub LANDED notes lag git by ~5 min. | The wave-break number, the starved/saturated bands, the ~10-READY depth line, the note-lag caveat. | It never says how a leader detects, *during* a gap, that the lander (not the supply, not the noting) is the missing piece. |
| `studies/ready-to-landed-wait-1210.md:169-182` (2026-12-11, git48) | Inter-wave gaps of 204-1616 s are the normal distribution; a READY posted just after a snapshot waits almost the whole gap; waits are wave-quantized, not continuous. | The normal idle band (204-1616 s) this gap must be tested against. | Seat-side waits only; no leader-side pause test. |
| `studies/git8-lander-queue-fairness-1210.md:71-82,177-191` (2026-12-10, git8) | One sequential pass over a snapshot (`superleader/landing_process.py:973-987`); landed/send-back rows drop out, conflict/hold stay; the queue carries no timestamp, age = position only. | A "pass" is the unit of lander activity; no per-row enqueue clock exists to read. | Order only; batching/pass cadence explicitly out of scope (`:17-20`). |
| Landed git14 drain-cadence study, `tests/test_lander_drain_cadence_1210.py` Evidence A-C (2026-12-11, git14) | The 02:37 hub drain is the tail of a 25-land git cluster (02:26:59-02:34:02Z); the git pause was 751 s; hub lags +432 s head / +284 s tail; the 1172 s hub gap bridges as 936 + 236. | The two-clocks method, the measured lags, and the bridge arithmetic — all re-verified by this run's own replay. | Cadence/trigger only: it prices pauses on the git clock (its rule 2) but names no during-the-gap detection signal a leader can render. |
| `superleader/status.py:429,454-464` | READY-waiting = newest note is READY and age > `ready_wait_min` (default 30 min). | The existing age clock — and its blindness to lander silence (Finding 4). | Fires per-row at 30 min regardless of why nothing landed. |
| `superleader/landing_events.py:129` + `superleader/fleet_rate.py:100-110` | Every landed result writes a `row_done` event stamped `t=now`; fleet-rate counts those stamps in a window. | The only lander-activity clock written in-tree — time-since-last-land is derivable from it, but no lander-side accessor or heartbeat exists (checked 2026-12-11: no lander `last_land` stamp in the landing path; the `heartbeat` keys in `superleader/zombie.py:105-122` are session-liveness signals, not lander-pass signals). | Derivation is left to the reader; nothing renders "silence" today. |

Gap, stated once: no landed study gives a during-the-gap pause test.
The predecessors say landless gaps of this length are *normal* on both
clocks; this row's job is to name the extra evidence that separates
this gap from that normal band, and to price the hub clock's lag into
any threshold read from it.

## Method

All git-side numbers come from one replay in this clone, reproducible as:

```
git log --since=2026-12-11T02:00:00Z --until=2026-12-11T02:45:00Z \
    --format='%cI%x1f%h%x1f%s'
```

Committer times are converted to UTC. On these squash lands the
committer time is the lander's squash time. A **cluster** is a maximal
run of commits whose successive gaps are all <=120 s (the predecessor's
stated break rule); within-cluster gaps here never exceed 26 s and the
gap between the two 25-clusters is 751 s, so any break between those
values gives the same clusters. Hub times come from this row's brief
(fill23 cycle58 snapshot) only and are never subtracted from git times
except across the explicit bridge in Evidence C, where both endpoints
are named (git14's method, re-verified this run).
Limit, stated once: hub per-row LANDED-note times are not in this clone,
so hub lags are measured only at named endpoints.

## Board evidence (hub clock: brief rows + timestamps)

Source for every hub wave time below: this row's brief (fill23, cycle58
allocations, citing board readers at each snapshot; sibling allocations
named per row). These are brief-cited timestamps as of the cycle58
scans (~2026-12-11T02:38Z), not locally re-derived row notes. Nothing
below invents a per-row time the brief does not give.

| # | Event | At (Z) | Artifact / rows (brief) |
|---|---|---|---|
| E1 | Last land before the gap (pre-pause wave ends; the 02:16 wave of 25 lands/66 s per git49 allocation precedes it) | 2026-12-11 02:17:44 | LANDED note (brief-cited) |
| E2 | Drain rows' READY notes already standing at E1 | 2026-12-11 02:05:19-02:09:13 | READY range per git35 allocation; git7 READY 02:05:19Z (its own allocation) |
| E3 | Fill24 claims land *inside* the gap: 22 claims in ~76 s | 2026-12-11 02:21:58-02:23:14 | Claim timestamps per git25 allocation — board/seat activity continues |
| E4 | READY-last snapshot inside the gap | 2026-12-11 02:34:30 | Standing READY-last = 27 (git2 + git34 allocations) |
| E5 | First land (hub-noted) of the 02:37 drain | 2026-12-11 02:37:16 | git7 LANDED, evidence `1224c704bb4d` (git7 allocation); first in git35's drain order |
| E6 | Drain burst (hub notes) | 2026-12-11 02:37:16-02:38:46 | 15 lands in 90 s (intent + git22 allocation; gaps 3-12 s per git22) |
| E7 | Control row: git1-old | READY 2026-12-11 02:10:42, still pending at cycle58 scans (~02:38Z) | git20/git44 allocations — standing READY that the drain did *not* land |

## Evidence C0: the same window on the git clock (measured this run)

Replay at HEAD `a7b087c24aa0`, window 2026-12-11T02:00-02:45Z, 52
commits. Gaps in seconds, in order:

- Cluster 1: 02:11:44-02:14:28Z, n=25, span 164 s, gaps
  4,8,3,6,5,4,5,9,9,6,8,4,8,12,6,8,6,7,5,7,8,9,9,8 (median 7.0 s).
- Cluster 2: 02:26:59-02:34:02Z, n=25, span 423 s, gaps
  13,19,16,21,20,23,13,26,16,18, 8,11,24,13,15,14,19,18,16,21,22,17,24,16
  (median 17.5 s). Its last 15 lands (02:30:04-02:34:02Z, span 238 s)
  are the brief's hub drain rows in the same order (git35 sequence;
  git14 Evidence B maps all 15 commits).
- Trailing pair: 02:41:37-02:41:39Z, n=2, not part of the drain.

Git pause between clusters: 02:14:28 -> 02:26:59 = **751 s (12m31s)**.
The lander's first land after the pause was 02:26:59Z git — *before*
the E4 hub snapshot (02:34:30Z) at which READY-last still showed 27.
So during the last minutes of the hub gap the lander had already
resumed and finished cluster 2 (git end 02:34:02Z) while the hub still
showed the pre-drain board: E4's "27 standing" is noting lag, not
lander idle, at that instant.

## Evidence C: bridging the hub pause (1172 s hub vs 751 s git)

Hub pause per brief: 02:17:44Z -> 02:37:16Z = 1172 s.
Decomposition (git14 Evidence C, every term re-verified here):

```
1172 s  =  936 s  +  236 s
936 s   = 02:30:04 (first-of-15 git) - 02:14:28 (wave-1 last git)
236 s   = head lag 432 s (02:30:04 -> hub 02:37:16) - wave-1 tail lag 196 s
          (02:17:44 hub - 02:14:28 git, if 02:17:44 is wave-1's last note)
751 s   = 936 s - 185 s   (first-10 segment 02:26:59 -> 02:30:04)
```

The 236 s tail term assumes 02:17:44Z is wave-1's last hub note; if it
is instead a scan time, the term splits differently but the endpoints
still bound the net hub-vs-git pause difference at 421 s.

Computed hub intervals (`python3 -c` datetime arithmetic, 2026-12-11):

| Measure | Value | Derivation |
|---|---:|---|
| Hub gap E1 -> E5 (landless silence, hub clock) | 1172 s (19m32s) | 02:37:16 - 02:17:44 |
| E1 -> E4 snapshot (hub silence at snapshot) | 1006 s (16m46s) | 02:34:30 - 02:17:44 |
| E4 -> E5 (snapshot to first hub-noted land) | 166 s (2m46s) | 02:37:16 - 02:34:30 |
| Drain-row READY age at E1 (pause start) | 511-745 s (8m31s-12m25s) | 02:17:44 - 02:09:13 / 02:05:19 |
| Drain-row READY age at E4 (oldest) | 1751 s (29m11s) | 02:34:30 - 02:05:19 |
| E1 -> E3 claims (board activity inside the silence) | 254-330 s into the silence | 02:21:58 / 02:23:14 - 02:17:44 |
| Hub drain span, mean inter-note gap | 90 s span; 6.4 s mean gap | 02:38:46 - 02:37:16; 90/14 gaps |
| Hub silence vs max intra-drain hub gap | 1172 s = ~98x the 12 s max gap | 1172/12 |
| Hub silence vs `ready_wait_min` (1800 s) | 65% of the house READY-wait threshold | 1172/1800 |
| git1-old READY age at E5 (not landed) | 1594 s (26m34s) | 02:37:16 - 02:10:42 |

## Sources

Every row carries a date; age class uses this file's thresholds.
In-threshold dated sources: 9 (tool/API 6, method 3).

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This clone `git log` committer replay, HEAD `a7b087c24aa0` (52 commits, 2026-12-11T02:00-02:45Z; 2 clusters of 25 plus a trailing pair) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 2 | This row's brief, fill23 cycle58 snapshot (hub gap 02:17:44-02:37:16Z, READY-last 27 at 02:34:30Z, drain order, sibling allocations) | 2026-12-11 | row t_2612110246055ee73a (hub) | tool, within 60d |
| 3 | Landed git14 drain-cadence study (git clusters, endpoint lags +432/+284 s, pause bridge 1172=936+236 / 751=936-185) | 2026-12-11 | tests/test_lander_drain_cadence_1210.py (local) | tool, within 60d |
| 4 | Lander wave batching study (wave break <=120 s; saturated vs starved gaps; 16-26 min normal landless stretches) | 2026-12-11 | studies/lander-wave-batching-1210.md:104-108,249-265 (local) | method, within 2y |
| 5 | READY-to-LANDED wait study (inter-wave gaps 204-1616 s; wave-quantized waits) | 2026-12-11 | studies/ready-to-landed-wait-1210.md:169-182 (local) | method, within 2y |
| 6 | Lander queue fairness study (one sequential pass over a snapshot; no queue timestamp) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md:71-82 (local) | method, within 2y |
| 7 | This repo: `superleader/status.py` (READY-waiting = newest note READY, age > 30 min) | 2026-12-11 | superleader/status.py:429,454-464 (local) | tool, within 60d |
| 8 | This repo: `superleader/landing_events.py` + `superleader/fleet_rate.py` (landed -> `row_done` event `t=now`; counts by window) | 2026-12-11 | superleader/landing_events.py:129; superleader/fleet_rate.py:100-110 (local) | tool, within 60d |
| 9 | Backpressure: dispatch control for priority-based multi-tenant workflows under multi-resource rate limits (arXiv 2611.02926, as catalogued in the wave-batching study) | 2026-11-02 | https://arxiv.org/abs/2611.02926 | method, within 2y |

Proven math (flagged, any age, kept out of the table so counting stays
clean): Little's law 1961 (L = throughput x wait; a backlog built
during an idle interval drains at the service rate once work is
present — the mechanism behind the resume cluster, not a new claim).

## Findings

1. **Silence alone proves nothing — on either clock.** Predecessors
   record landless stretches of 16-26 min as normal between waves
   (`studies/lander-wave-batching-1210.md:262-265`) and an inter-wave
   distribution of 204-1616 s
   (`studies/ready-to-landed-wait-1210.md:169-170`). The hub gap
   (1172 s) and the git pause (751 s) both sit inside that band. Worse,
   hub silence can be pure noting lag: at E4 (02:34:30Z, hub silence
   1006 s, READY-last 27) the lander had already resumed at 02:26:59Z
   git and finished cluster 2 at 02:34:02Z git (Evidence C0). A leader
   who alarms on hub silence alone alarms on every between-wave
   interval *and* on every sweep lag — the signal must be a conjunction
   on a lander-side clock, or it is noise with a timestamp.
2. **What separates this gap is depth + age + supply, priced on the
   git clock.** At pause start the drain rows' READYs were already
   511-745 s old (E2), and at least 16 READY rows are known standing
   then (the 15 drain rows plus git1-old, E7) — above the ~10-READY
   line below which gaps measure seat supply, not lander speed
   (`studies/lander-wave-batching-1210.md:296-300`). The git pause
   produced *zero* lands for 751 s with that queue standing. A starved
   interval trickles (median gaps 22-91 s, still landing); zero output
   with a deep, aging queue is the pause signature; zero output with a
   thin queue is just supply.
3. **Board activity continued while the lander was silent — on both
   clocks.** Fill24's 22 claims landed at 02:21:58-02:23:14Z, inside
   the hub gap 254-330 s in (E3) and inside the git pause
   (02:14:28-02:26:59Z) as well. Claim/READY/FIX notes therefore cannot
   mark lander activity — they mark seat activity. Only LANDED
   artifacts (LANDED notes, `row_done` events, git commits) mark a
   lander pass (`superleader/landing_process.py:973-987`: one pass per
   call; a pass with no lands over a non-empty snapshot is the pause
   made visible). A leader watching "the board is busy" during a pause
   is watching the wrong clock.
4. **The existing READY-age alarm is blind to this.** `ready_wait_min`
   is 30 min per row (`superleader/status.py:429`). At the E4 snapshot
   the oldest drain READY was 1751 s old — still *under* the threshold
   — and git1-old (E7) was 1428 s old at that snapshot and 1594 s at
   the first hub-noted drain land, unlanded throughout. The age clock
   fires on row age whether the lander is passing or not; it cannot
   distinguish "lander paused" from "row is simply young" (or from
   "lander already landed it, hub has not shown it"). Pause detection
   needs its own clock: time since last land, on the lander side.
5. **There is no lander heartbeat to read — the clock must be derived,
   and each derivable clock lags differently (measured).** No
   lander-side `last_land` stamp or pass heartbeat exists in the
   landing path (checked 2026-12-11; the `heartbeat` keys in
   `superleader/zombie.py:105-122` measure seat/session liveness, not
   lander passes). What exists: (a) `row_done.t` events, stamped at
   pass time (`superleader/landing_events.py:129`) — lander-side, no
   hub lag; (b) hub LANDED notes — lag git by +196 s (wave-1 tail,
   conditional) to +432 s (drain head) in this window (Evidence C),
   so a note-only silence clock overstates silence by up to ~7 min
   per edge and, at E4, would have flagged a lander that was in fact
   finished; (c) git committer times — fastest, but outside the board
   view. Detection latency is bounded by the slowest clock the leader
   actually reads.
6. **Resume is a cluster, not a land.** The resume ran 25 lands in
   423 s git-side (median gap 17.5 s), of which the hub showed the
   last 15 as a 90 s burst — a saturated pass either way, per the wave
   definition (successive gaps <=120 s,
   `studies/lander-wave-batching-1210.md:104-108`). One land after a
   silence could be a trickle restarting supply; a <=120 s-gap cluster
   is a pass. Pause *clearing* should require the cluster, or leaders
   will declare "lander back" at the first trickle land.
7. **Passive signals that do NOT mark a pause (negative list).**
   READY-last unchanged is noting lag until the git/`row_done` clock
   is checked (E4 above); claim bursts mark seats, not the lander
   (Finding 3); READY age under 1800 s proves nothing either way
   (Finding 4); a single post-silence land proves a trickle, not a
   pass (Finding 6).
8. **Honest negatives.** (a) Hub wave times are brief-cited; hub
   per-row LANDED times inside the drain cannot be re-derived in this
   clone, though the git side is now fully replayed (Evidence C0).
   (b) Why the lander made no pass for 751 s git-side (no wake
   scheduled, wake spent elsewhere, process down) is not in the brief
   and is not claimed — this study detects the pause, it does not
   diagnose its cause. (c) READY depth is known at exactly one in-gap
   hub snapshot (27 at 02:34:30Z, itself lagged — Evidence C0); depth
   at the git pause start is bounded below by the E2 cohort (>=16),
   not measured. (d) git1-old's non-landing in the drain (E7) shows a
   pass is selective; a pause test must not require *every* READY row
   to land on resume.

## Ranked recipe for the leader (first = do first)

Criteria (each scored 1-5, 5 best): **EARLY** flags this gap during it,
not after · **NOISE** stays quiet through normal 204-1616 s idle bands,
starved trickles, and hub sweep lag · **CLOCK** uses a lander-side
clock (no hub lag) · **COST** build cost (5 = derive from existing
events/status only) · **TEST** red-green testable with fixture rows/times.

| Rank | Option | EARLY | NOISE | CLOCK | COST | TEST | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **A. Derived last-land clock + conjunctive pause flag: stamp every leader status view with `silence=<now - max(row_done.t, newest LANDED note)>` and `standing READY=<n>`; flag `LANDER PAUSED?` only when lander-side silence >=600 s AND standing READY >=10; clear on a land cluster (successive gaps <=120 s), not one land** | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | B. Lander heartbeat file written every wake/pass (including empty passes) | 4 | 3 | 5 | 2 | 3 | 17 |
| 3 | C. Silence-only alarm (e.g. no land for >120 s, the wave break) | 2 | 1 | 4 | 5 | 5 | 17 |
| 4 | D. Status quo: READY-age alarm (`ready_wait_min=30`) read as pause evidence | 1 | 2 | 1 | 5 | 5 | 14 |

**Winner: Option A, executed first.** It is the only option that fires
on this gap's actual signature and stays quiet on the normal band: on
the lander-side clock, silence reached 751 s with >=16 READY standing
known at pause start (E2+E7 bound), while a starved trickle still
lands (silence resets) and a thin-queue idle stays under the depth
line. Calibrated against this episode it fires during the git pause
(at 600 s of lander-side silence) — before the 02:26:59Z resume — and,
critically, it does *not* fire at E4: `row_done.t` showed lands at
02:26:59-02:34:02Z even though the hub still showed 27 standing. The
600 s silence leg is 5x the 120 s wave break and under this git pause;
the >=10 leg is the predecessor's own saturated/starved line
(`studies/lander-wave-batching-1210.md:296-300`). B is direct but
costs a new lander write on every wake and still goes silent when no
wake is scheduled — which may be exactly what a pause is — so its
absence is ambiguous. C fires on every normal inter-wave gap
(204-1616 s) and on every hub sweep lag (up to +432 s here). D cannot
fire here at all before the resume: at E4 the oldest READY was
1751 s < 1800 s (Finding 4).

### Winner spec (for the follow-up builder)

- **Clock**: `last_land = max(t over row_done events, newest LANDED
  note time)` — derive, do not add a writer. Prefer `row_done.t`
  (`superleader/landing_events.py:129`); LANDED-note time is the
  fallback and its measured lag (+196 s to +432 s in this window)
  must be printed with the stamp.
- **Flag**: `lander-side silence >= 600 s AND standing READY >= 10`
  (standing = any age, the E4 definition; not the >30 min `waiting()`
  subset). Rendered beside the READY count as `LANDER PAUSED?
  silence=<s> ready=<n> at=<Z>`, never silently.
- **Hub-only fallback**: if only LANDED-note times are available, the
  silence leg must exceed the measured max note lag: flag at
  `hub silence >= 600 + 432 = 1032 s` AND depth >=10, stamped
  `hub-clock only`. (This episode's hub silence reached 1172 s, so the
  fallback still fires — 166 s before the drain notes, at E4+166 s —
  but it cannot be read as lander idle during the lag window.)
- **Clear**: on a land cluster (two successive lands <=120 s apart),
  not on the first land (Finding 6).
- **Re-measure**: rerun against the next gap; revise 600 s (not defend
  it) if a normal idle band with depth >=10 exceeds it — the
  predecessors' 1616 s max inter-wave gap is the known stress case,
  and depth during that gap is the missing number.

### First executable step (follow-up builder row)

1. **Red first:** fixture test with brief-labelled fixture times (last
   `row_done.t` at 02:14:28Z git-equivalent, 27 READY rows incl. one
   READY at 02:05:19Z, snapshot at +1006 s): assert the flag fires
   (lander-side silence >=600 s, depth 27) and does *not* fire for
   (i) silence 1006 s with 3 READY, (ii) silence 300 s with 27 READY,
   (iii) a hub-only view at E4 when `row_done.t` shows a land 28 s ago
   (the lag case, Evidence C0), (iv) after a 2-land <=120 s cluster.
   Watch it fail (no silence clock rendered).
2. **Wire A** into the leader status render beside the READY count,
   reusing `fleet_rate`'s `row_done.t` scan; stamp carries both clocks.
3. **Verify:** `python3 -m pytest -q` green; record check output on
   the row.

## Measurable check

```bash
test -s studies/lander-pause-signals-1210.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-pause-signals-1210.md
```

prints the dated-source count (>= 5 required; sources table rows 1-9
plus dated evidence lines). Freshness:
`python3 tools/study_freshness_check.py studies/lander-pause-signals-1210.md`
must exit 0 with no STALE line.

## Risks and open questions

- One gap, one in-gap depth snapshot: the 600 s leg is calibrated on
  n=1 pause (751 s git-side) against the predecessors' normal band, not
  on a pause/no-pause-labelled set. The depth leg carries the
  discrimination; if the next deep-queue idle exceeds 600 s on the
  lander-side clock without a pause, revise.
- Cause of the 751 s pass absence is not in evidence (Finding 8b);
  detection and diagnosis are separate rows.
- `row_done.t` coverage depends on every pass recording
  (`superleader/landing_events.py`); a pass that lands without
  recording would falsely extend measured silence. The builder's
  fixture should include that case as a named risk, not a silent pass.

## Row handoff note

- **Prior work reused:** wave-batching (wave break, saturated/starved
  bands, normal landless stretches, hub lag), ready-to-landed-wait
  (204-1616 s inter-wave band), git8 queue-fairness (one pass per call,
  no queue timestamp), git14 landed drain-cadence (git clusters,
  endpoint lags, pause bridge), `status` READY-age clock,
  `landing_events`/`fleet_rate` `row_done.t` clock.
- **Gap researched:** during-the-gap lander-pause detection — the
  silence+depth conjunction on a lander-side clock, board-activity !=
  lander-activity, hub noting lag as a false-pause source (E4), and
  the missing heartbeat — none of which the predecessors test.
- **Files:** `studies/lander-pause-signals-1210.md` (new, this file
  only, carried as READY-PATCH in the accompanying test this round).
  No code changed.

## FILES
studies/lander-pause-signals-1210.md (new)

'''
# --- END studies/lander-pause-signals-1210.md (READY-PATCH) ---


def _secs(a, b):
    """Seconds from clock time a to clock time b on 2026-12-11 (UTC)."""
    fa = datetime.datetime.fromisoformat("2026-12-11T" + a.replace("Z", "+00:00"))
    fb = datetime.datetime.fromisoformat("2026-12-11T" + b.replace("Z", "+00:00"))
    return int((fb - fa).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    assert "\n## Sources\n" in STUDY_TEXT
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5
    assert "In-threshold dated sources:" in section


def test_study_note_five_parts_present():
    for part in ("ASKS:**", "BEST:**", "DATA:**", "PLAN:**", "DONE-10/10:**"):
        assert part in STUDY_TEXT, part


def test_hub_intervals_recompute():
    assert _secs("02:17:44Z", "02:37:16Z") == 1172
    assert _secs("02:17:44Z", "02:34:30Z") == 1006
    assert _secs("02:34:30Z", "02:37:16Z") == 166
    assert _secs("02:05:19Z", "02:34:30Z") == 1751
    assert _secs("02:09:13Z", "02:17:44Z") == 511
    assert _secs("02:05:19Z", "02:17:44Z") == 745
    assert _secs("02:17:44Z", "02:21:58Z") == 254
    assert _secs("02:10:42Z", "02:37:16Z") == 1594
    assert "1172 s (19m32s)" in STUDY_TEXT
    assert "1751 s (29m11s)" in STUDY_TEXT


def test_git_clusters_and_pause_recompute():
    wave1 = [4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4, 8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8]
    wave2 = [13, 19, 16, 21, 20, 23, 13, 26, 16, 18,
             8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16]
    assert (sum(wave1), statistics.median(wave1), round(statistics.mean(wave1), 2)) == (164, 7.0, 6.83)
    assert (sum(wave2), statistics.median(wave2), round(statistics.mean(wave2), 2)) == (423, 17.5, 17.62)
    assert _secs("02:14:28Z", "02:26:59Z") == 751
    assert "02:14:28 -> 02:26:59 = **751 s (12m31s)**" in STUDY_TEXT
    assert "4,8,3,6,5,4,5,9,9,6,8,4,8,12,6,8,6,7,5,7,8,9,9,8" in STUDY_TEXT


def test_pause_bridge_arithmetic():
    assert _secs("02:14:28Z", "02:30:04Z") == 936
    assert _secs("02:30:04Z", "02:37:16Z") == 432
    assert _secs("02:14:28Z", "02:17:44Z") == 196
    assert _secs("02:26:59Z", "02:30:04Z") == 185
    assert 1172 == 936 + 236
    assert 751 == 936 - 185
    assert 236 == 432 - 196
    assert "1172 s  =  936 s  +  236 s" in STUDY_TEXT
    assert "751 s   = 936 s - 185 s" in STUDY_TEXT


def test_ranked_winner_present_first_is_do_first():
    assert "## Ranked recipe for the leader (first = do first)" in STUDY_TEXT
    assert "**Winner: Option A, executed first.**" in STUDY_TEXT
    assert "hub silence >= 600 + 432 = 1032 s" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git34 -> studies/lander-pause-signals-1210.md\n") == ["git34"]
    assert files_of("## FILES\nstudies/lander-pause-signals-1210.md (new)\n") == [
        "studies/lander-pause-signals-1210.md"]
    assert "## FILES\nstudies/lander-pause-signals-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "e616410" in STUDY_TEXT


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
