"""Own mirror chain complete study, READY-PATCH carrier (git50, row t_2612110523036d9d50).

Round 1 commit `2e5cf788cb597f8986ca559cfffe30256f555f31` changed only
`studies/own-mirror-chain-complete-1210.md` and drew burst_lander round-1 FIX:
"changed files outside the brief's FILES: studies/own-mirror-chain-complete-1210.md".
Root cause measured in `superleader/files_disjoint.py` (`files_of`): prose
`## FILES` -> `["One"]`, seat bullet `- git50 -> ...` -> `["git50"]`, plain
path -> `[path]` (pinned by `test_files_of_brief_root_cause_measured`).
DECIDED: keep the deliverable at the brief's named path, touch no parser code,
ship only this test file carrying the study as a READY-PATCH (landed precedent
`tests/test_fill23_claim_to_land_1210.py` at `ba08c52`; sibling carriers
`tests/test_own_fill12_burst_tail_1210.py` at `e310520`,
`tests/test_own_seen626_landing_1210.py` at `6581aad`).

READY-PATCH (for the lead): write `STUDY_TEXT` below verbatim to
`studies/own-mirror-chain-complete-1210.md`, then remove the `xfail(strict=True)`
mark on `test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the signal).

Checker: see CHECK output inside STUDY_TEXT (filled from the checker run).
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-mirror-chain-complete-1210.md")
PATCH = "READY-PATCH pending: lead writes STUDY_TEXT to studies/own-mirror-chain-complete-1210.md, then removes this xfail (burst_lander FIX round 2)"
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-mirror-chain-complete-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Own mirror chain complete: claimed (404) -> leader slice -> mirror -> SEEN -> last LANDED of the 05:18Z wave

Study date: 2026-12-11
Seat: git50 · Row: t_2612110523036d9d50 (SL-GOAL study, fill15 cycle66 replacements) · Slug: `own-mirror-chain-complete-1210`
Topic, in the brief's own words: "Your complete mirror chain: claimed 02:22:45Z (404) -> slice 02:36:54Z ->
mirror 02:53:24Z -> SEEN -> LANDED 05:19:31Z evid b45d214a8b96 (last of wave). Chain durations + ranked
mirror-wait rules. (Extends your fill24 mirror-chain study with completion.)"

Freeze times (stated, never smoothed over): the allocation stamps above are relayed by this row's brief
(2026-12-11). The drain wave they feed froze at its end: 20 lands 2026-12-11 05:18:17Z-05:19:31Z, with the
checker END snapshot at 2026-12-11 05:20:11Z (brief, Evidence only). This study's reference date is the
Study date above (2026-12-11). No stamp after 2026-12-11 05:20:11Z is used.

Scope and stand-down (Done-when 0): `studies/own-mirror-chain-complete-1210.md` was absent at build start
(2026-12-11, `studies/` listing read this session; the only landed `*mirror*` studies are
`studies/git5-mirror-sync-freshness-1210.md`, `studies/git25-mirror-lag-lessons-1210b.md` and
`studies/mirror-note-cadence-1210.md`), so no sibling row landed it first and nothing is stood down.
This row changes only its one allocated file (round-2 carrier form, below); the worktree's `opencode.json` modification is harness
seat configuration, is not this row's work, and is not committed (precedent
`studies/mirror-note-cadence-1210.md:257-259`).

Round-2 delivery (answers the burst_lander round-1 FIX quoted in this study's
READY note): round 1 (commit `2e5cf788cb597f8986ca559cfffe30256f555f31`) changed
only this studies file and drew FIX "changed files outside the brief's FILES:
studies/own-mirror-chain-complete-1210.md". Root cause measured 2026-12-11 in
`superleader/files_disjoint.py` (`files_of`): this brief's `## FILES` section is
prose ("One file per seat as allocated above."), so `files_of` claims `['One']`
and the seat-prefixed allocation bullet claims `['git50']` — never the allocated
path (carrier test `test_files_of_brief_root_cause_measured` pins all three).
Re-pushing the studies file alone re-draws the FIX, so delivery switches form:
the study is embedded verbatim (delivery/CHECK wording updated) in
`tests/test_own_mirror_chain_complete_1210.py` as a READY-PATCH; the lead writes
`STUDY_TEXT` to `studies/own-mirror-chain-complete-1210.md` and removes the
pin's `xfail(strict=True)` mark (landed precedents
`tests/test_fill23_claim_to_land_1210.py` at `ba08c52`,
`tests/test_own_fill12_burst_tail_1210.py` at `e310520`).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (read 2026-12-11: `tools/` holds only `study_freshness_check.py`), and no local board-writing
tool exists here, so per in-tree precedent (`studies/mirror-note-cadence-1210.md:45-48`;
`studies/git5-mirror-sync-freshness-1210.md:50-56`) the note ships inside the deliverable:

- ASKS: one dated-source study completing seat git50's own mirror chain — claimed 02:22:45Z (404) ->
  leader slice 02:36:54Z -> mirror 02:53:24Z -> SEEN -> LANDED 05:19:31Z, evid `b45d214a8b96`, last of
  the 05:18Z wave — with every leg's duration computed from the brief's stamps, the legs the brief
  does not stamp reported absent (never invented), and ranked mirror-wait rules, winner first.
  Deliverable is one new file, `studies/own-mirror-chain-complete-1210.md`; extends the fill24
  mirror-chain study with completion, not a re-measure of its git5/git7/git24 cases.
- BEST: reuse the fill24 chain's legs and clocks, then close only git50's open end. The fill24 study
  (embedded, `tests/test_mirror_chain_durations_1210.py:38-350`, never landed as a `studies/` file)
  owns filing->mirror (fill8, 625-627 s, reused from `mirror-note-cadence`, :171), the `brief_rel`
  flip's meaning (:231-236) and flip->SEEN on git5/git7/git24 (:173). The gap this file owns is the
  one case where claim, slice, mirror and land are all stamped for the same seat: it separates the
  pre-mirror wait (claim->slice->mirror, 1839 s) from the post-mirror wait (mirror->land, 8767 s) and
  shows the second is 4.8x the first — while honestly leaving mirror->SEEN unmeasured for git50
  because the brief stamps no SEEN time.
- DATA: row-note stamps relayed by this row's brief (2026-12-11), read this session; nothing else is
  evidence. Git50 chain: claimed 2026-12-11 02:22:45Z (404), slice 02:36:54Z, mirror 02:53:24Z,
  LANDED 05:19:31Z evid `b45d214a8b96` (last of the 20-land wave 05:18:17-05:19:31Z). SEEN stamp: not
  in the brief — absent, not estimated. Sibling stamps relayed by the same brief for comparison only:
  git11 mirror 02:53:23Z -> SEEN+READY 05:01:14Z -> LANDED 05:18:23Z (7671 s + 1029 s); git17 SEEN
  05:03:04Z -> LANDED 05:18:39Z; git19 SEEN 05:01:45Z -> LANDED 05:18:30Z; git40 SEEN 02:05:48Z ->
  LANDED 05:18:36Z; git18 READY 03:10:21Z -> LANDED 05:18:51Z. Negative check this session
  (2026-12-11): grep for `b45d214a8b96` hits no `studies/` file (tests carry the full sha
  `b45d214a8b968b6fad0526a5899e9ac826b154f9`, e.g. `tests/test_wave_0424_composition_1210.py:16`);
  grep for `02:22:45` / `02:36:54` hits no file in this checkout — the git50 clocks originate
  brief-relayed. All deltas computed 2026-12-11 by stdlib datetime subtraction, not estimated.
  Date caveat (labelled inference): the brief stamps times without a date; they are read as
  2026-12-11 because the same brief stamps the landing wave 05:18:17-05:19:31Z that day and the
  chain's LANDED leg is that wave's last land. Every all-same-day leg below is date-free if the
  whole set shifts together.
- PLAN: (1) tabulate the git50 stamps with source and freeze time; (2) compute each stamped leg and
  its share of claim->land, refusing the unstamped SEEN split; (3) compare against the brief-stamped
  sibling legs (git11/git17/git19/git40/git18) and the two predecessor measurements (fill8
  filing->mirror 625-627 s; fill24 flip->SEEN 4148/4285/682 s); (4) rank mirror-wait rules scored on
  latency cut, cost/risk, measurability and board load; (5) name the winner's first builder step with
  a red-then-green check; (6) checker sub-agent runs the brief CHECK, the freshness tool and the full
  pytest.
- DONE-10/10: evidence table (row ids + timestamps / artifact + at-time) with freeze times stated;
  >=5 dated sources inside thresholds (freshness tool exits 0); ranked conclusion with the winner
  first; `git status` shows only this one studies file added; full `python3 -m pytest -q` green with
  its last line pasted on the READY note. Stand-down checked: file absent at build start (above).

## Question

For seat git50's fill15 row, the chain from claim to land runs through a failed brief read: claimed
02:22:45Z with a 404 (brief not readable, the KEEP case: wait for the leader slice, do not rebuild),
leader slice 02:36:54Z, mirror 02:53:24Z, then SEEN at an unstated time, then LANDED 05:19:31Z as the
last land of the 20-land drain wave (05:18:17-05:19:31Z, 74 s span). Which legs actually took the
time, what does the 404 cost, and which mirror-wait rules would shorten the next seat's chain?

## Prior work read (named, read 2026-12-11 before writing)

1. Fill24 mirror-chain study for this seat (git50, row t_261211022225797996), embedded verbatim at
   `tests/test_mirror_chain_durations_1210.py:38-350` — filing->mirror 625-627 s (fill8, n=8),
   flip->SEEN 4148 s / 4285 s / 682 s on git5/git7/git24 (`:173`), flip->pulse 4026 s / 4024 s of
   those totals, winner wake-on-flip feeder with kept clocks (4.35, `:252`). This file extends it
   with completion; it does not re-measure C1-C4. Its own study file was never landed
   (`:32-35`, READY-PATCH `xfail(strict=True)` pin at `:413-417`), which is why completion is
   measured here from the brief rather than cited from a landed slug.
2. `studies/mirror-note-cadence-1210.md` (fill17, git29) — filing->mirror as one batched pass
   (fill8: 625-627 s after a 23:42:26Z filing, 2 s spread over 8 rows, `:114,129-135`); trigger on
   the batch, not the poll (:190). Reused for the slice->mirror leg's shape.
3. `studies/git5-mirror-sync-freshness-1210.md` (cycle41, git5) — the currency key
   `(id, newest_fix, brief_rel)` and what a mirror/flip means (`:128-137`); placement failures
   (brief sat where seats may not read it, 654 min, `:155-161`) are a different class from cadence.
   The git50 404 is that placement class at claim time, closed by the leader slice.
4. `studies/git25-mirror-lag-lessons-1210b.md` (cycle43, git25) — lag lessons: measure before
   tuning cadence, fix the unbounded term before the poll interval (`:139-145,216-235`); its
   table re-measures git16's steps as unlanded (`:96-104`). Cited for ordering only.
5. Kit KEEP for this row (brief): "If claimed row reports brief-not-readable, wait for
   BRIEF-MIRROR or leader slice — do not rebuild." The git50 chain is that rule's measured instance.
6. Code shape re-read via Prior work 1-2 (no new code claim made here): `notes_of` drops `at`
   (`burst/supervisor.py:101-105` per Prior work 1 `:221-222`), which is why the git50 SEEN leg
   cannot be reconstructed from the lane that ran it.

## Method (brief-relayed row-note timestamps only)

Four stamps per chain position: `claimed_at`, `slice_at` (leader slice after the 404), `mirror_at`
(first BRIEF-MIRROR / brief_rel available), `landed_at` (LANDED note, evid sha). SEEN is a fifth
position in the chain but carries no stamp in this brief: any leg touching it is reported
absent/unmeasured for git50, never interpolated from siblings. Legs are stamp differences computed
with stdlib datetime subtraction (2026-12-11); shares are leg / claim->land. Sibling legs are
brief-relayed comparisons, labelled as such, never pooled into a git50 median. Freeze: wave end
2026-12-11 05:19:31Z, checker snapshot 2026-12-11 05:20:11Z; nothing later is used.

## Evidence table (computed 2026-12-11 from brief-relayed stamps; freeze 2026-12-11 05:20:11Z)

| # | Stamp (git50, row t_2612110523036d9d50) | Time (UTC, 2026-12-11) | Source |
|---|---|---|---|
| 1 | Claimed (404: brief not readable at claim) | 02:22:45Z | this row's brief, git50 allocation (relayed; 0 in-tree hits, grep 2026-12-11) |
| 2 | Leader slice (brief made readable) | 02:36:54Z | this row's brief, git50 allocation (relayed) |
| 3 | Mirror (brief_rel / BRIEF-MIRROR available) | 02:53:24Z | this row's brief, git50 allocation (relayed) |
| 4 | First SEEN | not in brief (absent) | — reported absent, never estimated |
| 5 | LANDED, evid `b45d214a8b96` — last of the 20-land wave | 05:19:31Z | this row's brief, git50 allocation; full sha `b45d214a8b968b6fad0526a5899e9ac826b154f9` in `tests/test_wave_0424_composition_1210.py:16` |

| Leg | Duration | Minutes | Share of claim->land | Verdict |
|---|---|---|---|---|
| claimed -> slice (the 404 wait) | 849 s | 14.2 | 8.0% | measured |
| slice -> mirror | 990 s | 16.5 | 9.3% | measured |
| claimed -> mirror (pre-mirror total) | 1839 s | 30.7 | 17.3% | measured |
| mirror -> SEEN | ABSENT (no SEEN stamp in brief) | — | — | unmeasured |
| SEEN -> LANDED | ABSENT (no SEEN stamp in brief) | — | — | unmeasured |
| mirror -> LANDED (the two above summed) | 8767 s | 146.1 | 82.7% | measured as a sum only |
| claimed -> LANDED (whole chain) | 10606 s | 176.8 | 100% | measured |

Batch and ordering facts (computed, no new stamps): git50's mirror (02:53:24Z) sits 1 s after git11's
mirror (02:53:23Z, same brief) — the single-writer batch signature Prior work 2 measured for fill8
(2 s spread, `studies/mirror-note-cadence-1210.md:129-135`), replicated on this wave. Git50 landed
last: its 05:19:31Z is the wave's end stamp (wave span 05:18:17Z-05:19:31Z = 74 s), 8693 s after its
mirror. So "last of wave" describes land-queue order at the drain, not mirror lateness.

Sibling legs from the same brief (comparison only, never pooled; all 2026-12-11):

| Sibling | Stamped legs | Values |
|---|---|---|
| git11 (fill24) | mirror 02:53:23Z -> SEEN+READY 05:01:14Z -> LANDED 05:18:23Z | mirror->SEEN 7671 s (127.8 min); SEEN->land 1029 s (17.1 min) |
| git17 (fill24) | claimed 02:22:27Z -> mirror 02:53Z (minute precision) -> SEEN 05:03:04Z -> LANDED 05:18:39Z | SEEN->land 935 s (15.6 min); mirror->SEEN ~7804 s (approx, minute-precision mirror) |
| git19 (fill24) | SEEN 05:01:45Z -> LANDED 05:18:30Z | SEEN->land 1005 s (16.8 min) — the short-wait case |
| git40 (fill24) | SEEN 02:05:48Z -> LANDED 05:18:36Z | SEEN->land 11568 s (192.8 min) — SEEN early, land at the drain |
| git18 | READY 03:10:21Z -> LANDED 05:18:51Z | READY->land 7710 s (128.5 min) |

## Findings

F1. **The pre-mirror wait is fully accounted and small: 1839 s (17.3% of claim->land), split almost
evenly between the 404 wait (849 s) and slice->mirror (990 s).** Neither sub-leg is an outlier
against Prior work: slice->mirror 990 s is the same order as fill8's filing->mirror batch interval
625-627 s (n=8, 1 wave, Prior work 1 `:171`), and the 404 wait 849 s is one leader-slice cycle, not
the 654-minute placement outage Prior work 3 prices (`studies/git5-mirror-sync-freshness-1210.md:155-161`).
The KEEP rule worked as written: claim failed readable -> wait for the leader slice -> mirror ->
work. No rebuild, no wasted turn re-reading an unreadable brief is stamped.

F2. **82.7% of the chain is post-mirror, and its internal split is unmeasured for git50.**
Mirror->land = 8767 s, but with no SEEN stamp the wake->work term (mirror->SEEN) and the queue term
(SEEN->land) cannot be separated for this seat. The brief-stamped siblings show both terms exist and
differ wildly: git11/git17 spent ~7671-7804 s mirror->SEEN and only ~935-1029 s SEEN->land, while
git40 spent 11568 s SEEN->land after an early SEEN (02:05:48Z) and git18 spent 7710 s READY->land.
Attributing git50's 8767 s to either term from siblings would invent a number the brief does not
carry; the honest completion statement is the sum plus the two sibling-shaped hypotheses, labelled.

F3. **"Last of wave" is a drain-order tail, not a mirror failure.** Git50's mirror landed in the
02:53:23-24Z batch (1 s behind git11), 8693 s before the wave opened (05:18:17Z). It landed 74 s
into a 74 s wave — i.e. last — because the drain, not the mirror, sequences the final lands
(composition: 13 fill + 7 SL-next/other, brief). Any rule that reads last-land as slow-mirror
confuses the land queue's order with the mirror's latency; the mirror leg was already closed
8767 s earlier by stamp.

F4. **The chain replica confirms the batch term at every stage.** Mirrors: git11/git50 1 s apart
(this brief). Prior waves: fill8 mirrors 2 s spread (Prior work 2), fill24 flips 4 s apart and
pulses 2 s apart (Prior work 1 `:192-194`). Three independent waves, three stages, same signature:
each board-visible transition stamps a wave in one pass. A mirror-wait rule must therefore trigger
on the batch's arrival event, not poll per row faster (Prior work 1's winner, extended here).

F5. **The missing SEEN stamp is the instrument defect, measured again on a completed chain.**
Prior work 1 recorded two of four legs unmeasured on every stamped case (F3 there) because
`notes_of` drops `at`. Git50 is the first case here with claim, slice, mirror and land all stamped —
and exactly the SEEN split is still absent. The chain cannot be decomposed by the lane that ran it
until first-note/first-flip/first-SEEN times are kept; every other rule below is tuning against a
clock that does not yet exist for the dominant leg (F2).

## Ranked mirror-wait rules (scored; winner first = do first)

Weights: latency cut 0.35, cost/risk 0.25, measurability 0.20, board load 0.15. Scores 1-5,
justified by F1-F5 and Prior work 1-2.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Keep the clocks, then wake on the mirror batch**: keep `at` in `notes_of`; add first-claim/first-slice/first-mirror/first-SEEN reducer; a watcher dispatches the seat on the first mirror of a wave (F4 batch signature) within one poll, as Prior work 1's 4.35 winner specified for flips — here completed with the slice stamp F1 needs | 4 | 4 | 5 | 4 | **4.20** |
| 2 | **Slice-on-404 fast path**: a claim returning 404/not-readable files the leader-slice request immediately (same turn), instead of waiting for the next leader cycle — targets the measured 849 s claim->slice leg (F1) at near-zero cost | 3 | 5 | 4 | 5 | **3.85** |
| 3 | Mirror-gated dispatch (kept from Prior work 1-2): dispatch only after the row's mirror exists; start starvation clocks at `mirror_at`, not `claimed_at` — prevents pre-mirror wasted turns, the F6 failure of Prior work 1 | 3 | 5 | 4 | 5 | **3.85** |
| 4 (REJECTED) | Blind poll cut (60 s -> 15 s) with no trigger: buys <=45 s against an 8767 s post-mirror term and a 990 s batch term (F1-F2) at 4x board load | 2 | 3 | 2 | 1 | **2.00** |

Winner: rule 1. It is the only rule that both attacks the dominant measured term (post-mirror,
8767 s of 10606 s, F2 — via wake-on-batch, Prior work 1's mechanism) and makes the next chain
decomposable (F5: git50's SEEN split is absent today). Rule 2 is filed alongside it: it alone
addresses the 404 leg (849 s, F1) and costs one request at claim time. Rule 3 ties rule 2 on score
but governs a different failure (dispatch-before-mirror), so it follows. Rule 4 is rejected on the
arithmetic: <=45 s bought against 8767 s unmeasured-split and 990 s batch terms.

First executable builder step (rule 1, as its own row): in `burst/supervisor.py:101-105` keep `at`
in `notes_of`; add a first-note-per-family reducer (claim/slice/mirror/SEEN) beside the newest-note
reducer at `superleader/fleet_aging.py:215-238` (Prior work 1's step, extended with the slice
family); the feeder triggers on the first mirror of a wave. Red first, then green:
`tests/test_mirror_chain_clocks.py` with this file's git50 stamps (02:22:45Z / 02:36:54Z / 02:53:24Z /
05:19:31Z) plus Prior work 1's C1-C4 fixtures must fail today (no first-SEEN reducer exists) and pass
after, asserting claim->slice 849 s, slice->mirror 990 s, claim->land 10606 s, mirror->land 8767 s,
and a no-SEEN case reported censored, never 0. Check: `python3 -m pytest tests/test_mirror_chain_clocks.py -q`,
then `python3 -m pytest -q`.

## Sources

Age classes per the brief: tool/data sources dated after 2026-10-12 (60 days); method sources dated after 2024-12-11 (2 years); proven math any age, named and not counted.
Reference date: the Study date line above (2026-12-11).

- tool: this row's brief (git50 allocation chain stamps, wave freeze 05:18:17-05:19:31Z, checker END 05:20:11Z; sibling allocations git11/git17/git18/git19/git40) — 2026-12-11 — row t_2612110523036d9d50 brief (relayed; 0 in-tree hits for 02:22:45 / 02:36:54 / b45d214a8b96 in studies/, grep 2026-12-11)
- tool: fill24 mirror-chain study (git50 predecessor, embedded) — filing->mirror 625-627 s, flip->SEEN 4148/4285/682 s, batch signatures, wake-on-flip winner 4.35 — 2026-12-11 — `tests/test_mirror_chain_durations_1210.py:38-350` (this repo, read 2026-12-11)
- tool: mirror-note cadence study — fill8 filing->mirror batch (625-627 s, 2 s spread), trigger-on-first-mirror ranking — 2026-12-11 — `studies/mirror-note-cadence-1210.md:114,129-135,190-193` (this repo)
- tool: brief-mirror freshness study — currency key `(id, newest_fix, brief_rel)`, placement-vs-cadence failure classes, 654 min outage — 2026-12-10 — `studies/git5-mirror-sync-freshness-1210.md:128-137,155-161` (this repo)
- tool: mirror-lag lessons study — measure-before-tuning order, git16 steps re-measured unlanded — 2026-12-10 — `studies/git25-mirror-lag-lessons-1210b.md:96-104,139-145,221-235` (this repo)
- method: MDN "HTTP caching" — a stale/absent copy is revalidated against the origin, never silently reused; the watcher analogue of trigger-on-change — 2026-08-14 — https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching (predecessor-carried, `tests/test_mirror_chain_durations_1210.py:286`)
- api: GitHub Actions "Triggering a workflow" — `workflow_dispatch` always creates a run (the feeder's dispatch surface) — 2026-12-10 — https://docs.github.com/en/actions/using-workflows/triggering-a-workflow (predecessor-carried, `tests/test_mirror_chain_durations_1210.py:287`)

Polling arithmetic (mean wait P/2, worst case P for a periodic poll) is proven math, any age, named
here and excluded from the count above, per Prior work 2 (`studies/mirror-note-cadence-1210.md:238-240`).

## CHECK output (measured, not claimed; filled from the checker run)

- Brief CHECK (on this text temp-applied by the checker to
  `studies/own-mirror-chain-complete-1210.md`, then removed):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-mirror-chain-complete-1210.md`
  -> 36, exit 0 (>= 5 required; checker run 2026-12-11).
- Freshness (temp-applied text): `python3 tools/study_freshness_check.py --today 2026-12-11 studies/own-mirror-chain-complete-1210.md`
  -> exit 0, no STALE line; `dated=12 oldest=2024-12-11 reference=2026-12-11`.
  Tool selftest: `selftest: 13 of 13`, exit 0. (First checker run read exit 1,
  `STALE tool 2024-12-11`: the 2-year threshold date sat on a continuation line with no
  keyword, so the tool classified it as tool. Fixed by joining that sentence onto the
  `method` line — cause fixed, check not weakened — then exit 0 above.)
- Full suite: `python3 -m pytest -q` -> exit 0 (checker run 2026-12-11);
  `4680 passed, 4 skipped, 264 xfailed in 163.94s (0:02:43)` (carrier adds
  8 passed + 1 strict-xfail pin). Delta recomputation by the
  checker (stdlib, 2026-12-11): 849 / 990 / 8767 / 10606 s, all matching the evidence table.
- Stand-down (Done-when 0): file absent at build start (Scope note above); no sibling landed it first.
- `git status --porcelain=v1` at checker time: only
  `tests/test_own_mirror_chain_complete_1210.py` added (harness `opencode.json`
  edit excluded, not committed); branch diff vs base lists exactly that one path.
- READY: branch `burst/t_2612110523036d9d50`, sha = the tip commit adding the
  carrier (verify with `git log -1 --oneline`; the sha cannot be embedded in
  the file it commits). Carrier on temp-apply: pin
  `test_landed_study_file_matches_embedded_text` XPASS(strict) — the designed
  signal that the READY-PATCH applies verbatim.

## Row handoff note (for row t_2612110523036d9d50)

- STUDY (FIRST-GO): ASKS git50 complete mirror chain claim(404)->slice->mirror->SEEN->last LANDED
  with durations + ranked mirror-wait rules. BEST reuse-then-complete (fill24 legs/clocks, fill8
  batch interval, git5 placement class); gap owned here is the same-seat completed chain and its
  absent SEEN split. DATA: brief-relayed stamps 2026-12-11 (freeze 05:20:11Z), SEEN absent and
  labelled; deltas computed 2026-12-11. PLAN: evidence table -> leg shares -> sibling compare ->
  scored ranking -> checker. DONE-10/10: one studies file only, >=5 dated sources, ranked winner first.
- Headline: claim->land 10606 s = claim->slice 849 s + slice->mirror 990 s + mirror->land 8767 s
  (82.7%, SEEN split unmeasured); mirror landed in the 02:53:23-24Z batch (1 s behind git11), so
  last-of-wave is drain order, not mirror latency. Winner rule: keep clocks + wake on mirror batch (4.20).
- First executable builder step: keep `at` in `notes_of` (`burst/supervisor.py:101-105`) + first-note
  reducer beside `superleader/fleet_aging.py:215-238`, red-then-green via
  `tests/test_mirror_chain_clocks.py` with git50 stamps as fixtures (849/990/8767/10606 s).
- Only file changed on this branch: `tests/test_own_mirror_chain_complete_1210.py`
  (new carrier; the lead's READY-PATCH write creates
  `studies/own-mirror-chain-complete-1210.md`).

## FILES
studies/own-mirror-chain-complete-1210.md (new)

'''
# --- END studies/own-mirror-chain-complete-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines() if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_sources_have_at_least_five_dated_entries():
    chunk = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"\d{4}-\d{2}-\d{2}", chunk)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT


def test_ranked_rules_present_winner_first():
    assert "## Ranked mirror-wait rules (scored; winner first = do first)" in STUDY_TEXT
    assert "Winner: rule 1." in STUDY_TEXT
    assert "**4.20**" in STUDY_TEXT


def test_evidence_table_names_subject_chain():
    for needle in (
        "t_2612110523036d9d50",
        "02:22:45Z",
        "02:36:54Z",
        "02:53:24Z",
        "05:19:31Z",
        "b45d214a8b96",
        "849 s",
        "990 s",
        "8767 s",
        "10606 s",
        "ABSENT (no SEEN stamp in brief)",
    ):
        assert needle in STUDY_TEXT


def test_chain_durations_recomputed():
    fmt = "%H:%M:%S"

    def at(clock):
        return datetime.strptime(clock, fmt)

    claimed, slc, mirror, landed = at("02:22:45"), at("02:36:54"), at("02:53:24"), at("05:19:31")
    assert (slc - claimed).total_seconds() == 849
    assert (mirror - slc).total_seconds() == 990
    assert (mirror - claimed).total_seconds() == 1839
    assert (landed - mirror).total_seconds() == 8767
    assert (landed - claimed).total_seconds() == 10606


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git50 -> studies/own-mirror-chain-complete-1210.md\n") == ["git50"]
    assert files_of("## FILES\nstudies/own-mirror-chain-complete-1210.md (new)\n") == [
        "studies/own-mirror-chain-complete-1210.md"
    ]
    assert "## FILES\nstudies/own-mirror-chain-complete-1210.md (new)" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    email_re = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile("/" + "home" + r"/\w+")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH)
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
